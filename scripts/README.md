# Scripts

Put operational and plotting entrypoints here. Keep reusable logic in the
package and hypothesis-specific code in its experiment. Document required
inputs, exact invocation, outputs, and any external side effects.

Locate the checkout by walking up, never with a fixed `../..`, so scripts keep
working when they or the experiments they call move:

```bash
root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
until [[ -f "$root/pyproject.toml" && -d "$root/experiments" ]]; do
  [[ "$root" == / ]] && { echo "no checkout above $0" >&2; exit 1; }
  root="$(dirname "$root")"
done
```

Python scripts use `research_project.repository.repo_root(__file__)`.
