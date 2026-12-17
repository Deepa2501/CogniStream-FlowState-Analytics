import pytest
from pydantic import ValidationError

from database.schemas.event import ActivityEvent, EventSource


@pytest.mark.parametrize(
    "source",
    [
        EventSource.GITHUB,
        EventSource.JIRA,
        EventSource.SLACK,
        EventSource.IDE,
    ],
)
def test_all_event_sources(source):
    event = ActivityEvent(
        source=source,
        event_type="activity",
        actor_id="test_user",
    )

    assert event.source == source.value
    assert event.actor_id == "test_user"
    assert event.event_id is not None


def test_negative_duration_is_rejected():
    with pytest.raises(ValidationError):
        ActivityEvent(
            source=EventSource.IDE,
            event_type="coding_session",
            actor_id="test_user",
            duration_seconds=-10,
        )


def test_event_metadata_defaults_to_empty_dictionary():
    event = ActivityEvent(
        source=EventSource.GITHUB,
        event_type="commit",
        actor_id="test_user",
    )

    assert event.metadata == {}
