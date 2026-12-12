import json
from pathlib import Path

from conftest import load_script


def skill(plugins: Path, plugin: str, name: str, text: str) -> Path:
    path = plugins / plugin / "skills" / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\nname: {name}\ndescription: A test skill for the lint.\n---\n\n{text}\n")
    return path


def pin(plugins: Path, *dests: str) -> None:
    lock = plugins / "zae" / "vendored.json"
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.write_text(json.dumps({"components": {d: {} for d in dests}}))


def test_plugin_path_in_skill_is_an_error(tmp_path):
    path = skill(tmp_path, "zae", "a", "Run `.claude/plugins/foresight/scripts/x.py`.")
    errors, _ = load_script("lint-skills").lint(tmp_path)
    assert len(errors) == 1 and str(path) in errors[0]


def test_parents_index_in_script_is_an_error(tmp_path):
    script = tmp_path / "zae" / "scripts" / "x.py"
    script.parent.mkdir(parents=True)
    script.write_text("from pathlib import Path\nROOT = Path(__file__).parents[4]\n")
    errors, _ = load_script("lint-skills").lint(tmp_path)
    assert len(errors) == 1 and str(script) in errors[0]


def test_conflict_markers_are_an_error(tmp_path):
    path = skill(tmp_path, "zae", "a", "<<<<<<< ours\nmine\n=======\ntheirs\n>>>>>>> theirs")
    errors, _ = load_script("lint-skills").lint(tmp_path)
    assert errors and all(str(path) in e for e in errors)


def test_unknown_skill_reference_in_fork_is_an_error(tmp_path):
    pin(tmp_path)
    skill(tmp_path, "zae", "a", "Then run `/zae:nope`.")
    errors, _ = load_script("lint-skills").lint(tmp_path)
    assert len(errors) == 1 and "nope" in errors[0]


def test_known_and_builtin_references_are_fine(tmp_path):
    pin(tmp_path)
    skill(tmp_path, "zae", "a", "Use `/a`, then the `a` skill, then `/compact`.")
    errors, _ = load_script("lint-skills").lint(tmp_path)
    assert errors == []


def test_unknown_reference_in_pinned_skill_is_ignored(tmp_path):
    pin(tmp_path, "skills/a")
    skill(tmp_path, "zae", "a", "Then run `/zae:nope` and the `ghost` skill.")
    errors, _ = load_script("lint-skills").lint(tmp_path)
    assert errors == []


def test_long_skill_is_a_warning(tmp_path):
    skill(tmp_path, "zae", "a", "\n".join(["line"] * 201))
    errors, warnings = load_script("lint-skills").lint(tmp_path)
    assert errors == [] and len(warnings) == 1
