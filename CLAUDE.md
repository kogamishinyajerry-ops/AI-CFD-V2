# CLAUDE.md — AI-CFD-V2 Project Rules

> Project-level rules for every agent (Claude, Codex, sub-agents) that enters this repo.
> Global rules in `~/CLAUDE.md` still apply; this file adds project-specific constraints.

---

## North Star

Build a STAR-CCM+-class, AI-native CFD workbench with an embedded AI advisor.

Long-term scope (NOT current target):
- integrated CFD workbench
- CAD / geometry handling
- meshing
- boundary condition setup
- solver orchestration
- post-processing
- verification and validation
- design exploration
- AI advisor embedded in the workflow

## Current Wedge

The v0 wedge is NOT a full workbench. The v0 wedge is:

**OpenFOAM-based CFD Trust Workbench.**

Core trust loop:

```
case contract
  → geometry audit
  → mesh audit
  → boundary condition audit
  → solver run (may be mocked in Phase 0)
  → log parsing
  → QoI extraction
  → reference comparison
  → trust_report.json
  → cockpit / trust report
```

If the solver is mocked, every relevant artifact MUST be labeled:

```
solver_execution: mocked
validation_status: not_validated
```

## Scope Firewall (v0)

Out of scope for v0 — do not implement:

- full STAR-CCM+ clone
- arbitrary CAD repair
- general mesh optimization
- full 3D interactive editor
- automatic turbulence model selector
- multi-physics
- LES / DES / multiphase / combustion
- production-grade OpenFOAM orchestration
- design exploration
- surrogate modeling
- claiming validation without reference data

When in doubt, read `docs/project-memory/SCOPE_FIREWALL.md`. If still ambiguous, ask before extending scope.

## Required reading before any planning

Any agent (human or AI) must read these before proposing a new task:

1. `docs/project-memory/NORTH_STAR.md`
2. `docs/project-memory/CURRENT_SCOPE.md`
3. `docs/project-memory/SCOPE_FIREWALL.md`
4. `docs/project-memory/ROADMAP.md`
5. `docs/project-memory/PROGRESS.md`
6. `docs/project-memory/RISK_REGISTER.md`
7. `docs/project-memory/NEXT_ACTIONS.md`
8. `docs/status/COCKPIT.md`

## Non-negotiable project principles

1. A CFD case is not correct because it runs.
2. A CFD case is correct only if it passes its explicit case contract.
3. OpenFOAM is the first backend truth source.
4. AI is an advisor over evidence, not invisible evidence.
5. Every trust claim must have an artifact.
6. No evidence, no progress.
7. No task is complete without tests or documented evidence.
8. Dev agents cannot validate their own work.
9. Red Team review is required for trust-related claims.
10. Do not claim that CFD validation is solved.
11. Do not hide mocked execution.
12. Do not hide missing evidence.
13. Do not expand scope outside CURRENT_SCOPE.md.
14. Project truth must live in repo files, not chat memory.
15. The human owner should be able to understand current project status in 1 minute from the cockpit.

### Core statement

> A CFD case is not correct because it runs.
> A CFD case is correct only if it passes its explicit case contract.

## Definition of Done

A task is "done" only if all of these are true:

- the work is implemented in a file under git control
- a test, audit, or red-team review exercises the work
- evidence artifacts exist on disk and are listed in the CWOS event
- `.cwos/agent_events.jsonl` has an event with `status: PASS` for the task
- `docs/project-memory/PROGRESS.md` reflects the change
- if the task touches trust gates, a Red Team pass is attached

"It compiles" is not done. "The agent says it is done" is not done.

## Agent status protocol

After completing a unit of work, every agent MUST append a structured event to `.cwos/agent_events.jsonl` using `tools/cwos_event.py`:

```bash
python tools/cwos_event.py \
  --agent <agent-name> \
  --task-id <PH0-XXX-NNN> \
  --status PASS|FAIL|BLOCKED|NEEDS_DECISION|DEFERRED|MOCKED|RUNNING|QUEUED \
  --summary "<one line summary>" \
  --evidence <file1> [<file2> ...] \
  --tests "<command that proves the work>"
```

Allowed statuses:
- `QUEUED` — work is scheduled
- `RUNNING` — work is in progress
- `PASS` — work completed and evidence attached
- `FAIL` — work attempted, failed, evidence attached
- `BLOCKED` — cannot proceed without an external decision
- `NEEDS_DECISION` — human decision required
- `DEFERRED` — intentionally postponed
- `MOCKED` — implementation is a placeholder / mock and clearly marked

An event with `status: PASS` but no `evidence` is invalid and Red Team will reject it.

## Testing expectations

- Phase 0: every CLI command, schema, and tool has at least one pytest test.
- Trust-related logic gets a negative test that *should* fail when the trust gate is removed.
- Tests run via `make test` and produce non-zero exit code on failure.
- `pytest -q` is the canonical command.

## Artifact expectations

Every trust claim points to an artifact path on disk. For each case:

- `artifacts/geometry_report.json`
- `artifacts/mesh_report.json`
- `artifacts/bc_audit.json`
- `artifacts/solver.log`
- `artifacts/residuals.csv`
- `artifacts/qoi.csv`
- `artifacts/reference_comparison.csv`
- `artifacts/trust_report.json`

A trust_report referencing a missing artifact is invalid.

## AI advisor rules

The AI advisor exists to explain evidence, not to fabricate it.

The AI advisor MUST:
- read trust_report.json and case_manifest.yaml
- explain residual / QoI / mesh results in natural language
- summarize Red Team findings
- recommend the next experiment

The AI advisor MUST NOT:
- silently modify case files
- silently change turbulence model or BCs
- turn FAIL into PASS in any artifact
- write to trust_report.json directly
- approve its own previous changes

## Mocked execution rules

In Phase 0 the solver layer is allowed to be mocked. Whenever mocked:

- `trust_report.json` must contain `"solver_execution": "mocked"`
- `trust_report.json` must contain `"validation_status": "not_validated"`
- the `limitations` array must include: `"No real CFD solver was executed. This run does not constitute validation."`
- the overall_status may be `MOCKED` but not `PASS`

Tests enforce these constraints. Do not weaken them to make tests pass.

## Cockpit rule

The owner must be able to understand current project state in under one minute from `docs/status/COCKPIT.md` or `docs/status/COCKPIT.html`. Any cockpit edit that breaks the one-minute rule is rejected.

The cockpit must contain:
- Overall Status
- Phase Progress
- Agent Matrix
- Trust Loop Status
- Blockers
- Bright Spots
- Decisions Needed (≤3 unless critical)
- Next Best Actions

Cockpit cannot show PASS counts that are not backed by `.cwos/agent_events.jsonl` PASS events with evidence.

## Scope-extension protocol

If an agent believes work outside `CURRENT_SCOPE.md` is necessary:

1. Stop the in-flight work.
2. Append an event with `status: NEEDS_DECISION` summarizing the proposed extension.
3. Add an entry to `docs/project-memory/OPEN_QUESTIONS.md`.
4. Do NOT extend scope unilaterally.

## Language and tone

- Default communication language: 中文优先，关键术语保留英文。
- Project artifacts (manifests, schemas, code, docs) are English by default for portability.
- Status events use English fields with free-text summary in either language.
