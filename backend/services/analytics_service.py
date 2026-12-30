
import json

import polars as pl

from database.clickhouse import get_clickhouse_client
from processing.cleaning.event_cleaner import clean_activity_events
from processing.transformations.activity_transformer import (
    transform_activity_events,
)
from processing.transformations.developer_analytics import (
    summarize_developer_activity,
    summarize_source_activity,
)
from processing.transformations.context_switch_analytics import (
    context_switches_by_developer,
    source_transition_summary,
    daily_context_switch_trend,
)
from processing.transformations.flow_state_analytics import (
    build_focus_sessions,
    summarize_focus_sessions,
)



def fetch_activity_events() -> pl.DataFrame:
    """Fetch activity events from ClickHouse."""

    client = get_clickhouse_client()

    result = client.query(
        """
        SELECT
            event_id,
            source,
            event_type,
            actor_id,
            timestamp,
            project_id,
            duration_seconds,
            metadata
        FROM activity_events
        ORDER BY actor_id, timestamp, event_id
        """
    )

    columns = result.column_names
    records = []

    for row in result.result_rows:
        record = dict(zip(columns, row))
        record["event_id"] = str(record["event_id"])
        records.append(record)

    if not records:
        return pl.DataFrame(
            schema={
                "event_id": pl.String,
                "source": pl.String,
                "event_type": pl.String,
                "actor_id": pl.String,
                "timestamp": pl.Datetime(
                    time_unit="ms",
                    time_zone="UTC",
                ),
                "project_id": pl.String,
                "duration_seconds": pl.Float64,
                "metadata": pl.String,
            }
        )

    return pl.DataFrame(
        records,
        infer_schema_length=None,
    )


def get_processed_activity_events() -> pl.DataFrame:
    """Fetch, clean and transform activity events."""

    df = fetch_activity_events()

    if df.is_empty():
        return df

    return transform_activity_events(
        clean_activity_events(df)
    )


def get_developer_analytics() -> list[dict]:
    df = get_processed_activity_events()

    if df.is_empty():
        return []

    return summarize_developer_activity(df).to_dicts()


def get_source_analytics() -> list[dict]:
    df = get_processed_activity_events()

    if df.is_empty():
        return []

    return summarize_source_activity(df).to_dicts()


def get_context_switch_analytics() -> dict:
    df = get_processed_activity_events()

    if df.is_empty():
        return {
            "by_developer": [],
            "source_transitions": [],
            "daily_trend": [],
        }

    return {
        "by_developer": context_switches_by_developer(
            df
        ).to_dicts(),
        "source_transitions": source_transition_summary(
            df
        ).to_dicts(),
        "daily_trend": daily_context_switch_trend(
            df
        ).to_dicts(),
    }


def get_focus_session_analytics(
    inactivity_threshold_seconds: int = 1800,
) -> list[dict]:
    df = get_processed_activity_events()

    if df.is_empty():
        return []

    sessions = build_focus_sessions(
        df,
        inactivity_threshold_seconds,
    )

    return summarize_focus_sessions(
        sessions
    ).to_dicts()


def get_overview_analytics() -> dict:
    df = get_processed_activity_events()

    if df.is_empty():
        return {
            "total_events": 0,
            "total_developers": 0,
            "total_context_switches": 0,
            "total_sources": 0,
        }

    return {
        "total_events": df.height,
        "total_developers": df["actor_id"].n_unique(),
        "total_context_switches": int(
            df["context_switch"].sum()
        ),
        "total_sources": df["source"].n_unique(),
    }
