# ADR-F-000 — Final plan decision register

- **Status:** Accepted — user approved through PR #6 merge authorization
- **Date:** 2026-12-28
- **Approved by:** User, via the PR #6 review/fix/merge instruction
- **Issue:** https://github.com/bifa90/Odaina-Render/issues/5
- **Source:** `odaina_render_agent_execution_plan_final.md`

## Decision

ADR-F-01 through ADR-F-13 are accepted as the normative decision register for Odaina Render v1. The initial schemas under `docs/schemas/` are frozen as version `1.0.0`.

| ADR | Decision summary |
|---|---|
| ADR-F-01 | Architect + interior designer; visual Archviz, not executive CAD/BIM. |
| ADR-F-02 | Architect and Interior Output Packs are P0. |
| ADR-F-03 | Canonical standards registry; R-15 wind, R-17 curtains; R-17/R-18 conditional. |
| ADR-F-04 | Visual/coordinative outputs only; no calibrated or executive claims. |
| ADR-F-05 | Explicit output profile IDs; v1 video is draft only. |
| ADR-F-06 | G0 requires all ADR-F decisions to be closed; suspension does not pass. |
| ADR-F-07 | Stable ElementId with deterministic source-key fallback when GUID is absent. |
| ADR-F-08 | v1 includes SKP, IFC, glTF, FBX, and OBJ after license review. |
| ADR-F-09 | Views include persp, ortho, section, plan, elevation, and rcp. |
| ADR-F-10 | Ten languages; ar/en human reviewed and eight machine-labelled. |
| ADR-F-11 | Canonical deterministic Manifest; image tolerance is separate. |
| ADR-F-12 | No miniature Output Pack in phase 2; first full pack in phase 5. |
| ADR-F-13 | Performance budgets require named devices and approved numeric values before G0. |

## Approval record

- [x] User reviewed this register and the final plan.
- [x] User approved ADR-F-01…13 through the PR #6 merge authorization.
- [x] User reviewed and froze the initial schemas in `docs/schemas/`.
- [x] Accepted ADRs are dated and approval evidence is recorded; none are suspended.

Approval evidence is recorded in this ADR and PR #6; no cryptographic signature is implied. PR #2 is merged. PR #4 and Issue #3 on the previous branch were not modified.
