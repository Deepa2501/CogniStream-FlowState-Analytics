import polars as pl


def summarize_developer_activity(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """
    Generate developer-level activity metrics.

    Metrics:
    - Total activity events
    - Average gap between consecutive events
    - Total context switches
    - Total IDE activity duration
    """

    required_columns = [
        "actor_id",
        "source",
        "time_since_previous_seconds",
        "context_switch",
        "duration_seconds",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    summary = (
        df.group_by("actor_id")
        .agg(
            pl.len().alias("total_events"),

            pl.col("time_since_previous_seconds")
            .filter(
                pl.col("time_since_previous_seconds") > 0
            )
            .mean()
            .alias("average_activity_gap_seconds"),

            pl.col("context_switch")
            .cast(pl.Int64)
            .sum()
            .alias("total_context_switches"),

            pl.when(pl.col("source") == "ide")
            .then(pl.col("duration_seconds"))
            .otherwise(None)
            .sum()
            .alias("total_ide_duration_seconds"),
        )
        .sort("actor_id")
    )

    return summary


def summarize_source_activity(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """
    Calculate event counts for each developer and source.
    """

    required_columns = ["actor_id", "source"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return (
        df.group_by(["actor_id", "source"])
        .agg(
            pl.len().alias("event_count")
        )
        .sort(["actor_id", "source"])
    )