import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from conftest import REPO, git

PLUGIN = REPO / "plugins" / "zae"
HOOK = PLUGIN / "hooks" / "session_start.py"
FILES = ("issue-tracker.md", "triage-labels.md", "domain.md", "conventions.md")


def load_hook():
    spec = importlib.util.spec_from_file_location("zae_session_start", HOOK)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    git("init", "-q", cwd=root)
    return root


def paths_in(text: str) -> list[Path]:
    return [Path(word.strip("`.")) for word in text.split() if word.startswith("`/")]


def test_points_to_plugin_references(repo):
    text = load_hook().context(repo, PLUGIN)
    paths = paths_in(text)
    assert [p.name for p in paths] == list(FILES)
    for p in paths:
        assert p.parent == PLUGIN / "references" and p.is_file()


def test_repo_docs_agents_wins(repo):
    ours = repo / "docs" / "agents" / "issue-tracker.md"
    ours.parent.mkdir(parents=True)
    ours.write_text("# Issue tracker: GitLab\n")
    paths = paths_in(load_hook().context(repo, PLUGIN))
    assert paths[0] == ours
    assert all(p.parent == PLUGIN / "references" for p in paths[1:])


def test_quiet_where_foresight_is_enabled(repo, capsys, monkeypatch):
    settings = repo / ".claude" / "settings.json"
    settings.parent.mkdir()
    settings.write_text(json.dumps({"enabledPlugins": {"foresight@foresight-vendored": True}}))
    hook = load_hook()
    assert hook.context(repo, PLUGIN) == ""
    monkeypatch.chdir(repo)
    monkeypatch.setenv("CLAUDE_PLUGIN_ROOT", str(PLUGIN))
    assert hook.main() == 0
    assert capsys.readouterr().out == ""


def test_not_a_repo():
    paths = paths_in(load_hook().context(None, PLUGIN))
    assert [p.parent for p in paths] == [PLUGIN / "references"] * 4


def test_bad_settings_json(repo):
    settings = repo / ".claude" / "settings.json"
    settings.parent.mkdir()
    settings.write_text("{")
    paths = paths_in(load_hook().context(repo, PLUGIN))
    assert len(paths) == 4


def test_main_prints_hook_json(repo):
    run = subprocess.run(
        [sys.executable, str(HOOK)], cwd=repo, capture_output=True, text=True, timeout=30,
        env={**os.environ, "CLAUDE_PLUGIN_ROOT": str(PLUGIN)},
    )
    assert run.returncode == 0
    out = json.loads(run.stdout)["hookSpecificOutput"]
    assert out["hookEventName"] == "SessionStart"
    assert "## Agent skills (zae)" in out["additionalContext"]


def test_main_outside_a_repo_still_prints(tmp_path):
    run = subprocess.run(
        [sys.executable, str(HOOK)], cwd=tmp_path, capture_output=True, text=True, timeout=30,
        env={**os.environ, "CLAUDE_PLUGIN_ROOT": str(PLUGIN)},
    )
    assert run.returncode == 0
    assert "Issue tracker" in json.loads(run.stdout)["hookSpecificOutput"]["additionalContext"]


def section(text: str, title: str) -> str:
    return text.split(f"### {title}\n", 1)[1].split("\n### ", 1)[0]


def test_repo_tracker_summary_comes_from_its_own_file(repo):
    ours = repo / "docs" / "agents" / "issue-tracker.md"
    ours.parent.mkdir(parents=True)
    ours.write_text("<!-- a comment first -->\n# Issue tracker: Local Markdown\n\nIssues live in `.scratch/`.\n")
    tracker = section(load_hook().context(repo, PLUGIN), "Issue tracker")
    assert "Local Markdown" in tracker
    assert "GitHub" not in tracker
    assert str(ours) in tracker


def test_every_repo_file_replaces_the_default_summary(repo):
    agents = repo / "docs" / "agents"
    agents.mkdir(parents=True)
    (agents / "triage-labels.md").write_text("# Triage labels: plain names\n")
    (agents / "domain.md").write_text("no heading here\n")
    text = load_hook().context(repo, PLUGIN)
    labels, domain = section(text, "Triage labels"), section(text, "Domain docs")
    assert "plain names" in labels and "`triage:` labels" not in labels
    assert "GLOSSARY.md" not in domain and str(agents / "domain.md") in domain
    assert "GitHub issues" in section(text, "Issue tracker")  # no repo file: the default stays


def skills_on_disk() -> dict[str, bool]:
    found = {}
    for path in sorted((PLUGIN / "skills").glob("*/SKILL.md")):
        front = path.read_text().split("---", 2)[1]
        found[path.parent.name] = "disable-model-invocation: true" in front
    return found


def test_lists_every_skill_once_and_marks_the_ones_only_the_user_starts(repo):
    import re
    text = load_hook().context(repo, PLUGIN)
    listed = re.findall(r"^- `zae:([a-z0-9-]+)`( \(u\))?: \S", text, re.M)
    assert sorted(name for name, _ in listed) == sorted(skills_on_disk())
    assert {name: bool(mark) for name, mark in listed} == skills_on_disk()


def test_the_rule_comes_before_the_list_and_names_what_now(repo):
    text = load_hook().context(repo, PLUGIN)
    assert text.startswith("# zae: skills first")
    assert text.index("check whether a skill below fits") < text.index("- `zae:wayfinder`")
    assert '"zae:what-now"' in text


def test_a_skill_whose_folder_is_missing_is_left_out(repo, tmp_path):
    plugin = tmp_path / "plugin"
    (plugin / "skills" / "tdd").mkdir(parents=True)
    (plugin / "skills" / "tdd" / "SKILL.md").write_text("---\nname: tdd\ndescription: x\n---\n")
    (plugin / "skills" / "triage").mkdir()
    (plugin / "skills" / "triage" / "SKILL.md").write_text("---\nname: triage\ndisable-model-invocation: true\n---\n")
    text = load_hook().context(repo, plugin)
    assert "- `zae:tdd`: " in text and "- `zae:triage` (u): " in text
    assert "zae:wayfinder`" not in text and "Review and ship" not in text


def test_a_user_only_skill_that_fits_is_handed_to_the_user(repo):
    text = load_hook().context(repo, PLUGIN)
    assert "do not do its work by your own habits: tell the user the command to type, with its argument, and stop" in text
