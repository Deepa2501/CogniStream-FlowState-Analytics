import polars as pl
import pytest

from analytics.interruptions.interruption_analyzer import (
    analyze_interruptions,
)


def create_events():
    return pl.DataFrame(
        {
            "actor_id": [
                "developer_1",
                "developer_1",
                "developer_1",
                "developer_1",
                "developer_2",
                "developer_2",
            ],
            "timestamp": [
                "2026-12-15T09:00:00Z",
                "2026-12-15T09:10:00Z",
                "2026-12-15T09:20:00Z",
                "2026-12-15T10:00:00Z",
                "2026-12-15T09:00:00Z",
                "2026-12-15T09:15:00Z",
            ],
            "source": [
                "ide",
                "slack",
                "slack",
                "slack",
                "github",
                "slack",
            ],
            "event_type": [
                "coding_session",
                "notification",
                "channel_activity",
                "notification",
                "commit",
                "channel_activity",
            ],
        }
    )


def test_counts_slack_notifications():
    result = analyze_interruptions(create_events())
    developer_1 = result.filter(pl.col("actor_id") == "developer_1")

    assert developer_1["interruption_count"].to_list() == [1, 1]


def test_channel_activity_is_not_an_interruption():
    result = analyze_interruptions(create_events())
    developer_2 = result.filter(pl.col("actor_id") == "developer_2")

    assert developer_2["interruption_count"].to_list() == [0]


def test_calculates_interruption_frequency():
    result = analyze_interruptions(create_events())
    first_session = result.filter(
        (pl.col("actor_id") == "developer_1")
        & (pl.col("session_id") == 1)
    )

    assert first_session["interruptions_per_hour"].item() == 3.0


def test_empty_dataframe():
    events = pl.DataFrame(
        schema={
            "actor_id": pl.String,
            "timestamp": pl.String,
            "source": pl.String,
            "event_type": pl.String,
        }
    )

    result = analyze_interruptions(events)
    assert result.is_empty()
    assert "interruption_count" in result.columns


def test_missing_required_column():
    events = pl.DataFrame(
        {
            "actor_id": ["developer_1"],
            "timestamp": ["2026-12-15T09:00:00Z"],
        }
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        analyze_interruptions(events)


def test_invalid_session_threshold():
    with pytest.raises(ValueError, match="must be positive"):
        analyze_interruptions(create_events(), session_gap_minutes=0)


def test_no_notifications_returns_zero_counts():
    events = create_events().filter(
        pl.col("event_type") != "notification"
    )

    result = analyze_interruptions(events)

    assert result["interruption_count"].to_list() == [0, 0]


def test_zero_duration_session_has_zero_frequency():
    events = create_events().filter(
        (pl.col("actor_id") == "developer_1")
        & (pl.col("event_type") == "notification")
    ).head(1)

    result = analyze_interruptions(events)

    assert result["focus_duration_minutes"].item() == 0.0
    assert result["interruptions_per_hour"].item() == 0.0
