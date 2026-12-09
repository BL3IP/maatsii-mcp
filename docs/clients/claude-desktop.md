# Maatsii MCP in Claude Desktop

## Steps

1. Preferred: Settings, Connectors, Add custom connector, paste the URL, no authentication.
2. Alternative: add the stdio bridge config below to `claude_desktop_config.json`. It needs Node.js.
3. Restart Claude Desktop.

## Config

```json
{
  "mcpServers": {
    "maatsii": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.maatsii.com/mcp"
      ]
    }
  }
}
```
File in this repo: [`configs/claude-desktop.json`](../../configs/claude-desktop.json).

## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
