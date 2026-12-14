"""frontier, run the way an installed plugin runs it: from a copy of the plugin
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
    log.write(" ".join(args) + "\\n")
data = json.loads((state / "data.json").read_text())
if data.get("fail"):
    sys.stderr.write("HTTP 404: Not Found\\n")
    sys.exit(1)
if args[:1] == ["api"]:
    path = next(a for a in args[1:] if not a.startswith("-") and a != ".login")
    if path == "user":
        print(data["me"])
    elif path.endswith("/sub_issues"):
        pages = data["pages"]
        print(json.dumps(pages if "--slurp" in args else [i for p in pages for i in p]))
    else:
        number = path.rsplit("/", 1)[1]
        print(json.dumps({"assignees": [{"login": l} for l in data["after_claim"].get(number, [data["me"]])]}))
'''


def issue(number, state="open", assignees=(), blocked_by=0, labels=()):
    return {
        "number": number,
        "title": f"Ticket {number}",
        "html_url": f"https://github.com/o/r/issues/{number}",
        "state": state,
        "assignees": [{"login": a} for a in assignees],
        "labels": [{"name": n} for n in labels],
        "issue_dependencies_summary": {"blocked_by": blocked_by},
    }


@pytest.fixture
def run(tmp_path: Path):
    plugin = tmp_path / "cache" / "zae"
    shutil.copytree(REPO / "plugins" / "zae" / "scripts", plugin / "scripts")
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

    def _run(*args: str, pages, after_claim=None, me="me", fail=False):
        (state / "data.json").write_text(
            json.dumps({"pages": pages, "after_claim": after_claim or {}, "me": me, "fail": fail})
        )
        (state / "calls.log").write_text("")
        env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "FAKE_GH_STATE": str(state)}
        done = subprocess.run(
            [sys.executable, str(plugin / "scripts" / "frontier"), *args],
            cwd=repo, env=env, capture_output=True, text=True,
        )
        calls = (state / "calls.log").read_text().splitlines()
        return done, calls

    return _run


def test_lists_open_unassigned_unblocked_children_in_order(run):
    pages = [[
        issue(13, assignees=["someone"]),
        issue(14, blocked_by=1),
        issue(16, labels=["wayfinder:grilling"]),
        issue(11, state="closed"),
    ], [issue(15)]]
    done, calls = run("12", pages=pages)
    assert done.returncode == 0, done.stderr
    out = json.loads(done.stdout)
    assert [t["number"] for t in out] == [16, 15]
    assert out[0] == {
        "number": 16, "title": "Ticket 16", "url": "https://github.com/o/r/issues/16", "labels": ["wayfinder:grilling"],
    }
    assert len(calls) == 1 and "issues/12/sub_issues" in calls[0]


def test_hash_before_the_number_is_accepted(run):
    done, calls = run("#12", pages=[[issue(15)]])
    assert [t["number"] for t in json.loads(done.stdout)] == [15]
    assert "issues/12/sub_issues" in calls[0]


def test_empty_frontier_prints_an_empty_list(run):
    done, _ = run("12", pages=[[issue(13, assignees=["someone"])]])
    assert done.returncode == 0 and json.loads(done.stdout) == []


def test_claim_assigns_the_first_and_prints_it(run):
    done, calls = run("12", "--claim", pages=[[issue(14, blocked_by=1), issue(15), issue(16)]])
    assert done.returncode == 0, done.stderr
    assert json.loads(done.stdout)["number"] == 15
    assert "issue edit 15 --add-assignee @me" in calls
    assert not any("edit 16" in c for c in calls)
    assert len(calls) == 3


def test_claim_lost_to_a_login_that_sorts_first_moves_to_the_next(run):
    done, calls = run(
        "12", "--claim", pages=[[issue(15), issue(16)]], after_claim={"15": ["alice", "me"]},
    )
    assert json.loads(done.stdout)["number"] == 16
    assert "issue edit 15 --remove-assignee @me" in calls
    assert "issue edit 16 --add-assignee @me" in calls


def test_claim_contested_is_kept_by_the_login_that_sorts_first(run):
    done, calls = run(
        "12", "--claim", pages=[[issue(15), issue(16)]], after_claim={"15": ["me", "zed"]},
    )
    assert json.loads(done.stdout)["number"] == 15
    assert not any("remove-assignee" in c for c in calls)


def test_claim_with_nothing_to_take_prints_null(run):
    done, calls = run("12", "--claim", pages=[[issue(13, assignees=["someone"])]])
    assert done.returncode == 0 and json.loads(done.stdout) is None
    assert "nothing to take" in done.stderr
    assert len(calls) == 1


def test_gh_failure_stops_with_its_message(run):
    done, _ = run("12", pages=[], fail=True)
    assert done.returncode != 0
    assert "HTTP 404" in done.stderr and done.stdout == ""
