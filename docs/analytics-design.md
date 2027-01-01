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
### 8.5 Interruption Analytics — Implemented

The Interruption Analytics Engine has been implemented using Python and Polars.

Implemented capabilities:

- Identifies Slack notification events as potential workflow interruptions.
- Excludes ordinary Slack channel activity from interruption counts.
- Reuses Flow-State session detection with a configurable inactivity threshold.
- Associates notifications with their developer work sessions.
- Calculates interruption counts per session and developer.
- Calculates interruption frequency per hour of recorded session duration.
- Handles empty datasets, missing columns, sessions without notifications, and zero-duration sessions.

### 8.6 Synthetic Dataset Validation

The engine was validated using the 120-event synthetic dataset.

Validation results:

- 30 detected work sessions across five developers.
- 15 potential Slack notification interruptions.
- 3 potential interruptions per developer.
- 6 sessions per developer.
- Average recorded session duration of 6 minutes.
- 29 automated tests passed across the project.

### 8.7 Responsible Interpretation

A Slack notification is classified as a potential interruption, not proof of an actual distraction or cognitive disruption.

Interruption frequency is an activity-based estimate calculated from notifications associated with detected sessions. Notifications outside a session's recorded activity boundaries are not assigned to that session.


### 8.8 Context-Switching Analytics — Implemented

The Context-Switching Analytics Engine has been implemented using Python and Polars.

Implemented capabilities:

- Detects transitions between development tools using consecutive event sources.
- Detects project transitions when both previous and current project IDs are available.
- Calculates source switch count, project switch count, and unique context switch count.
- Counts a transition only once when both source and project change together.
- Generates readable switch details showing previous and current source and project.
- Reuses Flow-State session detection with a configurable inactivity threshold.
- Prevents context switches from being counted across separate work sessions.
- Handles null project IDs, empty datasets, missing columns, and invalid session thresholds.

### 8.9 Testing and Validation

The Context-Switching Analytics Engine is covered by 11 automated unit tests.

Tests cover:

- Source and project switch detection.
- Unique context switch calculation.
- Switch detail generation.
- No-switch scenarios.
- Session boundary handling.
- Null project handling.
- Empty datasets and missing required columns.
- Invalid and custom session thresholds.

All 11 context-switching unit tests passed.

### 8.10 Responsible Interpretation

Context switches represent observable transitions between development tools or projects. They do not directly measure cognitive disruption or mental workload.

Context-switching tax is not currently calculated because reliable recovery-time data is not yet available. It remains a planned metric for future development.


## 16. Unified Developer Workflow Analytics Engine

The Unified Developer Workflow Analytics Engine combines the
outputs of three independent analytics modules:

- Flow-State Analytics
- Interruption Analytics
- Context-Switching Analytics

### Objective

Provide a consolidated session-level report that helps analyze
developer productivity, focus duration, interruptions, and
context-switching behavior.

### Implementation

Module: `analytics/workflow_analytics/workflow_analyzer.py`

Function: `analyze_developer_workflow()`

The engine reuses the existing analytics modules and merges
their results using `actor_id` and `session_id`.

### Output Metrics

- Actor ID
- Session ID
- Session Start and End
- Event Count
- Focus Duration (minutes)
- Interruption Count
- Interruptions per Hour
- Source Switch Count
- Project Switch Count
- Context Switch Count
- Switch Details

### Validation

- Supports configurable session-gap thresholds.
- Handles empty datasets.
- Validates required input columns.
- Fills missing interruption and context-switch metrics
  with appropriate zero values.
- Maintains consistent session-level output.

### Testing

Added `tests/test_workflow_analyzer.py` with 9 test cases.

Full project test suite: 49 tests passed.
