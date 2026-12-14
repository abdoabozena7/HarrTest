# Managed execution runbook

Load for managed-single or team-parallel. Existing native admission, preservation, ownership, QA and repair gates remain mandatory. Corporate and greenfield retain their specialized runbooks.

## Managed Workflow (`managed-single` & `team-parallel` — Above Threshold Only)

When user intent or task risk crosses into **`managed-single`** or **`team-parallel`**, start as coordinator. Read the adaptive orchestration reference for the preflight; avoid unrelated reference files or redundant `VERSION` reads unless a specialized mode requires them. `team.py quickstart` pins `VERSION` automatically.

### 1. Source-grounded Inspection and Adaptive Team Design
- Complete the mandatory internal preflight; read affected entrypoints, callers, analogous implementations, repository instructions, config/options, dependencies and adjacent existing tests. Expand to resolve uncertainty before admission.
- Choose task-specific owners and reviewer responsibilities; record actual source paths/symbols, placement and reuse decisions in the shared contract and owner briefs; list relevant existing files in `read_sources` (or the applicable Team/root source context). Identify what QA must compare against those precedents. Use the existing reviewed decomposition path where required. Supplemental specialists are read-only and advisory; their findings must be reconciled by the coordinator and formal QA.
- Map requested outcomes and task-specific failure questions; cover relevant error, security and performance invariants, not unrelated filesystem or streaming checks. Put source precedents, concrete failure questions and observable checks in the contract, owner briefs and integration_check.

- Before sealing, reconcile design-affecting findings and complete the
  [pre-write solution-fit check](adaptive-orchestration.md#4-pre-write-solution-fit-check-after-investigation-before-product-edits).
  Put the intended call path, reuse/placement, minimal alternative, conventions
  and resolved design conflicts in the existing contract and relevant briefs.
  Do not create another proof artifact or require a separate reviewer by default.

### 2. One-Command Pre-Edit Admission (`team.py quickstart`)
Before **any** product edit, write `.runtime-proof/quickstart.json` and run:
```text
python -B "<skill_base_dir>/scripts/team.py" --project "." quickstart --spec .runtime-proof/quickstart.json
```
Minimal `.runtime-proof/quickstart.json` (use forward slashes):
```json
{
  "id": "mission",
  "request": "<exact verbatim user request>",
  "contract": "<source-backed entrypoint, placement, local analogue/reuse and conventions; shared interfaces, preservation, error, security and performance invariants>",
  "outputs": ["src/pkg/mod.py", "tests/test_feature.py", "docs/usage.rst"],
  "read_sources": ["tests/test_existing.py"],
  "validation_context": [],
  "baseline_check": {
    "command": ["{python}", "-B", "-m", "pytest", "-p", "no:cacheprovider", "-q", "tests/test_existing.py"],
    "stdout_contains": "passed",
    "timeout_seconds": 120
  },
  "acceptance_check": {
    "command": ["{python}", "-B", "-m", "pytest", "-p", "no:cacheprovider", "-q", "tests/test_feature.py", "tests/test_existing.py"],
    "stdout_contains": "passed",
    "timeout_seconds": 120
  },
  "preserved_behavior": {
    "path": "src/pkg/mod.py",
    "location": "public CLI/API entrypoint",
    "behavior": "Unchanged behavior, exit codes, and output format when new opt-in is not used."
  }
}
```
- **List every file the implementer will edit or create in `outputs`** (product code, new/updated test files, and docs). `quickstart` auto-detects planned new files as absent at baseline, computes SHA-256s for existing files, seals `proof.py`, executes `baseline_check` on untouched source, initializes the `preservation-v1` ledger, registers the `schema: 2` `review-loop-v1` Team, and returns the ready native worker packet(s).
- Include the raw `threshold` input object (`schema`, `user_intent`, `task_signals` as in the threshold template), not the CLI result, in new quickstart specs, and tailor `brief` (or each task brief) to the actual source precedent, expected output and checks. Keep **one owner (`"impl"`, default)** for cohesive features sharing an invariant. Pass `"tasks": [{"id": "core", "outputs": [...]}, {"id": "cli", "outputs": [...]}]` only when genuinely disjoint deliverables have a stable interface and independent checks.
- Put read-only contract files that must stay byte-identical in `validation_context`.

### 3. Scoped Native Implementation (`task` -> `handoff --note`)
- Dispatch each ready packet using the native `task` tool:
  - `name`: exact packet `task_name` (e.g. `"impl"`)
  - `prompt`: exact packet `message` (do not summarize or replace it!)
  - `agent_type`: `"general-purpose"`
  - `mode`: `"background"` (retain `agent_id`). **Wait discipline:** When no other ready worker packet exists, **end your turn immediately** after launching `task(mode="background")` to await the completion notification—do **not** run extra searches or poll `read_agent` while waiting; once notified, call `read_agent(agent_id, wait=True)` once.
- **Coordinator rule:** Never edit worker-owned product files directly.
- **Worker rule:** Before the first product edit, independently check the
  proposed implementation against the nearest actual source precedent and the
  assigned contract. Resolve mismatches with the coordinator before writing;
  the owner brief must carry this instruction. Use native editor tools (`apply_patch` / `edit` / `create` — never shell redirection) so native `fileEdits` provenance is recorded; run both new and existing tests; fix any warnings-as-errors or test-helper signature bugs; finish with `team.py ... handoff --team mission --task <owner> --note "<summary>"`.

### 4. Integrate & Run Independent 6-Angle Adversarial QA (`integrate` -> `task(qa)` -> `qa-submit`)
- Run:
  ```text
  python -B "<skill_base_dir>/scripts/team.py" --project "." integrate --team mission
  ```
- Dispatch the returned `qa` packet via `task` (`name: "qa"`, `prompt`: exact `qa.message`, `agent_type: "general-purpose"`, `mode: "background"`), **end your turn immediately** to await notification, then call `read_agent(qa_agent_id, wait=True)` once.
- Independent `qa` keeps product files strictly read-only, verifies placement, reuse, layering, style and test conventions against actual original source (not just the implementation summary), inspects `git diff HEAD`, designs and runs finite independent checks using the actual project runner/runtime covering all six quality layers with applicable evidence and upstream test-suite validity, writes `.runtime-proof/teams/mission/qa-summary.json`, and runs `team.py qa-submit --team mission --summary ... --verdict pass|fail -- <ACTUAL_ARGV>`.

### 5. Owner Repair Loop & Final Verification (`repair` -> `verify`)
- If `qa` returns `fail`, do **not** stop or edit code as coordinator. Run the printed repair command:
  ```text
  python -B "<skill_base_dir>/scripts/team.py" --project "." repair --team mission --task <owner> --evidence .runtime-proof/teams/mission/qa-evidence.json --observation "<scoped fix plan>" --refresh-note "<source diagnosis>"
  ```
- Send the returned `packet.message` to the original owner's `agent_id` with `write_agent` + `read_agent(wait=True)`, re-run `integrate`, and send the fresh `qa` packet to the original `qa` `agent_id` with `write_agent` + `read_agent(wait=True)` so `qa` re-runs fresh checks and resolves every prior finding ID. (For evidence-only blockers with `owner: null`, resume `qa` without dummy product edits.)
- Finally run:
  ```text
  python -B "<skill_base_dir>/scripts/team.py" --project "." verify --team mission
  ```
  Claim verified completion **only** when `verify` returns `"passed": true` and all required checks pass on current source.

