# Chart map

200 charts in 25 groups, from tick to daily. 13 of them are tick charts. The longest interval is 1D. There are no weekly charts. Some charts print weekly fan labels. Those are price levels, not charts.

Counts measured 2026-12-09 from `maatsii_chart_map`.

## Groups

| Group | Charts |
|---|---|
| 01 NQ | 6 |
| 02 ES | 6 |
| 16 Gold | 5 |
| 17 Energy | 11 |
| 08 Yield Curve & Credit | 20 |
| 23 Volatility | 9 |
| 25 Global & Macro | 8 |
| 21 Mega-Cap Tech | 10 |
| 20 Semiconductors | 6 |
| 19 ETFs & Rotation | 11 |
| 11 FX JPY & Other | 9 |
| 07 FI Long-Term | 7 |
| 24 Market Breadth | 4 |
| 03 YM | 6 |
| 04 RTY & Index Spreads | 10 |
| 06 FI 10-Year | 5 |
| 05 FI Short-Term | 3 |
| 13 Crypto BTC | 8 |
| 14 Crypto ETH | 8 |
| 09 Dollar & DXY | 13 |
| 10 FX EUR & GBP | 9 |
| 12 FX Crosses | 5 |
| 22 High-Beta & Speculative | 10 |
| 18 Metals & Agriculture | 7 |
| 15 Crypto Market & Alts | 4 |

Groups also answer to 64 aliases, such as NQ, ES, BTC or GOLD. Call `maatsii_chart_map` for the alias list.

## Intervals

| Interval | Charts |
|---|---|
| 100T | 5 |
| 1000T | 8 |
| 1M | 8 |
| 3M | 1 |
| 5M | 20 |
| 10M | 2 |
| 15M | 23 |
| 30M | 5 |
| 1H | 84 |
| 4H | 16 |
| 6H | 1 |
| 1D | 27 |

## Full list

- Authoritative map: call `maatsii_chart_map`.
- Plain text list of all 200 ids: https://api.maatsii.com/llm.txt
- Chart ids are not contiguous inside a group. Always resolve a symbol through the map.
- The header printed on a chart image wins over any map.
