// List the Maatsii tools, then fetch one chart and save the JPEG.
// Run: npm install && npm start            (chart id defaults to c5)
//      npx tsx get_chart.ts c4
import { writeFileSync } from "node:fs";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const MCP_URL = new URL("https://mcp.maatsii.com/mcp");
const chartId = process.argv[2] ?? "c5";

const client = new Client({ name: "maatsii-ts-example", version: "1.0.0" });
await client.connect(new StreamableHTTPClientTransport(MCP_URL));

const { tools } = await client.listTools();
console.log(`${tools.length} tools: ${tools.map((t) => t.name).join(", ")}`);

const result = await client.callTool({ name: "maatsii_get_chart", arguments: { id_or_ticker: chartId } });
const content = result.content as Array<{ type: string; text?: string; data?: string; mimeType?: string }>;
for (const part of content) {
  if (part.type === "image" && part.data) {
    const file = `${chartId}.jpg`;
    writeFileSync(file, Buffer.from(part.data, "base64"));
    console.log(`saved ${file} (${part.mimeType})`);
  } else if (part.type === "text" && part.text) {
    console.log(part.text.slice(0, 400));
  }
}
await client.close();
