# Maatsii MCP in ChatGPT

## Steps

1. Open Settings and find the connectors or apps section. Menu names change, so look for the option to add a custom MCP server.
2. Paste `https://mcp.maatsii.com/mcp`.
3. Choose No authentication.
4. Enable it in a chat.

## Config

```text
https://mcp.maatsii.com/mcp
```


## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
