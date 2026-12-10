"""Use Maatsii as a remote MCP tool in the grok Responses API. Standard library only.

Run: XAI_API_KEY=... python3 examples/grok/responses_mcp.py
The default model is the one the xAI remote MCP guide uses on 2026-12-09.
Set MODEL to use another model your account has.
"""
import json
import os
import urllib.request

API = "https://api.x.ai/v1/responses"
MODEL = os.environ.get("MODEL", "grok-4.7")
body = {
    "model": MODEL,
    "input": "List the maatsii tools, then say how many there are.",
    "tools": [{"type": "mcp", "server_url": "https://mcp.maatsii.com/mcp", "server_label": "maatsii"}],
}
req = urllib.request.Request(API, json.dumps(body).encode(), {
    "Content-Type": "application/json", "Authorization": "Bearer " + os.environ["XAI_API_KEY"]})
with urllib.request.urlopen(req, timeout=180) as r:
    out = json.loads(r.read())
for item in out.get("output", []):
    if item.get("type") == "mcp_list_tools":
        print(len(item.get("tools", [])), "tools")
    for part in item.get("content", []) or []:
        if part.get("type") == "output_text":
            print(part["text"])
