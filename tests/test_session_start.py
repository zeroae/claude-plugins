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
