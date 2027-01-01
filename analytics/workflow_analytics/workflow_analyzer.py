
import polars as pl

from analytics.flow_state.flow_state_analyzer import analyze_flow_state
from analytics.interruptions.interruption_analyzer import analyze_interruptions
from analytics.context_switching.context_switch_analyzer import (
    analyze_context_switching,
)


def analyze_developer_workflow(
    events: pl.DataFrame,
    session_gap_minutes: int = 30,
) -> pl.DataFrame:
    """
    Combine flow-state, interruption, and context-switching
    analytics into one unified developer workflow report.
    """

    required_columns = {
        "actor_id",
        "timestamp",
        "source",
        "event_type",
        "project_id",
    }

    missing_columns = required_columns - set(events.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if session_gap_minutes <= 0:
        raise ValueError("session_gap_minutes must be positive")

    empty_schema = {
        "actor_id": pl.String,
        "session_id": pl.UInt32,
        "session_start": pl.Datetime("us", "UTC"),
        "session_end": pl.Datetime("us", "UTC"),
        "event_count": pl.UInt32,
        "focus_duration_minutes": pl.Float64,
        "interruption_count": pl.UInt32,
        "interruptions_per_hour": pl.Float64,
        "source_switch_count": pl.UInt32,
        "project_switch_count": pl.UInt32,
        "context_switch_count": pl.UInt32,
        "switch_details": pl.List(pl.String),
    }

    if events.is_empty():
        return pl.DataFrame(schema=empty_schema)

    flow_report = analyze_flow_state(
        events,
        session_gap_minutes=session_gap_minutes,
    )

    interruption_report = analyze_interruptions(
        events,
        session_gap_minutes=session_gap_minutes,
    )

    context_report = analyze_context_switching(
        events,
        session_gap_minutes=session_gap_minutes,
    )

    if flow_report.is_empty():
        return pl.DataFrame(schema=empty_schema)

    interruption_metrics = interruption_report.select(
        [
            "actor_id",
            "session_id",
            "interruption_count",
            "interruptions_per_hour",
        ]
    )

    context_metrics = context_report.select(
        [
            "actor_id",
            "session_id",
            "source_switch_count",
            "project_switch_count",
            "context_switch_count",
            "switch_details",
        ]
    )

    workflow_report = (
        flow_report
        .join(
            interruption_metrics,
            on=["actor_id", "session_id"],
            how="left",
        )
        .join(
            context_metrics,
            on=["actor_id", "session_id"],
            how="left",
        )
        .with_columns(
            pl.col("interruption_count")
            .fill_null(0)
            .cast(pl.UInt32),
            pl.col("interruptions_per_hour")
            .fill_null(0.0)
            .cast(pl.Float64),
            pl.col("source_switch_count")
            .fill_null(0)
            .cast(pl.UInt32),
            pl.col("project_switch_count")
            .fill_null(0)
            .cast(pl.UInt32),
            pl.col("context_switch_count")
            .fill_null(0)
            .cast(pl.UInt32),
            pl.col("switch_details").fill_null(
                pl.lit([], dtype=pl.List(pl.String))
            ),
        )
        .select(list(empty_schema.keys()))
        .sort(["actor_id", "session_id"])
    )

    return workflow_report
