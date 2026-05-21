# AI-CFD-V2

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
