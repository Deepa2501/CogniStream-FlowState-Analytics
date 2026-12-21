
from unittest.mock import Mock, patch

from database.schemas.event import EventSource
from ingestion.jira.collector import fetch_jira_issues


def test_fetch_jira_issues():
    mock_response = Mock()

    mock_response.json.return_value = {
        "issues": [
            {
                "key": "COG-101",
                "fields": {
                    "summary": "Build analytics pipeline",
                    "status": {"name": "In Progress"},
                    "assignee": {"accountId": "developer123"},
                    "updated": "2026-12-18T10:00:00.000+0000",
                },
            }
        ]
    }

    mock_response.raise_for_status.return_value = None

    with patch(
        "ingestion.jira.collector.httpx.get",
        return_value=mock_response,
    ):
        events = fetch_jira_issues(
            domain="example",
            email="test@example.com",
            api_token="fake-test-token",
            project_key="COG",
        )

    assert len(events) == 1
    assert events[0].source == EventSource.JIRA.value
    assert events[0].event_type == "issue_updated"
    assert events[0].actor_id == "developer123"
    assert events[0].project_id == "COG"
    assert events[0].metadata["issue_key"] == "COG-101"
    assert events[0].metadata["status"] == "In Progress"
