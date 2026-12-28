# AGT-0.03 — License inventory and GPL/AGPL/FFmpeg decision

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/7
- **PR:** https://github.com/bifa90/Odaina-Render/pull/8
- **Branch:** `arena/8d700940-odaina-render`
- **Workflow:** Cumulative phase PR per `ADR-W-01`
- **Status:** Blocked — `B-01` project-license confirmation required; CI green

## Scope

Inventory current Rust, GitHub Actions, Python, workspace crates, and assets; record GPL/AGPL policy and FFmpeg isolation decision.

## Acceptance

- [x] Inventory covers Rust, Actions, Python, and workspace crates.
- [x] No GPL/AGPL dependency is present; future introduction is a Blocker.
- [x] FFmpeg is not bundled/linked/invoked; future use requires isolated process + ADR or replacement.
- [x] CI passes on Windows and Ubuntu.
- [ ] Repository owner confirms project license and adds root license text(s).
- [ ] No unresolved license conflict remains for G0.

## Blocker

- **B-01:** `Cargo.toml` declares `MIT OR Apache-2.0`, but no root `LICENSE` file exists. Owner confirmation and license text are required before G0/public distribution.

## Verification

- Inventory reviewed against current repository files and GitHub license metadata.
- Initial PR CI run: https://github.com/bifa90/Odaina-Render/actions/runs/52268612250
- Initial push CI run: https://github.com/bifa90/Odaina-Render/actions/runs/52268594094
- Latest cumulative-workflow PR CI run at `7c3104e`: https://github.com/bifa90/Odaina-Render/actions/runs/52269657349
- Latest cumulative-workflow push CI run at `7c3104e`: https://github.com/bifa90/Odaina-Render/actions/runs/52269649978
- `ubuntu-latest` and `windows-latest`: JSON syntax/structure, formatting, clippy, and workspace tests passed.
- No product code or media assets were added.

## Next steps after owner decision

1. Add the confirmed root license text(s) and update the inventory.
2. Run CI and record evidence.
3. Proceed to AGT-0.04 only after the license blocker is resolved; Corpus assets also require source/rights.
