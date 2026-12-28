# AGT-0.04 — Rights-cleared Corpus and reference packs

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/9
- **PR:** https://github.com/bifa90/Odaina-Render/pull/8
- **Branch:** `arena/8d700940-odaina-render`
- **Workflow:** Cumulative phase PR per `ADR-W-01`
- **Status:** In Progress — private Drive test folder; 11 SKP files (two initial plus nine newly received owner-declared files) and two derived GLB test assets registered; uploads ongoing; remaining Corpus/rights work, independent visual checks, and public-distribution review pending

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

- Private Drive test folder created with intake instructions and a rights template; registered private assets now use owner-declaration records for private testing only.
- Added `scripts/validate_corpus_intake.py` with unit tests and CI metadata validation.
- Private assets can be hashed locally with `--assets-dir corpus/private`; optional `sha256` and `size_bytes` columns detect mismatches, and private media remains ignored by Git.
- The initial two personal SKP files (`222.skp` and `2222.skp`) and their owner-supplied derived GLB files (`222.glb` and `2222.glb`) are registered for private testing; block names are confirmed, but SKP creation versions remain unconfirmed. The owner reports opening/saving both SKPs in SketchUp 2024 and 2022 without reported visible changes; this is a compatibility observation, not file-version metadata.
- The owner reported approximately 20 projects, mostly SKP, and asserted full ownership of the uploaded assets. Nine additional SKP files had arrived at the latest Drive inventory; all nine are registered for private testing, with fingerprints, sizes, source declarations, and GSketch checks recorded in `docs/execution/corpus-private-verification.md`. The upload is not complete, and these files are not yet 11 approved Corpus samples: project classification, completeness, expectations, and rights review remain pending. `222 (1).skp` is recorded as a possible variant of `personal-222`, not as a confirmed duplicate or derivative.
- Metadata-only validation is included in CI. Local SHA-256/size checks, Drive size/MD5 integrity checks, and lightweight signature smoke checks passed for the 11 SKP files currently registered; the two GLB downloads also matched Drive size/MD5 metadata. See `docs/execution/corpus-private-verification.md`.
- All nine newly registered SKP files passed GSketch `info --json` and `cutlist --json` and produced a one-page scaled PDF drawing. These are parser/export smoke checks, not SketchUp import, visual-completeness, or sample-approval results. Aggregate results and review limitations are recorded in `docs/execution/corpus-private-verification.md`.
- GSketch 0.1.50 parsed both SKP files with `info --json`, exported and re-read scratch `.gsk` models successfully, produced exactly matching cutlist JSON, and generated one-page PDFs whose differing content stream matched after scratch-filename normalization. These checks are not independent SketchUp import or pixel-perfect visual-fidelity verification.
- Both owner-supplied GLBs passed npm `gltf-validator` with zero errors/warnings. Direct glTF scene traversal found close normalized bounds to the SKP-derived STL exports (maximum absolute differences about 0.0156 mm and 0.0037 mm), but triangle counts differed by +0.90% and +0.76%. GSketch's own GLB info/export is not reliable ground truth for these files; visual fidelity and losslessness remain unproven.
- The six-format scratch study (`docs/execution/corpus-format-study.md`) found raw DAE surfaces close to SKP STL, but the GSketch DAE import/export/roundtrip path produced only 64,154/4,571 direct-STL facets and 64,241/4,571 roundtrip facets for `222`/`2222`, versus 73,184/726,022 SKP-STL facets. The CLI checks do not isolate the DAE importer from the STL exporter. Sampled native-SKP surface points also differed from the owner GLBs by up to about 150 mm and 190 mm, so neither derived format is a lossless or complete reference.
- The study evaluated SKP, DAE, FBX, GLB, OBJ, and BLEND. It recommends native SKP/RVT originals first and GLB/IFC as documented derived inputs, with DAE/FBX/OBJ/BLEND not mandatory intermediates on these probes. This is a preliminary recommendation for owner review, not an approved format decision. **ADR-F-08 remains unchanged**; any three-primary-format revision requires separate explicit approval.
- No private media, raw GSketch JSON, PDF, scratch `.gsk`, or GLB files were copied into the repository; no product code was added.
- Owner reports that both SKP files opened in Windows GSketch 0.1.50 with slight visual distortion; this is an owner observation, not verified lossless/visual fidelity.
- **verification-deferred:** 12 owner-supplied screenshots have been received and inspected; four UI captures establish application versions `24.0.553` and `22.0.354`, not SKP creation versions, and eight viewport captures are source references. Independent same-camera GLB-viewer and close-up checks remain deferred because no independent viewer/Display route was available. **Owner:** م. بلال فضل — Arch. Bilal Fadhl. **Next step:** provide any additional close-ups and compare the same camera view in SketchUp and an independent GLB viewer, recording only a non-sensitive result. Follow `docs/execution/corpus-format-intake.md`: native originals first, screenshots for each application/format, GLB or IFC as documented derived inputs, and no mandatory Blender conversion. Independent SketchUp and original SKP version verification remain pending.

## Next input

Continue with the remaining uploads as they arrive. For each project, complete the project name/category, native/derived relationships, completeness status, approved expectations, source and usage-rights records; incomplete files and rejected client concepts must not become approved expected-output references automatically. The owner's aggregate statement distinguishes personal/student-teaching work, a few rejected client concepts for which the client has a different version and no rights according to the owner, and unfinished projects. This is an owner declaration, not independent legal verification; per-file categories must be confirmed rather than inferred from filenames. For Revit, provide the RVT original and an IFC export with version/setup; for other applications, provide the native file, screenshot, and conversion metadata. Obtain the owner GLB converter/version/settings and any additional same-camera close-ups. Then build the required expectations, reference packs, and Manifests. Do not claim AGT-0.04, G0, or public distribution until the acceptance criteria, rights review, and remaining Phase 0 gates are complete.
