# AI-CFD-V2 — ARCHIVED (merged into cfd-harness-unified)

> **2026-05-21 · MIGRATED + ARCHIVED**: this project has been merged into
> [`cfd-harness-unified`](https://github.com/kogamishinyajerry-ops/cfd-harness-unified)
> at path `ui/backend/audit/`. New work should happen there, not here.
>
> - Merge branch: `feature/audit-cfdtrust-merge`
> - Merge tip SHA: `d65ff140a694eb27f11ecc55e96db8640431248c`
> - Charter DEC: [`DEC-V61-201`](https://github.com/kogamishinyajerry-ops/cfd-harness-unified/blob/feature/audit-cfdtrust-merge/.planning/decisions/2026-05-21_v61_201_aicfdv2_merge_audit_subsystem.md)
> - Governance review: Codex round 1 CHANGES_REQUIRED → 3 fixup commits → round 2 APPROVE (V133 round-cap=3)
>
> This repo is now **read-only / archived**. The 13-agent dev team,
> the 25-round Red Team review chain, the 6-gate trust contract engine,
> and all 3 canonical cases (flat_plate / BFS / channel) live in
> cfd-harness-unified/ui/backend/audit/. The channel case remains
> validated within 2.22% of NASA MKM 1999 DNS at the merge point.
>
> Why the merge: a strategy-director subagent review (2026-05-21) found
> AI-CFD-V2's North Star ("STAR-CCM+-class AI-native CFD workbench") was
> the same ambition as cfd-harness-unified. Continued independent
> maintenance with one maintainer was duplicate effort. The strategically
> valuable parts merge cleanly; the duplicate workbench ambition is
> dropped.

---

## What this project WAS (now history)

> AI-native CFD workbench scaffold — currently the **CFD Trust Workbench v0 wedge**, not a full CFD platform.

## What this project is

This project is **not** an autonomous CFD generator yet.

This project is **an AI-native, trust-centered CFD workbench scaffold** whose first job is to make CFD correctness explicit, machine-auditable, and reproducible.

## Current v0

- OpenFOAM-based trust loop scaffold
- machine-readable `case_manifest.yaml` per case
- audits for geometry / mesh / boundary conditions / solver / QoI / reference comparison
- `trust_report.json` artifact per case
- multi-agent project operating system in `.claude/agents/`
- repo-native project status (CWOS) in `.cwos/`
- 1-minute project cockpit in `docs/status/`

## What this project is NOT (v0)

- not a STAR-CCM+ clone
- not a CAD editor
- not a meshing UI
- not a multi-physics framework
- not a turbulence model auto-selector
- not a design exploration platform

See `docs/project-memory/SCOPE_FIREWALL.md` for the full out-of-scope list.

## Phase 0 honesty disclosure

Phase 0 **may use mocked solver execution**. When mocked:

- `trust_report.json` is labeled `solver_execution: "mocked"`
- `trust_report.json` is labeled `validation_status: "not_validated"`
- the cockpit reflects mocked status
- **no claim of real CFD validation is made**

The first goal is to make correctness explicit and auditable, not to fake passing CFD results.

## Quick start

```bash
# install (editable)
pip install -e .

# validate the sample case manifest
python -m cfdtrust.cli validate-manifest cases/flat_plate_rans_sst

# run the (mocked) trust loop end-to-end
make trust-loop

# build the cockpit
make cockpit

# run tests
make test

# do all of the above
make bootstrap-check
```

## Repo layout

```
.claude/        Claude Code agents, skills, settings
.cwos/          repo-native task/event/decision/metric state
docs/           project memory, strategy, V&V, product, engineering, status (cockpit)
cases/          CFD case directories (each with case_manifest.yaml + artifacts/)
src/cfdtrust/   Python package: CLI, audit modules, schemas
tools/          status + cockpit rendering scripts
tests/          pytest suite
```

## Where to look first

If you are a human:
- `docs/status/COCKPIT.md`

If you are an agent (Claude, Codex, sub-agent):
- `CLAUDE.md`
- `docs/project-memory/NORTH_STAR.md`
- `docs/project-memory/CURRENT_SCOPE.md`
- `docs/project-memory/SCOPE_FIREWALL.md`
- `docs/project-memory/NEXT_ACTIONS.md`
- `docs/status/COCKPIT.md`

## License

TBD (project owner to decide before any public distribution).
