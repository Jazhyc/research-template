# Experiments

Each hypothesis has one folder containing a README (hypothesis, baselines, data
provenance, frozen selection rule, commands and status), configuration, an
entrypoint and focused tests where practical. Copy [`_template/`](_template/)
to start one.

Group folders by research area as `experiments/<area>/<name>/` once there is
more than a handful, and well before about ten: moving experiments later
breaks recorded paths, receipts and resume commands. Use the same area names
for `docs/findings/` and `docs/decisions/`.

- Experiment names are unique across areas, so `experiment_dir(name)` resolves
  them and `results/<name>/`, `data/<name>/` and `logs/<platform>/<name>/`
  keep the bare name.
- Code never assumes its own depth: find the checkout with
  `research_project.repository.repo_root(__file__)`, and another experiment's
  files with `experiment_dir(name)`.
- Code that a second experiment needs, or that a long-lived default runs,
  moves to `src/research_project/` instead of being imported across folders.

| Area | Scope | Experiments |
| --- | --- | --- |
| (none yet) | | |

Scaffold examples, not research: [`smoke/`](smoke/) checks local run plumbing.
