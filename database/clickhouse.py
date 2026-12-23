
import json
import logging

import clickhouse_connect

from config.settings import settings

logger = logging.getLogger(__name__)

_client = None


def get_clickhouse_client():
    """Create and reuse a ClickHouse connection."""
    global _client

    if _client is None:
        _client = clickhouse_connect.get_client(
            host=settings.CLICKHOUSE_HOST,
            port=settings.CLICKHOUSE_PORT,
            username=settings.CLICKHOUSE_USER,
            password=settings.CLICKHOUSE_PASSWORD,
            database=settings.CLICKHOUSE_DATABASE,
        )

        logger.info("Connected to ClickHouse successfully.")

    return _client


def create_activity_events_table():
    """Create the unified activity events table."""
    client = get_clickhouse_client()

    query = """
    CREATE TABLE IF NOT EXISTS activity_events
    (
        event_id UUID,
        source LowCardinality(String),
        event_type String,
        actor_id String,
        timestamp DateTime64(3, 'UTC'),
        project_id Nullable(String),
        duration_seconds Nullable(Float64),
        metadata String
    )
    ENGINE = MergeTree()
    PARTITION BY toYYYYMM(timestamp)
    ORDER BY (source, timestamp, event_id)
    """

    client.command(query)
    logger.info("activity_events table is ready.")


def insert_activity_events(events):
    """Insert ActivityEvent objects into ClickHouse."""
    if not events:
        return 0

    client = get_clickhouse_client()

    rows = [
        [
            str(event.event_id),
            event.source,
            event.event_type,
            event.actor_id,
            event.timestamp,
            event.project_id,
            event.duration_seconds,
            json.dumps(event.metadata, default=str),
        ]
        for event in events
    ]

    columns = [
        "event_id",
        "source",
        "event_type",
        "actor_id",
        "timestamp",
        "project_id",
        "duration_seconds",
        "metadata",
    ]

    client.insert(
        "activity_events",
        rows,
        column_names=columns,
    )

    return len(rows)
