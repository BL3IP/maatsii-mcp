# What it costs to keep Maatsii free

<!-- costs:start -->
Maatsii is free to use. This is what it costs to run, updated 2026-12-09.

| Line item | Vendor | Plan | Billed | Maatsii share | Maatsii monthly | Status |
|---|---|---|---|---|---|---|
| MCP connector host, mcp.maatsii.com | DigitalOcean | Droplet, 4 vCPU, 8 GB, region NYC | monthly | 100% | $64.00 | Confirmed from receipt |
| Domain maatsii.com | Namecheap | 1 year renewal with domain privacy | yearly | 100% | $1.56 | Confirmed from receipt |
| Chart rendering | TradingView | Ultimate | monthly | 100% | $261.25 | Confirmed from receipt |
| Exchange data | TradingView | CME Group futures and options (CME, CBOT, COMEX, NYMEX) | monthly | 100% | $7.62 | Confirmed from receipt |
| Exchange data | TradingView | US stock markets (NYSE, NASDAQ, NYSE Arca, NASDAQ GIDS, OTC) | monthly | 100% | $10.83 | Confirmed from receipt |
| Exchange data | TradingView | Cboe CGIF Global Indices Feed | monthly | 100% | $6.53 | Confirmed from receipt |
| Exchange data | TradingView | NASDAQ Mutual Funds | monthly | 100% | $3.27 | Confirmed from receipt |
| Exchange data | TradingView | Cboe CFE Futures Exchange | monthly | 100% | $2.18 | Confirmed from receipt |
| Exchange data | TradingView | ICE Data Indices | monthly | 100% | $1.63 | Confirmed from receipt |
| CDN, DNS, tunnel and email routing for maatsii.com | Cloudflare | Pro plan, maatsii.com zone | monthly | 100% | $25.24 | Confirmed by owner |
| AI tools used to build and run Maatsii | Anthropic | Claude, 2 subscriptions | monthly | 100% | $439.00 | Confirmed by owner |
| AI tools used to build and run Maatsii | xAI | SuperGrok Heavy | monthly | 100% | $329.25 | Confirmed by owner |
| Internet for the capture host | Verizon | Fios Business 2 Gig | monthly | 100% | $115.99 | Confirmed by owner |
| Power for the capture host | Utility | Laptop, 24/7 | monthly | 100% | $35.00 | Estimated |
| Cooling for the capture host | Utility | 8k BTU mini split, 24/7 | monthly | 100% | $145.00 | Estimated |
| Email hello@maatsii.com | Cloudflare | Email Routing | monthly | 100% | $0.00 | Confirmed by owner |
| DNS and MCP registry listing | Cloudflare, MCP registry | Included, free to publish | monthly | 100% | $0.00 | Verified |
| CI | GitHub Actions | Public repositories | monthly | 100% | $0.00 | Verified |

**Confirmed:** $1,268.35 a month.

**Including estimated power:** $1,448.35 a month.

**Covered by sponsors so far:** $0.00 (0%), as of 2026-12-09.

**Funding goal:** $1,449 a month, the same goal as on [GitHub Sponsors](https://github.com/sponsors/BL3IP).

```text
[....................] 0%
```

Power is estimated at about $0.33 per kWh. It will be replaced with the metered utility figure when available.

Notes per line:

- 2. 18.68 a year, divided by 12.
- 3. 239.95 plus 21.30 tax. Includes 8.875% sales tax, as on the receipt.
- 4a. Includes 8.875% sales tax, as on the receipt.
- 4b. Includes 8.875% sales tax, as on the receipt.
- 4c. Includes 8.875% sales tax, as on the receipt.
- 4d. Includes 8.875% sales tax, as on the receipt.
- 4e. Includes 8.875% sales tax, as on the receipt.
- 4f. Includes 8.875% sales tax, as on the receipt.
- 5. The maatsii.com share of the account bill. DNS and email routing are included.
- 7. 400.00 plus 39.00 tax. Price confirmed by the owner. Includes 9.75% sales tax, which applies to software subscriptions at the billing address from 2027-01-01.
- 8. 300.00 plus 29.25 tax. Price confirmed by the owner. Includes 9.75% sales tax, which applies to software subscriptions at the billing address from 2027-01-01.
- 9. Single line. No backup line.
- 10. Estimated.
- 11. Estimated.
- 12. Free.
- 13. DNS is included in the Cloudflare plan. Publishing to the registry is free.
- 14. Free for public repositories.
<!-- costs:end -->

## Where extra money goes

The first unfunded item is fresher frames, which needs more capture CPU cores. See [the compute roadmap](compute-roadmap.md).

Source of every number: [`data/costs.json`](../data/costs.json). The table is rendered by `scripts/render_costs.py` and checked in CI.
