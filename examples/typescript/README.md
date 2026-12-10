# TypeScript example

Lists the 10 Maatsii tools, then fetches one chart and saves the JPEG. Uses the official MCP TypeScript SDK (`@modelcontextprotocol/sdk` 1.32.2) over streamable HTTP. No key.

```bash
npm install
npm start            # chart c5
npx tsx get_chart.ts c4
npm run typecheck
```

Output: the tool names, the chart metadata, and `c5.jpg` in this folder.
