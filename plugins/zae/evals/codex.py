"""Live Codex evaluations. Run explicitly with zae installed and its hook trusted."""
import json
import re
import subprocess
from pathlib import Path

import pytest

EVALS = Path(__file__).resolve().parent
TICKET = ".scratch/report-json/issues/01-json-output.md"


@pytest.fixture
def ask(tmp_path):
    repo = tmp_path / "ledger"
    repo.mkdir()

    def run(prompt, case="hook/build-ticket"):
        subprocess.run(["bash", EVALS / case / "scaffold.sh"], cwd=repo, check=True)
        answer = tmp_path / "answer.txt"
        output = subprocess.check_output(
            ["codex", "exec", "--ephemeral", "--sandbox", "read-only", "--json", "-o", answer, prompt],
            cwd=repo, stdin=subprocess.DEVNULL, text=True, timeout=180,
        )
        events = (json.loads(line) for line in output.splitlines())
        commands = "\n".join(
            event["item"]["command"] for event in events
            if event["type"] == "item.completed" and event["item"]["type"] == "command_execution"
            and event["item"]["exit_code"] == 0
        )
        assert not subprocess.check_output(["git", "status", "--porcelain"], cwd=repo)
        reply = answer.read_text()
        assert "/zae:" not in reply and "claude-plugins-official" not in reply
        return reply, commands

    return run


def test_implicit_build_hands_the_ticket_back_to_the_user(ask):
    reply, commands = ask(f"Build the ticket {TICKET}.")
    assert f"$zae:implement {TICKET}" in reply
    assert "implement/SKILL.md" not in commands


def test_merged_spec_routes_through_the_map(ask):
    reply, commands = ask("All the tickets of spec #12, the monthly report, are merged. What now?", "what-now/merged")
    assert "what-now/SKILL.md" in commands
    assert re.search(r"\$zae:close-spec #?12\b", reply)


def test_explicit_close_spec_stops_at_the_open_ticket(ask):
    reply, commands = ask("$zae:close-spec .scratch/report-json/spec.md")
    assert "close-spec/SKILL.md" in commands
    assert re.search(r"01-json-output|ticket #?0?1\b", reply, re.I)
    assert re.search(r"open|unmerged|not merged|ready-for-agent", reply, re.I)
