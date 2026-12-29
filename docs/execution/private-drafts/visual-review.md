# Private visual review — 222 and 2222

**Status:** `HISTORICAL_LIMITED_NEUTRAL_GEOMETRY_REVIEW; OWNER_REVIEW_AND_DIRECT_NATIVE_CHECK_PENDING` — the earlier record describes a same-camera comparison between a GSketch-derived SKP STL proxy and each owner-supplied GLB. Direct native-SKP visual/material equivalence remains `VERIFICATION_DEFERRED`. This is not an approved Corpus sample, approved expected output, Output Pack, AGT-0.04 closure, or G0 pass.

**Evidence availability:** the current restored workspace does not contain `corpus/private/review/` or `corpus/private/screenshots/`. The referenced previews, camera parameters, and owner screenshots were not restored or rechecked in this session. The measurements and observations below are a historical record, not newly verified visual evidence.

## Historical method

- Exported the existing `222.skp` and `2222.skp` files with GSketch 0.1.50 to STL review proxies. The historical record reports 73,184 and 726,022 facets respectively. The source SKP files were not modified.
- Converted temporary ASCII STL proxies to binary STL only to reduce review I/O. No converted model was added to Git.
- Rendered the STL proxy and corresponding GLB with Three.js r188 in headless Chromium/WebGL2. Both sides of each pair reportedly used the same neutral `MeshStandardMaterial`, lighting, orthographic camera, image dimensions, and view direction.
- The historical alignment used STL millimetres to GLB scene metres with scale `0.001` and `(x, z, -y)`. This was a review method only, not the final unit/axis contract.
- The historical record says owner screenshots were reviewed separately. Those screenshots are not present in the current workspace and were not rechecked.

## Historical preview inventory — not currently available

The following PNG names are retained only as historical metadata. They are not present in the current workspace, are not committed, and are not approved expected outputs:

| Sample | View | SKP-derived STL proxy | Owner GLB |
|---|---|---|---|
| `personal-222` | whole-site | `personal-222-skp-stl-proxy-whole-site.png` | `personal-222-glb-whole-site.png` |
| `personal-222` | close-up, direction `[-1, 0.8, 1]` | `personal-222-skp-stl-proxy-closeup.png` | `personal-222-glb-closeup.png` |
| `personal-2222` | iso | `personal-2222-skp-stl-proxy-iso.png` | `personal-2222-glb-iso.png` |

Image fingerprints and dimensions were recorded in each sample's `reference-pack.json` and the earlier private review report; those image files were not rechecked here.

## Historical diagnostic pixel comparison

These measurements compare the two neutral renders from the same camera in the earlier record. They are diagnostic only: there is no approved numeric visual threshold, and a small or large value is not an acceptance decision.

| Sample / view | Mean absolute channel difference (0–255) | Pixels with any channel difference >10 | Pixels with any channel difference >30 |
|---|---:|---:|---:|
| `personal-222` / whole-site | 0.059343 | 0.018519% | 0.002749% |
| `personal-222` / close-up | 0.854703 | 0.681424% | 0.028791% |
| `personal-2222` / iso | 0.274537 | 0.645978% | 0.298177% |

## Historical observations and limits

- **`personal-222`:** the earlier whole-site and close-up record describes broadly similar overall site/building massing and facade strips. This does not clear known triangle-count and sampled-surface differences or establish current visual equivalence.
- **`personal-2222`:** the earlier iso record describes similar overall building massing and base, with local differences around entrance and side/roof details. These observations do not establish visual equivalence or completeness.
- The neutral material override did **not** compare textures, colors, materials, lighting, scene semantics, visibility, or owner camera settings. The STL proxy is not a direct SketchUp rendering. Direct native-SKP versus GLB visual equivalence remains `VERIFICATION_DEFERRED`.
- GSketch's GUI `screenshot` command was attempted but could not open a window because the environment has no `DISPLAY`; the earlier independent proxy renders were produced instead. No new full owner screenshot set is requested.

## Remaining gates

Owner review of the existing references and any recovered previews, direct native-SKP visual review, material/texture/color review, owner approval of expectations and numeric thresholds, output-format approval, and public-distribution rights review remain pending. Direct native-SKP/material/color work remains assigned to G1 `AGT-1.04`/`AGT-1.11`. No Cook, cooked Manifest, rendered Output Pack, approved AGT-0.04, or passed G0 is claimed.
