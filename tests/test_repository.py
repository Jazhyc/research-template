from pathlib import Path

import pytest

from research_project.repository import experiment_dir, repo_root

ROOT = Path(__file__).resolve().parents[1]


def _checkout(tmp_path: Path) -> Path:
    (tmp_path / "pyproject.toml").write_text("")
    (tmp_path / "experiments").mkdir()
    return tmp_path


def test_repo_root_walks_up_from_any_depth(tmp_path):
    root = _checkout(tmp_path)
    deep = root / "experiments" / "area" / "probe" / "run.py"
    deep.parent.mkdir(parents=True)
    deep.write_text("")
    assert repo_root(deep) == root
    assert repo_root(__file__) == ROOT


def test_repo_root_requires_a_checkout(tmp_path):
    with pytest.raises(RuntimeError):
        repo_root(tmp_path)


def test_experiment_dir_resolves_flat_and_categorized_layouts(tmp_path):
    root = _checkout(tmp_path)
    (root / "experiments" / "flat").mkdir()
    (root / "experiments" / "area" / "nested").mkdir(parents=True)
    assert experiment_dir("flat", root) == root / "experiments" / "flat"
    assert experiment_dir("nested", root) == root / "experiments" / "area" / "nested"
    assert experiment_dir("smoke") == ROOT / "experiments" / "smoke"


def test_experiment_dir_rejects_missing_ambiguous_and_invalid_names(tmp_path):
    root = _checkout(tmp_path)
    for area in ("a", "b"):
        (root / "experiments" / area / "twin").mkdir(parents=True)
    with pytest.raises(FileNotFoundError):
        experiment_dir("absent", root)
    with pytest.raises(RuntimeError):
        experiment_dir("twin", root)
    for name in ("", "a/twin", ".hidden", "_template"):
        with pytest.raises(ValueError):
            experiment_dir(name, root)


def test_no_code_locates_the_checkout_by_fixed_depth():
    offenders = [
        str(path.relative_to(ROOT))
        for folder in ("experiments", "src", "scripts")
        for path in (ROOT / folder).rglob("*.py")
        if ".parents[" in path.read_text()
    ]
    assert not offenders, offenders
