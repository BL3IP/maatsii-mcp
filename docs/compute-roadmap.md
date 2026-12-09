# What more compute unlocks

Each row is one unlock. "Today" is measured, with its source. Targets are not set yet. Nothing here is a forecast.

| Unlock | Status | Needs | Today | Target | How to verify |
|---|---|---|---|---|---|
| Fresher frames | planned | More capture CPU cores | Median 1.2 s, p90 2.6 s (40 charts, 2026-12-09) | Not set | `python3 scripts/frame_age.py` |
| More charts and groups | planned | More TradingView chart connections and capture cores. Cores and memory per added chart are not measured yet | 200 charts, 25 groups. The plan allows 200 connections, all in use | Not set | `maatsii_chart_map` |
| More desks at once in the Lemonade analyst | planned | A local machine with more GPU or NPU memory | Offline demo only. Not run on Lemonade hardware yet | Not set | `python3 -m maatsii_lemonade bench` in [Maatsii Charts API](https://github.com/BL3IP/Maatsii-Charts-API/tree/main/lemonade) |
| Local inference benchmarks on AMD hardware: Ryzen AI Max, Radeon desktop GPU, Instinct through AMD Developer Cloud | planned | Access to each machine | Not run yet | Not set | [`docs/benchmarks/results/`](benchmarks/results/) |
| A second capture node | planned | A second capture host | One host | Not set | [`/healthz`](https://mcp.maatsii.com/healthz) and the live check history |
| Next host: AMD Ryzen AI Max+ PRO 495, 192 GB unified memory, 2 or 4 TB SSD | planned | The machine | Razer Blade 15 laptop, 64 GB | Not set | [docs/infrastructure.md](infrastructure.md) |
| Frame history for research and backtests | planned, not built | Object storage. Size not estimated yet | Not built | Not set | An endpoint exists only when it is built |
