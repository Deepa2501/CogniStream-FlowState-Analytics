# CogniStream Project Structure

## Overview
CogniStream follows a modular Python architecture to organize
data ingestion, processing, analytics, database operations and APIs.

## Directory Responsibilities

- ingestion: Collects activity events from GitHub, Jira, Slack and IDE sources.
- processing: Handles data cleaning and transformations.
- analytics: Contains flow-state, interruption and context-switching analysis.
- database: Organizes database schemas and storage operations.
- backend: Contains backend API modules.
- config: Stores centralized application configuration.
- tests: Contains automated tests.
- docs: Maintains project and technical documentation.

## Design Approach
Each module has a separate responsibility to support maintainability,
testing, scalability and future integration.
