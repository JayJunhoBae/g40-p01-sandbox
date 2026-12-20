import json
from datetime import datetime
from pathlib import Path

from bus_eta import minutes_until, next_buses

NOW = datetime.fromisoformat("2026-12-20T08:00:00+08:00")
SAMPLE = json.loads((Path(__file__).parent / "fixtures" / "bus_arrival_sample.json").read_text())


def test_minutes_until_rounds_down():
    assert minutes_until("2026-12-20T08:03:30+08:00", NOW) == 3


def test_minutes_until_empty_and_past():
    assert minutes_until("", NOW) is None
    assert minutes_until("2026-12-20T07:59:50+08:00", NOW) == 0


def test_next_buses_sample():
    assert next_buses(SAMPLE, NOW) == {"15": [3, 12], "43": [0]}


def test_next_buses_drops_buses_with_no_arrivals():
    empty = {"EstimatedArrival": ""}
    resp = {"Services": [{"ServiceNo": "7", "NextBus": empty, "NextBus2": empty, "NextBus3": empty}]}
    assert next_buses(resp, NOW) == {}


def test_next_buses_no_services():
    assert next_buses({"Services": []}, NOW) == {}
    assert next_buses({}, NOW) == {}


def test_fixture_is_readable():
    assert [s["ServiceNo"] for s in SAMPLE["Services"]] == ["15", "43"]
