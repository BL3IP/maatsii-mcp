"""Print the one click install links. Standard library only.

Run: python3 scripts/gen_install_links.py
GitHub strips custom URL schemes in READMEs, so these are the https forms.
"""
import base64
import json
import urllib.parse

MCP = "https://mcp.maatsii.com/mcp"
cursor = base64.b64encode(json.dumps({"url": MCP}, separators=(",", ":")).encode()).decode()
vscode = urllib.parse.quote(json.dumps({"type": "http", "url": MCP}, separators=(",", ":")), safe="")
print("cursor  ", "https://cursor.com/install-mcp?name=maatsii&config=" + urllib.parse.quote(cursor, safe=""))
print("vscode  ", "https://vscode.dev/redirect/mcp/install?name=maatsii&config=" + vscode)
print("insiders", "https://insiders.vscode.dev/redirect/mcp/install?name=maatsii&config=" + vscode + "&quality=insiders")
