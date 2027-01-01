
import polars as pl
import pytest

from analytics.context_switching.context_switch_analyzer import (
    analyze_context_switching,
)


def create_events():
    return pl.DataFrame(
        {
            "actor_id": ["dev_1"] * 5,
            "timestamp": [
                "2026-12-15T09:00:00Z",
                "2026-12-15T09:10:00Z",
                "2026-12-15T09:20:00Z",
                "2026-12-15T09:30:00Z",
                "2026-12-15T09:40:00Z",
            ],
            "source": [
                "github",
                "github",
                "slack",
                "slack",
                "jira",
            ],
            "project_id": [
                "project_a",
                "project_a",
                "project_a",
                "project_b",
                "project_b",
            ],
        }
    )


def test_detects_source_switches():
    result = analyze_context_switching(create_events())

    assert result["source_switch_count"].to_list() == [2]


def test_detects_project_switches():
    result = analyze_context_switching(create_events())

    assert result["project_switch_count"].to_list() == [1]


def test_counts_unique_context_switches():
    result = analyze_context_switching(create_events())

    assert result["context_switch_count"].to_list() == [3]


def test_returns_switch_details():
    result = analyze_context_switching(create_events())

    assert len(result["switch_details"][0]) == 3


def test_same_source_and_project_has_no_switch():
    events = create_events().head(2)

    result = analyze_context_switching(events)

    assert result["context_switch_count"].to_list() == [0]


def test_does_not_count_switch_across_sessions():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1", "dev_1"],
            "timestamp": [
                "2026-12-15T09:00:00Z",
                "2026-12-15T11:00:00Z",
            ],
            "source": ["github", "slack"],
            "project_id": ["project_a", "project_b"],
        }
    )

    result = analyze_context_switching(events)

    assert result.height == 2
    assert result["context_switch_count"].to_list() == [0, 0]


def test_empty_dataframe():
    events = pl.DataFrame(
        schema={
            "actor_id": pl.String,
            "timestamp": pl.String,
            "source": pl.String,
            "project_id": pl.String,
        }
    )

    result = analyze_context_switching(events)

    assert result.is_empty()
    assert "context_switch_count" in result.columns


def test_missing_required_column():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1"],
            "timestamp": ["2026-12-15T09:00:00Z"],
            "source": ["github"],
        }
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        analyze_context_switching(events)


def test_invalid_session_threshold():
    with pytest.raises(ValueError, match="must be positive"):
        analyze_context_switching(
            create_events(),
            session_gap_minutes=0,
        )


def test_null_project_does_not_create_project_switch():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1", "dev_1", "dev_1"],
            "timestamp": [
                "2026-12-15T09:00:00Z",
                "2026-12-15T09:10:00Z",
                "2026-12-15T09:20:00Z",
            ],
            "source": ["github", "github", "github"],
            "project_id": ["project_a", None, "project_b"],
        }
    )

    result = analyze_context_switching(events)

    assert result["project_switch_count"].to_list() == [0]
    assert result["context_switch_count"].to_list() == [0]


def test_custom_session_threshold():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1", "dev_1"],
            "timestamp": [
                "2026-12-15T09:00:00Z",
                "2026-12-15T09:40:00Z",
            ],
            "source": ["github", "slack"],
            "project_id": ["project_a", "project_a"],
        }
    )

    result = analyze_context_switching(
        events,
        session_gap_minutes=45,
    )

    assert result.height == 1
    assert result["source_switch_count"].to_list() == [1]
