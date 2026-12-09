# Maatsii MCP in VS Code

## Steps

1. Click Install in VS Code in the README, or run the command below.
2. Or add the config below to `.vscode/mcp.json` in your workspace.
3. Open the Chat view, pick Agent mode, and check that the maatsii tools are listed.

## Config

```json
{
  "servers": {
    "maatsii": {
      "type": "http",
      "url": "https://mcp.maatsii.com/mcp"
    }
  }
}
```
File in this repo: [`configs/vscode.mcp.json`](../../configs/vscode.mcp.json).

## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
