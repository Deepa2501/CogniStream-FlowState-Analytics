

import polars as pl

from analytics.flow_state.flow_state_analyzer import analyze_flow_state


def analyze_context_switching(
    events: pl.DataFrame,
    session_gap_minutes: int = 30,
) -> pl.DataFrame:
    """Analyze source and project transitions within developer sessions."""

    required_columns = {
        "actor_id",
        "timestamp",
        "source",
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
        "source_switch_count": pl.UInt32,
        "project_switch_count": pl.UInt32,
        "context_switch_count": pl.UInt32,
        "switch_details": pl.List(pl.String),
    }

    if events.is_empty():
        return pl.DataFrame(schema=empty_schema)

    sessions = analyze_flow_state(
        events,
        session_gap_minutes=session_gap_minutes,
    )

    if sessions.is_empty():
        return pl.DataFrame(schema=empty_schema)

    prepared = (
        events
        .with_columns(
            pl.col("timestamp")
            .cast(pl.String)
            .str.to_datetime(time_zone="UTC", strict=True)
        )
        .join(
            sessions.select(
                ["actor_id", "session_id", "session_start", "session_end"]
            ),
            on="actor_id",
            how="inner",
        )
        .filter(
            (pl.col("timestamp") >= pl.col("session_start"))
            & (pl.col("timestamp") <= pl.col("session_end"))
        )
        .sort(["actor_id", "session_id", "timestamp"])
        .with_columns(
            pl.col("source")
            .shift(1)
            .over(["actor_id", "session_id"])
            .alias("previous_source"),
            pl.col("project_id")
            .shift(1)
            .over(["actor_id", "session_id"])
            .alias("previous_project"),
        )
    )

    prepared = prepared.with_columns(
        (
            pl.col("source") != pl.col("previous_source")
        ).fill_null(False).alias("source_changed"),
        (
            pl.col("project_id").is_not_null()
            & pl.col("previous_project").is_not_null()
            & (pl.col("project_id") != pl.col("previous_project"))
        ).fill_null(False).alias("project_changed"),
    )

    prepared = prepared.with_columns(
        (
            pl.col("source_changed") | pl.col("project_changed")
        ).alias("context_changed")
    )

    prepared = prepared.with_columns(
        pl.when(pl.col("context_changed"))
        .then(
            pl.concat_str(
                [
                    pl.lit("source:"),
                    pl.col("previous_source").fill_null("unknown"),
                    pl.lit(" -> "),
                    pl.col("source"),
                    pl.lit(" | project:"),
                    pl.col("previous_project").fill_null("unknown"),
                    pl.lit(" -> "),
                    pl.col("project_id").fill_null("unknown"),
                ]
            )
        )
        .otherwise(None)
        .alias("switch_detail")
    )

    return (
        prepared
        .group_by(["actor_id", "session_id"])
        .agg(
            pl.col("session_start").first(),
            pl.col("session_end").first(),
            pl.col("source_changed")
            .sum()
            .cast(pl.UInt32)
            .alias("source_switch_count"),
            pl.col("project_changed")
            .sum()
            .cast(pl.UInt32)
            .alias("project_switch_count"),
            pl.col("context_changed")
            .sum()
            .cast(pl.UInt32)
            .alias("context_switch_count"),
            pl.col("switch_detail")
            .drop_nulls()
            .alias("switch_details"),
        )
        .sort(["actor_id", "session_id"])
    )
