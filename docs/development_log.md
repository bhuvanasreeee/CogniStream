# CogniStream – Development Log

This document records the daily development progress of CogniStream throughout its 28-day development roadmap.

## Week 1 – Project Foundation and Data Extraction

### Day 1 – Project Setup (15 December 2026)

- Created and cloned the CogniStream GitHub repository.
- Established the initial project folder structure.
- Created a Python virtual environment.
- Installed initial Python dependencies.
- Created `.gitignore` and `requirements.txt`.
- Verified the Python environment.
- Completed the initial GitHub commit and push.

**Status:** Completed.

### Day 2 – Configuration and Event Schema (16 December 2026)

- Created `.env.example` for project configuration.
- Implemented `config.py` to load project settings.
- Designed a common developer activity event schema.
- Created event validation logic.
- Prepared sample JSON datasets for GitHub, Slack and IDE events.
- Implemented validation for all seven sample events.
- Committed and pushed the changes.

**Status:** Completed.

### Day 3 – GitHub Event Extraction (17 December 2026)

- Developed `ingestion/github_extractor.py`.
- Read mock GitHub activity events from JSON.
- Generated processed GitHub event output.
- Implemented extraction logging.
- Successfully extracted two sample events.
- Committed and pushed the changes.

**Status:** Completed.

### Day 4 – Slack Event Extraction (18 December 2026)

- Developed `ingestion/slack_extractor.py`.
- Read mock Slack activity events.
- Generated processed Slack event output.
- Implemented extraction logging.
- Successfully extracted two sample events.
- Committed and pushed the changes.

**Status:** Completed.

### Day 5 – IDE Activity Extraction (19 December 2026)

- Developed `ingestion/ide_extractor.py`.
- Read mock IDE activity events.
- Generated processed IDE event output.
- Implemented extraction logging.
- Successfully extracted three sample events.
- Committed and pushed the changes.

**Status:** Completed.

### Day 6 – Apache Airflow Setup and Orchestration (20–21 December 2026)

- Installed and configured Docker Desktop with the WSL2 backend.
- Downloaded the Apache Airflow 3.4.1 Docker Compose configuration.
- Configured Airflow services and project directory mounting.
- Initialized the Airflow environment successfully.
- Created the DAG `cognistream_daily_extraction`.
- Configured three extraction tasks:
  - `extract_github_events`
  - `extract_slack_events`
  - `extract_ide_events`
- Configured daily scheduling and task retry settings.
- Verified that Airflow detected the DAG.
- Triggered a manual DAG run successfully.
- Verified all three extraction output files and their logs.
- Committed and pushed the Airflow implementation.

**Status:** Completed – Manual orchestration verified.

### Day 7 – React, Vite and Tremor Frontend Setup (22 December 2026)

- Verified the Airflow environment and inspected DAG execution.
- Created the React frontend using Vite.
- Installed Node.js and npm dependencies.
- Configured React 18.3.1 for Tremor compatibility.
- Installed and configured Tailwind CSS.
- Installed Tremor React components.
- Created an initial dashboard component in `frontend/src/App.jsx`.
- Added a sample Total Commits metric card.
- Started the Vite development server.
- Verified the frontend at `http://localhost:5173/`.
- Confirmed that the Tremor card rendered successfully.

**Status:** Completed – Initial frontend foundation established.

**Note:** The displayed commit metric is temporary test data, not a live GitHub metric.

## Week 1 Summary

The first week established the project foundation, mock developer activity extraction pipelines, Airflow orchestration, and the initial React dashboard.

### Completed components

- Python project environment and configuration.
- Common developer activity event schema.
- Mock GitHub, Slack and IDE extractors.
- Apache Airflow environment and daily extraction DAG.
- React + Vite frontend.
- Tailwind CSS and Tremor React setup.

### Known issue

The scheduled Airflow run on 22 December 2026 encountered task execution API timeouts. A subsequent manual DAG run completed successfully. Scheduled execution reliability still requires further verification.

## Upcoming Development

### Week 2 – Analytical Database and Data Processing

- Set up ClickHouse.
- Design analytical event tables.
- Clean and transform JSON event data using Polars.
- Load processed events into ClickHouse.
- Develop initial dashboard metrics.

### Week 3 – Flow-State and Context-Switching Analytics

- Develop uninterrupted flow-block detection.
- Implement SQL and Polars analytical logic.
- Identify context switches and workflow interruptions.
- Calculate flow-state metrics.
- Integrate analytical results into dashboard charts.

### Week 4 – Backend Integration and Final Dashboard

- Develop the FastAPI backend.
- Connect FastAPI to ClickHouse.
- Create secure analytical API endpoints.
- Integrate backend data with React.
- Polish and test the complete dashboard.
- Prepare the final project review.

---
## Day 8 – 23 December 2026: ClickHouse Database Setup

### Work Completed
- Set up ClickHouse using Docker Compose.
- Created `database/docker-compose.yml`.
- Started the ClickHouse server successfully.
- Configured persistent Docker volume storage for database data.
- Verified the ClickHouse container was running.
- Checked the installed ClickHouse version: 26.12.4.14.
- Created the `cognistream` database.
- Verified the database using `SHOW DATABASES`.
- Successfully executed a test SQL query.

### Outcome
ClickHouse is running successfully, and the CogniStream database is ready for developer activity event storage and analytics.

### Next Step
Create the event tables and define the database schema.
## Day 9 – 24 December 2026: ClickHouse Event Schema and Data Storage

### Work Completed
- Started the existing ClickHouse Docker container.
- Verified the existing `cognistream` database.
- Created the unified `developer_events` table.
- Defined six columns: event_id, developer_id, source, event_type, timestamp and details.
- Used the MergeTree table engine with developer and timestamp ordering.
- Inserted seven sample developer activity events.
- Stored events from GitHub, Slack and IDE sources.
- Verified all inserted records using SELECT.
- Executed SQL aggregation to count events by source.

### Event Distribution

|--------|------------------|
| Source | Number of Events |
|--------|------------------|
| GitHub |        2         |
| IDE    |        3         |
| Slack  |        2         |
| Total  |        7         |
|--------|------------------|

### Outcome
Successfully created and tested the unified ClickHouse event storage table. Developer activity events from multiple sources can now be stored and queried using SQL.

### Next Step
Prepare Polars-based JSON event cleaning and transformation.

## Day 10 – 25 December 2026: Polars Event Cleaning and Transformation

### Work Completed
- Verified the existing Polars installation.
- Inspected extracted GitHub, Slack and IDE JSON files.
- Created `processing/clean_events.py`.
- Loaded event data from all three JSON files.
- Combined the events into one unified dataset using Polars.
- Validated required event fields.
- Converted nested details objects into JSON strings.
- Converted timestamp strings into datetime values.
- Removed duplicate event IDs.
- Sorted events chronologically.
- Saved the cleaned dataset in Parquet format.
- Verified the cleaned dataset contains seven events.
- Checked the final DataFrame schema and event distribution.

### Event Distribution
|-----------|-------|
| Source    | Events|
|-----------|-------|
| GitHub    | 2     |
| IDE       | 3     |
| Slack     | 2     |
| **Total** | **7** |
|-----------|-------|
### Output File
`data/processed/cleaned_developer_events.parquet`

### Outcome
Successfully implemented and tested the Polars-based event cleaning and transformation pipeline. The three extracted JSON datasets are combined into a unified, cleaned Parquet dataset.

### Next Step
Load the cleaned developer activity events into ClickHouse.
## Day 11 – Loading Cleaned Events into ClickHouse

**Date:** 26 December 2026

### Completed Work
1. Configured Python connectivity using clickhouse-connect.
2. Configured local ClickHouse credentials using environment variables.
3. Created the developer_events_cleaned table.
4. Developed processing/load_events_to_clickhouse.py.
5. Loaded the cleaned Parquet dataset into ClickHouse.
6. Verified 7 existing records.
7. Confirmed duplicate checking skips previously inserted event IDs.

### Result
The cleaned developer events are available in ClickHouse.
The Python loader can skip existing records when executed again.

## Day 12 – Developer Analytics Dashboard

**Date:** 27 December 2026

### Completed Work
1. Improved the React dashboard layout and styling.
2. Added five KPI cards.
3. Installed and integrated Recharts.
4. Created an Events by Source bar chart.
5. Created an Event Distribution pie chart.
6. Added three Developer Activity Summary cards.
7. Verified the dashboard in the browser.
8. Successfully completed the production build.

### Result
The React dashboard displays verified sample event metrics and visual analytics.

### Pending
Connect the dashboard to the backend API for live database-driven metrics.

## Day 13 – Dashboard Data Validation and Integration Testing

**Date:** 27 December 2026

### Completed Work
1. Verified event counts by source using ClickHouse.
2. Verified all seven event types.
3. Validated coding, communication and repository activity counts.
4. Added the Developer Event Types bar chart.
5. Improved chart spacing and dashboard layout.
6. Successfully tested the production build.

### Validation Results
- Total events: 7
- Unique developers: 1
- GitHub events: 2
- IDE events: 3
- Slack events: 2
- Coding events: 3
- Communication events: 2
- Repository events: 2

### Pending
Dynamic dashboard data retrieval through FastAPI remains pending.

## Day 14 – Week 3  Review and Validation

### Completed Work
1. Verified the ClickHouse `developer_events_cleaned` table schema.
2. Confirmed that the table contains 7 developer activity events.
3. Verified 1 unique developer in the sample dataset.
4. Validated event distribution across GitHub, IDE and Slack.
5. Reviewed the React dashboard and its analytics charts.
6. Ran the frontend production build successfully.

### Validation Results
|-------------------|-----------------|
| Metric            | Verified Result |
|-------------------|-----------------|
| Total Events      |        7        |
| Unique Developers |        1        |
| GitHub Events     |        2        |
| IDE Events        |        3        |
| Slack Events      |        2        |
|-------------------|-----------------|
### Build Validation
- Command: `npm.cmd run build --prefix frontend`
- Result: Successful production build.
- Non-blocking warnings: Tailwind utility detection and JavaScript bundle size.

### Pending Work
- Connect the dashboard to live data through FastAPI.
- Replace hardcoded dashboard values with dynamically retrieved data.
- Optimize frontend bundle size.

### Week 3 Outcome
The ClickHouse database, cleaned event dataset and React analytics dashboard are established and validated. The project is ready to proceed to the next development phase.

## Day 15 – Coding Session Detection

### Completed Work
1. Reviewed developer activity events stored in ClickHouse.
2. Classified coding, communication and repository events.
3. Created `docs/flow_state_rules.md` to document initial detection rules.
4. Implemented coding-session detection using Python and Polars.
5. Identified coding session start and stop events.
6. Calculated session duration and potential context switches.
7. Exported session results into CSV and Parquet files.
8. Verified the generated CSV output.

### Validation Results
- Developer: DEV001
- Completed coding sessions: 1
- Session duration: 120 minutes
- Potential context switches: 2
- Session status: Completed

### Generated Files
- `processing/detect_coding_sessions.py`
- `data/processed/coding_sessions.csv`
- `data/processed/coding_sessions.parquet`
- `docs/flow_state_rules.md`

### Limitations
The current dataset contains only seven sample events. Communication events are treated as potential context switches, not confirmed interruptions. Actual uninterrupted coding duration is not yet calculated.

## Day 16 – Context-Switching Analysis

### Completed Work
1. Created a Python context-switch analysis module using Polars.
2. Loaded cleaned developer events and detected coding sessions.
3. Identified communication events occurring within coding sessions.
4. Classified Slack messages as Team Messages.
5. Classified direct mentions as Direct Mentions.
6. Calculated elapsed time from coding-session start.
7. Exported results into CSV and Parquet formats.
8. Verified the generated CSV output.

### Validation Results
- Total potential context switches: 2
- Team Messages: 1
- Direct Mentions: 1
- First event: 15 minutes after session start.
- Second event: 45 minutes after session start.

### Generated Files
- `processing/analyze_context_switches.py`
- `data/processed/context_switches.csv`
- `data/processed/context_switches.parquet`

### Limitations
Communication events are potential context-switch indicators, not confirmed interruptions. The current analysis uses a small sample dataset.

## Day 17 – Flow-State Metrics Calculation

### Completed Work
1. Created a flow metrics calculation module using Python and Polars.
2. Loaded cleaned developer events, coding sessions and context-switch records.
3. Calculated coding-session duration.
4. Counted coding events within each session.
5. Calculated potential context-switch frequency per hour.
6. Exported results into CSV and Parquet formats.
7. Verified the generated CSV output.

### Validation Results
- Developer: DEV001
- Sessions analyzed: 1
- Session duration: 120 minutes
- Coding events: 3
- Potential context switches: 2
- Potential switches per hour: 1.0

### Generated Files
- `processing/calculate_flow_metrics.py`
- `data/processed/flow_metrics.csv`
- `data/processed/flow_metrics.parquet`

### Limitations
These are sample-based activity metrics, not scientifically validated flow-state measurements. More developer activity data is required for meaningful analysis.



**Project:** CogniStream  
**Development Period:** 15 December 2026 – 11 January 2027  
**Roadmap:** 28 Days