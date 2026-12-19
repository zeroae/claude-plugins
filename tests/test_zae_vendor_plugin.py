"""The vendoring script serves any plugin of the repo, chosen with --plugin."""
import json
import sys

import pytest

from test_zae_vendor_fork import SKILL


@pytest.fixture
def repo(vendor, upstream, tmp_path, monkeypatch):
    """The script on tmp_path, with skills/s upstream; returns (vendor, upstream)."""
    monkeypatch.setattr(vendor, "ROOT", tmp_path)
    (tmp_path / "plugins" / "other").mkdir()
    upstream.write({"skills/s/SKILL.md": SKILL}, "add s")
    return vendor, upstream


def run(vendor, monkeypatch, *argv):
    monkeypatch.setattr(sys, "argv", ["zae-vendor.py", *argv])
    return vendor.main()


def test_add_to_another_plugin_keeps_its_own_records(repo, tmp_path, monkeypatch, capsys):
    vendor, upstream = repo
    assert run(vendor, monkeypatch, "--plugin", "other", "add", upstream.url, "skills/s") == 0
    other = tmp_path / "plugins" / "other"
    assert (other / "skills/s/SKILL.md").read_text() == SKILL
    assert "skills/s" in json.loads((other / "vendored.json").read_text())["components"]
    assert any((other / "licenses").iterdir())
    assert json.loads((tmp_path / "plugins/zae/vendored.json").read_text())["components"] == {}
    assert "/other:s" in capsys.readouterr().out


def test_fork_in_another_plugin(repo, tmp_path, monkeypatch):
    vendor, upstream = repo
    run(vendor, monkeypatch, "--plugin", "other", "add", upstream.url, "skills/s")
    assert run(vendor, monkeypatch, "--plugin", "other", "fork", "skills/s") == 0
    assert "skills/s" in json.loads((tmp_path / "plugins/other/forked.json").read_text())["components"]
    assert not (tmp_path / "plugins/zae/forked.json").exists()


def test_the_default_plugin_is_zae(repo, tmp_path, monkeypatch):
    vendor, upstream = repo
    assert run(vendor, monkeypatch, "add", upstream.url, "skills/s") == 0
    assert (tmp_path / "plugins/zae/skills/s/SKILL.md").is_file()


def test_check_without_a_plugin_covers_every_plugin_with_records(repo, tmp_path, monkeypatch, capsys):
    vendor, upstream = repo
    run(vendor, monkeypatch, "--plugin", "other", "add", upstream.url, "skills/s")
    (tmp_path / "plugins" / "plain").mkdir()
    capsys.readouterr()
    assert run(vendor, monkeypatch, "check") == 0
    out = capsys.readouterr().out
    assert "other: ok" in out and "zae: ok" in out and "plain" not in out

    (tmp_path / "plugins/other/skills/s/SKILL.md").write_text("changed\n")
    assert run(vendor, monkeypatch, "check") == 1
    out = capsys.readouterr().out
    assert "FAIL other: skills/s" in out and "--plugin other update skills/s" in out
    assert run(vendor, monkeypatch, "--plugin", "zae", "check") == 0


def test_a_plugin_that_does_not_exist_is_refused(repo, monkeypatch):
    vendor, upstream = repo
    with pytest.raises(SystemExit):
        run(vendor, monkeypatch, "--plugin", "nope", "check")
