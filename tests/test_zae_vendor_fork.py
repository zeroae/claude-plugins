import json

import pytest

SKILL = "---\nname: s\ndescription: A skill used by the tests.\n---\n\nline 1\nline 2\nline 3\nline 4\nline 5\n"


@pytest.fixture
def pinned(vendor, upstream):
    """skills/s pinned from upstream; returns (vendor, upstream, the pinned sha)."""
    sha = upstream.write({"skills/s/SKILL.md": SKILL}, "add s")
    assert vendor.add(upstream.url, "skills/s", None, None, False) == 0
    return vendor, upstream, sha


def test_fork_moves_the_record(pinned):
    vendor, upstream, sha = pinned
    before = (vendor.PLUGIN / "skills/s/SKILL.md").read_text()
    assert vendor.fork("skills/s") == 0
    assert "skills/s" not in json.loads(vendor.LOCK.read_text())["components"]
    rec = json.loads(vendor.FORKS.read_text())["components"]["skills/s"]
    assert rec["upstream"] == upstream.url
    assert rec["path"] == "skills/s"
    assert rec["ref"] == sha
    assert rec["license"] == "MIT"
    assert (vendor.PLUGIN / rec["license_file"]).is_file()
    assert rec["forked_on"]
    assert (vendor.PLUGIN / "skills/s/SKILL.md").read_text() == before


def test_fork_refuses_unknown_and_twice(pinned):
    vendor, _, _ = pinned
    with pytest.raises(SystemExit):
        vendor.fork("skills/none")
    vendor.fork("skills/s")
    with pytest.raises(SystemExit):
        vendor.fork("skills/s")


def test_update_refuses_a_fork(pinned, capsys):
    vendor, _, _ = pinned
    vendor.fork("skills/s")
    skill = vendor.PLUGIN / "skills/s/SKILL.md"
    skill.write_text(skill.read_text() + "our edit\n")
    with pytest.raises(SystemExit):
        vendor.update("skills/s", None, False)
    assert "merge" in capsys.readouterr().err
    assert "our edit" in skill.read_text()


def test_check_counts_forks_apart(pinned, capsys):
    vendor, _, _ = pinned
    vendor.fork("skills/s")
    skill = vendor.PLUGIN / "skills/s/SKILL.md"
    skill.write_text(skill.read_text() + "our edit\n")
    capsys.readouterr()
    assert vendor.check() == 0
    out = capsys.readouterr().out
    assert "1 forked" in out and "0 of our own" in out


def test_check_fails_on_fork_missing_license(pinned):
    vendor, _, _ = pinned
    vendor.fork("skills/s")
    rec = json.loads(vendor.FORKS.read_text())["components"]["skills/s"]
    (vendor.PLUGIN / rec["license_file"]).unlink()
    assert vendor.check() == 1


def test_remove_keeps_a_license_a_fork_uses(vendor, upstream):
    upstream.write({"skills/s/SKILL.md": SKILL, "skills/t/SKILL.md": SKILL.replace("name: s", "name: t")}, "add s, t")
    vendor.add(upstream.url, "skills/s", None, None, False)
    vendor.add(upstream.url, "skills/t", None, None, False)
    vendor.fork("skills/s")
    vendor.remove("skills/t")
    rec = json.loads(vendor.FORKS.read_text())["components"]["skills/s"]
    assert (vendor.PLUGIN / rec["license_file"]).is_file()
    assert vendor.check() == 0
