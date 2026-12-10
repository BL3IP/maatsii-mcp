# Changelog

Format: Keep a Changelog. Dates are YYYY-MM-DD.

## Unreleased

### Changed
- OpenAI and xAI examples default to the model ids in each vendor's own remote MCP docs (`gpt-6.2-astra`, `grok-4.7`), checked 2026-12-09.
- xAI example no longer sends `require_approval`, which the xAI Responses API does not support.

### Added
- Gemini CLI and Codex CLI setup guides and config files. Windsurf is left out until its own docs confirm the config format.
- TypeScript example using the official MCP SDK 1.32.2, checked against the live server.
- Real tool call transcripts in `examples/transcripts/`, with `scripts/capture_transcripts.py` to refresh them.
- A live chart image (c5) on the README first screen.
- `FUNDING.yml` links to the support section on maatsii.com.
- Sponsor and cost pages: `SPONSORS.md`, `docs/costs.md`, `docs/infrastructure.md`, `docs/compute-roadmap.md`, `docs/sponsor-tiers.md`, `docs/get-involved.md`, `docs/media-kit.md`.
- `data/costs.json` with `scripts/render_costs.py`, and a costs check workflow.
- Benchmark method and run format in `docs/benchmarks/`. Brand assets in `assets/brand/`.
- `FUNDING.yml`, compute offer and sponsor inquiry forms, a weekly sponsor wall workflow.
- This repository as the canonical home of the Maatsii MCP connector docs, configs and examples.
- `server.json` describing the registry entry `com.maatsii/linreg` 1.5.2. It is not published again; the live registry entry still lists the plugin repository.

## 1.5.2

- 2026-09-22: registry metadata added (repository, icon, website).
- 2026-12-09: server version strings moved to 1.5.2. Chart map corrections for one symbol and twelve ratio symbols.

## 1.5.1

- 2026-09-02: first registry listing as `com.maatsii/linreg`.
