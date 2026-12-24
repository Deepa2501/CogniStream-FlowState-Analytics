import polars as pl


def clean_activity_events(df: pl.DataFrame) -> pl.DataFrame:
    """
    Clean developer activity events using Polars.

    - Remove duplicate event IDs.
    - Remove rows with missing required fields.
    - Normalize timestamps to UTC.
    - Remove invalid timestamps.
    - Remove negative durations.
    """

    required_columns = [
        "event_id",
        "source",
        "event_type",
        "actor_id",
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

    cleaned = (
        df
        .drop_nulls(subset=required_columns)
        .unique(
            subset=["event_id"],
            keep="first",
            maintain_order=True
        )
        .with_columns(
            pl.col("timestamp")
            .cast(pl.String)
            .str.to_datetime(
                time_zone="UTC",
                strict=False
            )
        )
    )

    cleaned = cleaned.filter(
        pl.col("timestamp").is_not_null()
    )

    if "duration_seconds" in cleaned.columns:
        cleaned = cleaned.filter(
            pl.col("duration_seconds").is_null()
            | (pl.col("duration_seconds") >= 0)
        )

    return cleaned