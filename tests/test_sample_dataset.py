import polars as pl


def test_sample_dataset_has_120_events():
    df = pl.read_csv("data/raw/sample_events.csv")
    assert df.height == 120


def test_each_source_has_30_events():
    df = pl.read_csv("data/raw/sample_events.csv")

    counts = df.group_by("source").len()

    assert counts.height == 4
    assert counts["len"].to_list() == [30, 30, 30, 30]


def test_event_ids_are_unique():
    df = pl.read_csv("data/raw/sample_events.csv")

    assert df["event_id"].n_unique() == 120
