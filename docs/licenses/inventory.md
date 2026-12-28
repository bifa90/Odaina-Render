# Dependency and tooling license inventory

**AGT-0.03 — 2026-12-28**

**Status:** Blocked — `B-01` project-license confirmation required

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

## Project license — B-01 Blocker

`Cargo.toml` declares `license = "MIT OR Apache-2.0"` at workspace level, but the repository has no root `LICENSE` file. The repository owner must confirm the project license and add the corresponding license text(s) before G0 or public distribution. The agent has not chosen or changed the project license.

## GPL/AGPL policy

- No GPL/AGPL dependency is currently present.
- Introducing GPL/AGPL code or a linked dependency is a **Blocker** until a separate ADR approves isolation or replacement.
- No GPL/AGPL code may be linked into the Rust core or distributed as part of the repository without that ADR.

## FFmpeg decision

- FFmpeg is **not bundled, linked, or invoked** by the current repository.
- If FFmpeg is needed later for the OUT-08 draft-video profile, it must remain an isolated external process with a separate ADR and license review, or be replaced by a permissively licensed encoder.
- FFmpeg must not become a linked core dependency without a new ADR.

## Next inputs

- Owner decision and license text for `B-01`.
- Corpus assets with source and usage rights for AGT-0.04.
