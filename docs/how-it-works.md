# How it works

## The pipeline

1. Charts render continuously on a capture host.
2. `api.maatsii.com` serves each chart as a JPEG frame at `https://api.maatsii.com/{id}.jpg?raw=1&cb={unique}`.
3. `mcp.maatsii.com` is the MCP connector. It returns frames inline, plus the chart map, guides and setups.

Frames are 720x1280 JPEG. Measured 2026-12-09 over 40 charts: median frame age 1.2 s, 90 percent within 2.5 s. Each frame response carries `X-Frame-Age-Ms`, so you can measure it yourself with `scripts/frame_age.py`.

## What is on a frame

1. Header, top left: symbol, interval, exchange, then open, high, low, close.
2. Right axis: the price scale. Every price is read here.
3. Last price tag: the highlighted tag on the right axis. It equals the header close.
4. Fan labels: each line is labelled with its timeframe and type near the right axis.

## Fan geometry

- One linear regression fan per timeframe. A chart shows several fans.
- EQ is the centerline, the regression mean.
- R1 to R3 are resistance rails above EQ. S1 to S3 are support rails below it.
- Labels read as timeframe then type, for example "1H R" or "15M EQ".
- Weekly labels can appear on a chart. They are levels, not charts.

## The 11 section framework

`maatsii_analysis_framework` returns the full structure. Section names:

1. Executive Summary / Bias
2. Higher Timeframe Context
3. Intermediate Timeframes
4. Lower Timeframes
5. Fan Line Analysis
6. Tick Structure
7. Key Levels
8. Setup Identification
9. Intermarket Context
10. Risk / Invalidations
11. Actionable Levels + Recommendation

Call the tool for the full text.
