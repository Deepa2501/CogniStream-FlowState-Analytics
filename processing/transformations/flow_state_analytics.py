
import polars as pl


def build_focus_sessions(
    df: pl.DataFrame,
    inactivity_threshold_seconds: int = 1800,
) -> pl.DataFrame:
    """Build inferred activity sessions for each developer."""

    required_columns = [
        "actor_id",
        "timestamp",
        "time_since_previous_seconds",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if inactivity_threshold_seconds <= 0:
        raise ValueError(
            "Inactivity threshold must be greater than zero."
        )

    if df.is_empty():
        return df.with_columns(
            pl.Series("session_start", [], dtype=pl.Boolean),
            pl.Series("session_id", [], dtype=pl.Int64),
        )

    ordered = df.sort(["actor_id", "timestamp"])

    ordered = ordered.with_columns(
        (
            pl.col("time_since_previous_seconds").is_null()
            | (
                pl.col("time_since_previous_seconds")
                > inactivity_threshold_seconds
            )
        )
        .alias("session_start")
    )

    return ordered.with_columns(
        pl.col("session_start")
        .cast(pl.Int64)
        .cum_sum()
        .over("actor_id")
        .alias("session_id")
    )


def summarize_focus_sessions(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """Summarize inferred activity sessions by developer."""

    required_columns = [
        "actor_id",
        "session_id",
        "timestamp",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if df.is_empty():
        return pl.DataFrame(
            schema={
                "actor_id": pl.String,
                "total_focus_sessions": pl.UInt32,
                "average_session_duration_seconds": pl.Float64,
                "longest_session_duration_seconds": pl.Float64,
            }
        )

    sessions = (
        df.group_by(["actor_id", "session_id"])
        .agg(
            (
                pl.col("timestamp").max()
                - pl.col("timestamp").min()
            )
            .dt.total_seconds()
            .alias("session_duration_seconds")
        )
    )

    return (
        sessions
        .group_by("actor_id")
        .agg(
            pl.len().alias("total_focus_sessions"),
            pl.col("session_duration_seconds")
            .mean()
            .alias("average_session_duration_seconds"),
            pl.col("session_duration_seconds")
            .max()
            .alias("longest_session_duration_seconds"),
        )
        .sort("actor_id")
    )
