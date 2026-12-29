"""Persistência SQLite e consultas do pipeline IoT 1619."""

from contextlib import contextmanager
from pathlib import Path
import os
import sqlite3

STUDENT_ID = "1619"
DEVICE_ID = "device-1619"


def database_path() -> Path:
    configured = os.getenv("DATABASE_PATH")
    if configured:
        path = Path(configured)
    else:
        path = Path(__file__).resolve().parents[1] / "data" / "iot_1619.sqlite3"
    path.parent.mkdir(parents=True, exist_ok=True)
    return path


@contextmanager
def connection():
    conn = sqlite3.connect(str(database_path()), timeout=20)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute("PRAGMA foreign_keys = ON")
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize_database() -> None:
    with connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS event_attempts (
                attempt_id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id TEXT,
                received_at TEXT NOT NULL,
                payload TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                detail TEXT
            );

            CREATE TABLE IF NOT EXISTS processed_events (
                event_id TEXT PRIMARY KEY,
                device_id TEXT NOT NULL,
                metric TEXT NOT NULL,
                value REAL NOT NULL,
                unit TEXT NOT NULL,
                occurred_at TEXT NOT NULL,
                processed_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS quarantine (
                quarantine_id INTEGER PRIMARY KEY AUTOINCREMENT,
                attempt_id INTEGER NOT NULL UNIQUE,
                event_id TEXT,
                payload TEXT NOT NULL,
                reason TEXT NOT NULL,
                quarantined_at TEXT NOT NULL,
                FOREIGN KEY (attempt_id) REFERENCES event_attempts(attempt_id)
            );

            CREATE INDEX IF NOT EXISTS idx_attempts_status
                ON event_attempts(status);
            CREATE INDEX IF NOT EXISTS idx_attempts_event_id
                ON event_attempts(event_id);
            """
        )


def get_summary() -> dict:
    initialize_database()
    with connection() as conn:
        counts = {
            row["status"]: row["total"]
            for row in conn.execute(
                "SELECT status, COUNT(*) AS total FROM event_attempts GROUP BY status"
            )
        }
        total_received = sum(counts.values())
        processed = int(counts.get("processed", 0))
        duplicates = int(counts.get("duplicate", 0))
        invalid = int(counts.get("invalid", 0))
        quarantined = conn.execute("SELECT COUNT(*) FROM quarantine").fetchone()[0]

    return {
        "student_id": STUDENT_ID,
        "device_id": DEVICE_ID,
        "total_received": total_received,
        "processed": processed,
        "duplicates": duplicates,
        "invalid": invalid,
        "quarantined": int(quarantined),
        "status": "completed" if total_received else "waiting_for_events",
    }


def get_quarantine_events() -> list[dict]:
    initialize_database()
    with connection() as conn:
        rows = conn.execute(
            """
            SELECT event_id, payload, reason, quarantined_at
            FROM quarantine
            ORDER BY quarantine_id
            """
        ).fetchall()
    return [dict(row) for row in rows]
