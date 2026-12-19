
from unittest.mock import Mock, patch

from database.schemas.event import EventSource
from ingestion.slack.collector import fetch_slack_activity


def test_fetch_slack_activity():
    mock_response = Mock()

    mock_response.json.return_value = {
        "ok": True,
        "messages": [
            {
                "user": "U12345",
                "ts": "1797674400.000100",
                "thread_ts": "1797674400.000100",
                "reply_count": 2,
                "text": "This message must not be stored.",
            }
        ],
    }

    mock_response.raise_for_status.return_value = None

    with patch(
        "ingestion.slack.collector.httpx.get",
        return_value=mock_response,
    ):
        events = fetch_slack_activity(
            channel_id="C12345",
            token="fake-test-token",
        )

    assert len(events) == 1
    assert events[0].source == EventSource.SLACK.value
    assert events[0].event_type == "channel_activity"
    assert events[0].actor_id == "U12345"
    assert events[0].project_id == "C12345"
    assert events[0].metadata["channel_id"] == "C12345"
    assert events[0].metadata["has_replies"] is True
    assert "text" not in events[0].metadata
