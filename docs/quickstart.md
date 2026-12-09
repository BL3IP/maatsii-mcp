# Quickstart

Endpoint: `https://mcp.maatsii.com/mcp`. Streamable HTTP. No API key.

## Claude Code

```bash
claude mcp add --transport http maatsii https://mcp.maatsii.com/mcp
```

## Any other client

Add a remote MCP server with the URL above and no authentication. Per client steps: [clients](clients/).

## First prompts

- "List the maatsii tools." Expect 10.
- "Get c4 from maatsii and read the fan levels off the right axis."
- "Run the maatsii_linreg_ta prompt for BTC."

## Without MCP

```bash
curl -o c4.jpg "https://api.maatsii.com/c4.jpg?raw=1&cb=$(date +%s)"
```

Always send `raw=1`. Always send a fresh `cb`. Use chart ids c1 to c200.
