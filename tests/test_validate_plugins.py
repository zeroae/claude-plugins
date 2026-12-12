import json
import subprocess
from pathlib import Path

from conftest import REPO


def test_description_with_apostrophe_validates(tmp_path: Path):
    plugin = tmp_path / "plugins" / "p"
    (plugin / ".claude-plugin").mkdir(parents=True)
    (plugin / ".claude-plugin" / "plugin.json").write_text(json.dumps({"name": "p", "version": "0.1.0", "skills": "./skills/"}))
    (plugin / "README.md").write_text("# p\n")
    skill = plugin / "skills" / "s" / "SKILL.md"
    skill.parent.mkdir(parents=True)
    skill.write_text("---\nname: s\ndescription: Use when the user's request needs this skill to run.\n---\n\nBody.\n")
    (tmp_path / ".claude-plugin").mkdir()
    (tmp_path / ".claude-plugin" / "marketplace.json").write_text(json.dumps({"plugins": [{"name": "p"}]}))
    run = subprocess.run(
        [str(REPO / "scripts" / "validate-plugins.sh"), "plugins"],
        cwd=tmp_path, capture_output=True, text=True, timeout=120, env={"PATH": "/usr/bin:/bin", "CI": "1"},
    )
    assert "xargs" not in run.stderr + run.stdout
    assert run.returncode == 0, run.stdout + run.stderr
