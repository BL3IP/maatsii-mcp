"""Render costs from data/costs.json. Standard library only.

Run: python3 scripts/render_costs.py --check [--max-age DAYS]   exit 1 if anything would change
     python3 scripts/render_costs.py --write
Computes maatsii_monthly_usd per row and the summary, then fills the marked blocks:
  docs/costs.md      <!-- costs:start --> ... <!-- costs:end -->
  README.md          <!-- support:start --> ... <!-- support:end -->
  docs/media-kit.md  <!-- costs-summary:start --> ... <!-- costs-summary:end -->
Never edit text between the markers by hand. Never type a total.
"""
import datetime as dt
import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "costs.json"
STATUS = {"receipt": "Confirmed from receipt", "owner": "Confirmed by owner",
          "verified": "Verified", "estimated": "Estimated"}
SPONSORS = "https://github.com/sponsors/BL3IP"


def cents(x) -> Decimal:
    return Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP)


def usd(x: Decimal) -> str:
    return f"${x:,.2f}"


def compute(d: dict) -> dict:
    confirmed = estimated = Decimal(0)
    for r in d["rows"]:
        if r["status"] not in STATUS:
            raise SystemExit(f"row {r['id']}: unknown status {r['status']!r}")
        bill = cents(r["monthly_usd"]) / (12 if r["billing"] == "yearly" else 1)
        m = cents(bill * Decimal(r["maatsii_share_pct"]) / 100)
        r["maatsii_monthly_usd"] = float(m)
        if r["status"] == "estimated":
            estimated += m
        else:
            confirmed += m
    total = confirmed + estimated
    covered = cents(d["sponsors_monthly_usd"])
    d["summary"] = {
        "confirmed_usd": float(confirmed),
        "estimated_usd": float(estimated),
        "including_estimated_usd": float(total),
        "sponsors_usd": float(covered),
        "covered_pct": int((covered * 100 / total).to_integral_value(ROUND_HALF_UP)) if total else 0,
        "goal_usd": d["goal_monthly_usd"],
    }
    return d


def bar(pct: int) -> str:
    filled = min(20, pct // 5)
    return "[" + "#" * filled + "." * (20 - filled) + f"] {pct}%"


def costs_block(d: dict) -> str:
    s = d["summary"]
    lines = [f"Maatsii is free to use. This is what it costs to run, updated {d['as_of']}.", "",
             "| Line item | Vendor | Plan | Billed | Maatsii share | Maatsii monthly | Status |",
             "|---|---|---|---|---|---|---|"]
    for r in d["rows"]:
        lines.append(f"| {r['line_item']} | {r['vendor']} | {r['plan']} | {r['billing']} | {r['maatsii_share_pct']}% "
                     f"| {usd(cents(r['maatsii_monthly_usd']))} | {STATUS[r['status']]} |")
    lines += ["",
              f"**Confirmed:** {usd(cents(s['confirmed_usd']))} a month.",
              "",
              f"**Including estimated power:** {usd(cents(s['including_estimated_usd']))} a month.",
              "",
              f"**Covered by sponsors so far:** {usd(cents(s['sponsors_usd']))} ({s['covered_pct']}%), as of {d['sponsors_as_of']}.",
              "",
              f"**Funding goal:** ${s['goal_usd']:,} a month, the same goal as on [GitHub Sponsors]({SPONSORS}).",
              "",
              "```text",
              bar(s["covered_pct"]),
              "```",
              "",
              d["power_note"],
              "",
              "Notes per line:",
              ""]
    lines += [f"- {r['id']}. {r['note']}" for r in d["rows"] if r["note"]]
    return "\n".join(lines)


def support_block(d: dict) -> str:
    s = d["summary"]
    return "\n".join([
        f"Maatsii is free to use. Running it costs {usd(cents(s['including_estimated_usd']))} a month including estimated power. "
        f"Sponsors cover {s['covered_pct']}%.",
        "",
        f"[Sponsor on GitHub]({SPONSORS}). [What it costs](docs/costs.md). [What more compute unlocks](docs/compute-roadmap.md). "
        "[Get involved](docs/get-involved.md). [Sponsors](SPONSORS.md).",
    ])


def summary_block(d: dict) -> str:
    s = d["summary"]
    return "\n".join([
        f"- Confirmed monthly cost: {usd(cents(s['confirmed_usd']))}.",
        f"- Including estimated power: {usd(cents(s['including_estimated_usd']))}.",
        f"- Covered by sponsors: {usd(cents(s['sponsors_usd']))} ({s['covered_pct']}%). Goal: ${s['goal_usd']:,} a month.",
        f"- Full table: [docs/costs.md](costs.md). Source: `data/costs.json`, as of {d['as_of']}.",
    ])


def fill(path: Path, name: str, body: str) -> tuple[str, str]:
    old = path.read_text()
    pat = re.compile(rf"(<!-- {name}:start -->\n)(?:.*?\n)?(<!-- {name}:end -->)", re.S)
    if not pat.search(old):
        raise SystemExit(f"{path.relative_to(ROOT)}: markers for {name} not found")
    return old, pat.sub(lambda m: m.group(1) + body + "\n" + m.group(2), old)


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] not in ("--check", "--write"):
        print(__doc__)
        return 2
    raw = DATA.read_text()
    d = compute(json.loads(raw))
    targets = {DATA: (raw, json.dumps(d, indent=2) + "\n")}
    for rel, name, fn in (("docs/costs.md", "costs", costs_block), ("README.md", "support", support_block),
                          ("docs/media-kit.md", "costs-summary", summary_block)):
        targets[ROOT / rel] = fill(ROOT / rel, name, fn(d))
    stale = [p for p, (old, new) in targets.items() if old != new]
    if args[0] == "--write":
        for p in stale:
            p.write_text(targets[p][1])
        print(f"rendered {len(stale)} file(s)")
        return 0
    for p in stale:
        print(f"out of date: {p.relative_to(ROOT)}. Run: python3 scripts/render_costs.py --write")
    if "--max-age" in args:
        days = int(args[args.index("--max-age") + 1])
        age = (dt.date.today() - dt.date.fromisoformat(d["as_of"])).days
        if age > days:
            print(f"data/costs.json as_of {d['as_of']} is {age} days old (limit {days}). Recheck every row and update as_of.")
            stale.append(DATA)
    if not stale:
        print("costs are rendered and current")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
