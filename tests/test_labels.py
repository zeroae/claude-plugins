"""labels, run the way an installed plugin runs it: from a copy of the plugin
outside any repo, inside a temporary repo, with a stand-in `gh` on PATH."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from conftest import REPO, git

FAKE_GH = '''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
state = Path(os.environ["FAKE_GH_STATE"])
args = sys.argv[1:]
with open(state / "calls.log", "a") as log:
    log.write(json.dumps(args) + "\\n")
data = json.loads((state / "data.json").read_text())
if data.get("fail"):
    sys.stderr.write("HTTP 404: Not Found\\n")
    sys.exit(1)
if args[:2] == ["label", "list"]:
    print(json.dumps([{"name": n} for n in data["have"]]))
'''

SHARED = [l["name"] for l in json.loads((REPO / "plugins" / "zae" / "labels.json").read_text())["labels"]]


@pytest.fixture
def run(tmp_path: Path):
    plugin = tmp_path / "cache" / "zae"
    shutil.copytree(REPO / "plugins" / "zae" / "scripts", plugin / "scripts")
    shutil.copy(REPO / "plugins" / "zae" / "labels.json", plugin / "labels.json")
    repo = tmp_path / "repo"
    repo.mkdir()
    git("init", "-q", cwd=repo)
    state = tmp_path / "state"
    state.mkdir()
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    fake = bin_dir / "gh"
    fake.write_text(FAKE_GH)
    fake.chmod(0o755)

    def _run(*args: str, have=(), own=None, fail=False, cwd=None):
        (state / "data.json").write_text(json.dumps({"have": list(have), "fail": fail}))
        (state / "calls.log").write_text("")
        if own is not None:
            (repo / "docs" / "agents").mkdir(parents=True, exist_ok=True)
            (repo / "docs" / "agents" / "labels.json").write_text(own if isinstance(own, str) else json.dumps(own))
        env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "FAKE_GH_STATE": str(state)}
        done = subprocess.run(
            [sys.executable, str(plugin / "scripts" / "labels"), *args],
            cwd=cwd or repo, env=env, capture_output=True, text=True,
        )
        calls = [json.loads(line) for line in (state / "calls.log").read_text().splitlines()]
        return done, calls

    run_ = _run
    run_.repo = repo
    return run_


def test_shared_labels_are_family_value_with_a_colour_and_a_description():
    labels = json.loads((REPO / "plugins" / "zae" / "labels.json").read_text())["labels"]
    assert len({l["name"] for l in labels}) == len(labels)
    for label in labels:
        family, _, value = label["name"].partition(":")
        assert family in ("triage", "wayfinder", "origin") and value
        assert len(label["color"]) == 6 and int(label["color"], 16) >= 0
        assert label["description"] and len(label["description"]) <= 100


def test_an_empty_repo_is_shown_every_shared_label_and_nothing_is_changed(run):
    done, calls = run()
    assert done.returncode == 0, done.stderr
    assert [line for line in done.stdout.splitlines() if line.startswith("create: ")] == [f"create: {n}" for n in SHARED]
    assert "--apply" in done.stdout.splitlines()[-1]
    assert [c[:2] for c in calls] == [["label", "list"]]


def test_apply_creates_only_what_is_missing(run):
    have = [n for n in SHARED if n != "triage:parked"]
    done, calls = run("--apply", have=have)
    assert done.returncode == 0, done.stderr
    assert done.stdout.splitlines() == ["created: triage:parked"]
    assert len(calls) == 2
    assert calls[1][:3] == ["label", "create", "triage:parked"]
    assert "--color" in calls[1] and "--description" in calls[1]


def test_apply_renames_an_old_name_in_place(run):
    have = [n for n in SHARED if n != "triage:needs-triage"] + ["Needs-Triage", "bug"]
    done, calls = run("--apply", have=have)
    assert done.stdout.splitlines() == ["renamed: Needs-Triage -> triage:needs-triage"]
    assert calls[1][:5] == ["label", "edit", "Needs-Triage", "--name", "triage:needs-triage"]
    assert not any(c[:2] == ["label", "delete"] for c in calls)


def test_a_label_the_repo_has_is_left_alone_even_beside_its_old_name(run):
    done, calls = run("--apply", have=SHARED + ["wontfix"])
    assert done.stdout.splitlines() == ["labels: nothing missing"]
    assert len(calls) == 1


def test_the_repos_own_labels_are_added_from_any_folder_of_the_repo(run):
    own = {"labels": [{"name": "area:cli", "description": "The command line"}, {"name": "triage:parked"}]}
    sub = run.repo / "src"
    sub.mkdir()
    done, calls = run("--apply", have=SHARED, own=own, cwd=sub)
    assert done.stdout.splitlines() == ["created: area:cli"]
    assert calls[1] == ["label", "create", "area:cli", "--color", "ededed", "--description", "The command line"]


def test_a_broken_repo_file_stops_before_any_change(run):
    done, calls = run("--apply", own="{not json")
    assert done.returncode != 0
    assert "docs/agents/labels.json" in done.stderr
    assert not any(c[:2] in (["label", "create"], ["label", "edit"]) for c in calls)


def test_a_failing_gh_is_reported(run):
    done, _ = run(fail=True)
    assert done.returncode != 0
    assert "gh label list" in done.stderr


def test_a_repo_with_its_own_triage_labels_keeps_them(run):
    (run.repo / "docs" / "agents").mkdir(parents=True, exist_ok=True)
    (run.repo / "docs" / "agents" / "triage-labels.md").write_text("# Triage Labels\n")
    done, calls = run("--apply", have=["needs-triage", "wontfix", "bug"])
    assert done.returncode == 0, done.stderr
    lines = done.stdout.splitlines()
    assert "triage-labels.md" in lines[0]
    assert lines[1:] == [f"created: {n}" for n in SHARED if not n.startswith("triage:")]
    assert not any(c[:2] == ["label", "edit"] for c in calls)
    assert not any("triage:" in " ".join(c) for c in calls)
