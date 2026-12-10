<img src="assets/logo.svg" width="48" alt="Maatsii logo" align="left">

# Maatsii MCP

Live market charts your AI can read. 200 annotated charts, 10 tools, no API key.

[![Glama score](https://glama.ai/mcp/connectors/com.maatsii/linreg/badges/score.svg)](https://glama.ai/mcp/connectors/com.maatsii/linreg) [![MCP registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0%2Fservers%3Fsearch%3Dcom.maatsii%2Flinreg%26version%3Dlatest&query=%24.servers%5B0%5D.server.version&label=registry)](https://registry.modelcontextprotocol.io/v0/servers?search=com.maatsii) [![Server](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fmcp.maatsii.com%2Fhealthz&query=%24.version&label=server)](https://mcp.maatsii.com/healthz) [![Live check](https://github.com/BL3IP/maatsii-mcp/actions/workflows/live-check.yml/badge.svg)](https://github.com/BL3IP/maatsii-mcp/actions/workflows/live-check.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE) ![Auth: none](https://img.shields.io/badge/auth-none-brightgreen)

[![Add to Cursor](https://img.shields.io/badge/Add%20to-Cursor-000000?logo=cursor)](https://cursor.com/install-mcp?name=maatsii&config=eyJ1cmwiOiJodHRwczovL21jcC5tYWF0c2lpLmNvbS9tY3AifQ%3D%3D) [![Install in VS Code](https://img.shields.io/badge/Install%20in-VS%20Code-0098FF?logo=visualstudiocode)](https://vscode.dev/redirect/mcp/install?name=maatsii&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.maatsii.com%2Fmcp%22%7D) [![Install in VS Code Insiders](https://img.shields.io/badge/Install%20in-VS%20Code%20Insiders-24bfa5?logo=visualstudiocode)](https://insiders.vscode.dev/redirect/mcp/install?name=maatsii&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fmcp.maatsii.com%2Fmcp%22%7D&quality=insiders)

<img src="assets/sample-c5.jpg" width="240" alt="A live Maatsii chart, c5, NQ 1 hour: candles, linear regression fan lines with timeframe labels, and every price on the right axis. Captured 2026-12-09.">

```bash
claude mcp add --transport http maatsii https://mcp.maatsii.com/mcp
```

```text
https://mcp.maatsii.com/mcp
```

## Connect in 30 seconds

| Client | First step | Guide |
|---|---|---|
| Cursor | Click the Add to Cursor button in the README, or open Cursor Settings, MCP, Add new server. | [steps](docs/clients/cursor.md) |
| VS Code | Click Install in VS Code in the README, or run the command below. | [steps](docs/clients/vscode.md) |
| Claude Code | Run the command below in a terminal. | [steps](docs/clients/claude-code.md) |
| Gemini CLI | Run `gemini mcp add --transport http --scope user maatsii https://mcp.maatsii.com/mcp`. | [steps](docs/clients/gemini-cli.md) |
| Codex CLI | Add the `[mcp_servers.maatsii]` block to `~/.codex/config.toml`. | [steps](docs/clients/codex.md) |
| Claude Desktop | Preferred: Settings, Connectors, Add custom connector, paste the URL, no authentication. | [steps](docs/clients/claude-desktop.md) |
| Claude on the web | Open Settings, Connectors. | [steps](docs/clients/claude-web.md) |
| ChatGPT | Open Settings and find the connectors or apps section. | [steps](docs/clients/chatgpt.md) |
| xAI Grok API | Call the Responses API with an MCP tool entry, as below. | [steps](docs/clients/grok-api.md) |
| OpenAI Responses API | Call the Responses API with an MCP tool entry, as below. | [steps](docs/clients/openai-api.md) |

Config files for each client are in [`configs/`](configs/).

## What you get

<!-- facts:start -->
| | |
|---|---|
| Charts | 200 in 25 groups, tick to daily |
| Tools | 10, all read only |
| Setups | 64 (45 Fan, 19 Tick). Names and playbooks are returned by the connector |
| Prompts and resources | 1 prompt, 4 resources |
| Frame | 720x1280 JPEG. Median age 1.2 s (measured 2026-12-09) |
| Auth | None. No API key |
| Server | `maatsii-linreg-connector`, version read live in the badge above |
<!-- facts:end -->

## Tools

| Tool | What it does | Required arguments |
|---|---|---|
| `maatsii_get_chart` | Fetch one live chart by id (c1 to c200) or ticker. Returns the JPEG inline plus metadata: a frame URL with a fresh cache buster, symbol, interval and group. | `id_or_ticker` |
| `maatsii_get_group` | Fetch every chart in a group, by group name or alias. Returns each JPEG inline plus one metadata block for the whole group. | `group` |
| `maatsii_chart_map` | The authoritative map: every chart id with its symbol, interval and group, the group aliases, and which charts are tick charts. | none |
| `maatsii_list_setups` | List the active setups. Filters: type, direction, timeframe, category. | none |
| `maatsii_match_setup` | Optional cross check. Compares what the model read on the chart with the setup library and returns candidates, or nothing. | `vision_features` |
| `maatsii_get_setup` | Return one setup by id, with its playbook. | `id` |
| `maatsii_reading_guide` | How to read a Maatsii chart: header, right axis, last price tag, fan labels. | none |
| `maatsii_analysis_framework` | The 11 section multi timeframe analysis structure. | none |
| `maatsii_fan_guide` | How the linear regression fans work: centerline, rails, labels, confluence, slope. | none |
| `maatsii_get_concept` | Explain one Maatsii concept in a few sentences. | `concept` |

Schemas: [docs/tools.md](docs/tools.md). Prompts and resources: [docs/prompts-and-resources.md](docs/prompts-and-resources.md).

## Example prompts

- "Get NQ 15M from maatsii and read the fan levels off the right axis."
- "Pull the BTC group and tell me which timeframes agree."
- "Run the maatsii_linreg_ta prompt for ES."
- "Show the chart map and list the gold charts."
- "Explain rail parity with maatsii_get_concept."

## How it works

```mermaid
flowchart LR
  A[Your AI client] -->|MCP, streamable HTTP| B[mcp.maatsii.com]
  B -->|fetches frames| C[api.maatsii.com]
  C -->|720x1280 JPEG| B
  B -->|image plus metadata| A
```

1. Your client calls a tool on the connector.
2. The connector fetches a fresh frame and returns it inline with its metadata.
3. Your model reads the image: header, right axis, fan labels.

More: [docs/how-it-works.md](docs/how-it-works.md), [docs/chart-map.md](docs/chart-map.md), [docs/setups.md](docs/setups.md).

## Direct frame URLs, without MCP

```bash
curl -o c4.jpg "https://api.maatsii.com/c4.jpg?raw=1&cb=$(date +%s)"
```

Rules: always `raw=1`. Always a fresh `cb`. Use chart ids c1 to c200.

## Try it

- Glama listing: https://glama.ai/mcp/connectors/com.maatsii/linreg
- MCP Inspector: `npx @modelcontextprotocol/inspector` then connect to `https://mcp.maatsii.com/mcp` with streamable HTTP.

## Related

- [Maatsii Charts API](https://github.com/BL3IP/Maatsii-Charts-API): agent docs for the frame API, plus a local AMD Lemonade vision analyst.
- [Maatsii for Cursor](https://github.com/BL3IP/maatsii-cursor-plugin): the Cursor plugin.
- [maatsii.com](https://maatsii.com) and [@MaatsiiAI](https://x.com/MaatsiiAI).

## Help

[FAQ](docs/faq.md). [Troubleshooting](docs/troubleshooting.md). Email hello@maatsii.com.

## Support

[![Monthly cost](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FBL3IP%2Fmaatsii-mcp%2Fmain%2Fdata%2Fcosts.json&query=%24.summary.including_estimated_usd&prefix=%24&label=monthly%20cost&color=0f172a)](docs/costs.md) [![Costs covered](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FBL3IP%2Fmaatsii-mcp%2Fmain%2Fdata%2Fcosts.json&query=%24.summary.covered_pct&suffix=%25&label=costs%20covered&color=f97316)](https://github.com/sponsors/BL3IP)

<!-- support:start -->
Maatsii is free to use. Running it costs $1,448.35 a month including estimated power. Sponsors cover 0%.

[Sponsor on GitHub](https://github.com/sponsors/BL3IP). [What it costs](docs/costs.md). [What more compute unlocks](docs/compute-roadmap.md). [Get involved](docs/get-involved.md). [Sponsors](SPONSORS.md).
<!-- support:end -->

## Disclaimer

Not financial advice. Charts are rendered with TradingView. Maatsii is not affiliated with TradingView, Anthropic, OpenAI, xAI, Cursor, Microsoft or AMD.

## License

MIT. See [LICENSE](LICENSE).
