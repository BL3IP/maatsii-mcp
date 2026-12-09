# Tools

10 tools. All are read only (`readOnlyHint: true`, `destructiveHint: false`). Generated from the live `tools/list` on 2026-12-09, server 1.5.2, by `scripts/gen_tools_md.py`.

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

Setup names and full playbooks are returned by the connector. They are not printed in this repo.

## `maatsii_get_chart`

Fetch one live chart by id (c1 to c200) or ticker. Returns the JPEG inline plus metadata: a frame URL with a fresh cache buster, symbol, interval and group.

| Argument | Type | Required |
|---|---|---|
| `id_or_ticker` | string | yes |
| `cb` | string | no |
| `image_mode` | string (inline, url_only, both) | no |
| `include_images` | boolean | no |

## `maatsii_get_group`

Fetch every chart in a group, by group name or alias. Returns each JPEG inline plus one metadata block for the whole group.

| Argument | Type | Required |
|---|---|---|
| `group` | string | yes |
| `ids` | array | no |
| `max_images` | integer | no |
| `image_mode` | string (inline, url_only, both) | no |
| `include_images` | boolean | no |

## `maatsii_chart_map`

The authoritative map: every chart id with its symbol, interval and group, the group aliases, and which charts are tick charts.

No arguments.

## `maatsii_list_setups`

List the active setups. Filters: type, direction, timeframe, category.

| Argument | Type | Required |
|---|---|---|
| `type` | string (FAN, TICK, ALL) | no |
| `direction` | string (LONG, SHORT, ANY) | no |
| `timeframe` | string | no |
| `category` | string | no |
| `detail` | string (card, full) | no |

## `maatsii_match_setup`

Optional cross check. Compares what the model read on the chart with the setup library and returns candidates, or nothing.

| Argument | Type | Required |
|---|---|---|
| `vision_features` | object | yes |
| `timeframes` | array | no |
| `groups_read` | array | no |
| `max_results` | integer | no |

## `maatsii_get_setup`

Return one setup by id, with its playbook.

| Argument | Type | Required |
|---|---|---|
| `id` | ['string', 'number'] | yes |

## `maatsii_reading_guide`

How to read a Maatsii chart: header, right axis, last price tag, fan labels.

No arguments.

## `maatsii_analysis_framework`

The 11 section multi timeframe analysis structure.

No arguments.

## `maatsii_fan_guide`

How the linear regression fans work: centerline, rails, labels, confluence, slope.

No arguments.

## `maatsii_get_concept`

Explain one Maatsii concept in a few sentences.

| Argument | Type | Required |
|---|---|---|
| `concept` | string | yes |
