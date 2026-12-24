import polars as pl


def _validate_columns(df: pl.DataFrame, required: list[str]) -> None:
    missing = [
        column for column in required
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )


def context_switches_by_developer(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """Calculate context-switch counts for each developer."""

    _validate_columns(
        df,
        ["actor_id", "context_switch"]
    )

    return (
        df.group_by("actor_id")
        .agg(
            pl.col("context_switch")
            .cast(pl.Int64)
            .sum()
            .alias("total_context_switches")
        )
        .sort("actor_id")
    )


def source_transition_summary(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """Count transitions between activity sources."""

    _validate_columns(
        df,
        ["previous_source", "source", "context_switch"]
    )

    return (
        df.filter(
            pl.col("context_switch")
            & pl.col("previous_source").is_not_null()
        )
        .group_by(["previous_source", "source"])
        .agg(
            pl.len().alias("transition_count")
        )
        .sort(
            ["previous_source", "source"]
        )
    )


def daily_context_switch_trend(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """Calculate daily context-switch counts."""

    _validate_columns(
        df,
        ["timestamp", "context_switch"]
    )

    return (
        df.with_columns(
            pl.col("timestamp").dt.date().alias("activity_date")
        )
        .group_by("activity_date")
        .agg(
            pl.col("context_switch")
            .cast(pl.Int64)
            .sum()
            .alias("total_context_switches")
        )
        .sort("activity_date")
    )