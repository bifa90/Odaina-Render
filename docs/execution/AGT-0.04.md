# AGT-0.04 — Rights-cleared Corpus and reference packs

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/9
- **PR:** https://github.com/bifa90/Odaina-Render/pull/8
- **Branch:** `arena/8d700940-odaina-render`
- **Workflow:** Cumulative phase PR per `ADR-W-01`
- **Status:** In Progress — private Drive test folder created; two personal SKP samples plus two derived GLB test assets registered; remaining Corpus/rights work and public-distribution review pending

## Scope

Build a 20–50 sample architectural/interior Corpus with expectations, reference packs, and sample Manifests. Open assets may be stored in the repository; private assets must be represented only by fingerprints/results that do not disclose sensitive content.

## Acceptance

- [ ] 20–50 architectural/interior samples with approved expectations.
- [ ] Reference packs and expected outputs for each sample.
- [ ] Sample Manifests in the repository; private assets represented by fingerprints only.
- [ ] Source and usage-rights record for every asset.

## Dependencies

- `B-01` is resolved by the confirmed `MIT OR Apache-2.0` license and root `LICENSE`.
- The owner authorized a private Drive test folder and will add project assets there.
- Source and usage rights must be recorded for every asset; public distribution requires a separate rights review.

## Verification

- Private Drive test folder created with intake instructions and a blank rights template.
- Added `scripts/validate_corpus_intake.py` with unit tests and CI metadata validation.
- Private assets can be hashed locally with `--assets-dir corpus/private`; optional `sha256` and `size_bytes` columns detect mismatches, and private media remains ignored by Git.
- Two personal SKP files (`222.skp` and `2222.skp`) and their owner-supplied derived GLB files (`222.glb` and `2222.glb`) are registered for private testing; block names are confirmed, but SKP creation versions remain unconfirmed. The owner reports opening/saving both SKPs in SketchUp 2024 and 2022 without reported visible changes; this is a compatibility observation, not file-version metadata.
- Metadata-only validation is included in CI. Local SHA-256/size checks, Drive size/MD5 integrity checks, and lightweight signature smoke checks passed for the SKP files; the GLB downloads also matched Drive size/MD5 metadata. See `docs/execution/corpus-private-verification.md`.
- GSketch 0.1.50 parsed both SKP files with `info --json`, exported and re-read scratch `.gsk` models successfully, produced exactly matching cutlist JSON, and generated one-page PDFs whose differing content stream matched after scratch-filename normalization. These checks are not independent SketchUp import or pixel-perfect visual-fidelity verification.
- Both GLBs passed npm `gltf-validator` with zero errors/warnings. Direct glTF scene traversal found close normalized bounds to the SKP-derived STL exports (maximum absolute differences about 0.0156 mm and 0.0037 mm), but triangle counts differed by +0.90% and +0.76%. GSketch's own GLB info/export is not reliable ground truth for these files; visual fidelity and losslessness remain unproven.
- No private media, raw GSketch JSON, PDF, scratch `.gsk`, or GLB files were copied into the repository; no product code was added.
- Owner reports that both SKP files opened in Windows GSketch 0.1.50 with slight visual distortion; this is an owner observation, not verified lossless/visual fidelity.
- **verification-deferred:** GUI screenshot/name inspection requires `DISPLAY`/Wayland or owner-supplied screenshots; Xvfb/xauth were unavailable because Debian repositories were unreachable. The owner offered SketchUp screenshots. **Owner:** م. بلال فضل — Arch. Bilal Fadhl. **Next step:** upload private full-view/close-up and **Help > About SketchUp** screenshots, compare the same camera view in an independent GLB viewer, and record a non-sensitive result. Follow `docs/execution/corpus-format-intake.md`: native originals first, screenshots for each application/format, GLB or IFC as documented derived inputs, and no mandatory Blender conversion. Independent SketchUp and original SKP version verification remain pending.

## Next input

Upload the requested private screenshots and the remaining project assets with source/usage-rights metadata. For Revit, provide the RVT original and an IFC export with version/setup; for other applications, provide the native file, screenshot, and conversion metadata. Add the remaining assets, then build the required expectations, reference packs, and Manifests. Do not claim AGT-0.04, G0, or public distribution until the acceptance criteria, rights review, and remaining Phase 0 gates are complete.
