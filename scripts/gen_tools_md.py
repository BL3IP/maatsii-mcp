"""Print the tools table from the live tools/list, using our own descriptions from data/tools.json.

Run: python3 scripts/gen_tools_md.py
Fails if the live tool names differ from data/tools.json, so a new tool never ships undocumented.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mcp_client import connect, rpc  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ours = {t["name"]: t for t in json.loads((ROOT / "data" / "tools.json").read_text())["tools"]}
    connect()
    live = rpc("tools/list")["result"]["tools"]
    if {t["name"] for t in live} != set(ours):
        print("tool names differ. live:", sorted(t["name"] for t in live), "docs:", sorted(ours))
        return 1
    print("| Tool | What it does | Required arguments |")
    print("|---|---|---|")
    for t in live:
        req = ", ".join("`" + r + "`" for r in t["inputSchema"].get("required", [])) or "none"
        print("| `" + t["name"] + "` | " + ours[t["name"]]["description"] + " | " + req + " |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
