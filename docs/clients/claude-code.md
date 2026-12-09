# Maatsii MCP in Claude Code

## Steps

1. Run the command below in a terminal.
2. Start `claude` and run `/mcp` to confirm the server is connected.

## Config

```bash
claude mcp add --transport http maatsii https://mcp.maatsii.com/mcp
```


## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
