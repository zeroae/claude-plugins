import pytest

from test_zae_vendor_fork import SKILL


@pytest.fixture
def forked(vendor, upstream):
    upstream.write({"skills/s/SKILL.md": SKILL, "other.md": "other\n"}, "add s")
    vendor.add(upstream.url, "skills/s", None, None, False)
    vendor.fork("skills/s")
    return vendor, upstream


def test_status_lists_commits_touching_the_fork(forked, capsys):
    vendor, upstream = forked
    upstream.write({"skills/s/SKILL.md": SKILL + "more\n"}, "touch s")
    upstream.write({"other.md": "changed\n"}, "touch other")
    capsys.readouterr()
    assert vendor.status() == 2
    out = capsys.readouterr().out
    assert "skills/s" in out and "touch s" in out
    assert "touch other" not in out


def test_status_quiet_fork_is_current(forked, capsys):
    vendor, _ = forked
    capsys.readouterr()
    assert vendor.status() == 0
    out = capsys.readouterr().out
    assert "skills/s" in out and "up to date" in out


def test_status_fork_path_gone(forked, capsys):
    vendor, upstream = forked
    upstream.write({"skills/s/SKILL.md": None}, "drop s")
    capsys.readouterr()
    assert vendor.status() == 2
    assert "gone" in capsys.readouterr().out
