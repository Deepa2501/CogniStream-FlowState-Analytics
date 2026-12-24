import polars as pl
import pytest

from processing.transformations.context_switch_analytics import (
    context_switches_by_developer,
    source_transition_summary,
    daily_context_switch_trend,
)


@pytest.fixture
def sample_data():
    return pl.DataFrame({
        "actor_id": ["dev1", "dev1", "dev1", "dev2"],
        "previous_source": [None, "github", "ide", None],
        "source": ["github", "ide", "slack", "github"],
        "context_switch": [False, True, True, False],
        "timestamp": [
            "2026-12-15T09:00:00",
            "2026-12-15T10:00:00",
            "2026-12-15T11:00:00",
            "2026-12-16T09:00:00",
        ],
    }).with_columns(
        pl.col("timestamp").str.to_datetime()
    )


def test_context_switches_by_developer(sample_data):
    result = context_switches_by_developer(sample_data)

    assert result.height == 2

    dev1 = result.filter(
        pl.col("actor_id") == "dev1"
    )["total_context_switches"][0]

    assert dev1 == 2


def test_source_transition_summary(sample_data):
    result = source_transition_summary(sample_data)

    assert result.height == 2

    github_to_ide = result.filter(
        (pl.col("previous_source") == "github")
        & (pl.col("source") == "ide")
    )["transition_count"][0]

    assert github_to_ide == 1


def test_daily_context_switch_trend(sample_data):
    result = daily_context_switch_trend(sample_data)

    assert result.height == 2

    first_day = result.filter(
        pl.col("activity_date") == pl.date(2026, 12, 15)
    )["total_context_switches"][0]

    assert first_day == 2


def test_missing_columns_raise_error():
    df = pl.DataFrame({"actor_id": ["dev1"]})

    with pytest.raises(ValueError):
        context_switches_by_developer(df)

    with pytest.raises(ValueError):
        source_transition_summary(df)

    with pytest.raises(ValueError):
        daily_context_switch_trend(df)