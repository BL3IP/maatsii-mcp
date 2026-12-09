# Maatsii MCP in Claude on the web

## Steps

1. Open Settings, Connectors.
2. Choose Add custom connector.
3. Name it Maatsii and paste `https://mcp.maatsii.com/mcp`. Leave authentication empty.
4. Enable the connector in a chat from the tools menu.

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
