# ADR-W-01 — Cumulative phase workflow

- **Status:** Accepted
- **Date:** 2026-12-28
- **Approved by:** User, through the instructions to modify the plan and refine the workflow on 2026-12-28
- **Revision:** 2026-12-28 — batched substep verification; pushes do not merge; phase PR merges only at phase end
- **Scope:** Arena execution workflow; product acceptance gates are unchanged

## Context

Arena assigns one fixed branch per session. Creating and merging a separate PR for every small task creates avoidable merge overhead and multiple open PRs on the same head branch.

## Decision

1. Create an Issue for every task and implement the smallest complete, testable slice.
2. Group related substeps; after each group, run the available error checks and record their evidence.
3. Commit and push the verified group to the current session branch **without merging**. Maintain one cumulative PR for the current phase on that branch; update its title/body as work progresses.
4. Run CI after each push and keep task/gate evidence in the repository and PR.
5. Merge the phase PR **only at the end of the phase**, when the phase gate is passed and no Blocker or essential deferred verification remains.
6. Do not merge after every commit or task, and never merge directly into `main` outside a PR.

## Alternatives considered

- **Separate PR and merge per task:** rejected for Arena Phase 0 because it conflicts with the fixed single-branch workflow and adds unnecessary merge operations.
- **Direct cumulative push to `main`:** rejected; all changes remain through PR review.

## Consequences

- Task records may reference the cumulative phase PR rather than a separate PR per task.
- A green CI run alone does not authorize a phase merge; blockers and gate acceptance remain mandatory.
- A push without merge does not authorize progression to the next phase.
- Product phases retain their existing G1…G5 gates and Done-Verified requirements.

Approval evidence is the user's explicit plan-modification and workflow-refinement instructions on 2026-12-28; no cryptographic signature is implied.
