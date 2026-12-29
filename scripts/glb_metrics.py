#!/usr/bin/env python3
"""Inspect GLB structure without loading meshes or private image pixels.

The output is intentionally metadata-only: counts, conservative bounds derived
from POSITION accessor min/max values, material fields, and image hashes. It is
not a visual-equivalence or geometric-loss validator.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
from pathlib import Path
from typing import Any


class GlbError(ValueError):
    """Raised for an invalid or unsupported GLB container."""


def read_glb(path: str | Path) -> tuple[dict[str, Any], bytes, bytes]:
    """Return ``(JSON document, BIN chunk, complete file bytes)``."""
    raw = Path(path).read_bytes()
    if len(raw) < 20:
        raise GlbError("GLB is shorter than its header and first chunk header")
    magic, version, declared_length = struct.unpack_from("<4sII", raw, 0)
    if magic != b"glTF" or version != 2:
        raise GlbError("expected a binary glTF 2.0 file")
    if declared_length != len(raw):
        raise GlbError("GLB declared length does not match file size")

    offset = 12
    document: dict[str, Any] | None = None
    binary = b""
    while offset < len(raw):
        if offset + 8 > len(raw):
            raise GlbError("truncated GLB chunk header")
        length, kind = struct.unpack_from("<II", raw, offset)
        offset += 8
        if length > len(raw) - offset:
            raise GlbError("truncated GLB chunk payload")
        payload = raw[offset : offset + length]
        offset += length
        if kind == 0x4E4F534A:  # JSON
            if document is not None:
                raise GlbError("multiple JSON chunks")
            try:
                document = json.loads(payload.decode("utf-8").rstrip("\x00 "))
            except (UnicodeDecodeError, json.JSONDecodeError) as exc:
                raise GlbError("invalid GLB JSON chunk") from exc
        elif kind == 0x004E4942:  # BIN
            binary = payload
    if document is None:
        raise GlbError("GLB has no JSON chunk")
    return document, binary, raw


def _mat_mul(a: list[list[float]], b: list[list[float]]) -> list[list[float]]:
    return [
        [sum(a[row][k] * b[k][column] for k in range(4)) for column in range(4)]
        for row in range(4)
    ]


def _local_matrix(node: dict[str, Any]) -> list[list[float]]:
    if "matrix" in node:
        m = node["matrix"]
        if len(m) != 16:
            raise GlbError("node matrix must contain 16 values")
        # glTF matrices are column-major; these rows transform column vectors.
        return [
            [float(m[0]), float(m[4]), float(m[8]), float(m[12])],
            [float(m[1]), float(m[5]), float(m[9]), float(m[13])],
            [float(m[2]), float(m[6]), float(m[10]), float(m[14])],
            [float(m[3]), float(m[7]), float(m[11]), float(m[15])],
        ]

    translation = [float(v) for v in node.get("translation", [0, 0, 0])]
    scale = [float(v) for v in node.get("scale", [1, 1, 1])]
    x, y, z, w = [float(v) for v in node.get("rotation", [0, 0, 0, 1])]
    norm = math.sqrt(x * x + y * y + z * z + w * w)
    if norm == 0:
        raise GlbError("node rotation quaternion has zero length")
    x, y, z, w = x / norm, y / norm, z / norm, w / norm
    rotation = [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w), 0],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w), 0],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y), 0],
        [0, 0, 0, 1],
    ]
    t = [
        [1, 0, 0, translation[0]],
        [0, 1, 0, translation[1]],
        [0, 0, 1, translation[2]],
        [0, 0, 0, 1],
    ]
    s = [
        [scale[0], 0, 0, 0],
        [0, scale[1], 0, 0],
        [0, 0, scale[2], 0],
        [0, 0, 0, 1],
    ]
    return _mat_mul(_mat_mul(t, rotation), s)


def _transform_point(matrix: list[list[float]], point: list[float]) -> list[float]:
    x, y, z = point
    return [
        matrix[row][0] * x + matrix[row][1] * y + matrix[row][2] * z + matrix[row][3]
        for row in range(3)
    ]


def _primitive_triangles(document: dict[str, Any], primitive: dict[str, Any]) -> int:
    if primitive.get("mode", 4) != 4:
        return 0
    if "indices" in primitive:
        count = document["accessors"][primitive["indices"]]["count"]
    else:
        count = document["accessors"][primitive["attributes"]["POSITION"]]["count"]
    if count % 3:
        raise GlbError("triangle primitive index count is not divisible by three")
    return count // 3


def _image_bytes(document: dict[str, Any], binary: bytes, image: dict[str, Any]) -> bytes:
    if "uri" in image:
        return b""
    view_index = image.get("bufferView")
    if view_index is None:
        return b""
    view = document["bufferViews"][view_index]
    start = view.get("byteOffset", 0)
    end = start + view["byteLength"]
    if end > len(binary):
        raise GlbError("image bufferView exceeds BIN chunk")
    return binary[start:end]


def inspect_glb(path: str | Path) -> dict[str, Any]:
    """Return non-sensitive structural metrics for one GLB file."""
    document, binary, raw = read_glb(path)
    accessors = document.get("accessors", [])
    meshes = document.get("meshes", [])
    nodes = document.get("nodes", [])
    mesh_triangles = [
        sum(_primitive_triangles(document, primitive) for primitive in mesh.get("primitives", []))
        for mesh in meshes
    ]

    minimum = [math.inf, math.inf, math.inf]
    maximum = [-math.inf, -math.inf, -math.inf]
    scene_triangles = 0
    mesh_instances = 0
    active: set[int] = set()

    def visit(index: int, parent: list[list[float]]) -> None:
        nonlocal scene_triangles, mesh_instances
        if index in active:
            raise GlbError("cycle in glTF scene graph")
        if index < 0 or index >= len(nodes):
            raise GlbError("node index out of range")
        active.add(index)
        world = _mat_mul(parent, _local_matrix(nodes[index]))
        node = nodes[index]
        if "mesh" in node:
            mesh_index = node["mesh"]
            mesh_instances += 1
            scene_triangles += mesh_triangles[mesh_index]
            for primitive in meshes[mesh_index].get("primitives", []):
                position_index = primitive.get("attributes", {}).get("POSITION")
                if position_index is None:
                    continue
                accessor = accessors[position_index]
                if "min" not in accessor or "max" not in accessor:
                    # Conservative bounds are not claimed when min/max are absent.
                    continue
                lo, hi = accessor["min"], accessor["max"]
                for x in (lo[0], hi[0]):
                    for y in (lo[1], hi[1]):
                        for z in (lo[2], hi[2]):
                            point = _transform_point(world, [x, y, z])
                            for axis in range(3):
                                minimum[axis] = min(minimum[axis], point[axis])
                                maximum[axis] = max(maximum[axis], point[axis])
        for child in node.get("children", []):
            visit(child, world)
        active.remove(index)

    identity = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    scenes = document.get("scenes", [])
    scene_index = document.get("scene", 0)
    if scenes:
        for root in scenes[scene_index].get("nodes", []):
            visit(root, identity)

    materials = []
    for material in document.get("materials", []):
        pbr = material.get("pbrMetallicRoughness", {})
        materials.append(
            {
                "name": material.get("name"),
                "base_color_factor": pbr.get("baseColorFactor"),
                "has_base_color_texture": "baseColorTexture" in pbr,
                "alpha_mode": material.get("alphaMode", "OPAQUE"),
                "double_sided": material.get("doubleSided", False),
                "extensions": sorted(material.get("extensions", {})),
            }
        )

    images = []
    for image in document.get("images", []):
        payload = _image_bytes(document, binary, image)
        images.append(
            {
                "mime_type": image.get("mimeType"),
                "buffer_view": image.get("bufferView"),
                "byte_length": len(payload) if payload else None,
                "sha256": hashlib.sha256(payload).hexdigest() if payload else None,
                "external_uri": "uri" in image,
            }
        )

    bounds = None
    if all(math.isfinite(v) for v in minimum + maximum):
        bounds = {
            "method": "conservative transform of POSITION accessor AABB corners",
            "min": minimum,
            "max": maximum,
        }
    return {
        "path": str(path),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "size_bytes": len(raw),
        "generator": document.get("asset", {}).get("generator"),
        "counts": {
            "nodes": len(nodes),
            "meshes": len(meshes),
            "materials": len(materials),
            "images": len(images),
            "textures": len(document.get("textures", [])),
            "accessors": len(accessors),
            "mesh_definition_triangles": sum(mesh_triangles),
            "scene_mesh_instances": mesh_instances,
            "scene_triangles": scene_triangles,
        },
        "bounds": bounds,
        "materials": materials,
        "images": images,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("glb", type=Path)
    parser.add_argument("--output", type=Path, help="write JSON instead of stdout")
    args = parser.parse_args()
    try:
        result = inspect_glb(args.glb)
    except (OSError, GlbError, KeyError, IndexError, TypeError) as exc:
        parser.exit(1, f"ERROR: {exc}\n")
    text = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
