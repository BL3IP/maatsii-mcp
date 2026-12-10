# tools/list

Captured 2026-12-10 00:17 UTC from https://mcp.maatsii.com/mcp with `scripts/capture_transcripts.py`.

## Request

```json
{
  "method": "tools/list"
}
```

## Response

```text
Names and required arguments only. Full descriptions: docs/tools.md

[
  {
    "name": "maatsii_get_chart",
    "required": [
      "id_or_ticker"
    ]
  },
  {
    "name": "maatsii_get_group",
    "required": [
      "group"
    ]
  },
  {
    "name": "maatsii_chart_map",
    "required": []
  },
  {
    "name": "maatsii_list_setups",
    "required": []
  },
  {
    "name": "maatsii_match_setup",
    "required": [
      "vision_features"
    ]
  },
  {
    "name": "maatsii_get_setup",
    "required": [
      "id"
    ]
  },
  {
    "name": "maatsii_reading_guide",
    "required": []
  },
  {
    "name": "maatsii_analysis_framework",
    "required": []
  },
  {
    "name": "maatsii_fan_guide",
    "required": []
  },
  {
    "name": "maatsii_get_concept",
    "required": [
      "concept"
    ]
  }
]
```
