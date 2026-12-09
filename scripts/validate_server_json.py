"""Validate server.json against its declared schema. Needs the jsonschema package (CI installs it).

Run: pip install jsonschema && python3 scripts/validate_server_json.py
Also checks the registry rules that the schema cannot: description length and a remote with no packages.
"""
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    doc = json.loads((ROOT / "server.json").read_text())
    problems = []
    if len(doc.get("description", "")) > 100:
        problems.append("description is longer than 100 characters")
    if doc.get("packages"):
        problems.append("a remote only server must not list packages")
    if not any(r.get("type") == "streamable-http" for r in doc.get("remotes", [])):
        problems.append("no streamable-http remote")
    try:
        import jsonschema
    except ImportError:
        print("jsonschema is not installed, skipped the schema check. Rule checks only.")
    else:
        with urllib.request.urlopen(doc["$schema"], timeout=40) as r:
            schema = json.loads(r.read())
        for err in jsonschema.Draft7Validator(schema).iter_errors(doc):
            problems.append("schema: " + err.message[:160])
    for p in problems:
        print("FAIL", p)
    print("server.json", "FAIL" if problems else "PASS", "version", doc.get("version"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
