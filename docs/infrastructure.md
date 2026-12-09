# What Maatsii runs on

## The pipeline

```mermaid
flowchart LR
  A[TradingView renders the charts] --> B[Capture host]
  B --> C[api.maatsii.com frames, behind Cloudflare]
  C --> D[mcp.maatsii.com connector]
  D --> E[Your AI client]
  C --> E
```

## Live numbers

| Fact | Value | Source |
|---|---|---|
| Charts and groups | 200 charts in 25 groups | `maatsii_chart_map` on the connector |
| Frame age | Median 1.2 s, p90 2.6 s, 40 charts, measured 2026-12-09 | [`scripts/frame_age.py`](../scripts/frame_age.py) |
| Throughput | 6,000 requests in 10 minutes, 5,934 frames served, zero 429 responses, measured 2026-12-09 | 10 requests a second for 600 s against the frame URLs |
| Server version | Read live | [`/healthz`](https://mcp.maatsii.com/healthz) |

## Hardware

| Role | Machine | CPU | Memory | Where | Status |
|---|---|---|---|---|---|
| Chart capture and frame API | Razer Blade 15 Advanced laptop (2020), Ubuntu 24.04 | Intel Core i7-10875H, 8 cores, 16 threads | 64 GB | Dedicated room | Owned, in service |
| MCP connector | DigitalOcean droplet, Ubuntu 24.04, nginx | 4 vCPU | 8 GB | Cloud, region NYC | Rented, in service |
| Next host: capture and local inference | AMD Ryzen AI Max+ PRO 495 system | 16 cores, integrated Radeon GPU and NPU | 192 GB unified, 2 or 4 TB SSD | Dedicated room | Planned, not owned |

## Uptime facts

- The capture host runs 24/7 in a room cooled by a dedicated 8k BTU mini split.
- The internet line is Verizon Fios Business 2 Gig. It is a single line. There is no backup line.
- There is one capture host. If it goes down, frames stop until it is back.
- The TradingView plan allows 200 chart connections. All 200 are in use.

## Built with

Cloudflare, TradingView, DigitalOcean, Ubuntu, nginx and Verizon Fios. Maatsii pays for these. They are vendors, not sponsors.

## Supported by

None yet. See [SPONSORS.md](../SPONSORS.md).

## More

[What it costs](costs.md). [What more compute unlocks](compute-roadmap.md). [Benchmarks](benchmarks/README.md).
