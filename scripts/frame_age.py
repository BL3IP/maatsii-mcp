"""Measure frame freshness from the X-Frame-Age-Ms header. Standard library only.

Run: python3 scripts/frame_age.py [number of charts, default 40]
Prints median, p90 and max frame age. This is the number behind any freshness claim in the docs.
"""
import random
import statistics
import sys
import time
import urllib.request


def age(i: int) -> float:
    url = f"https://api.maatsii.com/c{i}.jpg?raw=1&cb=age-{time.time_ns()}-{i}"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "maatsii-frame-age/1"}), timeout=30) as r:
        r.read()
        return float(r.headers["X-Frame-Age-Ms"])


def main() -> int:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ids = random.sample(range(1, 201), n)
    ages = sorted(age(i) for i in ids)
    print(f"{n} charts: median {statistics.median(ages) / 1000:.1f} s, p90 {ages[int(n * 0.9) - 1] / 1000:.1f} s, max {ages[-1] / 1000:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
