# Phase 0 private corpus format study — 2026-12-28

- **Status:** investigation complete for two private test samples; not an AGT-0.04 completion claim, a G0 pass, or public-distribution clearance.
- **Samples:** `personal-222` and `personal-2222`, owned by **م. بلال فضل — Arch. Bilal Fadhl**, for private testing only.
- **Originals:** the SKP files and their fingerprints remain unchanged. All conversions and render probes were scratch files outside Git.
- **Tools:** GSketch 0.1.50; `libassimp@0.5.0`; `obj2gltf@3.2.0`; `fbx2gltf@0.9.7-p1`; `gltf-validator@2.0.0-dev.3.10`. A historical limited visual review record also lists Three.js r188/headless Chromium. The owner-supplied GLBs identify their generator as `SimLab GLTF`, but its version and detailed settings are unconfirmed.
- **Not run:** independent SketchUp or Blender. Blender `bpy==4.5.18` could not be imported because the environment lacks X/GL libraries. No Blender result is claimed. The later Three.js review was limited to neutral STL-proxy/GLB geometry and is not a direct native-SKP, material, or scene-equivalence test.
- **Evidence availability:** the later Three.js review is a historical record. The current workspace does not contain `corpus/private/review/` or `corpus/private/screenshots/`; referenced previews, camera parameters, and screenshots were not restored or rechecked.

## Method and normalization

The study compared native SKP-derived ASCII STL, raw GSketch COLLADA (DAE), owner-supplied GLB, Assimp DAE/FBX/OBJ/GLB conversions, OBJ2glTF, and FBX2glTF outputs. Counts alone were not treated as equivalence.

- glTF scene transforms were applied before comparison. For the SKP-STL comparison, glTF metre/Y-up coordinates were normalized to SKP millimetre/Z-up coordinates as `(x, -z, y) × 1000`.
- FBX output retained raw coordinates on the order of 100× the DAE coordinates and used different axis metadata. FBX comparisons were therefore repeated only after applying the COLLADA unit scale `0.0254` and axis normalization `(x, z, -y)`.
- Surface checks used area-weighted samples (5,000 per direction in the main comparisons, 2,000 for the FBX/DAE check, and 10,000 for the initial DAE/GLB check). They are evidence, not an exhaustive proof of identity. Distances below are approximate and expressed in millimetres after normalization.
- GSketch `info.faces` values are not interchangeable with Assimp triangle counts. STL facet counts and cut-list rows are reported separately.

## Main structural results

| Check | `personal-222` | `personal-2222` |
|---|---:|---:|
| SKP-derived STL facets | 73,184 | 726,022 |
| Raw GSketch DAE triangles | 73,171 | 726,060 |
| Owner-supplied GLB triangles | 73,841 | 731,510 |
| GSketch direct DAE-to-STL facets | 64,154 | 4,571 |
| GSketch DAE-roundtrip-SKP-to-STL facets | 64,241 | 4,571 |
| SKP cut-list rows / scenes | 17 / 1 | 30 / 0 |
| Owner GLB re-import cut-list rows / scenes | 18 / 0 | 198 / 0 |
| DAE and DAE-roundtrip cut-list rows / scenes | 20 / 0 | 3 / 0 |

### Surface and geometry findings

| Comparison | `personal-222` | `personal-2222` |
|---|---|---|
| SKP STL → raw DAE | maximum sampled distance about 0.0071 mm; 0/5,000 samples over 1 mm | maximum about 0.0018 mm; 0/5,000 over 1 mm |
| Raw DAE → SKP STL | maximum about 0.0072 mm; 0/5,000 over 1 mm | maximum about 0.0019 mm; 0/5,000 over 1 mm |
| SKP STL → owner GLB | maximum about 150.0001 mm; 6/5,000 over 1 mm and 5/5,000 over 100 mm | maximum about 190.0032 mm; 140/5,000 over 1 mm and 95/5,000 over 100 mm |
| Owner GLB → SKP STL | maximum about 0.0242 mm; 0/5,000 over 1 mm | maximum about 0.0045 mm; 0/5,000 over 1 mm |
| Normalized FBX ↔ raw DAE | maximum sampled distance about 0.011 mm; no samples over 1 mm | maximum about 0.005 mm; no samples over 1 mm |
| SKP STL → GSketch DAE-roundtrip STL | 216/5,000 samples over 1 mm | 4,645/5,000 over 1 mm |

The raw DAE is therefore **not generally a corrupt geometry export**: its sampled surface is very close to the native SKP-derived STL. The very large loss occurs on the GSketch DAE import/export/roundtrip path. The direct DAE-to-STL check shows that the loss is not specific to the SKP roundtrip, but these CLI runs do not isolate the DAE importer from the STL exporter. The GSketch binary contains a triangle-simplification warning, but the exact threshold was not exposed; the measured path-level loss is recorded without inventing a threshold or assigning it to Assimp.

The owner GLB has a separate completeness/visibility/export difference. Sampled native-SKP surface points were far from the owner GLB, concentrated in the scratch DAE groups `g0` for `222` and `g4` for `2222`; the reverse owner-GLB→SKP-STL samples were close. This localizes missing or altered native surface coverage rather than a uniform offset. It does not prove whether the owner GLB intentionally omitted hidden parts or whether a converter dropped visible parts. The owner must supply the GLB export settings and review the historical same-camera neutral STL-proxy/GLB record to resolve that question; its preview bytes are absent and were not rechecked, and direct native-SKP and material/visibility checks remain open.

Assimp DAE→OBJ/GLB preserved the raw DAE triangle counts and corresponding geometry within floating-point/export precision. Normalized FBX surface checks also remained close to DAE. These measurements do not support blaming Assimp's raw geometry export, but they do not isolate the responsible stage inside GSketch.

## Format evaluation

| Format | Evidence and limitations | Phase 0 route |
|---|---|---|
| **SKP** | Native source with the best available group/scene/cut-list semantics. GSketch parsed it and its `.gsk` roundtrip preserved cut-list JSON and PDF streams after scratch-name normalization. This is not independent SketchUp verification or proof of creation version. | **Recommended canonical source for the current SketchUp samples, subject to the existing native-source policy.** Preserve the original and its fingerprint; use application screenshots as supporting evidence. |
| **DAE** | Raw geometry is close to SKP STL, but the GSketch DAE import/export/roundtrip path loses facets, especially for `2222`. Material/default-group mapping, names, hierarchy, and cut-list semantics also change. | **Not recommended as a primary format or mandatory GSketch intermediate on these probes.** Retain only as a documented scratch/exchange candidate after a successful target-application test. |
| **FBX** | After unit/axis normalization, sampled geometry remains close to DAE. The tested FBX2glTF route produced zero images, flattened the scene to two nodes/one mesh, and wrote glass as `OPAQUE` with alpha `1.0`. Validator success does not detect those semantic losses. | **Optional derived exchange only.** Do not select it as the current primary route. Record converter/settings and repeat material/visibility checks for every sample. |
| **GLB / glTF** | Owner GLBs pass `gltf-validator` with zero errors/warnings, and bounds are close to SKP STL, but triangle counts differ and sampled native surfaces are missing or altered as described above. Names, hierarchy, scenes, materials, and cut lists are not equivalent. Assimp-generated GLBs from DAE had external image URIs and 40/51 validator errors; OBJ2glTF outputs were structurally valid but are not proof of visual equivalence. | **Best derived real-time candidate only after per-sample validation.** The current owner GLBs remain comparison inputs, not expected-output references or lossless archives. |
| **OBJ** | Assimp OBJ preserves the raw DAE geometry counts. OBJ2glTF embedded 11/15 images and retained glass `BLEND` alpha `0.501961`/`0.811765`, with zero validator errors/warnings. OBJ still lacks the native hierarchy/scenes and reported 3D-UV-to-2D warnings; texture/color-space comparisons remain unresolved. | **Optional geometry-exchange input, not a semantic master.** Use only with MTL/texture and conversion metadata and a target-application check. |
| **BLEND** | No runnable Blender result was obtained in this environment because `bpy` lacked X/GL libraries. A Blender or glTF roundtrip would still require its own geometry, material, and visual checks. | **Optional Blender working file only.** Do not require Blender or assume a COLLADA/glTF route is lossless for this corpus. |

### Materials, names, and color space

- DAE XML contains 14/18 material records and 11/15 image references for the two samples; the owner GLBs contain 13/18 materials and 11/16 images. Counts include default/unnamed records and must not be compared without filtering.
- The owner GLB glass diffuse alpha is approximately `0.501961`/`0.811765`; its PBR base alpha is rounded to `0.5`/`0.81`. OBJ2glTF retains `BLEND` with alpha `0.501961`/`0.811765`. Assimp GLB and FBX2glTF instead wrote glass alpha `1.0` (the latter as `OPAQUE`).
- Assimp's glass RGB values are consistent with sRGB-to-linear conversion of the owner GLB values (for example, `0.392157 → 0.127438`). OBJ2glTF retains the numeric values. This explains the numeric difference, but does **not** establish which color-space interpretation is visually correct; a rendered comparison is still required.
- Derived formats do not preserve the confirmed Arabic block names or the native component/scene semantics in the tested GSketch re-imports. SKP remains necessary for those semantics.

## Recommended Phase 0 intake route for owner review — not an approved format decision

The measurements support the following **preliminary recommendation for owner review**. It is not an approved final format decision, an ADR change, or authorization to change the v1 scope:

1. **Keep each native original first**—SKP for these SketchUp samples and RVT for Revit samples—with its fingerprint, source, usage rights, application version, and screenshots.
2. **Use GLB as a documented derived real-time candidate**, not as a replacement for SKP/RVT. Record the source-SKP/RVT fingerprint, converter/version/settings, texture and alpha checks, and an independent same-camera visual result before using it as an expected output. The historical limited neutral proxy/GLB result is recorded as metadata, but its preview bytes are absent and it does not replace the material/visibility or direct-native checks.
3. **Use IFC alongside RVT for Revit**, with IFC version/export settings and a loss report.
4. **Do not require DAE, FBX, OBJ, or BLEND as conversion intermediates.** If another application needs conversion, prefer its native glTF/IFC import/export or a documented direct-link add-in; record the add-in/version/settings and validate the result. No add-in has been tested here.
5. **Do not select a universal three-primary-format set from two samples.** A three-format proposal and any removal of FBX/OBJ from v1 require a separate, explicit ADR revision and user approval.

**ADR-F-08 is unchanged.** The accepted v1 scope remains SKP, IFC, glTF, FBX, and OBJ after license review, with the required spikes and G1 tests. This report changes the Phase 0 intake recommendation only; it does not silently narrow that accepted scope.

## Remaining verification and inputs

- Register the remaining private project/student samples until the approved 20–50-sample Corpus and rights records are complete; two samples are insufficient for AGT-0.04.
- For each sample, retain native originals and record expectations, reference packs, expected outputs, Manifests, source/usage rights, and derivative fingerprints/converter/settings.
- Review the historical same-camera neutral STL-proxy/GLB record; the referenced renders are absent and were not rechecked. If they are recovered, review them and obtain close-ups of any reported distortion. Direct native-SKP and material/visibility checks remain separate. The historical SketchUp screenshot references identify application UI versions (`24.0.553` and `22.0.354`), not SKP creation versions or GLB visual equivalence.
- Obtain the owner GLB converter/version/settings and clarify hidden-part/visibility handling. Run independent SketchUp import checks when a suitable environment is available.
- If BLEND is needed, run it on a display-equipped Blender environment and record the actual version/route; do not infer a result from the failed `bpy` import.

**Developer/attribution:** م. بلال فضل — Arch. Bilal Fadhl, with AI assistance. The SVG logo remains pending. Private assets remain private; no public/external upload is authorized by this study.
