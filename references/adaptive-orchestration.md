# Adaptive orchestration and codebase fit

Apply this internal preflight to every code-changing task, regardless of model or
host. The coordinator owns this decision, not the user. It is not a new public
planning phase, a fixed agent roster, or a new proof schema. Use the existing
execution threshold, Team, preservation and Corporate gates.

## 1. Read before design, design before writes

For existing code, inspect the current checkout and applicable repository and
directory instructions (for example AGENTS.md, CONTRIBUTING.md, project-specific
rules). Locate the real entrypoint and trace relevant callers, callee boundaries
and data flow. Read the closest analogous feature and its tests; inspect
configuration, dependency/lock files and error paths where relevant. Check for
uncommitted user changes without overwriting them. Use search to locate source,
then read the actual implementations; file names and summaries are not evidence.

Before the first edit, the coordinator must be able to identify:

- Actual entrypoint and intended owning module/symbol, with source paths.
- Closest valid analogue and existing utility, interface, pattern or extension
  point to reuse. If none exists, state what was searched and why a new
  abstraction is needed.
- Local conventions: layering, naming, types, imports, configuration, logging,
  errors, dependency injection, async/concurrency, test fixtures and formatting,
  as applicable. Prefer project-specific patterns over generic preferences.
- Existing behavior, caller compatibility, trust boundaries and test oracles
  that must remain intact. Note user changes and uncertain or conflicting facts.
- A minimal compatible change surface and the actual checks for it.

This is scoped discovery, not a whole-repository scan. Expand when the source
disagrees with the initial plan. Do not choose a new folder, duplicate service,
dependency, wrapper, public API or architectural style merely because it is
familiar. Follow higher-priority repository policy and user requirements; do not
copy known unsafe patterns blindly. Explain necessary deviations and test them.
A greenfield task still checks workspace rules and existing scaffolding; record
absence of relevant precedents rather than inventing examples.

If required source is unavailable, pause the affected edit and report the
specific missing evidence; continue independent authorized work if possible.
Do not claim the codebase was inspected based on a remote summary or memory.

## 2. Detect maintained/company-like context without asking

Treat explicit workplace instructions or concrete repository signals (team
rules, mature analogous features, shared public contracts, CI/lint/typecheck,
review conventions, production configuration) as reasons to prioritize local
architecture and compatibility. A private remote, organization name or size
alone is not proof of employment. If uncertain, use the same conservative
codebase-fit defaults for existing code. Do not infer employer identity, send
private source to unauthorized reviewers, or enable Corporate enrollment from
these signals. The existing risk and intent threshold remains authoritative.

Clean code means maintainable in THIS codebase: reuse the natural extension
point, match dependency direction, naming, error/logging and test style,
avoid speculative helpers, new layers or dependencies. Do not refactor nearby
legacy code just to match a generic ideal; do not copy an unsafe precedent.

## 3. Design the team internally

After discovery, map user outcomes to work and potential failures. For each
candidate role, define the following concise internal card:

| Field | What to decide |
| --- | --- |
| Purpose | Unique deliverable or risk question that improves this result |
| Inputs | Actual paths/symbols, requirements, contracts and dependencies |
| Ownership | Exact exclusive write paths, or explicitly read-only |
| Output | Observable artifact, patch, findings or test evidence |
| Acceptance | Specific check, expected result and what would falsify it |
| Order | Dependencies, parallel eligibility and handoff destination |
| Why | Quality benefit versus overlap, context loss and coordination cost |

Combine roles that share a mutable invariant. Resolve unstable contracts before
parallel implementation. Never create agents per file, arbitrary quota, or
generic quality layer. Prefer parallel *independent* work, not simultaneous
writes to coupled components. Keep one integration owner for shared contracts,
locks and generated files. Review-only agents must not become hidden writers.

Evaluate execution-threshold-v1 with real signals after discovery. Direct or
explicitly read-only work retains zero native workers and zero proof ceremony;
the coordinator performs relevant checks itself. On managed tiers use the
required native owner(s) and independent QA. Select additional read-only
specialists only when a concrete risk needs genuinely separate scrutiny (for
example architecture placement, migration rollback, a visual detail or a
performance workload). Dispatch through the actual host API, keep distinct
identities and findings, and do not grant them product writes or recursive
delegation. Respect host caps, spending restrictions, company privacy rules and
user instructions; serialize when shared resources would conflict.

The formal Team packets, identities, receipts, integration and QA rules remain
unchanged. Supplemental reviewers are advisory evidence, not automatically
verified Team actors. Record their source-backed findings and actual invocation
IDs in existing private planning/evidence context when managed; formal QA must
independently reconcile relevant findings and run its required checks. If tools
are unavailable, perform a separate serial review when allowed and label it
non-independent; never fabricate a worker or a passing managed gate.

## Focused review without a production team

For a nontrivial task below managed thresholds, supply concrete independent
failure questions to select focused-review. Parent is the only writer. Give
each native reviewer the original task, actual source paths/symbols, nearest
precedent, distinct failure hypothesis, evidence/check, timing dependency and
explicit read-only product scope. No recursive delegation. Ask for expected
versus observed, paths, reproduction/check and uncertainty. Retain actual
invocation identity and reconcile findings. No proof state is required; do not
claim formal Team verification. If tools unavailable, label self-review as
non-independent. No specialist for trivial work. Existing managed and Corporate
triggers take precedence.

## 4. Pre-write solution-fit check (after investigation, before product edits)

Reading source alone is not enough. After the chosen investigation/review
roles return findings, reconcile them against the actual code and check the
proposed solution, not a patch written on speculation. Before the coordinator
or any owner makes its first product edit, establish:

- The proposed call/data flow, target symbols and closest source precedent.
- The existing abstraction or extension point to reuse; compare a minimal
  alternative before introducing a new helper, layer, dependency or API.
- Compatible signatures, boundaries, errors, logging, naming, typing and
  test conventions; the affected old behavior and regression check.
- Any conflicting finding or unresolved interface and its resolution. If the
  necessary source is missing, leave the affected writes blocked; do not guess.

For trivial edits this is a short inline self-check, not an artifact. For
nontrivial design risks use an existing authorized read-only specialist before
writing where independence adds value, not an automatic architecture agent.
Resolve blockers before implementation; record relevant decisions in existing
briefs/contracts or internal context. Do not add a mandatory review stage,
new proof format, extra approval, or repeated whole-repository scan. For managed
work do this before sealing, then each owner validates the intended approach
against its local source again before writing. Keep formal post-edit QA intact.

## 5. Bind the design to the existing workflow

For direct changes retain the decisions internally, implement in the current
agent and inspect the final diff against the local precedent; do not introduce a
new file or ceremony just to record the preflight.

For managed quickstart, include the evaluated threshold, source paths in
read_sources (or validation_context only for protected unchanged inputs),
source-backed architectural decisions in contract, and task-specific briefs
with scoped outputs and independent checks. Reviewed Team/root plans use
their existing scope_evidence, responsibility, interface, check and source
bindings. Maintain the existing TODO/requirement ledger and preservation
inventory; do not invent duplicate tracking formats. Do not add an unlisted
writer or change a sealed plan behind the gates.

Every implementation owner independently reads its relevant actual source and
closest analogue before modifying its own files. If its observed placement or
contract conflicts with the assignment, it returns the source evidence to the
coordinator before editing outside scope. Send native packets exactly as emitted.

Replan on material new evidence (wrong abstraction, unstable interface, newly
observed risk, failed check or missing capability), preserve previous decisions
and failed checks, and use the existing repair/admission mechanism. Adapt
advisory questions, ordering, checks and unsealed ownership only when there
is a concrete benefit; rerun the threshold when the task signals change. Stop
the affected writes before an ownership conflict, retain valid work and use
supported revision/admission if available. A sealed ownership change is not
ordinary repair: never bypass the seal, reset evidence or invent a transition.
If the host cannot safely admit the revised scope, continue independent work
and disclose the specific blocker. Never let a reviewer repair a product file
directly or let one agent certify its own implementation as independent evidence.

## 6. Verify company-code fit independently

A pass requires more than executing successfully. Compare the integrated diff
with the original call path and analogue. Check location, reuse, dependency
direction, conventions, error/logging behavior, test style, compatibility and
whether a future maintainer would find the change in the expected module.
Identify concrete mismatches by path/symbol, expected precedent and observation.
Route blockers through the existing architecture layer and owner repair loop;
retest current source. Keep necessary deviations and their justification visible.
Run the normal test/lint/typecheck/build and task-specific acceptance checks
where applicable. A passing runtime check does not waive a confirmed
architecture failure. Missing evidence is not a pass.

## 7. Examples (illustrative, not mandatory role lists)

- **Existing company API feature:** Trace route -> service -> repository and
  read a similar endpoint plus its fixtures. Keep one implementation owner if
  the change shares the service contract; independent QA checks actual callers,
  old/new behavior and architecture. Add a read-only authorization reviewer
  only if access control is materially affected.
- **Visual game overhaul:** Identify actual rendering, assets and behavior
  interfaces; split genuinely independent environment and vehicle visuals only
  when write scopes and interfaces permit. Keep animation and geometry coupled
  with their owner. Add a focused visual reviewer with real captures and a
  behavior-preservation check; never split just to increase agent count.
- **Localized typo or small compatible fix:** Read the affected code and closest
  precedent, choose direct execution, test and inspect diff. No native workers.
- **Migration or concurrency change:** Resolve schema/ordering first, use one
  owner for the invariant, schedule distinct read-only rollback or race checks
  if warranted; use the required Corporate or managed gate and test real paths.

The goal is maintainable code that belongs in the project, plus credible
verification. Neither maximum agent count nor generic clean-code advice is a
quality metric.
