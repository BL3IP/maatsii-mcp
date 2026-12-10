# tools/call maatsii_get_group

Captured 2026-12-10 00:17 UTC from https://mcp.maatsii.com/mcp with `scripts/capture_transcripts.py`.

## Request

```json
{
  "method": "tools/call",
  "params": {
    "name": "maatsii_get_group",
    "arguments": {
      "group": "NQ"
    }
  }
}
```

## Response

```text
{
  "group": "01 NQ",
  "count": 6,
  "group_ids": [
    "c1",
    "c2",
    "c3",
    "c4",
    "c5",
    "c6"
  ],
  "charts": [
    {
      "id": "c1",
      "symbol": "NQ1!",
      "interval": "100T",
      "group": "01 NQ",
      "url": "https://api.maatsii.com/c1.jpg?cb=mcp-1796861868058-a570df1c&raw=1",
      "image": "inline",
      "bytes": 119126,
      "sha256": "ce068c2f9150f95e7dbeac4d013f22a98bc098efbc3661b0c01728ceb6c21b3b",
      "fetched_at": "2026-12-10T00:17:48.150Z",
      "frame_ts": "1796861867740.0686"
    },
    {
      "id": "c2",
      "symbol": "NQ1!",
      "interval": "1000T",
      "group": "01 NQ",
      "url": "https://api.maatsii.com/c2.jpg?cb=mcp-1796861868058-f2d60523&raw=1",
      "image": "inline",
      "bytes": 114861,
      "sha256": "5e9b46916a5e233a23aa9d3d03384315037bcd6726fc2d49246357d5575eeb42",
      "fetched_at": "2026-12-10T00:17:48.287Z",
      "frame_ts": "1796861865250.1045"
    },
    {
      "id": "c3",
      "symbol": "NQ1!",
      "interval": "1M",
      "group": "01 NQ",
      "url": "https://api.maatsii.com/c3.jpg?cb=mcp-1796861868058-21ce65d6&raw=1",
      "image": "inline",
      "bytes": 108870,
      "sha256": "99a59b456322ce5e8ec00614b6ae26f211efe61112540e78cd373084a85d80d5",
      "fetched_at": "2026-12-10T00:17:48.390Z",
      "frame_ts": "1796861867150.0771"
    },
    {
      "id": "c4",
      "symbol": "NQ1!",
      "interval": "15M",
      "group": "01 NQ",
      "url": "https://api.maatsii.com/c4.jpg?cb=mcp-1796861868058-b0c25481&raw=1",
      "image": "inline",
      "bytes": 118144,
      "sha256": "a151841781f28723d0352914a225c6907ac5cfba34fab62d0dc14160a0c9220d",
      "fetched_at": "2026-12-10T00:17:48.248Z",
      "frame_ts": "1796861866531.0862"
    },
    {
      "id": "c5",
      "symbol": "NQ1!",
      "interval": "1H",
      "group": "01 NQ",
      "url": "https://api.maatsii.com/c5.jpg?cb=mcp-1796861868058-62e17850&raw=1",
      "image": "inline",
      "bytes": 112241,
      "sha256": "1a86681d3f6dc3a2d210aeb436c029b5975763b17515928c4a391b544b546c2d",
      "fetched_at": "2026-12-10T00:17:48.223Z",
      "frame_ts": "1796861867682.0693"
    },
    {
      "id": "c6",
      "symbol": "NQ1!",
      "interval": "4H",
      "group": "01 NQ",
      "url": "https://api.maatsii.com/c6.jpg?cb=mcp-1796861868058-a84aecc8&raw=1",
      "image": "inline",
      "bytes": 111843,
      "sha256": "e5b230edbd9f7fde78e1f88a2a82872031d04006a2b755bc3fc344380b076cd5",
      "fetched_at": "2026-12-10T00:17:48.325Z",
      "frame_ts": "1796861867495.0723"
    }
  ],
  "omitted": [],
  "degraded": false,
  "read": "Vision the inline JPEG (or render the url): confirm symbol+timeframe from the printed title, read the RIGHT-AXIS last-price tag (= header Close) and the labelled <TF> <type> fan lines. Pass each chart's interval to maatsii_match_setup."
}

c1 | NQ1! | 100T | 01 NQ | url=https://api.maatsii.com/c1.jpg?cb=mcp-1796861868058-a570df1c&raw=1

[image: image/jpeg, 119,126 bytes, data omitted from this transcript]

c2 | NQ1! | 1000T | 01 NQ | url=https://api.maatsii.com/c2.jpg?cb=mcp-1796861868058-f2d60523&raw=1

[image: image/jpeg, 114,861 bytes, data omitted from this transcript]

c3 | NQ1! | 1M | 01 NQ | url=https://api.maatsii.com/c3.jpg?cb=mcp-1796861868058-21ce65d6&raw=1

[image: image/jpeg, 108,870 bytes, data omitted from this transcript]

c4 | NQ1! | 15M | 01 NQ | url=https://api.maatsii.com/c4.jpg?cb=mcp-1796861868058-b0c25481&raw=1

[image: image/jpeg, 118,144 bytes, data omitted from this transcript]

c5 | NQ1! | 1H | 01 NQ | url=https://api.maatsii.com/c5.jpg?cb=mcp-1796861868058-62e17850&raw=1

[image: image/jpeg, 112,241 bytes, data omitted from this transcript]

c6 | NQ1! | 4H | 01 NQ | url=https://api.maatsii.com/c6.jpg?cb=mcp-1796861868058-a84aecc8&raw=1

[image: image/jpeg, 111,843 bytes, data omitted from this transcript]
```
