import polars as pl
import pytest

from processing.cleaning.event_cleaner import clean_activity_events


@pytest.fixture
def sample_events():
    return pl.DataFrame({
        "event_id": ["id1", "id1", "id2", "id3", "id4"],
        "source": ["github", "github", "slack", "jira", "ide"],
        "event_type": ["commit", "commit", "message", "issue", "session"],
        "actor_id": ["user1", "user1", "user2", "user3", "user4"],
        "timestamp": [
            "2026-12-24T10:00:00Z",
            "2026-12-24T10:00:00Z",
            "2026-12-24T11:00:00Z",
            "invalid-date",
            "2026-12-24T12:00:00Z",
        ],
        "duration_seconds": [None, None, None, 100.0, -10.0],
    })


def test_removes_duplicate_event_ids(sample_events):
    cleaned = clean_activity_events(sample_events)

    assert cleaned["event_id"].n_unique() == cleaned.height


def test_removes_invalid_timestamps(sample_events):
    cleaned = clean_activity_events(sample_events)

    assert cleaned["timestamp"].null_count() == 0


def test_removes_negative_durations(sample_events):
    cleaned = clean_activity_events(sample_events)

    durations = cleaned["duration_seconds"].drop_nulls()

    assert all(value >= 0 for value in durations.to_list())


def test_preserves_null_durations(sample_events):
    cleaned = clean_activity_events(sample_events)

    assert cleaned["duration_seconds"].null_count() == 2


def test_raises_error_for_missing_required_columns():
    df = pl.DataFrame({
        "event_id": ["id1"],
        "source": ["github"],
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        clean_activity_events(df)


def test_preserves_valid_events(sample_events):
    cleaned = clean_activity_events(sample_events)

    assert cleaned.height == 2
    assert set(cleaned["event_id"].to_list()) == {"id1", "id2"}