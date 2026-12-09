# Benchmarks

Local inference runs of the Maatsii Lemonade analyst, measured with:

```bash
PYTHONPATH=lemonade python3 -m maatsii_lemonade bench --desks NQ,BTC --loops 3 --workers 2 --out lemonade/benchmark-out
```

The analyst lives in [Maatsii Charts API](https://github.com/BL3IP/Maatsii-Charts-API/tree/main/lemonade).

## What is measured

- Frames read per minute.
- Latency per chart.
- JSON parse success rate.
- Tokens per second, as Lemonade reports them.

Each run is one file in [`results/`](results/), in the format of [`results/schema.json`](results/schema.json): date, hardware, Lemonade version, model id, desks, workers, loops, metrics, raw output path and donor, if any.

## Runs

No runs published yet.

Runs on donated hardware are listed first and say "Hardware provided by" the donor. Published numbers are never edited. A correction is a new run.

Method: [METHODOLOGY.md](METHODOLOGY.md).
