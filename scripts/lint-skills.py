#!/usr/bin/env python3
"""Lint the plugins for mistakes `claude plugin validate` does not catch.

  lint-skills.py [plugins_dir]     (default: plugins)

Errors (exit 1):
  - a `.claude/plugins/` path in a skill: it only works where the plugin sits
    inside one repo, never from the plugin cache
  - `parents[` in a plugin's Python script: a script finds the repo from the
    current directory, not by counting folders up from itself
  - a merge conflict marker in any plugin file
  - in zae's forks and own skills (not its pinned copies, which are upstream's
    text): a reference to a skill zae does not have
Warnings:
  - a SKILL.md over 200 lines, which the model may not read in full
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

LONG = 200
# Claude Code's own slash commands, which a skill may name.
BUILTINS = {"compact", "clear", "help", "init", "config", "model", "context", "review", "loop", "schedule"}
MARKER = re.compile(r"^(<{7} |>{7} |={7}$)", re.M)
# `/name`, `/zae:name`, or "the `name` skill"
REFERENCE = re.compile(r"`/(?:zae:)?([a-z][a-z0-9-]*)`|the `([a-z][a-z0-9-]*)` skill")


def text_files(root: Path):
    for path in sorted(root.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            try:
                yield path, path.read_text()
            except (UnicodeDecodeError, OSError):
                continue


def pinned(plugin: Path) -> set[str]:
    lock = plugin / "vendored.json"
    if not lock.is_file():
        return set()
    return set(json.loads(lock.read_text()).get("components", {}))


def lint(plugins_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    for path, text in text_files(plugins_dir):
        rel = path.relative_to(plugins_dir).parts
        if len(rel) > 2 and rel[1] == "skills" and ".claude/plugins/" in text:
            errors.append(f"{path}: names a `.claude/plugins/` path; name the file relative to the skill's own folder")
        if path.suffix == ".py" and "parents[" in text:
            errors.append(f"{path}: uses `parents[`; find the repo with `git rev-parse --show-toplevel`")
        if MARKER.search(text):
            errors.append(f"{path}: has a merge conflict marker")
        if path.name == "SKILL.md" and text.count("\n") > LONG:
            warnings.append(f"{path}: {text.count(chr(10))} lines; over {LONG} the model may not read it all")

    zae = plugins_dir / "zae"
    skills = zae / "skills"
    if skills.is_dir():
        have = {p.name for p in skills.iterdir() if p.is_dir()}
        for folder in sorted(p for p in skills.iterdir() if p.is_dir()):
            if f"skills/{folder.name}" in pinned(zae):
                continue
            for path, text in text_files(folder):
                for m in REFERENCE.finditer(text):
                    name = m.group(1) or m.group(2)
                    if name not in have and name not in BUILTINS:
                        errors.append(f"{path}: names the skill `{name}`, which zae does not have")
    return errors, warnings


def main() -> int:
    plugins_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "plugins")
    errors, warnings = lint(plugins_dir)
    for w in warnings:
        print(f"WARN {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"lint: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
