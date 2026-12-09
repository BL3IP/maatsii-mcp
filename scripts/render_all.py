"""Render the marked blocks in README.md from data/facts.json. Standard library only.

Run: python3 scripts/render_all.py --check   (exit 1 if a block would change)
     python3 scripts/render_all.py --write
Never edit text between the markers by hand.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def facts_block(f: dict) -> str:
    age = f["frame_age"]
    return "\n".join([
        "| | |", "|---|---|",
        f"| Charts | {f['charts']} in {f['groups']} groups, tick to daily |",
        f"| Tools | {f['tools']}, all read only |",
        f"| Setups | {f['setups']['total']} ({f['setups']['fan']} Fan, {f['setups']['tick']} Tick). Names and playbooks are returned by the connector |",
        f"| Prompts and resources | {f['prompts']} prompt, {f['resources']} resources |",
        f"| Frame | {f['frame']['width']}x{f['frame']['height']} {f['frame']['format']}. Median age {age['median_ms'] / 1000:.1f} s (measured {age['measured']}) |",
        "| Auth | None. No API key |",
        f"| Server | `{f['server_name']}`, version read live in the badge above |",
    ])


def main() -> int:
    f = json.loads((ROOT / "data" / "facts.json").read_text())
    readme = ROOT / "README.md"
    text = readme.read_text()
    new = re.sub(r"(<!-- facts:start -->\n).*?(\n<!-- facts:end -->)", lambda m: m.group(1) + facts_block(f) + m.group(2), text, flags=re.S)
    if "--write" in sys.argv:
        readme.write_text(new)
        print("rendered")
        return 0
    if new != text:
        print("README facts block is out of date. Run: python3 scripts/render_all.py --write")
        return 1
    print("rendered blocks are up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
