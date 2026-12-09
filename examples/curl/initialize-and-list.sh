#!/usr/bin/env bash
# Initialize, then list the tools, with curl only.
set -euo pipefail
URL="https://mcp.maatsii.com/mcp"
H=(-H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" -H "MCP-Protocol-Version: 2025-06-18")
parse() { python3 -c 'import sys,json
raw=sys.stdin.read()
data=[l[5:] for l in raw.splitlines() if l.startswith("data:")]
print(json.dumps(json.loads(data[0] if data else raw)))'; }
curl -s "${H[@]}" -X POST "$URL" -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"1"}}}' | parse | python3 -c 'import sys,json; d=json.load(sys.stdin)["result"]["serverInfo"]; print(d["name"], d["version"])'
curl -s "${H[@]}" -X POST "$URL" -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' | parse | python3 -c 'import sys,json; t=json.load(sys.stdin)["result"]["tools"]; [print(" ", x["name"]) for x in t]; print(len(t), "tools")'
