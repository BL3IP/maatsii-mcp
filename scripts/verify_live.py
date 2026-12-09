"""Check the live connector against data/facts.json. Standard library only. No secrets.

Run: python3 scripts/verify_live.py
Fails loudly when a count or version differs. A failure means: update data/facts.json from live,
run scripts/render_all.py --write, and open a pull request. Never edit live to match the docs.
"""
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mcp_client import connect, rpc, tool_text  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "https://registry.modelcontextprotocol.io/v0/servers?search=com.maatsii"


def get(url: str) -> dict:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "maatsii-verify/1"}), timeout=40) as r:
        return json.loads(r.read())


def main() -> int:
    facts = json.loads((ROOT / "data" / "facts.json").read_text())
    info = connect()
    tools = rpc("tools/list")["result"]["tools"]
    cmap = json.loads(tool_text("maatsii_chart_map", {}))
    setups = json.loads(tool_text("maatsii_list_setups", {"type": "ALL", "detail": "card"}))["setups"]
    health = get("https://mcp.maatsii.com/healthz")
    latest = [s["server"]["version"] for s in get(REGISTRY)["servers"]
              if s.get("_meta", {}).get("io.modelcontextprotocol.registry/official", {}).get("isLatest")]
    checks = [
        ("tools", facts["tools"], len(tools)),
        ("charts", facts["charts"], cmap["totalCharts"]),
        ("chart entries", facts["charts"], len(cmap["charts"])),
        ("groups", facts["groups"], cmap["totalGroups"]),
        ("tick charts", facts["tick_charts"], len(cmap.get("tickCharts", []))),
        ("setups", facts["setups"]["total"], len(setups)),
        ("fan setups", facts["setups"]["fan"], sum(s["id"].startswith("#") for s in setups)),
        ("tick setups", facts["setups"]["tick"], sum(s["id"].startswith("T") for s in setups)),
        ("healthz ok", True, health.get("ok")),
        ("healthz version equals serverInfo", info["serverInfo"]["version"], health.get("version")),
        ("server version equals registry latest", (latest or [None])[0], info["serverInfo"]["version"]),
    ]
    bad = 0
    for name, want, got in checks:
        ok = want == got
        bad += not ok
        print(("PASS" if ok else "FAIL"), name + ":", "expected", want, "live", got)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
