# AGT-0.03 — License inventory and GPL/AGPL/FFmpeg decision

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/7
- **PR:** https://github.com/bifa90/Odaina-Render/pull/8
- **Branch:** `arena/8d700940-odaina-render`
- **Workflow:** Cumulative phase PR per `ADR-W-01`
- **Status:** `B-01` resolved — owner confirmed `MIT OR Apache-2.0` and root `LICENSE` added; G0 remains pending

## Scope

Inventory current Rust, GitHub Actions, Python, workspace crates, and assets; record GPL/AGPL policy and FFmpeg isolation decision.

## Acceptance

- [x] Inventory covers Rust, Actions, Python, and workspace crates.
- [x] No GPL/AGPL dependency is present; future introduction is a Blocker.
- [x] FFmpeg is not bundled/linked/invoked; future use requires isolated process + ADR or replacement.
- [x] CI passes on Windows and Ubuntu.
- [x] Repository owner confirmed `MIT OR Apache-2.0`; root `LICENSE` includes both license texts.
- [x] No unresolved license conflict remains in the current repository inventory for G0; other G0 gates remain separate.

## License blocker resolution

- **B-01 (resolved 2026-12-28):** The owner confirmed `MIT OR Apache-2.0`; root `LICENSE` now contains the MIT and Apache License 2.0 texts, matching `Cargo.toml`.
- **G0:** remains unpassed because other Phase 0 gates are incomplete. This resolution does not authorize product work or phase merging.

## Verification

- Inventory reviewed against current repository files and GitHub license metadata.
- Initial PR CI run: https://github.com/bifa90/Odaina-Render/actions/runs/52268612250
- Initial push CI run: https://github.com/bifa90/Odaina-Render/actions/runs/52268594094
- Cumulative-workflow PR CI run at `7c3104e`: https://github.com/bifa90/Odaina-Render/actions/runs/52269657349
- Cumulative-workflow push CI run at `7c3104e`: https://github.com/bifa90/Odaina-Render/actions/runs/52269649978
- License-change PR CI run at `1bd87ea`: https://github.com/bifa90/Odaina-Render/actions/runs/52271401708
- License-change push CI run at `1bd87ea`: https://github.com/bifa90/Odaina-Render/actions/runs/52271392505
- Local LICENSE, TOML, JSON, and diff validation after the license group: PASS.
- `ubuntu-latest` and `windows-latest`: JSON syntax/structure, formatting, clippy, and workspace tests passed.
- No product code or media assets were added.

## Next steps

1. AGT-0.04 private Drive testing is authorized; each asset still requires source/usage-rights metadata, and public distribution requires a separate rights review.
2. Complete the remaining Phase 0 gates before merging the cumulative PR; merging occurs only at phase end.
