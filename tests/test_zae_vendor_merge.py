import json
import subprocess

import pytest

from conftest import load_script
from test_zae_vendor_fork import SKILL


@pytest.fixture
def forked(vendor, upstream):
    upstream.write({"skills/s/SKILL.md": SKILL}, "add s")
    vendor.add(upstream.url, "skills/s", None, None, False)
    vendor.fork("skills/s")
    return vendor, upstream, vendor.PLUGIN / "skills/s/SKILL.md"


def record(vendor) -> dict:
    return json.loads(vendor.FORKS.read_text())["components"]["skills/s"]


def test_merge_clean(forked):
    vendor, upstream, ours = forked
    ours.write_text(ours.read_text().replace("line 1", "line 1, ours"))
    sha = upstream.write({"skills/s/SKILL.md": SKILL.replace("line 5", "line 5, theirs")}, "upstream edit")
    assert vendor.merge("skills/s") == 0
    text = ours.read_text()
    assert "line 1, ours" in text and "line 5, theirs" in text
    assert record(vendor)["ref"] == sha
    assert record(vendor)["merged_on"]


def test_merge_conflict_writes_markers(forked, tmp_path):
    vendor, upstream, ours = forked
    ours.write_text(ours.read_text().replace("line 1", "line 1, ours"))
    sha = upstream.write({"skills/s/SKILL.md": SKILL.replace("line 1", "line 1, theirs")}, "upstream edit")
    assert vendor.merge("skills/s") == 1
    assert "<<<<<<<" in ours.read_text()
    assert record(vendor)["ref"] == sha
    errors, _ = load_script("lint-skills").lint(tmp_path / "plugins")
    assert any(str(ours) in e for e in errors)


def test_merge_upstream_adds_file(forked):
    vendor, upstream, _ = forked
    upstream.write({"skills/s/extra.md": "extra\n"}, "add extra")
    assert vendor.merge("skills/s") == 0
    assert (vendor.PLUGIN / "skills/s/extra.md").read_text() == "extra\n"


def test_merge_upstream_deletes_edited_file(forked, capsys):
    vendor, upstream, ours = forked
    ours.write_text(ours.read_text() + "our edit\n")
    upstream.write({"skills/s/SKILL.md": None, "skills/s/keep.md": "k\n"}, "drop SKILL.md")
    capsys.readouterr()
    assert vendor.merge("skills/s") == 1
    assert "our edit" in ours.read_text()
    assert "SKILL.md" in capsys.readouterr().out


def test_merge_upstream_deletes_untouched_file(forked):
    vendor, upstream, _ = forked
    upstream.write({"skills/s/extra.md": "extra\n"}, "add extra")
    vendor.merge("skills/s")
    upstream.write({"skills/s/extra.md": None}, "drop extra")
    assert vendor.merge("skills/s") == 0
    assert not (vendor.PLUGIN / "skills/s/extra.md").exists()


def test_merge_nothing_new(forked, capsys):
    vendor, _, ours = forked
    before = ours.read_text()
    capsys.readouterr()
    assert vendor.merge("skills/s") == 0
    assert "nothing" in capsys.readouterr().out.lower()
    assert ours.read_text() == before


def test_merge_refuses_a_pinned_component(vendor, upstream):
    upstream.write({"skills/p/SKILL.md": SKILL}, "add p")
    vendor.add(upstream.url, "skills/p", None, None, False)
    with pytest.raises(SystemExit):
        vendor.merge("skills/p")


def test_merge_keeps_files_byte_for_byte(forked):
    vendor, upstream, _ = forked
    odd = "\n  leading blank line and indent\nno final newline"
    upstream.write({"skills/s/odd.md": odd}, "add odd")
    vendor.merge("skills/s")
    assert (vendor.PLUGIN / "skills/s/odd.md").read_text() == odd
    upstream.write({"skills/s/odd.md": None}, "drop odd")
    assert vendor.merge("skills/s") == 0
    assert not (vendor.PLUGIN / "skills/s/odd.md").exists()


def test_merge_upstream_renames_edited_file(forked, capsys):
    vendor, upstream, _ = forked
    body = "".join(f"reference line {i}\n" for i in range(20))
    upstream.write({"skills/s/a.md": body}, "add a")
    vendor.merge("skills/s")
    a = vendor.PLUGIN / "skills/s/a.md"
    a.write_text(a.read_text() + "our edit\n")
    subprocess.run(["git", "mv", "skills/s/a.md", "skills/s/b.md"], cwd=upstream.root, check=True)
    upstream.write({}, "rename a to b")
    capsys.readouterr()
    assert vendor.merge("skills/s") == 1
    out = capsys.readouterr().out
    assert "conflict" in out and "a.md" in out
    assert "our edit" in a.read_text()
    assert (vendor.PLUGIN / "skills/s/b.md").is_file()
