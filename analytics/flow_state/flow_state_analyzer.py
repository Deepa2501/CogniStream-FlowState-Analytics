
import polars as pl


def analyze_flow_state(
    events: pl.DataFrame,
    session_gap_minutes: int = 30,
) -> pl.DataFrame:
    """
    Identify developer activity sessions using inactivity gaps.

    A new session starts when the gap between consecutive
    events exceeds the configured threshold.
    """

    required_columns = {"actor_id", "timestamp"}

    missing_columns = required_columns - set(events.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    if session_gap_minutes <= 0:
        raise ValueError("session_gap_minutes must be positive")

    if events.is_empty():
        return pl.DataFrame(
            schema={
                "actor_id": pl.String,
                "session_id": pl.UInt32,
                "session_start": pl.Datetime("us", "UTC"),
                "session_end": pl.Datetime("us", "UTC"),
                "event_count": pl.UInt32,
                "focus_duration_minutes": pl.Float64,
            }
        )

    prepared = (
        events
        .with_columns(
            pl.col("timestamp")
            .cast(pl.String)
            .str.to_datetime(time_zone="UTC", strict=True)
        )
        .sort(["actor_id", "timestamp"])
        .with_columns(
            pl.col("timestamp")
            .diff()
            .over("actor_id")
            .dt.total_minutes()
            .alias("gap_minutes")
        )
        .with_columns(
            (
                pl.col("gap_minutes").is_null()
                | (pl.col("gap_minutes") > session_gap_minutes)
            )
            .cast(pl.UInt32)
            .alias("new_session")
        )
        .with_columns(
            pl.col("new_session")
            .cum_sum()
            .over("actor_id")
            .alias("session_id")
        )
    )

    return (
        prepared
        .group_by(["actor_id", "session_id"])
        .agg(
            pl.col("timestamp").min().alias("session_start"),
            pl.col("timestamp").max().alias("session_end"),
            pl.len().alias("event_count"),
        )
        .with_columns(
            (
                pl.col("session_end") - pl.col("session_start")
            )
            .dt.total_minutes()
            .cast(pl.Float64)
            .alias("focus_duration_minutes")
        )
        .sort(["actor_id", "session_id"])
    )
