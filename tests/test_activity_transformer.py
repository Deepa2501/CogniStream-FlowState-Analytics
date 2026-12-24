import polars as pl
import pytest

from processing.transformations.activity_transformer import (
    transform_activity_events,
)


@pytest.fixture
def sample_events():
    return pl.DataFrame({
        "event_id": ["id1", "id2", "id3", "id4"],
        "actor_id": ["user1", "user1", "user1", "user2"],
        "source": ["github", "github", "slack", "jira"],
        "timestamp": [
            "2026-12-24T10:00:00Z",
            "2026-12-24T10:30:00Z",
            "2026-12-24T11:00:00Z",
            "2026-12-24T10:00:00Z",
        ],
        "project_id": ["project_a", "project_a", "project_a", "project_b"],
    }).with_columns(
        pl.col("timestamp").str.to_datetime(time_zone="UTC")
    )


def test_preserves_all_events(sample_events):
    result = transform_activity_events(sample_events)

    assert result.height == sample_events.height


def test_calculates_time_gap(sample_events):
    result = transform_activity_events(sample_events)

    user_events = result.filter(
        pl.col("actor_id") == "user1"
    ).sort("timestamp")

    assert user_events["time_since_previous_seconds"][1] == 1800


def test_detects_source_change(sample_events):
    result = transform_activity_events(sample_events)

    user_events = result.filter(
        pl.col("actor_id") == "user1"
    ).sort("timestamp")

    assert user_events["context_switch"][2] is True


def test_first_event_has_no_previous_timestamp(sample_events):
    result = transform_activity_events(sample_events)

    first_event = result.filter(
        (pl.col("actor_id") == "user1")
        & (pl.col("timestamp") == pl.datetime(
            2026, 12, 24, 10, 0, 0, time_zone="UTC"
        ))
    )

    assert first_event["previous_timestamp"][0] is None
    assert first_event["context_switch"][0] is False


def test_raises_error_for_missing_columns():
    df = pl.DataFrame({
        "event_id": ["id1"],
        "actor_id": ["user1"],
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        transform_activity_events(df)