# OpenSKP SKP → GLB loss and safety report

- **Task:** AGT-0.04 private-draft investigation; Phase 0 remains open; native verification remains assigned to G1 `AGT-1.04` and `AGT-1.11`
- **Samples:** `personal-222` (`222.skp`) and `personal-2222` (`2222.skp`)
- **Status:** `DIAGNOSTIC_REPORT_COMPLETE_WITH_OPEN_G1_CHECKS; AGT-0.04_AND_G0_OPEN` — not a losslessness, visual-equivalence, Cook, Output Pack, AGT-0.04 closure, or G0 pass
- **Machine-readable evidence:** [`openskp-loss-report.json`](openskp-loss-report.json)

## Environment and conversion policy

OpenSKP **1.11.0** was installed with pip in `/tmp/odaina-openskp-venv` on Linux. Its package metadata declares `License-Expression: MIT`; source: <https://pypi.org/pypi/openskp/1.11.0/json>. Pillow was installed for texture embedding. The primary path was:

```sh
openskp convert --textures INPUT.skp OUTPUT.glb
```

A second OpenSKP A/B run used `--textures --single-surface`. It is recorded as a diagnostic alternative, not silently substituted for the primary path. **SKP2GLTF through Docker was not used**: OpenSKP succeeded for both samples, so the fallback condition did not occur. Docker/Podman is not available in this environment.

The four source/owner files were restored only into ignored `corpus/private/` storage. Their SHA-256 values still match `docs/execution/corpus-intake.csv`; no model, image, GLB, or generated preview is committed. OpenSKP's parser reports `24.0.553` for `222.skp` and `22.0.354` for `2222.skp`, with `Meter` units. These are parser-reported file metadata, not a new SketchUp application verification.

The installed OpenSKP 1.11.0 source shows the unit path explicitly: scene positions are metres/Y-up, internal inches are multiplied by `0.0254`, the axis mapping is `(x, z, -y)`, and the GLB CLI passes `units="m"` (the API default is `mm`). The owner GLBs contain explicit `0.0254` scale nodes plus root/component transforms. The comparison therefore uses **final transformed GLB scene coordinates**, including OpenSKP per-mesh origin translations, rather than raw accessor bounds. This reconciles the numerical unit path but is not independent SketchUp unit certification or a final unit/axis contract. The compact private reconciliation is `corpus/private/openskp/unit-transform-summary.json`: it records owner raw-node inventories (for example, `222.glb` has five explicit scale nodes and twelve matrix nodes; `2222.glb` has 161 explicit scale nodes and six matrix nodes), OpenSKP root/matrix counts, source baked-scene bounds, and final transformed bounds. OpenSKP default and single outputs match their recorded baked-scene bounds in this diagnostic; owner-to-OpenSKP maximum bounds deltas are `0.016728 mm` for `222` and `0.001997 mm` for `2222` under the provisional scene-unit interpretation. Raw node counts are inventory evidence, not unit certification.

## Source and structural results

OpenSKP baked each source scene without reporting unread root entities. The default GLB has exactly the same triangle and vertex counts and the same bounds as that baked scene. This is a useful conversion integrity check, **not independent proof of native SketchUp equivalence**.

| Sample | OpenSKP source metadata | Baked scene | Default OpenSKP GLB | Owner GLB |
|---|---|---|---|---|
| `personal-222` | 38 definitions; 113 instances; 50,144 faces; 25 materials; 1 tag | 215 primitives; 138,470 triangles; 323,657 vertices; 18 materials; 11 textures | 138,470 triangles; 323,657 vertices; 18 materials; 14 images | 73,841 triangles; 176,056 vertices; 13 materials; 11 images |
| `personal-2222` | 82 definitions; 386 instances; 9,145 faces; 36 materials; 1 tag | 2,635 primitives; 733,551 triangles; 1,133,209 vertices; 26 materials; 16 textures | 733,551 triangles; 1,133,209 vertices; 26 materials; 23 images | 731,510 triangles; 1,159,610 vertices; 18 materials; 16 images |

All six GLBs (two owner files and default/single-surface OpenSKP outputs) passed `gltf-validator` 2.0.0-dev.3.10 with **0 errors and 0 warnings**. Informational findings remain recorded in the JSON report; a clean structural validator result is not a geometry or appearance pass.

### Conversion timing and A/B structural comparison

| Sample / mode | Elapsed | Triangles | Difference from owner GLB | Materials / images | Validator errors / warnings / infos |
|---|---:|---:|---:|---:|---:|
| `222` default | 7.088 s | 138,470 | +64,629 (+87.52%) | 18 / 14 | 0 / 0 / 39 |
| `222` single-surface | 5.928 s | 73,174 | −667 (−0.90%) | 14 / 11 | 0 / 0 / 23 |
| `2222` default | 20.762 s | 733,551 | +2,041 (+0.28%) | 26 / 23 | 0 / 0 / 137 |
| `2222` single-surface | 20.442 s | 725,163 | −6,347 (−0.87%) | 18 / 16 | 0 / 0 / 127 |

Triangle-count changes are representation differences, not by themselves proof of loss. The default mode preserves the baked scene's separate front/back representation; `--single-surface` intentionally writes each face once with front paint and double-sided rendering, so it can discard front/back material distinctions.

## Measured geometry comparison

Each GLB was loaded one at a time and `trimesh.Scene.to_geometry()` applied the complete scene graph, including owner node scale/rotation and OpenSKP per-mesh origin translations. Scene-bounds deltas below are in millimetres under the common final-GLB-scene-unit interpretation. Surface distances are **2,000 samples per direction**, using `trimesh.sample_surface` and `closest_point` with seed `20261228`; they are diagnostics, not exhaustive maxima and not an approved image/geometry tolerance. The transform-aware reports are retained privately as `corpus/private/openskp/{222,2222}.{default,single}-transformed-surface.json`.

### Primary default OpenSKP path

| Sample | Bounds max abs delta | Owner → OpenSKP: max / p95 / >1 mm samples | OpenSKP → owner: max / p95 / >1 mm samples |
|---|---:|---|---|
| `personal-222` | 0.016728 mm | 0.024218 / 0.010147 mm / 0.0% | 0.024027 / 0.009868 mm / 0.0% |
| `personal-2222` | 0.001997 mm | 0.002927 / 0.001921 mm / 0.0% | **190.001472 / 0.002152 mm / 1.9%** |

The `personal-2222` reverse-direction outliers are material to the loss decision: the close forward direction does not prove that every OpenSKP surface is represented in the owner GLB. No complete source-element-to-GLB mapping was established. Therefore **whole-element preservation and the conditional ≤1 mm representational check are not established for `personal-2222`**. The `personal-222` sampled result is supportive only and is not an exhaustive proof either.

### Single-surface A/B diagnostic

| Sample | Owner → OpenSKP single: max / >1 mm | OpenSKP single → owner: max / >1 mm |
|---|---|---|
| `personal-222` | 0.024218 mm / 0.0% | **150.000242 mm / 0.05%** |
| `personal-2222` | 0.002927 mm / 0.0% | **190.001238 mm / 2.4%** |

The A/B result does not justify hiding the default-path difference or declaring either mode lossless. It keeps the discrepancy visible for G1 investigation.

### Outlier attribution

A second private diagnostic repeated the same seeded samples while retaining each sampled face's source/target glTF node, mesh, and material. It reproduced the statistics above and attributed the `>1 mm` reverse outliers as follows:

| Sample / mode | Reverse outliers >1 mm | Source material | Source `_ds` meshes | Source component IDs (sample counts) |
|---|---:|---|---:|---|
| `personal-222` single | 1 | `[Granite Light Gray]` | 1 | `180659` (1) |
| `personal-2222` default | 38 | `[Pavers Modular Brick]` | 35 | `597749` (12), `614979` (10), `608063` (7), `623304` (3), `635039` (3), `652690` (3) |
| `personal-2222` single | 48 | `[Pavers Modular Brick]` | 35 | `597749` (20), `614979` (13), `608063` (7), `635039` (5), `652690` (3) |

The forward direction has zero sampled outliers over 1 mm in all four reports. The reverse outliers are therefore localized to particular OpenSKP paver (and one granite) mesh primitives, not a uniform scene-wide offset. The predominance of `_ds` names is consistent with a front/back or double-sided representation difference, but omitted/displaced geometry is also possible. These diagnostics do not establish which native SKP elements were intended to be visible, do not prove a rendered appearance error, and do not resolve the outliers without native element mapping and visual review. Full node/mesh/material records remain in ignored `corpus/private/openskp/{222,2222}.{default,single}-outlier-attribution.json` files.

## Materials, textures, and color

Material-name-matched inspection compared raw glTF factors, alpha/double-sided fields, and decoded images. Across the two samples, for the three distinct non-textured colored materials, the OpenSKP values match the owner sRGB values after the IEC 61966-2-1 sRGB→linear conversion within float32 rounding (maximum absolute error `2.81e-08`). Thus the large numeric factor differences are **explained by color-space conversion**, not automatically a visible color change:

| Sample | Colored material | Owner sRGB factor → OpenSKP linear factor | Maximum error from expected linear value |
|---|---|---|---:|
| `personal-222` | `[Translucent Glass Blue]` | `[0.392157, 0.584314, 0.929412, 0.5]` → `[0.127438, 0.300544, 0.846873, 0.5]` | `2.80e-08` |
| `personal-222` | `[0018_Brown]` | `[0.647059, 0.164706, 0.164706, 1]` → `[0.376262, 0.023153, 0.023153, 1]` | `2.71e-08` |
| `personal-2222` | `[Translucent Glass Blue]` | same glass conversion; alpha `0.81` | `2.80e-08` |
| `personal-2222` | `[0047_Khaki]` | `[0.941176, 0.901961, 0.549020, 1]` → `[0.871367, 0.791298, 0.262251, 1]` | `2.80e-08` |

Texture identity was not preserved byte-for-byte: **zero decoded-pixel hash matches** were found in the material-name-matched image pairs. All compared image pairs retained the same dimensions, but their decoded pixels differ after OpenSKP processing/re-encoding. The largest absolute difference between per-image mean RGB channels was `1.270914/255` for `personal-222` (`[Granite Light Gray]`) and `0.451708/255` for `personal-2222`; these are diagnostics, not approved visual thresholds. Detailed per-material measurements remain in the ignored `*-material-color-compare.json` files.

There are also semantic differences requiring G1 review: `[0018_Brown]` changes from owner `MASK` to OpenSKP `OPAQUE` in `personal-222`, and `[0047_Khaki]` does the same in `personal-2222`. Default mode has 12/18 `doubleSided` differences for the name-matched records in `personal-222`/`personal-2222`; single-surface has zero in these matched records but intentionally changes the front/back representation. These raw fields do not prove final rendered appearance.

The earlier neutral STL-proxy review did not compare materials, textures, lighting, or exact owner cameras. **Color/texture appearance remains `VERIFICATION_DEFERRED` to G1 under ADR-F-11**; no numeric image tolerance is invented here.

## Decision and next verification

- Native SKP bytes and recorded fingerprints are preserved.
- Default OpenSKP preserves the counts and bounds of its own baked source scene for both samples.
- This diagnostic investigation does **not** certify native/GLB equivalence, whole-element completeness, color appearance, owner/visual approval, Cook, a rendered Output Pack, AGT-0.04 closure, or G0.
- The localized `personal-2222` paver outliers, the single `personal-222` granite outlier, alpha-mode changes, and texture/appearance differences remain open G1 verification items in **AGT-1.04** and **AGT-1.11**. ADR-F-08 remains unchanged; this report does not reduce v1 to SKP/GLB only.
- No Cook or rendered Output Pack was requested or produced. Existing Manifest/Output Pack JSON files remain metadata-only drafts with empty file lists.

## Reproduction and retained private evidence

The exact commands, output SHA-256 values, validator summaries, transform-aware bounds, surface samples, and material/image diagnostics are in [`openskp-loss-report.json`](openskp-loss-report.json). The binding Drive/repository intake reconciliation is in [`corpus-intake-reconciliation.md`](corpus-intake-reconciliation.md). Raw models, generated GLBs, logs, thumbnails, and diagnostic JSON remain in ignored `corpus/private/`; only non-sensitive measurements and metadata are in Git.

The dependency-free structural inspector is `scripts/glb_metrics.py`; its synthetic regression tests are `scripts/test_glb_metrics.py`. Surface diagnostics additionally used the private OpenSKP environment's `trimesh`, `numpy`, `scipy`, and `rtree`; they are not required for metadata-only CI.
