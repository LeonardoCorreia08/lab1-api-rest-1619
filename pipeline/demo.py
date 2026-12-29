"""Cenário determinístico de demonstração exigido no Lab 4."""

from datetime import datetime, timedelta, timezone
import json

from pipeline.database import get_summary
from pipeline.processor import process_raw_message


def build_demo_messages() -> list[str]:
    start = datetime.now(timezone.utc).replace(microsecond=0)
    events = []
    samples = [
        ("evt-1619-001", "temperature", 23.5, "C"),
        ("evt-1619-002", "humidity", 61.0, "%"),
        ("evt-1619-003", "temperature", 24.1, "C"),
        ("evt-1619-004", "humidity", 58.0, "%"),
    ]

    for index, (event_id, metric, value, unit) in enumerate(samples):
        event = {
            "event_id": event_id,
            "device_id": "device-1619",
            "metric": metric,
            "value": value,
            "unit": unit,
            "occurred_at": (start + timedelta(seconds=index)).isoformat().replace("+00:00", "Z"),
        }
        events.append(event)

    duplicate = dict(events[-1])
    invalid = {
        "event_id": "evt-1619-005",
        "device_id": "device-1619",
        "metric": "temperature",
        "value": "vinte e quatro",
        "unit": "C",
        "occurred_at": (start + timedelta(seconds=5)).isoformat().replace("+00:00", "Z"),
    }

    messages = events + [duplicate, invalid]
    return [json.dumps(item, ensure_ascii=False, separators=(",", ":")) for item in messages]


def seed_demo_scenario() -> dict:
    summary = get_summary()
    if summary["total_received"] == 0:
        for message in build_demo_messages():
            process_raw_message(message)
    return get_summary()
