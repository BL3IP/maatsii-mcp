# Maatsii media kit

Facts as of 2026-12-09.

## What Maatsii is

Maatsii gives AI models live market charts to read: 200 annotated chart frames as JPEG, through a remote MCP server with no API key. Your model reads the chart image itself, not a table of prices.

## Live facts

| Fact | Value | Source |
|---|---|---|
| Charts | 200 in 25 groups | `maatsii_chart_map` |
| Tools | 10, all read only | `tools/list` on https://mcp.maatsii.com/mcp |
| Setups | 64 (45 Fan, 19 Tick) | `maatsii_list_setups` |
| Server version | ![server](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fmcp.maatsii.com%2Fhealthz&query=%24.version&label=server) | [`/healthz`](https://mcp.maatsii.com/healthz) |
| Registry | `com.maatsii/linreg` | [MCP registry](https://registry.modelcontextprotocol.io/v0/servers?search=com.maatsii) |
| Glama | Listed | [Glama](https://glama.ai/mcp/connectors/com.maatsii/linreg) |
| Stars | ![Stars](https://img.shields.io/github/stars/BL3IP/maatsii-mcp) | Read live |

## Who uses it

Traders and developers who give AI models live market charts to read, through MCP clients such as Claude, ChatGPT, Cursor and Grok.

## What sponsors get

See [the tiers](sponsor-tiers.md).

## What compute unlocks

1. Fresher frames.
2. More charts and groups.
3. More desks at once in the local Lemonade analyst.

Full list: [the compute roadmap](compute-roadmap.md).

## Costs

<!-- costs-summary:start -->
- Confirmed monthly cost: $1,268.35.
- Including estimated power: $1,448.35.
- Covered by sponsors: $0.00 (0%). Goal: $1,449 a month.
- Full table: [docs/costs.md](costs.md). Source: `data/costs.json`, as of 2026-12-09.
<!-- costs-summary:end -->

## Brand assets

[assets/brand/](../assets/brand/): logo as SVG and PNG, and the colors.

## Contact

hello@maatsii.com
