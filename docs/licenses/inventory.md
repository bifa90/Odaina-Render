# Dependency and tooling license inventory

**AGT-0.03 — 2026-12-28**

**Status:** `B-01` resolved — owner confirmed `MIT OR Apache-2.0` and root `LICENSE` added; G0 remains pending other Phase 0 gates

## Inventory

| Component | Source | License | Status |
|---|---|---|---|
| Rust toolchain | https://github.com/rust-lang/rust | MIT OR Apache-2.0 | Recorded; license texts reviewed |
| `actions/checkout@v7` | https://github.com/actions/checkout | MIT | Recorded; license verified through GitHub API |
| `dtolnay/rust-toolchain@stable` | https://github.com/dtolnay/rust-toolchain | MIT | Recorded; license verified through GitHub API |
| Python 3 standard library | https://github.com/python/cpython | PSF-2.0 | Recorded; `LICENSE` reviewed; no third-party Python packages |
| `odaina-core` workspace crate | Local workspace | MIT OR Apache-2.0 (workspace metadata) | No external crate dependencies |
| GitHub-hosted Windows/Ubuntu runners | GitHub Actions platform | Platform-provided; not redistributed | Not a repository dependency |

No model, font, image, or other media asset is added by this task. The uploaded reference image is not in the repository and must have source/rights registered before use in Corpus.

## Project license — B-01 resolved

The repository owner confirmed `MIT OR Apache-2.0` on 2026-12-28. Root `LICENSE` now contains the full MIT and Apache License 2.0 texts and the dual-license notice. `Cargo.toml` remains `license = "MIT OR Apache-2.0"` at workspace level, matching the confirmed choice.

This resolves `B-01` only. G0 remains pending the other Phase 0 requirements, and no product phase is authorized by this change.

License text source: `https://github.com/github/choosealicense.com` (`_licenses/mit.txt` and `_licenses/apache-2.0.txt`).

Developer/attribution: **Arch. Bilal Fadhl (م. بلال فضل)**, with AI assistance. The project logo is pending in SVG format; no logo asset is included yet.

Private Drive assets are authorized for private testing only. Each asset still requires a source and usage-rights record; public distribution requires a separate rights review.

## GPL/AGPL policy

- No GPL/AGPL dependency is currently present.
- Introducing GPL/AGPL code or a linked dependency is a **Blocker** until a separate ADR approves isolation or replacement.
- No GPL/AGPL code may be linked into the Rust core or distributed as part of the repository without that ADR.

## FFmpeg decision

- FFmpeg is **not bundled, linked, or invoked** by the current repository.
- If FFmpeg is needed later for the OUT-08 draft-video profile, it must remain an isolated external process with a separate ADR and license review, or be replaced by a permissively licensed encoder.
- FFmpeg must not become a linked core dependency without a new ADR.

## Next inputs

- Corpus assets with source and usage rights for AGT-0.04.
- Remaining Phase 0 evidence and gates; merging the cumulative PR remains conditional on G0 and no open Blocker.
