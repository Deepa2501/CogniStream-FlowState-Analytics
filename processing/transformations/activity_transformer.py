import polars as pl


def transform_activity_events(df: pl.DataFrame) -> pl.DataFrame:
    """
    Transform cleaned developer activity events.

    Adds previous-event details, time gaps and
    a preliminary context-switch indicator.
    """

    required_columns = [
        "event_id",
        "actor_id",
        "source",
        "timestamp",
        "project_id",
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    transformed = (
        df
        .sort(["actor_id", "timestamp", "event_id"])
        .with_columns(
            pl.col("timestamp")
            .shift(1)
            .over("actor_id")
            .alias("previous_timestamp"),

            pl.col("source")
            .shift(1)
            .over("actor_id")
            .alias("previous_source"),

            pl.col("project_id")
            .shift(1)
            .over("actor_id")
            .alias("previous_project"),
        )
        .with_columns(
            (
                pl.col("timestamp") - pl.col("previous_timestamp")
            )
            .dt.total_seconds()
            .alias("time_since_previous_seconds"),
        )
        .with_columns(
            (
                pl.when(
                    pl.col("time_since_previous_seconds") > 0
                )
                .then(
                    (pl.col("source") != pl.col("previous_source"))
                    | (
                        pl.col("project_id")
                        != pl.col("previous_project")
                    )
                )
                .otherwise(False)
                .fill_null(False)
            )
            .alias("context_switch")
        )
    )

    return transformed