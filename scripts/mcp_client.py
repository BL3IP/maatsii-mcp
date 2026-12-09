"""Tiny MCP client used by the scripts in this folder. Standard library only."""

import json
import urllib.request

MCP = "https://mcp.maatsii.com/mcp"
HEADERS = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
           "MCP-Protocol-Version": "2025-06-18"}
_session = {"id": None, "n": 0}


def rpc(method: str, params: dict | None = None, notify: bool = False) -> dict:
    """One JSON RPC call over streamable HTTP. Handles plain JSON and SSE replies."""
    _session["n"] += 1
    body = {"jsonrpc": "2.0", "method": method, "params": params or {}}
    if not notify:
        body["id"] = _session["n"]
    headers = dict(HEADERS)
    if _session["id"]:
        headers["Mcp-Session-Id"] = _session["id"]
    req = urllib.request.Request(MCP, json.dumps(body).encode(), headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            _session["id"] = r.headers.get("Mcp-Session-Id") or _session["id"]
            raw = r.read().decode()
    except urllib.error.HTTPError:
        if notify:
            return {}
        raise
    if notify or not raw.strip():
        return {}
    for line in raw.splitlines():
        if line.startswith("data:"):
            return json.loads(line[5:])
    return json.loads(raw)


def connect() -> dict:
    info = rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                              "clientInfo": {"name": "maatsii-example", "version": "1"}})["result"]
    rpc("notifications/initialized", notify=True)
    return info


def tool_text(name: str, args: dict) -> str:
    result = rpc("tools/call", {"name": name, "arguments": args})["result"]
    return "\n".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
