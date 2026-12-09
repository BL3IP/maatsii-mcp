"""Use Maatsii as a remote MCP tool in the openai Responses API. Standard library only.

Run: OPENAI_API_KEY=... python3 examples/openai/responses_mcp.py
Set MODEL to a model your account can use. The default below may not match your account.
"""
import json
import os
import urllib.request

API = "https://api.openai.com/v1/responses"
MODEL = os.environ.get("MODEL", "gpt-5")
body = {
    "model": MODEL,
    "input": "List the maatsii tools, then say how many there are.",
    "tools": [{"type": "mcp", "server_url": "https://mcp.maatsii.com/mcp", "server_label": "maatsii", "require_approval": "never"}],
}
req = urllib.request.Request(API, json.dumps(body).encode(), {
    "Content-Type": "application/json", "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]})
with urllib.request.urlopen(req, timeout=180) as r:
    out = json.loads(r.read())
for item in out.get("output", []):
    if item.get("type") == "mcp_list_tools":
        print(len(item.get("tools", [])), "tools")
    for part in item.get("content", []) or []:
        if part.get("type") == "output_text":
            print(part["text"])
