# Current state

Stage: template scaffold; no research project or paid runs configured.

## Starting point

- Read `start_here.md` and replace the research-program prompts.
- `current.md` lists what is in force; it is empty until the first selection.
- A CPU smoke experiment demonstrates config snapshots and run provenance.
- No dataset, model, cloud account, or compute allocation has been selected.

## Active runs

None. When launching, record job ID, target, code/config identity, log/output
paths, monitoring mechanism and cadence, and recovery command here.

## Next actions

1. Define the research question and smallest credible baseline.
2. Establish data provenance, evaluation, and resource constraints.
3. Implement and verify the first project-specific experiment.

## Handoff format

Replace this guidance with the last verified state: date, relevant commits,
completed work, exact checks and outcomes, retained evidence, blockers, and next
commands. Keep this file short; link findings and decisions for the details.

## Scaffold verification (2026-11-27)

`bash setup_dev.sh`, `make check` (lint, formatting, 20 tests including the
docs layout and repository-location checks) and `make smoke` passed with
Python 3.12 and `UV_CACHE_DIR` set to a writable scratch directory. The smoke
metric was the expected Brier score of 0.25. Recheck these facts in the new
checkout and replace this template-specific handoff with project progress.
