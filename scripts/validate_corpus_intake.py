#!/usr/bin/env python3
"""Validate Corpus intake metadata and optionally hash local assets."""

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = [
    "asset_id",
    "file_name",
    "source_or_owner",
    "license_or_permission",
    "usage_scope",
    "attribution",
    "private_or_open",
    "notes",
]
OPTIONAL_FIELDS = ["sha256", "size_bytes"]
USAGE_SCOPES = {"private test", "internal use", "public distribution"}
PRIVACY_VALUES = {"private", "open"}
ASSET_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
SHA256_PATTERN = re.compile(r"^[0-9a-fA-F]{64}$")
SIZE_PATTERN = re.compile(r"^[0-9]+$")


def _configure_console_output():
    """Keep non-ASCII asset names printable on legacy Windows consoles."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(errors="backslashreplace")


class IntakeError(ValueError):
    """Raised when an intake record is invalid."""


def _text(value):
    return (value or "").strip()


def _validate_row(row, line_number):
    record = {
        field: _text(row.get(field)) for field in REQUIRED_FIELDS + OPTIONAL_FIELDS
    }
    asset_id = record["asset_id"]
    file_name = record["file_name"]

    if not ASSET_ID_PATTERN.fullmatch(asset_id):
        raise IntakeError(
            f"line {line_number}: asset_id must contain only letters, digits, dot, underscore, or hyphen"
        )
    if (
        not file_name
        or file_name in {".", ".."}
        or "/" in file_name
        or "\\" in file_name
        or Path(file_name).name != file_name
    ):
        raise IntakeError(f"line {line_number}: file_name must be a plain file name, not a path")

    sha256 = record["sha256"].lower()
    if sha256 and not SHA256_PATTERN.fullmatch(sha256):
        raise IntakeError(f"line {line_number}: sha256 must be 64 hexadecimal characters")
    record["sha256"] = sha256 or None

    size_bytes = record["size_bytes"]
    if size_bytes and not SIZE_PATTERN.fullmatch(size_bytes):
        raise IntakeError(f"line {line_number}: size_bytes must be a non-negative integer")
    record["size_bytes"] = int(size_bytes) if size_bytes else None

    for field in ("source_or_owner", "license_or_permission", "usage_scope", "private_or_open"):
        if not record[field]:
            raise IntakeError(f"line {line_number}: {field} is required")

    record["usage_scope"] = record["usage_scope"].lower()
    record["private_or_open"] = record["private_or_open"].lower()
    if record["usage_scope"] not in USAGE_SCOPES:
        raise IntakeError(
            f"line {line_number}: usage_scope must be one of {sorted(USAGE_SCOPES)}"
        )
    if record["private_or_open"] not in PRIVACY_VALUES:
        raise IntakeError(
            f"line {line_number}: private_or_open must be private or open"
        )
    if (
        record["usage_scope"] == "public distribution"
        and record["license_or_permission"].lower() in {"unknown", "none", "n/a"}
    ):
        raise IntakeError(f"line {line_number}: public distribution requires a known license or permission")
    if record["private_or_open"] == "private" and record["usage_scope"] == "public distribution":
        raise IntakeError(f"line {line_number}: a private asset cannot be marked for public distribution")

    return record


def read_intake(csv_path):
    with Path(csv_path).open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise IntakeError(f"{csv_path}: missing CSV header")
        missing = [field for field in REQUIRED_FIELDS if field not in reader.fieldnames]
        if missing:
            raise IntakeError(f"{csv_path}: missing columns: {missing}")

        records = []
        seen_ids = set()
        seen_files = set()
        for line_number, row in enumerate(reader, start=2):
            if None in row:
                raise IntakeError(f"line {line_number}: too many CSV fields")
            if not any(_text(value) for value in row.values()):
                continue
            record = _validate_row(row, line_number)
            if record["asset_id"] in seen_ids:
                raise IntakeError(f"line {line_number}: duplicate asset_id {record['asset_id']}")
            if record["file_name"] in seen_files:
                raise IntakeError(f"line {line_number}: duplicate file_name {record['file_name']}")
            seen_ids.add(record["asset_id"])
            seen_files.add(record["file_name"])
            records.append(record)
        return records


def _hash_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_intake(csv_path, assets_dir=None, metadata_only=False):
    records = read_intake(csv_path)
    if records and assets_dir is None and not metadata_only:
        raise IntakeError("--assets-dir is required for intake records, or use --metadata-only")
    if metadata_only:
        assets_dir = None

    root = assets_dir.resolve() if assets_dir is not None else None
    for record in records:
        expected_sha256 = record["sha256"]
        expected_size = record["size_bytes"]
        if root is None:
            # Metadata-only mode preserves declared fingerprints without claiming
            # that the private asset was read or rehashed.
            continue
        candidate = (root / record["file_name"]).resolve()
        try:
            candidate.relative_to(root)
        except ValueError as exc:
            raise IntakeError(f"asset path escapes assets directory: {record['file_name']}") from exc
        if not candidate.is_file():
            raise IntakeError(f"asset file not found: {candidate}")

        actual_size = candidate.stat().st_size
        actual_sha256 = _hash_file(candidate)
        if expected_sha256 is not None and actual_sha256 != expected_sha256:
            raise IntakeError(
                f"{record['asset_id']}: sha256 mismatch "
                f"(expected {expected_sha256}, got {actual_sha256})"
            )
        if expected_size is not None and actual_size != expected_size:
            raise IntakeError(
                f"{record['asset_id']}: size mismatch "
                f"(expected {expected_size}, got {actual_size})"
            )
        record["sha256"] = actual_sha256
        record["size_bytes"] = actual_size
    return records


def main(argv=None):
    _configure_console_output()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "csv",
        nargs="?",
        type=Path,
        default=Path("docs/execution/corpus-intake.csv"),
        help="intake CSV path (default: docs/execution/corpus-intake.csv)",
    )
    parser.add_argument("--assets-dir", type=Path, help="directory containing local asset files")
    parser.add_argument(
        "--metadata-only",
        action="store_true",
        help="validate metadata without checking or hashing asset files (for CI)",
    )
    args = parser.parse_args(argv)

    try:
        records = validate_intake(args.csv, args.assets_dir, args.metadata_only)
    except (IntakeError, OSError, UnicodeError, csv.Error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if not records:
        print("No assets registered; intake template is valid (0 assets)")
    for record in records:
        if record["sha256"]:
            suffix = " (metadata only)" if args.metadata_only else ""
            print(
                f"OK {record['asset_id']} {record['file_name']} "
                f"sha256={record['sha256']}{suffix}"
            )
        else:
            print(f"OK {record['asset_id']} {record['file_name']} (metadata only)")
    print(f"Validated {len(records)} intake record(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
