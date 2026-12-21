
from datetime import datetime, timezone

from database.schemas.event import ActivityEvent, EventSource


def fetch_ide_activity(
    records: list[dict],
) -> list[ActivityEvent]:
    """Convert synthetic IDE activity records into unified events."""

    events = []

    for record in records:
        timestamp_value = record.get("timestamp")

        if not timestamp_value:
            continue

        if isinstance(timestamp_value, str):
            timestamp = datetime.fromisoformat(
                timestamp_value.replace("Z", "+00:00")
            )
        else:
            timestamp = timestamp_value

        if timestamp.tzinfo is None:
            timestamp = timestamp.replace(tzinfo=timezone.utc)

        events.append(
            ActivityEvent(
                source=EventSource.IDE,
                event_type=record.get(
                    "event_type", "application_activity"
                ),
                actor_id=record.get("actor_id", "synthetic-developer"),
                timestamp=timestamp,
                project_id=record.get("project_id", "cognistream-demo"),
                duration_seconds=record.get("duration_seconds"),
                metadata={
                    "application": record.get("application", "unknown"),
                    "activity_category": record.get(
                        "activity_category", "unknown"
                    ),
                    "synthetic": True,
                },
            )
        )

    return events
