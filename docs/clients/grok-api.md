# Maatsii MCP in xAI Grok API

## Steps

1. Call the Responses API with an MCP tool entry, as below.
2. Set `XAI_API_KEY` in your environment first.
3. See `examples/grok/responses_mcp.py` for a runnable script.

## Config

```json
{
  "tools": [
    {
      "type": "mcp",
      "server_url": "https://mcp.maatsii.com/mcp",
      "server_label": "maatsii"
    }
  ]
}
```
File in this repo: [`configs/xai-responses.json`](../../configs/xai-responses.json).

## Check it worked

Ask: "List the maatsii tools." You should get 10 tools. Then ask: "Get c4 from maatsii and read the levels off the right axis."

## Troubleshooting

- No tools listed: the endpoint is `https://mcp.maatsii.com/mcp`. It takes POST only, so a browser shows an error. That is normal.
- Old chart image: every frame URL needs a fresh `cb` value. Ask the model to fetch again.
- Still stuck: open an issue with the client setup template, or write to hello@maatsii.com.

Back to the [README](../../README.md).
