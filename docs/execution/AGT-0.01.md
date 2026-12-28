# AGT-0.01 — Repository foundation and CI

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/1
- **PR:** https://github.com/bifa90/Odaina-Render/pull/2
- **Branch:** `arena/7ea16154-odaina-render`
- **Status:** Done-Verified for the AGT-0.01 foundation scope; PR remains open for review

## Scope

Foundation workspace, Windows/Ubuntu CI, and Issue/PR/ADR/language-report templates. No product feature is included.

## Acceptance

- [x] Reference workspace and architecture note exist.
- [x] Issue, PR, ADR, and language-report templates exist.
- [x] Initial tooling license inventory exists.
- [x] CI is green on `ubuntu-latest` and `windows-latest`.
- [x] Evidence is linked in this task record.

## Verification

- Local `cargo`/`rustc` are unavailable in Arena; no local Rust result is claimed.
- CI is the verification path for this foundation task; there is no essential deferred verification for AGT-0.01.
- **CI run:** https://github.com/bifa90/Odaina-Render/actions/runs/52261920796
- **Implementation commit verified:** `15b0b71725158bf99037262c23ccbfff6b48dd99`
- `ubuntu-latest`: formatting, clippy, and workspace tests passed.
- `windows-latest`: formatting, clippy, and workspace tests passed.
- The earlier checkout Node.js deprecation warning was addressed by upgrading to `actions/checkout@v7`; the final run completed without annotations.

## Gate status

AGT-0.01 is complete, but **G0 is not passed**. AGT-0.02 through AGT-0.10 and their evidence remain required before product tasks.

## Evidence

- `Cargo.toml`
- `crates/odaina-core/`
- `.github/workflows/ci.yml`
- `.github/ISSUE_TEMPLATE/`
- `.github/pull_request_template.md`
- `docs/licenses/inventory.md`
- `docs/architecture/reference-structure.md`
