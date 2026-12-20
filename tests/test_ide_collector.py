
from datetime import datetime, timezone

from database.schemas.event import EventSource
from ingestion.ide.collector import fetch_ide_activity


def test_fetch_ide_activity():
    records = [
        {
            "timestamp": "2026-12-20T10:00:00Z",
            "event_type": "application_activity",
            "actor_id": "developer-01",
            "project_id": "cognistream-demo",
            "duration_seconds": 600,
            "application": "VS Code",
            "activity_category": "coding",
        }
    ]

    events = fetch_ide_activity(records)

    assert len(events) == 1
    assert events[0].source == EventSource.IDE.value
    assert events[0].actor_id == "developer-01"
    assert events[0].duration_seconds == 600
    assert events[0].metadata["application"] == "VS Code"
    assert events[0].metadata["activity_category"] == "coding"
    assert events[0].metadata["synthetic"] is True


def test_missing_timestamp_is_skipped():
    records = [
        {"application": "VS Code"}
    ]

    events = fetch_ide_activity(records)

    assert len(events) == 0
