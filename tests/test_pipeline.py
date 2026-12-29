import json

import pytest

from pipeline.database import get_quarantine_events, get_summary
from pipeline.demo import build_demo_messages, seed_demo_scenario
from pipeline.processor import process_raw_message


@pytest.fixture()
def isolated_database(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "iot_1619_test.sqlite3"))


def test_duplicate_event_is_counted_only_once(isolated_database):
    event = {
        "event_id": "evt-1619-test-duplicate",
        "device_id": "device-1619",
        "metric": "temperature",
        "value": 22.5,
        "unit": "C",
        "occurred_at": "2026-12-29T10:00:00Z",
    }

    first = process_raw_message(event)
    second = process_raw_message(event)
    summary = get_summary()

    assert first["status"] == "processed"
    assert second["status"] == "duplicate"
    assert summary["total_received"] == 2
    assert summary["processed"] == 1
    assert summary["duplicates"] == 1


def test_invalid_event_is_isolated_in_quarantine(isolated_database):
    event = {
        "event_id": "evt-1619-test-invalid",
        "device_id": "device-1619",
        "metric": "temperature",
        "value": "quente",
        "unit": "C",
        "occurred_at": "2026-12-29T10:00:00Z",
    }

    result = process_raw_message(event)
    summary = get_summary()
    quarantine = get_quarantine_events()

    assert result["status"] == "invalid"
    assert summary["processed"] == 0
    assert summary["invalid"] == 1
    assert summary["quarantined"] == 1
    assert quarantine[0]["event_id"] == "evt-1619-test-invalid"
    assert quarantine[0]["reason"] == "value deve ser numérico"


def test_lab4_demo_has_expected_final_counts(isolated_database):
    messages = build_demo_messages()
    assert len(messages) == 6

    for message in messages:
        process_raw_message(message)

    summary = get_summary()
    assert summary == {
        "student_id": "1619",
        "device_id": "device-1619",
        "total_received": 6,
        "processed": 4,
        "duplicates": 1,
        "invalid": 1,
        "quarantined": 1,
        "status": "completed",
    }


def test_seed_demo_scenario_does_not_duplicate_on_second_call(isolated_database):
    first = seed_demo_scenario()
    second = seed_demo_scenario()

    assert first["total_received"] == 6
    assert second["total_received"] == 6
    assert second["processed"] == 4
    assert second["duplicates"] == 1
    assert second["invalid"] == 1


def test_malformed_json_is_quarantined(isolated_database):
    result = process_raw_message("{not-json")
    summary = get_summary()

    assert result["status"] == "invalid"
    assert result["reason"] == "payload não contém JSON válido"
    assert summary["invalid"] == 1
    assert summary["quarantined"] == 1


def test_unhashable_metric_is_quarantined(isolated_database):
    event = {
        "event_id": "evt-1619-test-invalid-metric",
        "device_id": "device-1619",
        "metric": ["temperature"],
        "value": 22.5,
        "unit": "C",
        "occurred_at": "2026-12-29T10:00:00Z",
    }

    result = process_raw_message(event)
    assert result["status"] == "invalid"
    assert result["reason"] == "metric deve ser temperature ou humidity"
    assert get_summary()["quarantined"] == 1
