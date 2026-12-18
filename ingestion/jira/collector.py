import re
import os
from datetime import datetime, timezone

import httpx

from database.schemas.event import ActivityEvent, EventSource


def fetch_jira_issues(
    domain: str,
    email: str,
    api_token: str,
    project_key: str,
    max_results: int = 50,
) -> list[ActivityEvent]:
    """Fetch Jira issues and convert them into CogniStream events."""

    base_url = f"https://{domain}.atlassian.net"
    url = f"{base_url}/rest/api/3/search/jql"

    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    auth = (email, api_token)

    params = {
        "jql": f"project = {project_key} ORDER BY updated DESC",
        "maxResults": min(max(max_results, 1), 100),
        "fields": "summary,status,assignee,updated",
    }

    response = httpx.get(
        url,
        headers=headers,
        auth=auth,
        params=params,
        timeout=20.0,
    )
    response.raise_for_status()

    events = []

    for item in response.json().get("issues", []):
        fields = item.get("fields", {})
        assignee = fields.get("assignee") or {}

        updated = fields.get("updated")

        if updated:
            normalized_timestamp = updated.replace("Z", "+00:00")
            normalized_timestamp = re.sub(
                r"([+-]\d{2})(\d{2})$",
                r"\1:\2",
                normalized_timestamp,
            )
            timestamp = datetime.fromisoformat(normalized_timestamp)
        else:
            timestamp = datetime.now(timezone.utc)

        event = ActivityEvent(
            source=EventSource.JIRA,
            event_type="issue_updated",
            actor_id=assignee.get("accountId", "unassigned"),
            timestamp=timestamp.astimezone(timezone.utc),
            project_id=project_key,
            metadata={
                "issue_key": item["key"],
                "summary": fields.get("summary", ""),
                "status": fields.get("status", {}).get("name", "Unknown"),
            },
        )

        events.append(event)

    return events
