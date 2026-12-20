import json
from datetime import datetime
from pathlib import Path

from bus_eta import minutes_until

NOW = datetime.fromisoformat("2026-12-20T08:00:00+08:00")
SAMPLE = json.loads((Path(__file__).parent / "fixtures" / "bus_arrival_sample.json").read_text())


def test_minutes_until_rounds_down():
    assert minutes_until("2026-12-20T08:03:30+08:00", NOW) == 3


def test_minutes_until_empty_and_past():
    assert minutes_until("", NOW) is None
    assert minutes_until("2026-12-20T07:59:50+08:00", NOW) == 0


def test_fixture_is_readable():
    assert [s["ServiceNo"] for s in SAMPLE["Services"]] == ["15", "43"]
