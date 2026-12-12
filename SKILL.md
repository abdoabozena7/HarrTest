---
name: harrtest
description: Improve software work by understanding the actual codebase, dynamically designing task-specific execution and independent checks, and preserving project conventions and behavior. Simple tasks stay direct; focused reviews and managed teams are used only when justified. Not for conversation-only requests.
---

# HarrTest 5.2 — adaptive execution preview

**Role check:** Admitted Team implementation/QA packets and scoped read-only
specialist packets are child assignments. Follow your assignment; do not
re-enter HarrTest, spawn children, or expand the assigned write scope.

## Start here — internal execution strategy, not a user-facing plan

Treat the user's request as the product scope. Before implementing, design
the smallest effective strategy for THIS task. Do not start with a fixed
team, generic roles, a proof pipeline or a target agent count.

1. **Understand the actual project.** For every existing-code change, inspect
   applicable repo/directory instructions, real entrypoint and callers,
   nearest analogous implementation, relevant tests and dependencies. Identify
   the natural owning module/symbol, existing abstractions to reuse, local
   layering, naming, types, errors, logging, test conventions and preserved
   behavior. Inspect existing user changes. A README alone is insufficient.
   If no analogue exists establish that from source; if essential source is
   inaccessible, do not guess or edit the affected area. Greenfield work
   checks existing scaffolding and workspace rules. Expand discovery only
   as necessary to resolve uncertainties.
2. **Think in failures and decisions, not generic roles.** What could make
   this result work but still be unacceptable? Identify task-specific risks,
   unknowns, hard design decisions, dependencies and acceptance outcomes.
   Compare direct execution, independent specialist review, sequential or
   parallel owners. Choose the arrangement that catches those failures with
   the least coordination cost. For each proposed agent specify its unique
   mission, actual source paths/symbols, inputs, output, allowed write scope
   (or read-only), dependencies, check and why independence adds value.
   Omit roles without a distinct purpose. Resolve unknown interfaces before
   parallel writing; keep coupled invariants and shared assets with one owner.
3. **Select the route after discovery.** Use the threshold below to constrain
   execution, not to replace creative decomposition. Use actual native tools,
   respecting host/model/spending/privacy restrictions. Never simulate agents
   or invent their results. Reassess on material new evidence.
4. **Execute and challenge the result.** Use the smallest authorized change,
   preserve existing features, public contracts, conventions and user changes.
   No unnecessary refactors, duplicate abstractions, dependencies, branches,
   worktrees or ceremony. Keep a concise TODO for nontrivial work using the
   host tracker or existing managed ledger. Inspect the diff against original
   code precedents, run task-specific checks, fix concrete problems and
   rerun affected checks. A passing test cannot waive a concrete architecture
   failure; missing required evidence remains UNVERIFIED.

Examples, not a roster: a UI change may need a rendered-interaction reviewer;
a ranking change may need a ties/ordering reviewer; an experiment may need
a leakage/control auditor; a company API change may need a compatibility
reviewer. A tiny fix may need only the parent. Invent the appropriate
questions and roles for the actual task.

## Route selection (execution-threshold-v1)

Use [the threshold contract](references/execution-threshold.md) before
spawning or writing proof state. Explicit read-only/direct constraints,
Corporate enrollment and existing managed risk rules take priority. For
below-managed-threshold nontrivial work, a concrete independent failure
question may justify focused-review. Never invent one to obtain an agent.

| Route | Execution |
| --- | --- |
| read-only | Inspect/answer only; no edits, workers or proof files. |
| direct | Parent implements and checks; no workers or proof files. |
| focused-review | Parent is sole writer; distinct read-only specialists answer material failure questions before or after edits as appropriate. No Team/quickstart or proof state. |
| managed-single | One native implementation owner + independent formal QA; additional focused advisory specialists when useful. |
| team-parallel | Disjoint native owners with stable interfaces and independent checks + formal QA; advisory specialists when useful. |
| corporate | Existing Corporate root, plan/coverage review, owners and QA. |

For borderline tasks, use the read-only CLI without creating a spec file:
`python -B <skill>/scripts/team.py --project . threshold --kind localized_change --write-files 2`
Add `--review-question "concrete source-grounded failure question"` only
when independent scrutiny would improve quality. Never downgrade managed or
Corporate obligations to focused review. No branch/worktree unless requested.

## Execute the chosen route

- **Read-only/direct:** Inspect and execute directly. For edits, compare
  source precedents and run the smallest meaningful real check. No native
  workers or .runtime-proof. For explicit read-only plans return only the
  requested plan/revision; do not implement.
- **Focused review:** Follow [adaptive orchestration](references/adaptive-orchestration.md).
  Parent writes; actual specialist packets include distinct failure questions,
  source context, read-only product scope and observable evidence. Reconcile
  actual findings. If native tools are unavailable, perform a separate
  self-review if allowed; label it non-independent and disclose missing evidence.
- **Managed existing-code:** Load [managed-execution.md](references/managed-execution.md).
  Preserve quickstart, baseline, preservation ledger, native owner packets,
  independent six-layer QA, repair loop and final Team verification. Put actual
  source precedents, failure questions and task-specific checks in the shared
  contract, briefs and integration_check. Advisory specialists cannot replace
  formal QA. Send generated native packets exactly as emitted.
- **Corporate:** For HARRTEST_CORPORATE_GOAL or explicit schema-4/Corporate
  request load [corporate-workflow.md](references/corporate-workflow.md);
  retain original request, reviewed-v1, corporate-v1, plan/coverage reviews,
  root sealing and final root verification.
- **Substantial greenfield:** Load [quality-intent.md](references/quality-intent.md)
  and [production-teams.md](references/production-teams.md); retain reviewed-v1
  and integration.detail_review for consequential details. Small cohesive
  greenfield work stays direct.
- **Specialized tasks:** Load relevant [web](references/web-validation.md),
  [simulation](references/simulation-validation.md), [builder](references/project-builder.md)
  or [memory](references/project-context-memory.md) instructions as needed.
  Existing active seals retain their pinned build and original semantics.

## Finish with evidence

Inspect changed and new files, compare architecture and local conventions,
replay affected old behavior and test relevant security, resilience and
performance invariants. Do not apply filesystem or streaming tests to unrelated
tasks. Visual work needs real rendered evidence; experiments need reproducible
measurements and controls. Use the project's actual runner/runtime. Report
concise outcomes, checks and limitations. For nontrivial work, optionally
summarize actual delegated roles and findings, not private reasoning. Never
claim managed verification without passing required gates.

Full guidance: [adaptive orchestration](references/adaptive-orchestration.md).
