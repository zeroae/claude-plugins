"""changelog, run the way an installed plugin runs it: from a copy of the
plugin outside any repo, inside a temporary repo, with the real git-cliff."""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from conftest import REPO, git

pytestmark = pytest.mark.skipif(shutil.which("git-cliff") is None, reason="git-cliff is not installed")


@pytest.fixture
def repo(tmp_path: Path):
    plugin = tmp_path / "cache" / "zae"
    shutil.copytree(REPO / "plugins" / "zae" / "scripts", plugin / "scripts")
    shutil.copy(REPO / "plugins" / "zae" / "cliff.toml", plugin / "cliff.toml")
    root = tmp_path / "repo"
    root.mkdir()
    git("init", "-q", "-b", "main", cwd=root)
    git("config", "user.email", "test@example.com", cwd=root)
    git("config", "user.name", "Test", cwd=root)

    class Repo:
        path = root

        def commit(self, message: str) -> None:
            git("commit", "-q", "--allow-empty", "-m", message, cwd=root)

        def tag(self, name: str) -> None:
            git("tag", name, cwd=root)

        def changelog(self, *args: str, cwd: Path | None = None):
            return subprocess.run(
                [sys.executable, str(plugin / "scripts" / "changelog"), *args],
                cwd=cwd or root, capture_output=True, text=True,
            )

    return Repo()


def test_entries_are_grouped_by_type_with_the_first_paragraph_of_the_body(repo):
    repo.commit("fix(cli): The report exits 0 on an empty month (#7)\n\nCloses #6\n\nAn empty month printed a stack trace.\nNow it prints nothing.\n\nEvidence: 4 tests.\n\nCo-authored-by: A <a@example.com>")
    repo.commit("feat(report): The report can be written as a CSV file (#8)\n\nBookkeepers hand the file to the accountant.")
    repo.commit("wip")
    done = repo.changelog()
    assert done.returncode == 0, done.stderr
    out = done.stdout
    assert out.splitlines()[0] == "## Unreleased"
    assert out.index("### Features") < out.index("### Fixes")
    assert "- **report**: The report can be written as a CSV file (#8)\n  Bookkeepers hand the file to the accountant." in out
    assert "- **cli**: The report exits 0 on an empty month (#7)\n  An empty month printed a stack trace. Now it prints nothing." in out
    for left_out in ("Closes", "Evidence", "Co-authored", "wip"):
        assert left_out not in out


def test_a_body_that_is_a_list_of_commits_gives_no_summary(repo):
    repo.commit("feat(a): One thing is true (#1)\n\n* feat(a): One thing\n\n* fix(a): Another")
    repo.commit("chore(b): Nothing to say")
    out = repo.changelog().stdout
    assert "- **a**: One thing is true (#1)\n" in out and "* feat" not in out
    assert "### Chores" in out and "- **b**: Nothing to say" in out


def test_a_change_a_reader_must_act_on_is_marked(repo):
    repo.commit("feat(api)!: The token is read from the header")
    assert "- **Needs action.** **api**: The token is read from the header" in repo.changelog().stdout


def test_without_a_range_it_reports_what_merged_since_the_last_tag(repo):
    repo.commit("feat(a): Old thing")
    repo.tag("v1.0.0")
    repo.commit("fix(a): New thing")
    out = repo.changelog().stdout
    assert "New thing" in out and "Old thing" not in out
    out = repo.changelog("--tag", "v1.1.0").stdout
    assert out.startswith("## 1.1.0 (") and "New thing" in out


def test_a_range_is_passed_through(repo):
    repo.commit("feat(a): First")
    repo.commit("feat(a): Second")
    repo.commit("feat(a): Third")
    out = repo.changelog("HEAD~2..HEAD~1").stdout
    assert "Second" in out and "First" not in out and "Third" not in out


def test_the_repos_own_cliff_toml_wins_from_any_folder(repo):
    (repo.path / "cliff.toml").write_text('[changelog]\nbody = "OWN {{ commits | length }}"\n')
    repo.commit("feat(a): First")
    sub = repo.path / "src"
    sub.mkdir()
    assert repo.changelog(cwd=sub).stdout.strip() == "OWN 1"


def test_nothing_is_written_to_the_repo(repo):
    repo.commit("feat(a): First")
    repo.changelog()
    assert git("status", "--porcelain", cwd=repo.path) == ""


def test_outside_a_repo_it_says_so(repo, tmp_path):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    done = repo.changelog(cwd=elsewhere)
    assert done.returncode != 0 and "changelog: git rev-parse" in done.stderr
