# Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| 405 in a browser | The endpoint takes POST only | Use an MCP client |
| Client shows 0 tools | Wrong URL or an auth field was filled in | Use `https://mcp.maatsii.com/mcp` with no authentication |
| Same image as before | Cached frame | Fetch again. Every frame URL needs a new `cb` |
| HTML instead of an image | `raw=1` is missing | Add `?raw=1` |
| A chart shows a notice instead of a chart | Upstream capture issue | Fetch again later, or report it |

Check the server: `curl -s https://mcp.maatsii.com/healthz`
Check everything: `python3 scripts/verify_live.py`
