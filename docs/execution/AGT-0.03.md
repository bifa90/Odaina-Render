# AGT-0.03 — License inventory and GPL/AGPL/FFmpeg decision

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/7
- **PR:** pending creation from `arena/8d700940-odaina-render`
- **Branch:** `arena/8d700940-odaina-render`
- **Status:** Blocked — `B-01` project-license confirmation required

## Scope

Inventory current Rust, GitHub Actions, Python, workspace crates, and assets; record GPL/AGPL policy and FFmpeg isolation decision.

## Acceptance

- [x] Inventory covers Rust, Actions, Python, and workspace crates.
- [x] No GPL/AGPL dependency is present; future introduction is a Blocker.
- [x] FFmpeg is not bundled/linked/invoked; future use requires isolated process + ADR or replacement.
- [ ] Repository owner confirms project license and adds root license text(s).
- [ ] No unresolved license conflict remains for G0.

## Blocker

- **B-01:** `Cargo.toml` declares `MIT OR Apache-2.0`, but no root `LICENSE` file exists. Owner confirmation and license text are required before G0/public distribution.

## Verification

- Inventory reviewed against current repository files and GitHub license metadata.
- CI: pending push and workflow run.
- No product code or media assets were added.

## Next steps after owner decision

1. Add the confirmed root license text(s) and update the inventory.
2. Run CI and record evidence.
3. Proceed to AGT-0.04 only after the license blocker is resolved; Corpus assets also require source/rights.
