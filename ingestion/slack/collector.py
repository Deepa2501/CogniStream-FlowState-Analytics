
import os
from datetime import datetime, timezone

import httpx

from database.schemas.event import ActivityEvent, EventSource


SLACK_API = "https://slack.com/api"


def fetch_slack_activity(
    channel_id: str,
    token: str | None = None,
    limit: int = 100,
) -> list[ActivityEvent]:
    """Fetch Slack channel activity metadata without storing message content."""

    slack_token = token or os.getenv("SLACK_BOT_TOKEN")

    if not slack_token:
        raise ValueError("Slack token is required.")

    response = httpx.get(
        f"{SLACK_API}/conversations.history",
        headers={"Authorization": f"Bearer {slack_token}"},
        params={"channel": channel_id, "limit": min(max(limit, 1), 1000)},
        timeout=20.0,
    )
    response.raise_for_status()

    payload = response.json()

    if not payload.get("ok"):
        raise ValueError(
            f"Slack API error: {payload.get('error', 'Unknown error')}"
        )

    events = []

    for message in payload.get("messages", []):
        timestamp_value = message.get("ts")

        if not timestamp_value:
            continue

        timestamp = datetime.fromtimestamp(
            float(timestamp_value),
            tz=timezone.utc,
        )

        events.append(
            ActivityEvent(
                source=EventSource.SLACK,
                event_type="channel_activity",
                actor_id=message.get("user", "unknown"),
                timestamp=timestamp,
                project_id=channel_id,
                metadata={
                    "channel_id": channel_id,
                    "thread_ts": message.get("thread_ts"),
                    "has_replies": message.get("reply_count", 0) > 0,
                    "synthetic": False,
                },
            )
        )

    return events
