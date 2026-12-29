# Private AGT-0.04 draft reference and output metadata

**Status:** `PRIVATE_DRAFT_METADATA_AND_HISTORICAL_LIMITED_REVIEW; OWNER_REVIEW_PENDING` — these are metadata drafts, not an approved Corpus sample set, approved expected output, cooked Manifest, rendered Output Pack, or G0 pass. AGT-0.04 remains incomplete. Public distribution requires separate rights review.

This directory contains metadata for the two delegated private drafts, `personal-222` and `personal-2222`. It contains no model or image bytes. The native and derived models remain in ignored `corpus/private/` storage. The ten per-sample JSON drafts are preserved byte-for-byte; their status fields still explicitly say `NOT_OWNER_APPROVED`/`NOT_APPROVED`.

## Artifacts

Each sample directory contains:

- `expectations.json`: private-draft review requirements. They are not owner-approved; numeric image tolerance and final output format remain pending.
- `reference-pack.json`: native/derived fingerprints, historical screenshot fingerprints, structural evidence, rights scope, and visual-review limitations.
- [`visual-review.md`](visual-review.md): historical method, preview inventory, diagnostic pixel measurements, observations, and remaining direct-native-SKP gate.
- `settings.json`: deterministic private-draft settings record. Units, axes, numeric visual thresholds, output format, profiles, and generated views remain pending where marked.
- `manifest.draft.json`: a schema-shaped planning record with `files: []`. It is **not** a canonical cooked Manifest. `project_fingerprint` is the native SKP SHA-256; `settings_fingerprint` is the SHA-256 of `settings.json`; `cook_fingerprint` is only a deterministic draft identifier, not a Cook result.
- `output-pack.draft.json`: a schema-shaped plan for six ADR-F-09 view kinds. It has no variants, profiles, naming output, board template, or rendered files. It is **not** a rendered Output Pack and does not change ADR-F-12.

## Evidence availability

The four existing model files were restored from private Drive storage and matched the canonical intake SHA-256 and sizes. The current restored workspace does **not** contain `corpus/private/screenshots/` or `corpus/private/review/`. Therefore the earlier screenshot references, preview files, camera parameters, and visual observations are historical metadata only; those image bytes and previews were not restored or rechecked in this session. Their paths are not proof of current availability.

Historical reference-pack entries identify viewport/UI captures for SketchUp 2024 `24.0.553` and SketchUp Pro 2022 `22.0.354`. Even if those captures are later recovered, they establish application-version evidence only—not SKP creation versions or GLB visual equivalence.

## Historical limited independent visual review

The earlier record describes a same-camera comparison between each GSketch-derived SKP STL proxy and its owner-supplied GLB using neutral materials and a repeatable orthographic camera. The method and diagnostic measurements remain in [`visual-review.md`](visual-review.md), but the referenced preview PNGs and exact camera parameters are absent from the current workspace and were not rechecked.

This review did **not** compare textures, materials, lighting, scene semantics, or the exact owner camera. The STL proxy is not a direct SketchUp rendering. Direct native-SKP versus GLB visual equivalence therefore remains `VERIFICATION_DEFERRED`; owner review and approval remain pending. No new full screenshot set is requested by this record.

## Rights and gate limits

Both samples remain private-test records with public distribution not approved. Incomplete projects and rejected client concepts are not converted into approved expected outputs. No Cook, final output generation, approved Manifest, approved Output Pack, native-equivalence claim, AGT-0.04 closure, or G0 pass is claimed.
