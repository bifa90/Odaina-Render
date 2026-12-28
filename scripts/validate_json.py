#!/usr/bin/env python3
"""Validate JSON syntax and required top-level schema fields without dependencies."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "docs" / "schemas"
REQUIRED_FIELDS = {"$schema", "$id", "title", "type", "properties"}


def main() -> None:
    paths = sorted(SCHEMA_DIR.glob("*.json"))
    if not paths:
        raise SystemExit(f"No JSON schemas found in {SCHEMA_DIR}")

    for path in paths:
        with path.open(encoding="utf-8") as handle:
            document = json.load(handle)
        missing = REQUIRED_FIELDS - set(document)
        if missing:
            raise SystemExit(f"{path}: missing fields: {sorted(missing)}")
        if document["type"] != "object":
            raise SystemExit(f"{path}: top-level type must be object")
        print(f"OK {path.relative_to(ROOT)}")

    print(f"Validated JSON syntax and required top-level fields for {len(paths)} schema documents")


if __name__ == "__main__":
    main()
