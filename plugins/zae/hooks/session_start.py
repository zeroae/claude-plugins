#!/usr/bin/env python3
"""zae's SessionStart hook: lists zae's skills with the rule to check them
before acting, and tells the session where its issue tracker, triage labels,
domain docs and conventions are described.

The skill list is grouped by stage. A skill only the user can start is marked
(u), read from its own frontmatter, and a skill whose folder is missing is
left out.

Matt Pocock's skills expect that to "have been provided to you", which
`setup-matt-pocock-skills` otherwise writes into each repo. This prints the
same block, pointing at the plugin's own references, so no repo needs setup.
A repo that has its own `docs/agents/<file>` gets that file instead, summed up
by the file's own first heading, never by zae's default line. In a repo
whose settings enable foresight it prints nothing: foresight leads there.

Nothing here may fail a session: any error reads as "not a repo" or "no
settings", and the hook exits 0.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

TIMEOUT_S = 5
OVERRIDABLE = ("issue-tracker.md", "triage-labels.md", "domain.md")
# Each section: its title, the reference file, and zae's own one-line summary.
SECTIONS = (
    ("Issue tracker", "issue-tracker.md", "GitHub issues, through `gh`."),
    ("Triage labels", "triage-labels.md", "`triage:` labels."),
    ("Domain docs", "domain.md", "Single context: `GLOSSARY.md` at the repo root, ADRs in `docs/adr/`."),
    ("Conventions", "conventions.md", "Commit and pull request titles, merging, release notes, labels and issue types."),
)

# Each stage's skills, in the order of the flow, each with a one-line summary.
STAGES = (
    ("Plan", (
        ("wayfinder", "chart a foggy, many-session effort as a map of decision tickets"),
        ("grill-with-docs", "sharpen an idea by interview, recording the glossary and ADRs"),
        ("grilling", "the interview itself, with no paper trail"),
        ("prototype", "throwaway code that answers one design question"),
        ("research", "read primary sources into a cited note"),
        ("to-spec", "turn the conversation or a finished map into specs"),
        ("to-tickets", "split a spec into tickets with blocking links"),
        ("triage", "sort and place issues someone else opened"),
    )),
    ("Build", (
        ("implement", "one ticket, built and reviewed"),
        ("implement-spec", "a spec's tickets to one pull request"),
        ("tdd", "one red-green slice at a time"),
        ("diagnosing-bugs", "a hard bug, with a tight feedback loop first"),
        ("codebase-design", "the deep-module vocabulary"),
        ("domain-modeling", "the glossary and ADRs"),
    )),
    ("Review and ship", (
        ("review", "review a branch, sized to the change"),
        ("council", "a review by three models of different providers"),
        ("receiving-code-review", "give each review finding one outcome"),
        ("pr", "a pull request's title and body"),
        ("babysit-pr", "watch a pull request through CI and review bots"),
        ("leaving-pr-comments", "format a comment posted on GitHub"),
        ("close-spec", "check a built spec's stories in the real app, and close it on sign-off"),
    )),
    ("Helpers", (
        ("what-now", "which skill fits"),
        ("handoff", "a portable note for another session"),
        ("wait-what", "re-pitch a message that did not land"),
        ("wizard", "a script for steps only a human can take"),
        ("writing-for-agents", "writing skills and agent documents"),
        ("unslop", "cut AI tells from any writing"),
    )),
)
RULE = (
    "Before you act on a request (a reply, a question back, a file read), check whether a skill below fits it. "
    "If one might, call the Skill tool with its full `zae:` name and follow it; it overrides your habits, and "
    "the user's own instructions override it. Never follow a skill from memory: the copy you remember has drifted.\n\n"
    'Not sure which fits? Call the Skill tool with "zae:what-now", the map of the flow. (u) marks a skill only '
    "the user can start, by typing its slash command. When one fits the request, do not do its work by your own "
    "habits: tell the user the command to type, with its argument, and stop."
)


def user_only(skill_file: Path) -> bool | None:
    """Whether only the user can start the skill; None when it cannot be read."""
    try:
        front = skill_file.read_text().split("---", 2)[1]
    except (OSError, UnicodeDecodeError, IndexError):
        return None
    return any(line.replace(" ", "") == "disable-model-invocation:true" for line in front.splitlines())


def skill_list(plugin_root: Path) -> str:
    parts = ["# zae: skills first", RULE]
    for stage, skills in STAGES:
        lines = []
        for name, summary in skills:
            mark = user_only(plugin_root / "skills" / name / "SKILL.md")
            if mark is not None:
                lines.append(f"- `zae:{name}`{' (u)' if mark else ''}: {summary}")
        if lines:
            parts.append(stage + "\n" + "\n".join(lines))
    return "\n\n".join(parts)


def repo_root() -> Path | None:
    try:
        run = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, timeout=TIMEOUT_S
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return Path(run.stdout.strip()) if run.returncode == 0 and run.stdout.strip() else None


def foresight_enabled(repo: Path) -> bool:
    try:
        settings = json.loads((repo / ".claude" / "settings.json").read_text())
        plugins = settings.get("enabledPlugins") or {}
        return any(name.startswith("foresight@") and on for name, on in plugins.items())
    except (OSError, ValueError, AttributeError):
        return False


def first_heading(path: Path) -> str:
    try:
        for line in path.read_text().splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    except (OSError, UnicodeDecodeError):
        pass
    return ""


def context(repo: Path | None, plugin_root: Path) -> str:
    if repo is not None and foresight_enabled(repo):
        return ""
    parts = [skill_list(plugin_root), "## Agent skills (zae)"]
    for title, name, summary in SECTIONS:
        own = repo / "docs" / "agents" / name if repo is not None and name in OVERRIDABLE else None
        if own is not None and own.is_file():
            heading = first_heading(own)
            summary, path = (f"This repo's own: {heading}." if heading else "This repo's own."), own
        else:
            path = plugin_root / "references" / name
        parts.append(f"### {title}\n\n{summary} See `{path}`.")
    return "\n\n".join(parts) + "\n"


def main() -> int:
    try:
        root = os.environ.get("CLAUDE_PLUGIN_ROOT")
        plugin_root = Path(root) if root else Path(__file__).resolve().parent.parent
        text = context(repo_root(), plugin_root)
        if text:
            print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
    except Exception:  # a hook must never fail the session
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
