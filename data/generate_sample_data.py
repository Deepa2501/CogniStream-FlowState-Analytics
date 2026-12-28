import csv
import json
from datetime import datetime, timedelta, timezone
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database.schemas.event import ActivityEvent, EventSource


OUTPUT = Path("data/raw/sample_events.csv")

EVENT_TYPES = {
    "github": ["commit", "pull_request", "code_review"],
    "jira": ["issue_created", "issue_updated", "task_completed"],
    "slack": ["notification", "channel_activity"],
    "ide": ["file_opened", "coding_session", "file_saved"],
}


def generate_events():
    events = []
    start_time = datetime.now(timezone.utc) - timedelta(days=1)

    for source_index, source in enumerate(EventSource):
        for i in range(30):
            source_name = source.value

            event = ActivityEvent(
                source=source,
                event_type=EVENT_TYPES[source_name][i % len(EVENT_TYPES[source_name])],
                actor_id=f"developer_{(i % 5) + 1}",
                timestamp=start_time + timedelta(minutes=i * 10 + source_index * 2),
                project_id="COGNISTREAM",
                duration_seconds=300 if source_name == "ide" else None,
                metadata={"synthetic": True}
            )

            events.append(event.model_dump(mode="json"))

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=events[0].keys())
        writer.writeheader()

        for event in events:
            event["metadata"] = json.dumps(event["metadata"])
            writer.writerow(event)

    print(f"Generated {len(events)} synthetic events.")
    print(f"Dataset saved to: {OUTPUT}")


if __name__ == "__main__":
    generate_events()