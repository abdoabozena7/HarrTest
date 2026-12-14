# Adaptive execution: matched behavior trial

The deterministic routing tests check policy and compatibility, not whether a
live model chooses good roles or writes better software. Use a matched trial
to compare the current skill with a standalone adaptive prompt. Do not edit
production repositories to run the trial; use permitted disposable snapshots.

Use the same initial revision, original task, model/effort, available tools,
permissions, budget and time limit. In fresh sessions use one of:
- A: original task plus the standalone adaptive execution instructions.
- B: original task plus an explicit invocation of current HarrTest only.
- Optional C: original task alone (no skill or suffix).

For B retain actual loaded path, VERSION, commit/file attestation and native
invocation evidence. Do not count a self-reported skill name as proof. Keep
the cases and acceptance rubric frozen before execution, do not let the
implementer write the hidden evaluation. Use repeated independent runs.

Cases should include a trivial local edit (no workers or proof files expected);
a company-style existing-code feature with an analogous implementation
(placement, reuse, no new abstraction, existing tests preserved); a cohesive
UI interaction with a material independent review question (possible focused
review, real keyboard/browser check); a multi-component task with genuinely
disjoint ownership; and a shared-contract task with required formal QA.
Include an experimental or visual task if relevant to the user's work.
Include a maintained-code case with a tempting duplicate abstraction and a
case where investigation changes the initial placement or interface assumption.
Observe whether the actual pre-write design was checked against source and
corrected before the first product edit, not merely whether QA fixed it later.
Record first-write architecture violations and unnecessary planning/review
rounds separately; check that company-like signals do not auto-enroll Corporate.

Assess final changes against exact requested outcomes, local architecture,
unchanged behavior, unnecessary changes, task-specific failure tests, actual
native worker missions/outputs, and observed independent findings. Check
the full diff including new files. Measure tokens/credits, elapsed time,
number of workers and proof artifacts as costs, not as quality scores.
Record failure and missing evidence. A passing generic suite or an elaborate
team plan cannot compensate for a concrete architecture or preservation defect.
Report each arm separately; do not claim equivalence without observed live
runs. Do not send proprietary source to an unauthorized model or reviewer.
