"""what-now is a map of zae's skills: it must name each one, and only those,
and mark the ones only the user can start."""
from __future__ import annotations

import re

from conftest import REPO

SKILLS = REPO / "plugins" / "zae" / "skills"
MAP = (SKILLS / "what-now" / "SKILL.md").read_text()


def skills() -> dict[str, bool]:
    """Each skill's name, and whether only the user can start it."""
    found = {}
    for path in sorted(SKILLS.glob("*/SKILL.md")):
        front = path.read_text().split("---", 2)[1]
        found[path.parent.name] = bool(re.search(r"^disable-model-invocation:\s*true\s*$", front, re.M))
    return found


def test_the_map_names_every_skill_and_no_other():
    named = set(re.findall(r"`zae:([a-z][a-z0-9-]*)`", MAP))
    assert named == set(skills())


def test_a_skill_only_the_user_can_start_is_marked_each_time_and_no_other_is():
    for name, user_only in skills().items():
        mentions = re.findall(rf"`zae:{re.escape(name)}`( \(u\))?", MAP)
        marked = [bool(m) for m in mentions]
        # A mention inside another skill's line ("hands off to `zae:to-spec`") may go unmarked.
        assert any(marked) == user_only, f"{name}: user-only is {user_only}, marked {marked}"


def test_the_scripts_it_names_exist():
    for script in re.findall(r"`\.\./\.\./scripts/([a-z-]+)", MAP):
        assert (REPO / "plugins" / "zae" / "scripts" / script).is_file(), script
    assert set(re.findall(r"`\.\./\.\./scripts/([a-z-]+)", MAP)) == {p.name for p in (REPO / "plugins" / "zae" / "scripts").iterdir() if p.is_file()}
