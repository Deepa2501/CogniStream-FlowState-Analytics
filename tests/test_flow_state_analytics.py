
import polars as pl
import pytest

from processing.transformations.flow_state_analytics import (
    build_focus_sessions,
    summarize_focus_sessions,
)


def sample_events():
    return pl.DataFrame({
        "actor_id": [
            "developer_1",
            "developer_1",
            "developer_1",
            "developer_2",
            "developer_2",
        ],
        "timestamp": [
            "2026-12-29 09:00:00",
            "2026-12-29 09:10:00",
            "2026-12-29 10:00:00",
            "2026-12-29 09:00:00",
            "2026-12-29 09:10:00",
        ],
        "time_since_previous_seconds": [
            None,
            600,
            3000,
            None,
            600,
        ],
    }).with_columns(
        pl.col("timestamp").str.to_datetime()
    )


def test_build_focus_sessions():
    result = build_focus_sessions(sample_events())

    assert result["session_id"].to_list() == [
        1, 1, 2, 1, 1
    ]

    assert result["session_start"].to_list() == [
        True, False, True, True, False
    ]


def test_session_ids_are_independent_per_developer():
    result = build_focus_sessions(sample_events())

    developer_1 = result.filter(
        pl.col("actor_id") == "developer_1"
    )

    developer_2 = result.filter(
        pl.col("actor_id") == "developer_2"
    )

    assert developer_1["session_id"].min() == 1
    assert developer_2["session_id"].min() == 1


def test_summarize_focus_sessions():
    result = summarize_focus_sessions(
        build_focus_sessions(sample_events())
    )

    developer_1 = result.filter(
        pl.col("actor_id") == "developer_1"
    )

    assert developer_1["total_focus_sessions"].item() == 2
    assert developer_1[
        "average_session_duration_seconds"
    ].item() == 300
    assert developer_1[
        "longest_session_duration_seconds"
    ].item() == 600


def test_empty_dataframe():
    df = pl.DataFrame(
        schema={
            "actor_id": pl.String,
            "timestamp": pl.Datetime,
            "time_since_previous_seconds": pl.Int64,
        }
    )

    result = build_focus_sessions(df)

    assert result.is_empty()
    assert "session_id" in result.columns


def test_invalid_inactivity_threshold():
    with pytest.raises(ValueError):
        build_focus_sessions(
            sample_events(),
            inactivity_threshold_seconds=0,
        )


def test_missing_columns():
    df = pl.DataFrame({
        "actor_id": ["developer_1"],
    })

    with pytest.raises(ValueError):
        build_focus_sessions(df)
