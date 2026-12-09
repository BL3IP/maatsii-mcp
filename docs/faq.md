# FAQ

**Do I need a key?** No. The connector runs with authentication off.

**Is it free?** Yes.

**Is this financial advice?** No. Maatsii renders and annotates charts. It places no trades.

**How fresh are the frames?** Measured 2026-12-09: median age 1.2 s. Check any frame with the `X-Frame-Age-Ms` header.

**Which timeframes?** Tick to daily. No weekly charts.

**Can I see the setups?** Counts are public: 64 setups, 45 Fan, 19 Tick. Names and playbooks are returned by the connector.

**Is the server open source?** The server is private and hosted. This repo holds the docs, configs and examples under MIT.

**Why does the endpoint show an error in a browser?** It accepts POST only. A browser sends GET and gets 405.
