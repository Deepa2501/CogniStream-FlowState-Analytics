
import csv
import json
from pathlib import Path
from datetime import datetime
from uuid import UUID

from database.clickhouse import (
    create_activity_events_table,
    insert_activity_events,
)
from database.schemas.event import ActivityEvent, EventSource


CSV_PATH = Path("data/raw/sample_events.csv")


def load_events():
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {CSV_PATH}. "
            "Run python data/generate_sample_data.py first."
        )

    events = []

    with CSV_PATH.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["event_id"] = UUID(row["event_id"])
            row["source"] = EventSource(row["source"])
            row["timestamp"] = datetime.fromisoformat(
               row["timestamp"].replace("Z", "+00:00")
            )
            row["duration_seconds"] = (
                float(row["duration_seconds"])
                if row["duration_seconds"]
                else None
            )
            row["metadata"] = json.loads(row["metadata"])

            events.append(ActivityEvent(**row))

    return events


if __name__ == "__main__":
    create_activity_events_table()
    events = load_events()
    inserted = insert_activity_events(events)

    print(f"Successfully inserted {inserted} events into ClickHouse.")
