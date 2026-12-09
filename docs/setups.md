# Setups

The connector serves 64 setups: 45 Fan and 19 Tick.

This repo publishes counts only. Names and full playbooks are returned by the connector.

- `maatsii_list_setups` lists them. Filters: type (FAN, TICK, ALL), direction, timeframe, category.
- `maatsii_get_setup` returns one setup by id.
- `maatsii_match_setup` is an optional cross check after the model has read the chart.

Tick setups apply only on tick charts. There are 13 tick charts today.
