"""Publish gate: no owner placeholders. Standard library only.

Run: python3 scripts/check_placeholders.py [paths...]   (default: every tracked file)
Flags the owner placeholder marker anywhere, and TODO, TBD, XXX, lorem in docs, README, SPONSORS.md and .github.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = "[[" + "JASON:"
SOFT = re.compile(r"\b(TODO|TBD|XXX|lorem)\b")
BINARY = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".pdf", ".zip"}
SELF = Path(__file__).resolve()


def files() -> list[Path]:
    if len(sys.argv) > 1:
        return [Path(a) for a in sys.argv[1:]]
    out = subprocess.run(["git", "-C", str(ROOT), "ls-files"], capture_output=True, text=True).stdout
    return [ROOT / p for p in out.splitlines() if p]


def main() -> int:
    hits = 0
    for f in files():
        if f.suffix.lower() in BINARY or not f.is_file() or f.resolve() == SELF:
            continue
        try:
            lines = f.read_text("utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        rel = str(f)
        soft = "/docs/" in "/" + rel or "/.github/" in "/" + rel or f.name.lower() in ("readme.md", "sponsors.md")
        for n, line in enumerate(lines, 1):
            if MARK in line or (soft and SOFT.search(line)):
                print(f"{rel}:{n}: {line.strip()[:120]}")
                hits += 1
    print(f"placeholders: {hits} hit(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
