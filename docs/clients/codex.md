# Maatsii MCP in Codex CLI

## Steps

1. Add the block below to `~/.codex/config.toml` (or `.codex/config.toml` in a trusted project).
2. Start `codex` and ask it to list the maatsii tools. You should get 10.

## Config

```toml
[mcp_servers.maatsii]
url = "https://mcp.maatsii.com/mcp"
```

Same block: [configs/codex.config.toml](../../configs/codex.config.toml). Format from the official Codex MCP docs: https://developers.openai.com/codex/mcp

## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
