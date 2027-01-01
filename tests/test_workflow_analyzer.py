
import polars as pl
import pytest

from analytics.workflow_analytics.workflow_analyzer import (
    analyze_developer_workflow,
)


@pytest.fixture
def sample_events():
    return pl.DataFrame(
        {
            "actor_id": [
                "dev_1",
                "dev_1",
                "dev_1",
                "dev_1",
                "dev_1",
            ],
            "timestamp": [
                "2027-01-01T09:00:00Z",
                "2027-01-01T09:02:00Z",
                "2027-01-01T09:04:00Z",
                "2027-01-01T09:06:00Z",
                "2027-01-01T09:08:00Z",
            ],
            "source": [
                "github",
                "github",
                "slack",
                "jira",
                "jira",
            ],
            "event_type": [
                "commit",
                "push",
                "notification",
                "issue_update",
                "issue_comment",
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


def test_workflow_report_contains_all_metrics(sample_events):
    result = analyze_developer_workflow(sample_events)

    expected_columns = [
        "actor_id",
        "session_id",
        "session_start",
        "session_end",
        "event_count",
        "focus_duration_minutes",
        "interruption_count",
        "interruptions_per_hour",
        "source_switch_count",
        "project_switch_count",
        "context_switch_count",
        "switch_details",
    ]

    assert result.columns == expected_columns
    assert result.height == 1


def test_workflow_report_combines_all_analyzers(sample_events):
    result = analyze_developer_workflow(sample_events)

    row = result.row(0, named=True)

    assert row["actor_id"] == "dev_1"
    assert row["event_count"] == 5
    assert row["focus_duration_minutes"] == 8.0
    assert row["interruption_count"] == 1
    assert row["interruptions_per_hour"] == 7.5
    assert row["source_switch_count"] == 2
    assert row["project_switch_count"] == 1
    assert row["context_switch_count"] == 2
    assert len(row["switch_details"]) == 2


def test_workflow_report_preserves_multiple_developers():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_2", "dev_1"],
            "timestamp": [
                "2027-01-01T10:00:00Z",
                "2027-01-01T09:00:00Z",
            ],
            "source": ["github", "github"],
            "event_type": ["commit", "commit"],
            "project_id": ["project_a", "project_b"],
        }
    )

    result = analyze_developer_workflow(events)

    assert result.height == 2
    assert result["actor_id"].to_list() == ["dev_1", "dev_2"]


def test_workflow_report_uses_custom_session_gap(sample_events):
    result = analyze_developer_workflow(
        sample_events,
        session_gap_minutes=5,
    )

    assert result.height == 1
    assert result["event_count"][0] == 5


def test_workflow_report_handles_empty_events():
    events = pl.DataFrame(
        schema={
            "actor_id": pl.String,
            "timestamp": pl.String,
            "source": pl.String,
            "event_type": pl.String,
            "project_id": pl.String,
        }
    )

    result = analyze_developer_workflow(events)

    assert result.is_empty()
    assert len(result.columns) == 12
    assert result.columns == [
        "actor_id",
        "session_id",
        "session_start",
        "session_end",
        "event_count",
        "focus_duration_minutes",
        "interruption_count",
        "interruptions_per_hour",
        "source_switch_count",
        "project_switch_count",
        "context_switch_count",
        "switch_details",
    ]


def test_workflow_report_handles_no_interruptions():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1", "dev_1"],
            "timestamp": [
                "2027-01-01T09:00:00Z",
                "2027-01-01T09:05:00Z",
            ],
            "source": ["github", "github"],
            "event_type": ["commit", "push"],
            "project_id": ["project_a", "project_a"],
        }
    )

    result = analyze_developer_workflow(events)

    assert result["interruption_count"][0] == 0
    assert result["interruptions_per_hour"][0] == 0.0


def test_workflow_report_handles_no_context_switches():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1", "dev_1"],
            "timestamp": [
                "2027-01-01T09:00:00Z",
                "2027-01-01T09:05:00Z",
            ],
            "source": ["github", "github"],
            "event_type": ["commit", "push"],
            "project_id": ["project_a", "project_a"],
        }
    )

    result = analyze_developer_workflow(events)

    row = result.row(0, named=True)

    assert row["source_switch_count"] == 0
    assert row["project_switch_count"] == 0
    assert row["context_switch_count"] == 0
    assert row["switch_details"] == []


def test_workflow_report_rejects_missing_columns():
    events = pl.DataFrame(
        {
            "actor_id": ["dev_1"],
            "timestamp": ["2027-01-01T09:00:00Z"],
        }
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        analyze_developer_workflow(events)


def test_workflow_report_rejects_invalid_session_gap(sample_events):
    with pytest.raises(ValueError, match="session_gap_minutes must be positive"):
        analyze_developer_workflow(
            sample_events,
            session_gap_minutes=0,
        )
