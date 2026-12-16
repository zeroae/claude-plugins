"""drift: how far a wayfinder map has moved from where it was charted.

The replay feeds it zeroae/zae-tunnel#433 as GitHub had it, one moment at a
time: a map charted with 9 tickets that grew to 21 and from one spec to three.
"""
from __future__ import annotations

import importlib.machinery
import importlib.util
import json
from pathlib import Path

from conftest import REPO

SCRIPT = REPO / "plugins" / "zae" / "scripts" / "drift"
loader = importlib.machinery.SourceFileLoader("drift", str(SCRIPT))
spec = importlib.util.spec_from_loader("drift", loader)
drift = importlib.util.module_from_spec(spec)
loader.exec_module(drift)

MAP_433 = json.loads((Path(__file__).parent / "fixtures" / "map-433.json").read_text())


def map_body(destination: str, notes: str = "") -> str:
    return f"## Destination\n\n{destination}\n\n## Notes\n\n{notes}\n\n## Decisions so far\n"


def tickets(n: int, start: str = "2026-12-01T10:00:00Z", **extra) -> list[dict]:
    return [{"created_at": start, "body": "", **extra} for _ in range(n)]


def at(moment: str) -> dict:
    """The report drift would have given on #433 at a moment."""
    edits = [e for e in MAP_433["edits"] if e["edited_at"] <= moment]
    open_ = [t for t in MAP_433["tickets"] if t["created_at"] <= moment]
    return drift.assess(edits[-1]["body"], MAP_433["created_at"], open_, [e["body"] for e in edits])


def first(reason: str) -> str:
    moments = sorted({e["edited_at"] for e in MAP_433["edits"]} | {t["created_at"] for t in MAP_433["tickets"]})
    return next(m for m in moments if any(reason in r for r in at(m)["reasons"]))


def ticket(moment: str) -> int:
    return next(t["number"] for t in MAP_433["tickets"] if t["created_at"] == moment)


def test_433_counts_nine_tickets_charted():
    report = at("2026-12-14T20:35:00Z")
    assert (report["charted"], report["tickets"], report["drift"]) == (9, 9, False)


def test_433_tickets_reach_twice_the_charted_number_before_the_document_host():
    moment = first("tickets, against 9")
    assert at(moment)["tickets"] == 18
    assert ticket(moment) in (474, 475)
    # The document host's tickets came after: #476 and #477.
    assert moment < next(t["created_at"] for t in MAP_433["tickets"] if t["number"] == 476)


def test_433_destination_changed_with_no_record_of_the_owner():
    moment = first("the Destination changed")
    assert moment == "2026-12-15T12:59:31Z"
    assert "Two specs" in [e for e in MAP_433["edits"] if e["edited_at"] == moment][0]["body"]


def test_433_as_it_stands():
    report = at("2026-12-16T00:00:00Z")
    assert report["drift"] and report["tickets"] == 21
    assert report["line"].startswith("Drift: 21 tickets, charted with 9")


def test_notes_give_the_charted_number():
    report = drift.assess(map_body("An outcome.", "Charted with 4 tickets."), "", tickets(7), None)
    assert (report["charted"], report["charted_from"], report["drift"]) == (4, "notes", False)
    assert drift.assess(map_body("An outcome.", "Charted with 4 tickets."), "", tickets(8), None)["drift"]


def test_an_answered_check_moves_the_base():
    notes = "Charted with 4 tickets.\nDrift checked at 8 tickets, 2026-12-02: the owner keeps going."
    assert not drift.assess(map_body("An outcome.", notes), "", tickets(15), None)["drift"]
    assert drift.assess(map_body("An outcome.", notes), "", tickets(16), None)["reasons"] == ["16 tickets, against 8 at the last check"]


def test_a_change_the_owner_made_is_not_drift():
    before, after = map_body("An outcome."), map_body("A wider outcome.", "Destination redrawn by the owner, 2026-12-02: wider.")
    report = drift.assess(after, "", tickets(3), [before, after])
    assert (report["destination_changes"], report["drift"]) == (1, False)
    assert drift.assess(map_body("A wider outcome."), "", tickets(3), [before, map_body("A wider outcome.")])["drift"]


def test_edits_elsewhere_in_the_map_are_not_changes():
    a, b = map_body("An outcome.", "one"), map_body("An outcome.", "two")
    assert drift.assess(b, "", tickets(1), [a, b])["destination_changes"] == 0


def test_found_on_tickets_are_counted():
    found = tickets(2, body="## Question\n\nWhy?\n\nFound on: #12")
    assert drift.assess(map_body("x", "Charted with 2 tickets."), "", found + tickets(1), None)["found_on"] == 2


def test_an_unread_history_is_said_and_is_not_drift():
    report = drift.assess(map_body("x", "Charted with 2 tickets."), "", tickets(2), None)
    assert report["destination_changes"] is None
    assert "could not be read" in report["line"] and not report["drift"]
