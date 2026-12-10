# initialize

Captured 2026-12-10 00:17 UTC from https://mcp.maatsii.com/mcp with `scripts/capture_transcripts.py`.

## Request

```json
{
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-06-18",
    "capabilities": {},
    "clientInfo": {
      "name": "maatsii-example",
      "version": "1"
    }
  }
}
```

## Response

```text
{
  "protocolVersion": "2025-06-18",
  "capabilities": {
    "tools": {
      "listChanged": true
    },
    "prompts": {
      "listChanged": true
    },
    "resources": {
      "listChanged": true
    }
  },
  "serverInfo": {
    "name": "maatsii-linreg-connector",
    "version": "1.5.2"
  }
}
```
