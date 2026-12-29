# AGT-0.04 draft sample selection — 2026-12-28

**Status:** `DRAFT_PRIVATE_METADATA_AND_HISTORICAL_LIMITED_REVIEW` — private-draft expectations, metadata reference packs, a historical limited proxy/GLB review record, and schema-shaped Manifest/Output Pack records exist for two samples. This is not an approved Corpus sample set, not an expected-output approval, not a cooked Manifest or rendered Output Pack, and not an AGT-0.04/G0 pass. Owner review and direct native/material/color checks remain open.

The owner authorized the agent to choose samples and revise those choices without further consultation. The owner also declared full ownership of the three RVT/IFC pairs and authorized private testing/development use for those records. This delegation does not independently certify legal ownership, grant public-distribution permission, or override the exclusions for incomplete projects and rejected client concepts. The machine-readable selection register is [`corpus-sample-selection.csv`](corpus-sample-selection.csv).

## Owner declaration and documented RVT/IFC pairs

The owner confirmed on 2026-12-28 that the following files are theirs and that they personally converted the corresponding RVT originals into IFC using their program version 2026. These relationships and the private testing/development authorization are recorded as **owner declarations**, not independent legal or Revit verification:

| Native RVT | Owner-declared self-converted IFC | Recorded relationship | Scope |
|---|---|---|---|
| `اسامة التركي.rvt` | `اسامة التركي.ifc` | `derived_from=personal-osama-al-turki-rvt` | private testing/development only |
| `الغسيل.rvt` | `الغسيل.ifc` | `derived_from=personal-al-ghaseel-rvt` | private testing/development only |
| `مشرروع المستشفى الاحساني.rvt` | `مشرروع المستشفى الاحساني.ifc` | `derived_from=personal-al-mustashfa-ahsani-rvt` | private testing/development only |

The six records are marked `OWNER_DOCUMENTED_PRIVATE_TEST_SAMPLE` in the selection register. This documents their owner/source relationship; it does not prove Revit import, visual completeness, approved expectations, or public-distribution rights. Rejected client concepts remain excluded from approved expected outputs.

## Selected draft candidates

| Sample | Native input | Derived comparison input | Owner-confirmed reference | Why selected for a private draft | Remaining blockers |
|---|---|---|---|---|---|
| `personal-222` | `222.skp` | `222.glb` | Block name `المستشفى`; historical owner-provided multi-angle SketchUp 2022/2024 screenshot references | Native and derived fingerprints, block-name declaration, existing parser/structural evidence, and a historical limited proxy/GLB review record are available; referenced preview bytes are not currently available | GLB triangle/geometry differences, direct native-SKP visual review, owner approval/final expectations, numeric thresholds/output format, and public rights review |
| `personal-2222` | `2222.skp` | `2222.glb` | Block name `الفيلا الكلاسيك`; historical owner-provided multi-angle SketchUp 2022/2024 screenshot references | Native and derived fingerprints, block-name declaration, existing parser/structural evidence, and a historical limited proxy/GLB review record are available; referenced preview bytes are not currently available | GLB triangle/geometry differences, direct native-SKP visual review, owner approval/final expectations, numeric thresholds/output format, and public rights review |

These are the two strongest **private draft candidates**, not two approved Corpus samples. The application versions in the historical screenshot references are application evidence, not SKP creation-version metadata; the screenshot bytes are not currently available and were not rechecked.

Private-draft artifacts for each sample are linked below; none is an approved expected output:

- `personal-222`: [`reference-pack.json`](private-drafts/personal-222/reference-pack.json), [`expectations.json`](private-drafts/personal-222/expectations.json), [`settings.json`](private-drafts/personal-222/settings.json), [`manifest.draft.json`](private-drafts/personal-222/manifest.draft.json), and [`output-pack.draft.json`](private-drafts/personal-222/output-pack.draft.json).
- `personal-2222`: [`reference-pack.json`](private-drafts/personal-2222/reference-pack.json), [`expectations.json`](private-drafts/personal-2222/expectations.json), [`settings.json`](private-drafts/personal-2222/settings.json), [`manifest.draft.json`](private-drafts/personal-2222/manifest.draft.json), and [`output-pack.draft.json`](private-drafts/personal-2222/output-pack.draft.json).

## Finalized private-draft expectations

The following are test requirements to evaluate, not claims that the outputs already pass them. They are finalized for private testing, **not owner-approved**. No numeric visual threshold or final output format is invented.

| Requirement | `personal-222` | `personal-2222` | Status / limit |
|---|---|---|---|
| Native/derived relationship | Compare `222.skp` with `222.glb`; preserve both fingerprints | Compare `2222.skp` with `2222.glb`; preserve both fingerprints | Metadata preservation pass; files remain private |
| Geometry completeness | Compare native SKP-derived geometry with GLB; investigate the documented triangle and surface differences | Compare native SKP-derived geometry with GLB; investigate the documented triangle and surface differences | Differences remain; proxy review is not a lossless/completeness pass |
| Materials and alpha | Record material/alpha differences; no pass is claimed from `gltf-validator` alone | Record material/alpha differences; no pass is claimed from `gltf-validator` alone | **Open** — the neutral proxy review did not compare materials or alpha |
| Hierarchy, tags, and scenes | Compare names, hierarchy, tags, and scenes; current differences remain open | Compare names, hierarchy, tags, and scenes; current differences remain open | **Open** — neutral scene-mesh review does not close semantic checks |
| Cut list and names | Compare cut-list rows and owner-confirmed block name; independent name verification remains open | Compare cut-list rows and owner-confirmed block name; independent name verification remains open | GSketch smoke evidence recorded; independent name verification remains open |
| Units and axes | Use the documented test normalization only as a comparison method; final unit/axis contract remains pending | Use the documented test normalization only as a comparison method; final unit/axis contract remains pending | Comparison-only transform recorded; final contract pending |
| Required views | `persp`, `ortho`, `section`, `plan`, `elevation`, `rcp` under ADR-F-09; actual views are not generated by this draft | `persp`, `ortho`, `section`, `plan`, `elevation`, `rcp` under ADR-F-09; actual views are not generated by this draft | `PENDING_NOT_GENERATED`; review PNGs are not ADR-F-09 output views |
| Acceptance thresholds | `PENDING_OWNER_REVIEW`; no numeric visual/geometry threshold is invented | `PENDING_OWNER_REVIEW`; no numeric visual/geometry threshold is invented | Diagnostic pixel measurements are not acceptance thresholds |
| Expected output format | `PENDING_FORMAT_REVIEW`; GLB remains a derived comparison input, not an approved final format | `PENDING_FORMAT_REVIEW`; GLB remains a derived comparison input, not an approved final format | Not approved |
| GLB structural validation | 0 errors/0 warnings; 9 informational findings rechecked | 0 errors/0 warnings; 60 informational findings rechecked | Structural validation only; informational geometry/image notices remain recorded |
| Existing visual references | Historical record: three viewport references and two UI captures | Historical record: five viewport references and two UI captures | Current screenshot bytes are absent and were not rechecked; no new full set requested |
| Independent STL-proxy/GLB visual review | Historical same-camera neutral STL-proxy/GLB record for whole-site and close-up views | Historical same-camera neutral STL-proxy/GLB iso record | `HISTORICAL_LIMITED_NEUTRAL_GEOMETRY`; preview bytes absent/not rechecked; not material/texture or direct-native equivalence |
| Direct native-SKP/GLB visual comparison | `VERIFICATION_DEFERRED`: direct native rendering was not available in this environment | `VERIFICATION_DEFERRED`: same limitation | Proxy review does not close this gate; next step is recorded in each reference pack |
| Owner approval | Expectations, thresholds, format, and expected outputs await owner review | Expectations, thresholds, format, and expected outputs await owner review | `PENDING_OWNER_REVIEW` |

## OpenSKP measurement follow-up

The OpenSKP 1.11.0 default and single-surface diagnostics are recorded in [`openskp-loss-report.md`](openskp-loss-report.md) and [`openskp-loss-report.json`](openskp-loss-report.json). They compare final transformed GLB scene geometry, raw material fields, and decoded images. They do not establish lossless conversion, rendered appearance, Cook output, an Output Pack, or G0. The `personal-2222` reverse-direction sampled outliers are localized to `[Pavers Modular Brick]` primitives (35/38 default and 35/48 single-surface outliers are `_ds` meshes; maximum about 190 mm under the provisional common-scene-unit interpretation); one `personal-222` single-surface outlier is `[Granite Light Gray]`. Alpha-mode changes and texture differences also remain open G1 checks.

## Independent visual review

The shared [`visual-review.md`](private-drafts/visual-review.md) is a historical record of a limited review. It says GSketch 0.1.50 supplied STL proxies and Three.js/headless Chromium rendered each proxy and GLB with neutral materials and the same orthographic camera per pair. The current workspace does not contain `corpus/private/review/` or `corpus/private/screenshots/`; the six preview PNGs, exact camera parameters, and owner screenshots were not restored or rechecked. The historical observations do not establish visual equivalence, material fidelity, or completeness. Direct native-SKP rendering remains `VERIFICATION_DEFERRED`.

The render-specific STL→GLB transform was derived from the GLB root matrix and checked against scene bounds. It is the inverse of the earlier glTF→SKP `(x, -z, y) × 1000` normalization, not a conflicting axis contract. It remains a review method only and does not establish the final unit/axis contract.

## Reference-pack draft contents

For each selected candidate, the private reference pack may contain only:

- the native SKP fingerprint and size;
- the derived GLB fingerprint and size;
- owner-supplied screenshot references and their camera/application metadata;
- non-sensitive parser, validator, and comparison results;
- explicit warnings for unresolved visual, hierarchy, material, and rights checks.

The historical limited proxy review is recorded under non-sensitive comparison results, including private-preview fingerprints and diagnostic measurements. Private models and images are not copied into Git. Owner screenshots, generated previews, and exact camera parameters are referenced historically but are absent from the current workspace and were not rechecked. No reference pack is approved by this document.

## Manifest and output status

No cook, final output generation, or approved Manifest is performed by this draft. The schema-shaped planning records have `files: []`; their `cook_fingerprint` is only a deterministic draft identifier, not a Cook result. Output file lists remain empty, and final settings, dimensions, color profile, and acceptance evidence remain `PENDING` until real outputs exist. A draft selection must not be represented as a completed Manifest or Output Pack.

Each sample's `manifest.draft.json` and `output-pack.draft.json` validate against their respective frozen schemas. The Output Pack draft plans the six ADR-F-09 view kinds but has no variants, profiles, naming output, board template, or rendered files. It is not a miniature Output Pack and does not change ADR-F-12.

## Exclusions and gates

- `222 (1).skp` and `222 (2).skp` are possible variants of `personal-222`; they are not counted as independent projects without confirmation.
- GLBs are derived comparison inputs, not independent projects or approved final formats.
- The three IFC/RVT pairs now have owner-confirmed self-conversion relationships and private testing/development authorization; independent Revit/visual review and public rights review remain pending.
- `images.jpg` is an **identity-only reference for the Al-Ashrafiya mosque minaret/program identity**. It is excluded from Corpus sample count and is not evidence of model visual fidelity.
- `الغسيل.jpg` is an owner-confirmed isometric block reference for `الغسيل.rvt`; it does not prove Revit import, IFC correspondence, completeness, or visual fidelity.
- Incomplete projects and rejected client concepts remain excluded from approved expected outputs.

## Gate result

AGT-0.04 remains **In Progress**. The owner declaration resolves only the private testing/development permission scope. The two private metadata draft packs and historical limited proxy/GLB review record exist as draft artifacts, but the required 20–50 approved architectural/interior samples, owner-approved expectations, direct native-SKP visual review, current visual evidence, complete reference packs and expected outputs, valid cooked Manifests, and complete source/rights records are not yet present. AGT-0.05 must not be represented as a passed successor phase until this gate is satisfied.
