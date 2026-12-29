
import polars as pl
import pytest

from analytics.flow_state.flow_state_analyzer import analyze_flow_state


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
        }
    )


def test_detects_developer_sessions():
    result = analyze_flow_state(create_events())
    developer_1 = result.filter(pl.col("actor_id") == "developer_1")
    assert developer_1.height == 2


def test_calculates_focus_duration():
    result = analyze_flow_state(create_events())
    developer_1 = result.filter(pl.col("actor_id") == "developer_1")
    assert developer_1["focus_duration_minutes"].to_list() == [20.0, 0.0]


def test_counts_events_per_session():
    result = analyze_flow_state(create_events())
    developer_1 = result.filter(pl.col("actor_id") == "developer_1")
    assert developer_1["event_count"].to_list() == [3, 1]


def test_empty_dataframe():
    events = pl.DataFrame(
        schema={"actor_id": pl.String, "timestamp": pl.String}
    )
    result = analyze_flow_state(events)
    assert result.is_empty()


def test_missing_required_column():
    events = pl.DataFrame({"actor_id": ["developer_1"]})
    with pytest.raises(ValueError, match="Missing required columns"):
        analyze_flow_state(events)


def test_invalid_session_threshold():
    with pytest.raises(ValueError, match="must be positive"):
        analyze_flow_state(create_events(), session_gap_minutes=0)


def test_custom_session_threshold():
    result = analyze_flow_state(create_events(), session_gap_minutes=45)
    developer_1 = result.filter(pl.col("actor_id") == "developer_1")
    assert developer_1.height == 1
