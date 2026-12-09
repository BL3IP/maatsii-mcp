"""List the Maatsii MCP tools. Standard library only.

Run: python3 examples/python/list_tools.py
"""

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


if __name__ == "__main__":
    info = connect()
    tools = rpc("tools/list")["result"]["tools"]
    print(info["serverInfo"]["name"], info["serverInfo"]["version"])
    for t in tools:
        print(" ", t["name"])
    print(len(tools), "tools")
