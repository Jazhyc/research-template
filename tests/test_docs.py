"""Documentation layout: complete indexes, dated headers and live links."""

import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LINK = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
DATE = re.compile(r"^Date: 20\d\d-\d\d-\d\d\.$", re.M)
FINDING = re.compile(r"^Status: completed\.$", re.M)
DECISION = re.compile(
    r"^Status: (current\.|historical; governs no future work\.|"
    r"superseded by \[[^\]]+\]\(([^)]+)\)\.)$",
    re.M,
)
PLAN = re.compile(r"^Status: (proposed|active|completed|abandoned)\.$", re.M)


def _records(folder):
    for path in sorted((DOCS / folder).rglob("*.md")):
        if path.name != "README.md" and not path.name.startswith("_"):
            yield path


def _head(path):
    return "\n".join(path.read_text().split("\n")[:8])


def test_records_sit_in_category_folders():
    for folder, depth in (("findings", 3), ("decisions", 3), ("plans", 2)):
        for path in _records(folder):
            assert len(path.relative_to(DOCS).parts) == depth, path


def test_every_record_is_indexed():
    index = (DOCS / "README.md").read_text()
    decisions = (DOCS / "decisions" / "README.md").read_text()
    for folder in ("findings", "decisions", "plans"):
        for path in _records(folder):
            rel = path.relative_to(DOCS).as_posix()
            assert f"]({rel})" in index, rel
            if folder == "decisions":
                assert f"]({rel.removeprefix('decisions/')})" in decisions, rel


def test_records_have_status_and_date():
    for folder, status in (("findings", FINDING), ("plans", PLAN)):
        for path in _records(folder):
            assert status.search(_head(path)) and DATE.search(_head(path)), path


def test_decisions_use_the_vocabulary_and_current_ones_are_listed():
    current = (DOCS / "current.md").read_text()
    for path in _records("decisions"):
        head = _head(path)
        match = DECISION.search(head)
        assert match and DATE.search(head), path
        if match.group(2):
            target = (path.parent / match.group(2)).resolve()
            assert "Status: current." in target.read_text(), (path, target)
        if match.group(1) == "current.":
            rel = path.relative_to(DOCS).as_posix()
            assert f"]({rel}" in current, f"current decision not in current.md: {rel}"


def test_markdown_links_resolve():
    tracked = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "*.md"],
        capture_output=True,
        text=True,
        cwd=ROOT,
        check=True,
    ).stdout.split()
    broken = []
    for rel in tracked:
        source = ROOT / rel
        if not source.is_file():
            continue
        text = CODE.sub("", source.read_text(errors="ignore"))
        for target in LINK.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target[0] in "#/<":
                continue
            resolved = os.path.normpath(source.parent / target.split("#")[0])
            top = os.path.relpath(resolved, ROOT).split(os.sep)[0]
            if top not in ("data", "results", "logs") and not os.path.exists(resolved):
                broken.append(f"{rel}: {target}")
    assert not broken, "\n".join(broken)
