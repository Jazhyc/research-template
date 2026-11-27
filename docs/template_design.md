# What this template takes from Gleipnir

Created from [Jazhyc/gleipnir](https://github.com/Jazhyc/gleipnir/tree/ffa47b2d9ebb4e490a61f1993d9e4050329cce2d)
at `ffa47b2d` on 2026-09-08 and updated from
[`88182ec4`](https://github.com/Jazhyc/gleipnir/tree/88182ec4173e5a842275ef984a7a274f09a7f081)
on 2026-11-27, after Gleipnir grouped its experiments and docs by research
area. The source was inspected; its training stack was not installed or executed.

| Source practice | Template adaptation |
| --- | --- |
| `AGENTS.md` defines scientific and operational expectations | Portable working agreement with explicit reading order and handoff |
| `experiments/<hypothesis>/` separates hypotheses from shared `src/gleipnir/` code | Copyable experiment brief and a neutral `src/research_project/` package |
| `docs/research_program.md`, findings, and decisions retain research context | Research program, short current-state file, and reusable note templates |
| `docs/decisions/config_driven_systems_screens.md` freezes resolved configs and shares runners | Small JSON-based CPU example with frozen config, hashes, status, and fresh output directories |
| Experiment READMEs predeclare baselines and promotion rules | Hypothesis, selection, stop, canary, and interpretation prompts |
| `figures/README.md` gives exact regeneration commands | Figure registry with input identity and finding links |
| Locked Python environment and ignored artifact trees | Python 3.12, uv lock, offline checks, and local artifact guides |
| Explicit compute monitoring and artifact collection | Portable compute record without inherited accounts or targets |
| `experiments/<category>/<name>/` with an index (2026-11 refactor) | `experiments/README.md` index; group by area before about ten experiments |
| `gleipnir.repository.repo_root` / `experiment_dir` replaced fixed `parents[N]` | `research_project.repository`, a walk-up shell snippet, and a test that rejects `.parents[` |
| Runtime code bound by path and SHA-256 inside experiments forced an alias layer, a promotion manifest and a GPU identity rerun to move | Rule: move shared or long-lived code to `src/` before receipts pin it; record module names and content hashes |
| `docs/{findings,decisions}/<category>/`, `current.md`, dated decisions index, `tests/layout/test_docs.py` | Same layout and status vocabulary, `current.md` beside the `state.md` handoff, `tests/test_docs.py` |
| Task guides in `docs/agent_guides/`, documentation maintenance rules in `AGENTS.md` | Empty guides folder with the loading rule; the same maintenance rules |
| `docs/infrastructure/` with per-provider pages and separate histories | `docs/infrastructure/README.md`, split per provider when needed |

Gleipnir's model families, teacher prompts, metrics, kernels, provider routing,
GPU recipes, Slurm partition, scratch paths, deployment tools, and historical
findings are project-specific. They are not defaults here. Hydra, model-serving
engines, training frameworks, cloud clients, and experiment trackers can be
added when a concrete experiment justifies them.

Gleipnir's import aliases (`gleipnir._compat`) and serving promotion manifest
are deliberately not carried over: they exist only to move code that receipts
had already pinned, which the structure rules above aim to avoid.

The new startup checklist and `docs/state.md` make the next session's starting
point explicit. The smoke runner intentionally has no resume or remote-launch
machinery: those contracts depend on the actual workload. It records local
provenance but does not promise reproducibility across arbitrary hardware.
