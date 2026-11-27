# Documentation index

Experiment READMEs describe executable work. Documents here record conclusions
that should influence later work. Every finding, decision and plan starts with
`Status:` and `Date:` lines and is listed below, newest first, under its
research area. `tests/test_docs.py` checks the indexes, headers and links.

- Findings record completed measurements: `Status: completed.`
- Decisions say whether they are in force: `current`, `superseded by <link>`
  or `historical` (see the [decisions index](decisions/README.md)).
- Plans say `proposed`, `active`, `completed` or `abandoned`.

## Start here

- [Start here](start_here.md): initialize a new project; removed after setup.
- [Current state](current.md): what is selected, in force and open now.
- [Handoff](state.md): active runs and the next session's starting point.
- [Research program](research_program.md): scientific intent and evaluation.
- [Infrastructure](infrastructure/README.md): environment, compute, budget and
  recovery.
- [Agent guides](agent_guides/README.md): instructions loaded by task.
- [Decisions](decisions/README.md): every decision, dated.
- [Experiments index](../experiments/README.md).
- [Template design](template_design.md): adaptation notes; removed after setup.

Other folders: `research/` (source-grounded literature notes and open
proposals) and `writeups/` (reader-facing drafts linked to canonical findings).

## Research areas

None yet. Use the same area names as the [experiments index](../experiments/README.md):
file each record under `findings/<area>/`, `decisions/<area>/` or `plans/`, and
add a section here per area with `Decisions:` and `Findings:` lists, each entry
written as `- [Title](findings/<area>/<name>.md) (YYYY-MM-DD): one-line result.`

`_template.md` files are prompts to copy, not records.
