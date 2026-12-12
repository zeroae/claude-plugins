#!/usr/bin/env python3
"""zae's SessionStart hook: tells the session where its issue tracker, triage
labels, domain docs and conventions are described.

Matt Pocock's skills expect that to "have been provided to you", which
`setup-matt-pocock-skills` otherwise writes into each repo. This prints the
same block, pointing at the plugin's own references, so no repo needs setup.
A repo that has its own `docs/agents/<file>` gets that file instead. In a repo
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
BLOCK = """## Agent skills (zae)

### Issue tracker

GitHub issues, through `gh`. See `{issue-tracker.md}`.

### Triage labels

`triage:` labels. See `{triage-labels.md}`.

### Domain docs

Single context: `GLOSSARY.md` at the repo root, ADRs in `docs/adr/`. See `{domain.md}`.

### Conventions

Commit and pull request titles, merging, labels and issue types. See `{conventions.md}`.
"""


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


def context(repo: Path | None, plugin_root: Path) -> str:
    if repo is not None and foresight_enabled(repo):
        return ""
    paths = {}
    for name in (*OVERRIDABLE, "conventions.md"):
        own = repo / "docs" / "agents" / name if repo is not None and name in OVERRIDABLE else None
        paths[name] = str(own if own is not None and own.is_file() else plugin_root / "references" / name)
    text = BLOCK
    for name, path in paths.items():
        text = text.replace("{" + name + "}", path)
    return text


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
