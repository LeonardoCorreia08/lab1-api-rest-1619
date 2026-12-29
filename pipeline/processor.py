"""Processamento idempotente e isolamento de eventos inválidos."""

from datetime import datetime, timezone
import json

from pipeline.database import connection, initialize_database
from pipeline.validator import validate_event


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def process_raw_message(raw_message: bytes | str | dict) -> dict:
    if isinstance(raw_message, bytes):
        raw_text = raw_message.decode("utf-8", errors="replace")
    elif isinstance(raw_message, str):
        raw_text = raw_message
    else:
        raw_text = json.dumps(raw_message, ensure_ascii=False, separators=(",", ":"))

    try:
        event = json.loads(raw_text)
        parse_error = None
    except (json.JSONDecodeError, TypeError):
        event = None
        parse_error = "payload não contém JSON válido"

    event_id = event.get("event_id") if isinstance(event, dict) else None
    if not isinstance(event_id, str):
        event_id = None

    reason = parse_error or validate_event(event)
    received_at = _utc_now()
    initialize_database()

    with connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO event_attempts(event_id, received_at, payload, status)
            VALUES (?, ?, ?, 'pending')
            """,
            (event_id, received_at, raw_text),
        )
        attempt_id = cursor.lastrowid

        if reason:
            conn.execute(
                """
                INSERT INTO quarantine(
                    attempt_id, event_id, payload, reason, quarantined_at
                ) VALUES (?, ?, ?, ?, ?)
                """,
                (attempt_id, event_id, raw_text, reason, received_at),
            )
            conn.execute(
                "UPDATE event_attempts SET status = 'invalid', detail = ? WHERE attempt_id = ?",
                (reason, attempt_id),
            )
            return {
                "attempt_id": attempt_id,
                "event_id": event_id,
                "status": "invalid",
                "reason": reason,
            }

        insert = conn.execute(
            """
            INSERT OR IGNORE INTO processed_events(
                event_id, device_id, metric, value, unit, occurred_at, processed_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                event["event_id"],
                event["device_id"],
                event["metric"],
                float(event["value"]),
                event["unit"],
                event["occurred_at"],
                received_at,
            ),
        )

        if insert.rowcount == 1:
            status = "processed"
            detail = "evento processado pela primeira vez"
        else:
            status = "duplicate"
            detail = "event_id já processado; repetição ignorada"

        conn.execute(
            "UPDATE event_attempts SET status = ?, detail = ? WHERE attempt_id = ?",
            (status, detail, attempt_id),
        )

    return {
        "attempt_id": attempt_id,
        "event_id": event_id,
        "status": status,
        "reason": detail,
    }
