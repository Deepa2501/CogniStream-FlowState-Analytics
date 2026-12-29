# CogniStream - Analytics Engineering Design

## 1. Purpose

The analytics module of CogniStream transforms processed developer activity events into meaningful workflow insights.

Its purpose is to understand developer focus patterns, interruptions, context switching, and workflow friction rather than measuring productivity through commits or lines of code.

## 2. Individual Module Scope

The analytics engineering contribution covers three primary modules:

### 2.1 Flow-State Analytics
- Identify continuous periods of development activity.
- Calculate focus duration.
- Analyze uninterrupted work blocks.
- Calculate average flow block duration.

### 2.2 Interruption Analytics
- Identify potential workflow interruptions.
- Calculate interruption frequency.
- Analyze interruption patterns and triggers where available.

### 2.3 Context-Switching Analytics
- Identify transitions between development tools and activities.
- Calculate context switch counts.
- Analyze switching patterns.
- Estimate context-switching tax when sufficient data is available.

## 3. Planned Analytics Metrics

| Metric | Purpose |
|---|---|
| Focus Duration | Measures continuous periods of development activity. |
| Interruption Frequency | Counts detected interruptions during work sessions. |
| Context Switch Count | Measures transitions between tools or activities. |
| Average Flow Block | Calculates average uninterrupted work duration. |
| Context-Switching Tax | Estimates time associated with workflow transitions and interruptions. |

## 4. Technology Stack

- Python: Analytics implementation.
- Polars: Data transformation and processing.
- ClickHouse: Analytical data storage and querying.
- Pytest: Analytics testing.

## 5. Data Processing Workflow

1. Receive processed developer activity events.
2. Validate required event fields.
3. Prepare data for analytical calculations.
4. Identify work sessions and potential interruptions.
5. Calculate context-switching patterns.
6. Generate aggregated analytics metrics.
7. Prepare structured outputs for backend integration.

## 6. Integration Requirements

- Analytics modules should remain independent and modular.
- Input and output contracts must be coordinated with the ingestion and database modules.
- Database queries should use agreed ClickHouse schemas.
- Analytics outputs should support future FastAPI integration.

## 7. Responsible Analytics

Flow-state and cognitive-load indicators are estimates derived from activity patterns. They are not direct measurements of a developer's mental state.

The analytics should support workflow improvement rather than employee surveillance or individual ranking.

## 8. Development Status

### 8.1 Flow-State Analytics — Implemented

The initial Flow-State Analytics Engine has been implemented using Python and Polars.

Implemented capabilities:

- Detects developer activity sessions using a configurable inactivity threshold.
- Uses a default session gap of 30 minutes.
- Groups events by developer and chronological timestamp.
- Calculates session start and end timestamps.
- Calculates the number of events in each session.
- Calculates focus duration in minutes.
- Supports empty datasets and validates required input columns.
- Supports custom session-gap thresholds.

### 8.2 Synthetic Dataset Validation

The analytics engine was validated using 120 synthetic developer activity events across five developers and four activity sources.

Validation results:

- 30 detected sessions.
- 6 sessions per developer.
- 4 events per session.
- Average session duration of 6 minutes.
- 21 automated tests passed.

### 8.3 Testing

Unit tests cover session detection, focus-duration calculation, event counting, empty datasets, missing columns, invalid thresholds, and custom thresholds.

### 8.4 Responsible Analytics

Focus duration represents the time between the first and last recorded events in a detected session. It is an activity-pattern-based estimate, not a direct measurement of uninterrupted cognitive focus.

Further analytics modules, including interruption detection and context-switching analysis, remain part of the development roadmap.