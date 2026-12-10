# tools/call maatsii_get_chart

Captured 2026-12-10 00:17 UTC from https://mcp.maatsii.com/mcp with `scripts/capture_transcripts.py`.

## Request

```json
{
  "method": "tools/call",
  "params": {
    "name": "maatsii_get_chart",
    "arguments": {
      "id_or_ticker": "c5"
    }
  }
}
```

## Response

```text
{
  "id": "c5",
  "symbol": "NQ1!",
  "interval": "1H",
  "group": "01 NQ",
  "url": "https://api.maatsii.com/c5.jpg?cb=mcp-1796861867284-6bbb8ecc&raw=1",
  "image": "inline",
  "bytes": 112643,
  "sha256": "4c6677cf38d172211b95ec02b52efeb96fab749f3472398b8662b24d70798fa5",
  "fetched_at": "2026-12-10T00:17:47.449Z",
  "frame_ts": "1796861865772.0972",
  "degraded": false,
  "read": "Vision the inline JPEG (or render the url): confirm symbol+timeframe from the printed title, read the RIGHT-AXIS last-price tag (= header Close) and the labelled <TF> <type> fan lines. Pass each chart's interval to maatsii_match_setup."
}

c5 | NQ1! | 1H | 01 NQ | url=https://api.maatsii.com/c5.jpg?cb=mcp-1796861867284-6bbb8ecc&raw=1

[image: image/jpeg, 112,643 bytes, data omitted from this transcript]
```
