# AGT-0.04 — Rights-cleared Corpus and reference packs

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/9
- **PR:** https://github.com/bifa90/Odaina-Render/pull/8
- **Branch:** `arena/8d700940-odaina-render`
- **Workflow:** Cumulative phase PR per `ADR-W-01`
- **Status:** In Progress — private Drive test folder created; two personal test assets registered; remaining Corpus/rights work and public-distribution review pending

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
- Two personal SKP files (`222.skp` and `2222.skp`) are registered for private testing; block names are confirmed, but versions remain unconfirmed (owner reports SketchUp 2024 and no previous-version prompt).
- Metadata-only validation is included in CI. Local SHA-256/size checks, Drive size/MD5 integrity checks, and lightweight signature smoke checks passed for both files; see `docs/execution/corpus-private-verification.md`.
- GSketch 0.1.50 parsed both SKP files with `info --json`, exported and re-read scratch `.gsk` models successfully, produced exactly matching cutlist JSON, and generated one-page PDFs whose differing content stream matched after scratch-filename normalization. These checks are not SketchUp import or pixel-perfect visual-fidelity verification.
- No private media, raw GSketch JSON, PDF, or scratch `.gsk` files were copied into the repository; no product code was added.
- Owner reports that both files opened in Windows GSketch 0.1.50 with slight visual distortion; this is an owner observation, not verified lossless/visual fidelity.
- **verification-deferred:** GUI screenshot/name inspection requires `DISPLAY`/Wayland; Xvfb/xauth were unavailable because Debian repositories were unreachable. **Owner:** م. بلال فضل — Arch. Bilal Fadhl. **Next step:** run the GUI check on a display-equipped machine and record a non-sensitive result; if distortion investigation is needed, an owner-supplied GLB may be evaluated as a separate derived private-test asset with conversion and rights metadata. SketchUp import and original SKP version verification also remain pending; GSketch did not independently confirm the Arabic block names or expose an SKP version field. See `docs/execution/corpus-private-verification.md`.

## Next input

Complete the deferred GUI name/visual check or an approved alternative, and record actual file-version information and non-sensitive results. If investigating the reported distortion, evaluate an owner-supplied GLB only with source, conversion-tool/settings, and usage-rights metadata. Add the remaining project assets with source/usage-rights metadata, then build the required expectations, reference packs, and Manifests. Do not claim AGT-0.04, G0, or public distribution until the acceptance criteria, rights review, and remaining Phase 0 gates are complete.
