# AGT-0.02 — Approve final ADRs and freeze initial schemas

- **Issue:** https://github.com/bifa90/Odaina-Render/issues/3
- **Dependency:** PR #2 / AGT-0.01 merged
- **Status:** In Review — proposed ADR and schemas; user approval required

## Prepared inputs

- `docs/adr/ADR-F-000-final-plan.md`
- `docs/schemas/project.schema.json`
- `docs/schemas/block.schema.json`
- `docs/schemas/view.schema.json`
- `docs/schemas/output-pack.schema.json`
- `docs/schemas/profile.schema.json`
- `docs/schemas/manifest.schema.json`
- `scripts/validate_json.py`

## Acceptance

- [ ] ADR-F-01…13 reviewed and accepted or changed explicitly by the user.
- [ ] Accepted ADRs are dated and signed; none are merely suspended.
- [ ] Initial schemas reviewed and frozen.
- [ ] JSON syntax/top-level validation passes on Windows and Ubuntu.
- [ ] G0 remains blocked until all Phase 0 gates pass.

## Next agent steps after user approval

1. Incorporate requested ADR/schema changes.
2. Mark the ADR register accepted with date and evidence.
3. Run the full CI and record the final run.
4. Keep product tasks blocked until G0 passes.

The ADR register remains **Proposed** until the user approves it; this slice does not self-approve ADRs.
