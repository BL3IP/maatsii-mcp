# Maatsii MCP in Cursor

## Steps

1. Click the Add to Cursor button in the README, or open Cursor Settings, MCP, Add new server.
2. Paste the config below into `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project).
3. Restart Cursor or toggle the server off and on.

## Config

```json
{
  "mcpServers": {
    "maatsii": {
      "url": "https://mcp.maatsii.com/mcp"
    }
  }
}
```
File in this repo: [`configs/cursor.mcp.json`](../../configs/cursor.mcp.json).

## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
