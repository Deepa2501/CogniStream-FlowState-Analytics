import polars as pl
import pytest

from processing.transformations.developer_analytics import (
    summarize_developer_activity,
    summarize_source_activity,
)


@pytest.fixture
def sample_transformed_data():
    return pl.DataFrame({
        "actor_id": ["dev1", "dev1", "dev1", "dev2"],
        "source": ["github", "ide", "slack", "github"],
        "time_since_previous_seconds": [None, 300.0, 600.0, None],
        "context_switch": [False, True, True, False],
        "duration_seconds": [None, 120.0, None, None],
    })


def test_developer_activity_summary(sample_transformed_data):
    result = summarize_developer_activity(
        sample_transformed_data
    )

    assert result.height == 2

    dev1 = result.filter(
        pl.col("actor_id") == "dev1"
    ).row(0, named=True)

    assert dev1["total_events"] == 3
    assert dev1["average_activity_gap_seconds"] == 450.0
    assert dev1["total_context_switches"] == 2
    assert dev1["total_ide_duration_seconds"] == 120.0


def test_source_activity_summary(sample_transformed_data):
    result = summarize_source_activity(
        sample_transformed_data
    )

    assert result.height == 4

    dev1_ide = result.filter(
        (pl.col("actor_id") == "dev1")
        & (pl.col("source") == "ide")
    ).row(0, named=True)

    assert dev1_ide["event_count"] == 1


def test_developer_summary_missing_columns():
    df = pl.DataFrame({
        "actor_id": ["dev1"],
        "source": ["github"],
    })

    with pytest.raises(ValueError):
        summarize_developer_activity(df)


def test_source_summary_missing_columns():
    df = pl.DataFrame({
        "actor_id": ["dev1"],
    })

    with pytest.raises(ValueError):
        summarize_source_activity(df)