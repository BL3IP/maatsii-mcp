# Contributing

This repo holds docs, client configs and examples for the Maatsii MCP connector. The server itself is private and hosted.

## Good contributions

- A client setup that is missing or out of date. Use the client setup issue template.
- A broken link, wrong count or unclear step.
- A new example that runs with the standard library.

## Rules

- Run `python3 scripts/check_dashes.py .` before you open a pull request.
- Counts come from `data/facts.json`. Do not type them by hand. Run `python3 scripts/render_all.py --write`.
- No setup names or playbook text. Names and playbooks are returned by the connector.
- Add a line under Unreleased in `CHANGELOG.md`.

Other ways to help: [docs/get-involved.md](docs/get-involved.md).

Questions: hello@maatsii.com
