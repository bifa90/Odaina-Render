# AGT-0.04 — Rights-cleared Corpus and reference packs

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/9
- **PR:** https://github.com/bifa90/Odaina-Render/pull/8
- **Branch:** `arena/8d700940-odaina-render`
- **Workflow:** Cumulative phase PR per `ADR-W-01`
- **Status:** In Progress — private Drive test folder created; owner will add project assets; public distribution requires separate rights review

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
- No private media was copied into the repository; no product code was added.
- Semantic Corpus content verification and SketchUp import verification have not run; the signature check is not a substitute for either.

## Next input

Open or import both registered files in SketchUp, record actual file-version information and block names, and save a non-sensitive import/result report. Add the remaining project assets with source/usage-rights metadata, then build the required expectations, reference packs, and Manifests. Do not claim AGT-0.04, G0, or public distribution until the acceptance criteria, rights review, and remaining Phase 0 gates are complete.
