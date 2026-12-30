import polars as pl

from analytics.flow_state.flow_state_analyzer import analyze_flow_state


def analyze_interruptions(
    events: pl.DataFrame,
    session_gap_minutes: int = 30,
) -> pl.DataFrame:
    """Analyze potential Slack notification interruptions per work session."""

    required_columns = {
        "actor_id",
        "timestamp",
        "source",
        "event_type",
    }
    missing_columns = required_columns - set(events.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if session_gap_minutes <= 0:
        raise ValueError("session_gap_minutes must be positive")

    sessions = analyze_flow_state(
        events,
        session_gap_minutes=session_gap_minutes,
    )

    if sessions.is_empty():
        return sessions.with_columns(
            pl.lit(0, dtype=pl.UInt32).alias("interruption_count"),
            pl.lit(0.0).alias("interruptions_per_hour"),
        )

    notifications = (
        events
        .filter(
            (pl.col("source") == "slack")
            & (pl.col("event_type") == "notification")
        )
        .with_columns(
            pl.col("timestamp")
            .cast(pl.String)
            .str.to_datetime(time_zone="UTC", strict=True)
        )
        .select(["actor_id", "timestamp"])
    )

    if notifications.is_empty():
        return (
            sessions
            .with_columns(
                pl.lit(0, dtype=pl.UInt32).alias("interruption_count")
            )
            .with_columns(
                pl.when(pl.col("focus_duration_minutes") > 0)
                .then(
                    pl.col("interruption_count")
                    / (pl.col("focus_duration_minutes") / 60)
                )
                .otherwise(0.0)
                .alias("interruptions_per_hour")
            )
        )

    interruption_counts = (
        notifications
        .join(sessions, on="actor_id", how="inner")
        .filter(
            (pl.col("timestamp") >= pl.col("session_start"))
            & (pl.col("timestamp") <= pl.col("session_end"))
        )
        .group_by(["actor_id", "session_id"])
        .agg(
            pl.len()
            .cast(pl.UInt32)
            .alias("interruption_count")
        )
    )

    return (
        sessions
        .join(
            interruption_counts,
            on=["actor_id", "session_id"],
            how="left",
        )
        .with_columns(
            pl.col("interruption_count").fill_null(0).cast(pl.UInt32)
        )
        .with_columns(
            pl.when(pl.col("focus_duration_minutes") > 0)
            .then(
                pl.col("interruption_count")
                / (pl.col("focus_duration_minutes") / 60)
            )
            .otherwise(0.0)
            .alias("interruptions_per_hour")
        )
        .sort(["actor_id", "session_id"])
    )
