"""Validação dos eventos recebidos pelo pipeline IoT 1619."""

from datetime import datetime
import math

DEVICE_ID = "device-1619"
ALLOWED_METRICS = {"temperature", "humidity"}


def validate_event(event) -> str | None:
    if not isinstance(event, dict):
        return "payload deve ser um objeto JSON"

    event_id = event.get("event_id")
    if not isinstance(event_id, str) or not event_id.strip():
        return "event_id ausente ou inválido"

    if event.get("device_id") != DEVICE_ID:
        return "device_id ausente ou diferente de device-1619"

    metric = event.get("metric")
    if not isinstance(metric, str) or metric not in ALLOWED_METRICS:
        return "metric deve ser temperature ou humidity"

    value = event.get("value")
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return "value deve ser numérico"
    if not math.isfinite(float(value)):
        return "value deve ser um número finito"

    unit = event.get("unit")
    if not isinstance(unit, str) or not unit.strip():
        return "unit ausente ou inválida"

    occurred_at = event.get("occurred_at")
    if not isinstance(occurred_at, str) or not occurred_at.strip():
        return "occurred_at ausente ou inválido"
    try:
        datetime.fromisoformat(occurred_at.replace("Z", "+00:00"))
    except ValueError:
        return "occurred_at deve estar no formato ISO 8601"

    return None
