#!/usr/bin/env python3
"""Regression tests for the dependency-free GLB metadata inspector."""

import json
import struct
import tempfile
import unittest
from pathlib import Path

from glb_metrics import GlbError, inspect_glb, read_glb


def make_glb() -> bytes:
    positions = struct.pack("<9f", 0, 0, 0, 1, 0, 0, 0, 2, 3)
    indices = struct.pack("<3H", 0, 1, 2)
    binary = positions + indices
    document = {
        "asset": {"version": "2.0", "generator": "test"},
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0, "matrix": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 10, 20, 30, 1]}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1, "mode": 4}]}],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": 3, "type": "VEC3", "min": [0, 0, 0], "max": [1, 2, 3]},
            {"bufferView": 1, "componentType": 5123, "count": 3, "type": "SCALAR"},
        ],
        "bufferViews": [
            {"buffer": 0, "byteOffset": 0, "byteLength": len(positions)},
            {"buffer": 0, "byteOffset": len(positions), "byteLength": len(indices)},
        ],
        "buffers": [{"byteLength": len(binary)}],
    }
    json_chunk = json.dumps(document, separators=(",", ":")).encode()
    json_chunk += b" " * ((-len(json_chunk)) % 4)
    binary += b"\x00" * ((-len(binary)) % 4)
    length = 12 + 8 + len(json_chunk) + 8 + len(binary)
    return struct.pack("<4sII", b"glTF", 2, length) + struct.pack("<II", len(json_chunk), 0x4E4F534A) + json_chunk + struct.pack("<II", len(binary), 0x004E4942) + binary


class GlbMetricsTests(unittest.TestCase):
    def test_scene_counts_and_transformed_conservative_bounds(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "triangle.glb"
            path.write_bytes(make_glb())
            result = inspect_glb(path)
        self.assertEqual(result["counts"]["scene_triangles"], 1)
        self.assertEqual(result["counts"]["mesh_definition_triangles"], 1)
        self.assertEqual(result["counts"]["scene_mesh_instances"], 1)
        self.assertEqual(result["bounds"]["min"], [10, 20, 30])
        self.assertEqual(result["bounds"]["max"], [11, 22, 33])

    def test_rejects_declared_length_mismatch(self):
        raw = bytearray(make_glb())
        struct.pack_into("<I", raw, 8, len(raw) + 1)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.glb"
            path.write_bytes(raw)
            with self.assertRaises(GlbError):
                read_glb(path)


if __name__ == "__main__":
    unittest.main()
