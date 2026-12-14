#!/usr/bin/env python3
"""zae's SessionStart hook: tells the session where its issue tracker, triage
labels, domain docs and conventions are described.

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
    parts = ["## Agent skills (zae)"]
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
