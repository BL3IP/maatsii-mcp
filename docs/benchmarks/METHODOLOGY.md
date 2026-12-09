# Benchmark method

- Desks: NQ and BTC, every run.
- Loops: 3. Workers: 2, unless the run file says otherwise.
- Warm up: one untimed loop after the model is loaded. It is not counted.
- Model: the id from `lemonade list`, written into the run file.
- Charts are fetched live with a fresh `cb` value. The frame age of each chart is recorded.
- Reproduce: install Lemonade, pull the model, run the command in [README.md](README.md), and compare with the run file.
- Donors may check facts (hardware, driver and software versions) before a write up is published. They may not change, remove or delay results.
