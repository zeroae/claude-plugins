"""An Apache-2.0 upstream may ship a NOTICE beside its LICENSE. The license says a copy
has to carry it, so it is copied to licenses/ and recorded like the license is."""
import json

import pytest

from test_zae_vendor_fork import SKILL

NOTICE = "Upstream\nCopyright 2026 Someone\n"


@pytest.fixture
def noticed(vendor, upstream):
    """skills/s pinned from an upstream that has a NOTICE beside its LICENSE."""
    upstream.write({"skills/s/SKILL.md": SKILL, "NOTICE": NOTICE}, "add s and a notice")
    assert vendor.add(upstream.url, "skills/s", None, None, False) == 0
    return vendor, upstream


def record(vendor, dest="skills/s"):
    return json.loads(vendor.LOCK.read_text())["components"][dest]


def test_add_copies_the_notice_beside_the_license(noticed):
    vendor, _ = noticed
    rec = record(vendor)
    assert rec["notice_file"].startswith("licenses/")
    assert rec["notice_file"] != rec["license_file"]
    assert (vendor.PLUGIN / rec["notice_file"]).read_text() == NOTICE
    assert vendor.check() == 0


def test_no_notice_upstream_records_none(vendor, upstream):
    upstream.write({"skills/s/SKILL.md": SKILL}, "add s")
    vendor.add(upstream.url, "skills/s", None, None, False)
    assert "notice_file" not in record(vendor)
    assert [p.name for p in vendor.LICENSES.iterdir()] == [record(vendor)["license_file"].split("/")[1]]


def test_check_fails_when_the_notice_is_gone(noticed, capsys):
    vendor, _ = noticed
    (vendor.PLUGIN / record(vendor)["notice_file"]).unlink()
    assert vendor.check() == 1
    assert "NOTICE" in capsys.readouterr().out


def test_fork_keeps_the_notice(noticed):
    vendor, _ = noticed
    notice_file = record(vendor)["notice_file"]
    vendor.fork("skills/s")
    assert json.loads(vendor.FORKS.read_text())["components"]["skills/s"]["notice_file"] == notice_file
    (vendor.PLUGIN / notice_file).unlink()
    assert vendor.check() == 1


def test_remove_drops_the_notice_only_when_no_component_names_it(noticed):
    vendor, upstream = noticed
    upstream.write({"skills/t/SKILL.md": SKILL.replace("name: s", "name: t")}, "add t")
    vendor.add(upstream.url, "skills/t", None, None, False)
    notice = vendor.PLUGIN / record(vendor)["notice_file"]
    vendor.remove("skills/s")
    assert notice.is_file()
    vendor.remove("skills/t")
    assert not notice.exists()


def test_update_drops_a_notice_that_upstream_removed(noticed):
    vendor, upstream = noticed
    notice = vendor.PLUGIN / record(vendor)["notice_file"]
    upstream.write({"NOTICE": None, "skills/s/SKILL.md": SKILL + "more\n"}, "drop the notice")
    vendor.update("skills/s", None, False)
    assert "notice_file" not in record(vendor)
    assert not notice.exists()
