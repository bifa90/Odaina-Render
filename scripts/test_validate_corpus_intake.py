#!/usr/bin/env python3
"""Unit tests for the Corpus intake validator."""

import csv
import hashlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from validate_corpus_intake import (
    IntakeError,
    OPTIONAL_FIELDS,
    REQUIRED_FIELDS,
    main,
    validate_intake,
)


def make_row(**overrides):
    row = {field: "" for field in REQUIRED_FIELDS}
    row.update(
        {
            "asset_id": "asset-001",
            "file_name": "asset.glb",
            "source_or_owner": "Project owner",
            "license_or_permission": "CC0-1.0",
            "usage_scope": "private test",
            "attribution": "",
            "private_or_open": "private",
            "notes": "",
        }
    )
    row.update(overrides)
    return row


def write_csv(path, rows, fieldnames=None):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames or REQUIRED_FIELDS)
        writer.writeheader()
        writer.writerows(rows)


class CorpusIntakeTests(unittest.TestCase):
    def test_blank_intake(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(path, [])
            self.assertEqual(validate_intake(path, metadata_only=True), [])

    def test_hashes_asset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "asset.glb").write_bytes(b"test")
            path = root / "intake.csv"
            write_csv(path, [make_row()])
            records = validate_intake(path, assets_dir=root)
            self.assertEqual(records[0]["sha256"], hashlib.sha256(b"test").hexdigest())

    def test_checks_expected_fingerprint_and_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = b"test"
            (root / "asset.glb").write_bytes(payload)
            path = root / "intake.csv"
            expected_hash = hashlib.sha256(payload).hexdigest()
            write_csv(
                path,
                [make_row(sha256=expected_hash, size_bytes=str(len(payload)))],
                fieldnames=REQUIRED_FIELDS + OPTIONAL_FIELDS,
            )

            metadata = validate_intake(path, metadata_only=True)
            self.assertEqual(metadata[0]["sha256"], expected_hash)
            self.assertEqual(metadata[0]["size_bytes"], len(payload))

            records = validate_intake(path, assets_dir=root)
            self.assertEqual(records[0]["sha256"], expected_hash)
            self.assertEqual(records[0]["size_bytes"], len(payload))

    def test_rejects_invalid_fingerprint(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(
                path,
                [make_row(sha256="not-a-hash")],
                fieldnames=REQUIRED_FIELDS + OPTIONAL_FIELDS,
            )
            with self.assertRaisesRegex(IntakeError, "sha256 must be 64"):
                validate_intake(path, metadata_only=True)

    def test_rejects_invalid_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(
                path,
                [make_row(size_bytes="1.5")],
                fieldnames=REQUIRED_FIELDS + OPTIONAL_FIELDS,
            )
            with self.assertRaisesRegex(IntakeError, "size_bytes must be"):
                validate_intake(path, metadata_only=True)

    def test_rejects_fingerprint_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "asset.glb").write_bytes(b"test")
            path = root / "intake.csv"
            write_csv(
                path,
                [make_row(sha256="0" * 64)],
                fieldnames=REQUIRED_FIELDS + OPTIONAL_FIELDS,
            )
            with self.assertRaisesRegex(IntakeError, "sha256 mismatch"):
                validate_intake(path, assets_dir=root)

    def test_rejects_size_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "asset.glb").write_bytes(b"test")
            path = root / "intake.csv"
            write_csv(
                path,
                [make_row(size_bytes="99")],
                fieldnames=REQUIRED_FIELDS + OPTIONAL_FIELDS,
            )
            with self.assertRaisesRegex(IntakeError, "size mismatch"):
                validate_intake(path, assets_dir=root)

    def test_metadata_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(path, [make_row()])
            records = validate_intake(path, metadata_only=True)
            self.assertIsNone(records[0]["sha256"])

    def test_missing_asset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "intake.csv"
            write_csv(path, [make_row()])
            with self.assertRaises(IntakeError):
                validate_intake(path, assets_dir=root)

    def test_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "intake.csv"
            write_csv(path, [make_row(file_name="../secret.glb")])
            with self.assertRaises(IntakeError):
                validate_intake(path, assets_dir=root)

    def test_rejects_private_public_distribution(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(path, [make_row(usage_scope="public distribution")])
            with self.assertRaises(IntakeError):
                validate_intake(path, metadata_only=True)

    def test_rejects_duplicate_asset_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(
                path,
                [make_row(), make_row(asset_id="asset-001", file_name="other.glb")],
            )
            with self.assertRaises(IntakeError):
                validate_intake(path, metadata_only=True)

    def test_non_ascii_filename_supports_legacy_console_encoding(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "intake.csv"
            write_csv(path, [make_row(file_name="اختبار مسجد.skp")])
            stdout_buffer = io.BytesIO()
            stderr_buffer = io.BytesIO()
            stdout = io.TextIOWrapper(stdout_buffer, encoding="cp1252")
            stderr = io.TextIOWrapper(stderr_buffer, encoding="cp1252")
            with patch("sys.stdout", stdout), patch("sys.stderr", stderr):
                result = main([str(path), "--metadata-only"])
                stdout.flush()
                stderr.flush()
            output = stdout_buffer.getvalue().decode("cp1252")
            self.assertEqual(result, 0)
            self.assertIn("\\u0627", output)
            self.assertEqual(stderr_buffer.getvalue(), b"")


if __name__ == "__main__":
    unittest.main()
