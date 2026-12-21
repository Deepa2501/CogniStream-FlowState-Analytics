
import os
from datetime import datetime, timezone

import httpx

from database.schemas.event import ActivityEvent, EventSource


GITHUB_API = "https://api.github.com"


def fetch_github_commits(
    owner: str,
    repo: str,
    per_page: int = 30,
) -> list[ActivityEvent]:
    """Fetch public GitHub commits and convert them into CogniStream events."""

    url = f"{GITHUB_API}/repos/{owner}/{repo}/commits"

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    response = httpx.get(
        url,
        headers=headers,
        params={"per_page": min(max(per_page, 1), 100)},
        timeout=20.0,
    )
    response.raise_for_status()

    events = []

    for item in response.json():
        commit = item["commit"]
        author = item.get("author") or {}

        author_name = (
            author.get("login")
            or commit.get("author", {}).get("name")
            or "unknown"
        )

        timestamp = datetime.fromisoformat(
            commit["author"]["date"].replace("Z", "+00:00")
        ).astimezone(timezone.utc)

        event = ActivityEvent(
            source=EventSource.GITHUB,
            event_type="commit",
            actor_id=author_name,
            timestamp=timestamp,
            project_id=f"{owner}/{repo}",
            metadata={
                "commit_sha": item["sha"],
                "repository": f"{owner}/{repo}",
                "message": commit["message"],
            },
        )

        events.append(event)

    return events
