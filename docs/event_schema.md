# CogniStream Event Schema

## Overview
CogniStream uses a standardized event schema to collect
developer activity from multiple sources.

## Supported Sources
- GitHub
- Jira
- Slack
- IDE (VSCode / ActivityWatch)

## Event Fields

| Field | Type | Description |
|---|---|---|
| event_id | UUID | Unique event identifier |
| source | String | Activity source |
| event_type | String | Type of activity |
| actor_id | String | Developer identifier |
| timestamp | Datetime | UTC event timestamp |
| project_id | String | Project identifier |
| duration_seconds | Float | Optional activity duration |
| metadata | JSON | Additional event information |

## Data Quality Rules
- Event IDs must be unique.
- Source must be one of the four supported sources.
- Required fields must not be null.
- Duration must be non-negative when provided.
- Timestamps use UTC.
- Metadata must not contain private message content.

## Synthetic Dataset
A sample dataset contains 120 synthetic events:
30 events per source.

Dataset location: data/raw/sample_events.csv
