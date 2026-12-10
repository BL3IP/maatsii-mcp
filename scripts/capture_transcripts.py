"""Capture real transcripts of a few tool calls into examples/transcripts/. Standard library only.

Run: python3 scripts/capture_transcripts.py
Every request and response is real, from https://mcp.maatsii.com/mcp. Only two changes are made:
inline JPEG data is replaced by a one line note with its size, and long outputs are cut where marked.
The script stops without writing if any response contains an em dash or en dash.
"""
import base64
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mcp_client as m  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "examples" / "transcripts"
DASH = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
CALLS = [
    ("get-chart", "maatsii_get_chart", {"id_or_ticker": "c5"}, None),
    ("get-group", "maatsii_get_group", {"group": "NQ"}, None),
    ("get-concept", "maatsii_get_concept", {"concept": "confluence"}, None),
    ("chart-map", "maatsii_chart_map", {}, 1200),
]


def render(content: list[dict], cut: int | None) -> str:
    parts = []
    for c in content:
        if c.get("type") == "image":
            size = len(base64.b64decode(c.get("data", "")))
            parts.append(f"[image: {c.get('mimeType')}, {size:,} bytes, data omitted from this transcript]")
        elif c.get("type") == "text":
            text = c["text"]
            if cut and len(text) > cut:
                text = text[:cut] + f"\n[cut here: {len(c['text']):,} characters in total]"
            parts.append(text)
    return "\n\n".join(parts)


def page(title: str, request: dict, body: str, when: str) -> str:
    return (f"# {title}\n\nCaptured {when} from https://mcp.maatsii.com/mcp with `scripts/capture_transcripts.py`.\n\n"
            f"## Request\n\n```json\n{json.dumps(request, indent=2)}\n```\n\n## Response\n\n```text\n{body}\n```\n")


def main() -> int:
    when = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    pages = {}
    info = m.connect()
    init_req = {"method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                                                   "clientInfo": {"name": "maatsii-example", "version": "1"}}}
    pages["initialize"] = page("initialize", init_req, json.dumps(info, indent=2), when)
    tools = m.rpc("tools/list")["result"]["tools"]
    rows = [{"name": t["name"], "required": t.get("inputSchema", {}).get("required", [])} for t in tools]
    pages["tools-list"] = page("tools/list", {"method": "tools/list"},
                               "Names and required arguments only. Full descriptions: docs/tools.md\n\n" + json.dumps(rows, indent=2), when)
    for slug, name, args, cut in CALLS:
        req = {"method": "tools/call", "params": {"name": name, "arguments": args}}
        res = m.rpc("tools/call", {"name": name, "arguments": args})["result"]
        pages[slug] = page(f"tools/call {name}", req, render(res.get("content", []), cut), when)
    bad = [k for k, v in pages.items() if DASH.search(v)]
    if bad:
        print(f"stopped: dash found in {bad}; nothing written")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    order = ["initialize", "tools-list", "get-chart", "get-group", "get-concept", "chart-map"]
    for i, k in enumerate(order, 1):
        (OUT / f"{i:02d}-{k}.md").write_text(pages[k])
    index = ["# Transcripts", "", f"Real calls to the Maatsii connector, captured {when}. Rerun `python3 scripts/capture_transcripts.py` to refresh.", ""]
    index += [f"{i}. [{k}]({i:02d}-{k}.md)" for i, k in enumerate(order, 1)]
    (OUT / "README.md").write_text("\n".join(index) + "\n")
    print(f"wrote {len(order) + 1} files to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
