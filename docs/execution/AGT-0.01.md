# AGT-0.01 — Repository foundation and CI

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/1
- **Branch:** `arena/7ea16154-odaina-render`
- **Status:** In Progress

## Scope

Foundation workspace, Windows/Ubuntu CI, and Issue/PR/ADR/language-report templates. No product feature is included.

## Acceptance

- [x] Reference workspace and architecture note exist.
- [x] Issue, PR, ADR, and language-report templates exist.
- [x] Initial tooling license inventory exists.
- [ ] CI is green on `ubuntu-latest` and `windows-latest`.
- [ ] Evidence is linked in this task record.

## Verification

- Local Rust verification: `verification-deferred` — Arena does not have `cargo`/`rustc`; GitHub Actions is the verification path.
- CI: pending branch push and workflow run.

## Evidence

- `Cargo.toml`
- `crates/odaina-core/`
- `.github/workflows/ci.yml`
- `.github/ISSUE_TEMPLATE/`
- `.github/pull_request_template.md`
- `docs/licenses/inventory.md`
