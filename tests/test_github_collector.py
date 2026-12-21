
from unittest.mock import Mock, patch

from ingestion.github.collector import fetch_github_commits
from database.schemas.event import EventSource


def test_fetch_github_commits():
    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "sha": "abc123",
            "author": {"login": "developer1"},
            "commit": {
                "message": "Add analytics module",
                "author": {
                    "name": "Developer One",
                    "date": "2026-12-17T10:00:00Z",
                },
            },
        }
    ]

    mock_response.raise_for_status.return_value = None

    with patch(
        "ingestion.github.collector.httpx.get",
        return_value=mock_response,
    ):
        events = fetch_github_commits("test-owner", "test-repo")

    assert len(events) == 1
    assert events[0].source == EventSource.GITHUB.value
    assert events[0].actor_id == "developer1"
    assert events[0].event_type == "commit"
    assert events[0].metadata["commit_sha"] == "abc123"
    assert events[0].project_id == "test-owner/test-repo"
