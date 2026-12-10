# Maatsii MCP in Gemini CLI

## Steps

1. Run the command below in a terminal.
2. Run `gemini mcp list`. It should show `maatsii` as Connected.

## Config

```bash
gemini mcp add --transport http --scope user maatsii https://mcp.maatsii.com/mcp
```

Or add this to `~/.gemini/settings.json` (user) or `.gemini/settings.json` (project). Same block: [configs/gemini-cli.settings.json](../../configs/gemini-cli.settings.json).

```json
{
  "mcpServers": {
    "maatsii": {
      "url": "https://mcp.maatsii.com/mcp",
      "type": "http"
    }
  }
}
```

Gemini CLI does not use MCP servers in a folder you have not trusted. If `gemini mcp list` shows `Disabled`, open `gemini` in that folder and trust it when asked. It also refuses to write project settings there, so use `--scope user` or trust the folder first.

Checked on 2026-12-09 with Gemini CLI 0.72.1: the command writes the block above and, in a trusted folder, `gemini mcp list` reports Connected.

## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
