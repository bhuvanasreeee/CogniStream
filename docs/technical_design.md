# CogniStream – Technical Design

## 1. Project Overview

CogniStream is a developer workflow analytics platform that combines activity events from GitHub, Slack and IDE environments to analyse workflow patterns, interruptions and estimated focus periods.

The system uses a data engineering pipeline to collect, process, store and visualize developer activity data.

## 2. System Architecture

### Planned Data Flow

```text
GitHub Events ─────┐
Slack Events ──────┼──> Python Extractors
IDE Events ────────┘
                         |
                         v
                  Apache Airflow
                  (Orchestration)
                         |
                         v
                  Raw Event Data
                         |
                         v
                  Polars Processing
                         |
                         v
                    ClickHouse
                  (OLAP Database)
                         |
                         v
                    FastAPI
                   (Backend)
                         |
                         v
                 React + Tremor
                   Dashboard
```

## 3. Technology Responsibilities
|----------------|------------------------------------------------|
|   Technology   |            Responsibility                      |
|----------------|------------------------------------------------| 
| Python         |  Event extraction and processing               |
| Apache Airflow |  Daily workflow scheduling and orchestration   |
| Polars         |  Data cleaning and transformation              |
| ClickHouse     |  Analytical event storage and queries          |
| SQL            |  Flow-state and context-switching calculations |
| FastAPI        |  Backend API and data delivery                 |
| React          |  Dashboard user interface                      |
| Vite           |  Frontend development and build                |
| Tremor React   |  Dashboard cards and charts                    |
| Tailwind CSS   |  Frontend styling                              |
|----------------|------------------------------------------------|
## 4. Event Sources

### GitHub Events

Mock GitHub events currently include:

- Commit events
- Pull request events

### Slack Events

Mock Slack events currently include:

- Message events
- Mention events

### IDE Events

Mock IDE events currently include:

- Coding started
- Code editing
- Coding stopped

## 5. Common Event Schema

All event sources follow a common event structure.
|--------------|-------------------------------------------|
| Field        |  Description                              |
|--------------|-------------------------------------------|
| event_id     | Unique event identifier                   |
| developer_id | Developer identifier                      |
| source       | Event source such as GitHub, Slack or IDE |
| event_type   | Type of activity                          |
| timestamp    | Date and time of event                    |
| details      | Additional event information              |
|--------------|-------------------------------------------|
### Example Event

```json
{
  "event_id": "EVT001",
  "developer_id": "DEV001",
  "source": "IDE",
  "event_type": "code_edit",
  "timestamp": "2026-12-16T10:30:00",
  "details": {
    "file": "main.py",
    "action": "edit"
  }
}
```

## 6. Data Extraction Design

Three Python extraction scripts have been implemented:

- `ingestion/github_extractor.py`
- `ingestion/slack_extractor.py`
- `ingestion/ide_extractor.py`

Each extractor reads its respective mock JSON input, generates processed output and records execution information in a log file.

### Current Output Locations

```text
data/
├── raw/
└── processed/
    ├── github_extracted.json
    ├── slack_extracted.json
    └── ide_extracted.json
```

## 7. Workflow Orchestration

Apache Airflow manages the extraction workflow through the DAG:

`cognistream_daily_extraction`

The DAG contains three independent tasks:

1. `extract_github_events`
2. `extract_slack_events`
3. `extract_ide_events`

The workflow is configured for daily scheduling, with one retry and a two-minute retry delay.

Manual DAG execution has been verified successfully. Scheduled execution reliability is still under verification.

## 8. Frontend Design

The initial frontend is built with:

- React 18.3.1
- Vite
- Tailwind CSS
- Tremor React

The current test interface contains a sample Total Commits metric card.

The sample value is temporary and will later be replaced by actual aggregated data.

## 9. Planned Analytics

The later implementation will include:

- Total developer commits.
- IDE activity duration.
- Uninterrupted focus blocks.
- Context-switching frequency.
- Slack interruptions during coding sessions.
- Flow-state duration estimates.
- Workflow interruption patterns.

Focus and cognitive-load indicators will be treated as estimates derived from activity logs, not direct measurements of mental states.

## 10. Planned Backend and Database

### ClickHouse

Will store structured developer activity events and aggregated analytical data.

### Polars

Will clean, transform and prepare event data for analytical processing.

### FastAPI

Will expose aggregated ClickHouse results through backend API endpoints to the React dashboard.

## 11. Security and Configuration

- Environment variables will be used for configuration.
- Secret credentials must not be committed to GitHub.
- Database and API configuration will be separated from application logic.
- Backend endpoints will expose only the required analytical data.

## 12. Current Technical Status

**Implemented:**
- Python environment and configuration.
- Common event schema and validation.
- Mock GitHub, Slack and IDE extraction.
- Airflow orchestration foundation.
- React + Vite frontend.
- Tailwind CSS and Tremor installation.

**Upcoming:**
- ClickHouse integration.
- Polars processing pipeline.
- Analytical SQL queries.
- Flow-state and context-switch detection.
- FastAPI backend.
- Complete dashboard integration.
### ClickHouse Database Setup

- Deployment: Docker Compose
- Docker image: `clickhouse/clickhouse-server:latest`
- Container name: `cognistream-clickhouse`
- HTTP port: 8123
- Native port: 9000
- Database name: `cognistream`
- Persistent storage: `clickhouse_data` Docker volume
- Verified ClickHouse version: 26.12.4.14

The ClickHouse server was started successfully, and database connectivity was verified using the ClickHouse command-line client.

Event table creation and data ingestion will be completed in the next development steps.
### Developer Activity Event Table

**Table name:** `developer_events`

**Database:** `cognistream`

**Storage engine:** MergeTree

**Sorting key:** `(developer_id, timestamp, event_id)`

|--------------|------------------------|------------------------------|
| Column       | Data Type              | Description                  |
|--------------|------------------------|------------------------------|
| event_id     |   String               | Unique event identifier      |
| developer_id |   String               | Developer identifier         |
| source       | LowCardinality(String) | GitHub, Slack or IDE         |
| event_type   | LowCardinality(String) | Type of developer activity   |
| timestamp    |  DateTime              | Event date and time          |
| details      |   String               | Additional event information |
|--------------|------------------------|------------------------------|

**Sample data verification:**
- GitHub: 2 events
- Slack: 2 events
- IDE: 3 events
- Total: 7 events

The table was successfully created, populated and tested using ClickHouse SQL queries.
### Polars Event Cleaning and Transformation

**Script:** `processing/clean_events.py`

**Input files:**
- `data/processed/github_extracted.json`
- `data/processed/slack_extracted.json`
- `data/processed/ide_extracted.json`

**Processing operations:**
1. Read events from the three extracted JSON files.
2. Validate the required event fields.
3. Combine all events into a unified Polars DataFrame.
4. Convert nested details objects into JSON strings.
5. Convert timestamp strings into datetime values.
6. Remove duplicate event IDs.
7. Sort events chronologically.
8. Save the cleaned dataset in Parquet format.

**Output file:** `data/processed/cleaned_developer_events.parquet`

**Verified result:**
- Total events: 7
- GitHub events: 2
- Slack events: 2
- IDE events: 3
- Duplicate events removed: 0

The cleaned dataset was successfully saved and read back using Polars. The final DataFrame contains six columns with the expected data types.
## Day 11 – ClickHouse Data Loading

### Data Flow
Cleaned Parquet File → Polars → Python Loader → ClickHouse

### Destination Table
developer_events_cleaned

### Table Columns
- event_id
- developer_id
- source
- event_type
- timestamp
- details

### Duplicate Prevention
The loader checks existing event IDs before inserting new records.
This prevents duplicate event IDs during repeated loading.

### Connection Configuration
ClickHouse credentials are loaded from the local .env file.
The .env file is excluded from Git.

Append:
## Day 12 – Dashboard Visualization

### Frontend
- React
- Vite
- Recharts
- Custom CSS

### Dashboard Components
- Total Events
- Unique Developers
- GitHub Events
- IDE Events
- Slack Events

### Charts
- Events by Source – Bar Chart
- Event Distribution – Pie Chart

### Activity Summary
- Coding Activity
- Communication Activity
- Repository Activity

### Data Status
The dashboard currently uses verified sample event values.
Live backend integration remains pending.

## Day 13 – Analytics Validation
### Verified Data Metrics
- Total events: 7
- Unique developers: 1
- GitHub events: 2
- IDE events: 3
- Slack events: 2
### Activity Categories
- Coding activity: 3 events
- Communication activity: 2 events
- Repository activity: 2 events
### Dashboard Visualizations
- Events by Source – Bar Chart
- Event Distribution – Pie Chart
- Developer Event Types – Horizontal Bar Chart
### Integration Status
Dashboard values are currently based on verified sample data.
Dynamic API integration is pending.

## Day 14 – Week 3 Technical Validation
### Database Validation
The `developer_events_cleaned` table was verified in ClickHouse.
Columns:
- event_id – String
- developer_id – String
- source – LowCardinality(String)
- event_type – LowCardinality(String)
- timestamp – DateTime
- details – String
### Dataset Validation
- Total events: 7
- Unique developers: 1
- GitHub events: 2
- IDE events: 3
- Slack events: 2
### Frontend Validation
The React and Vite frontend production build completed successfully.
The dashboard currently uses verified sample event values. Dynamic data retrieval through FastAPI and ClickHouse is planned for the backend integration phase.
### Week 3 Technical Outcome
The database schema, sample dataset, Polars cleaning workflow, ClickHouse loading process and frontend analytics dashboard have been established and validated.

## Day 15 – Coding Session Detection

### Processing Approach
The coding-session detection module reads cleaned developer events from the Parquet dataset using Polars.

### Detection Logic
- `coding_started` identifies session start.
- `coding_stopped` identifies session end.
- `message` and `mention` events inside a session are counted as potential context switches.
- Session duration is calculated from start and end timestamps.

### Output
The module generates:
- `coding_sessions.parquet`
- `coding_sessions.csv`

### Sample Validation
|----------------------------|-------------|
| Metric                     |   Result    |
|----------------------------|-------------|
| Completed sessions         | 1           |
| Session duration           | 120 minutes |
| Potential context switches | 2           |
|----------------------------|-------------|

### Limitations
The module currently processes sample data. Potential context switches do not establish confirmed interruptions. Uninterrupted coding duration and advanced flow-state metrics remain future implementation tasks.

## Day 16 – Context-Switching Analysis

### Processing Logic
The context-switch analysis module reads cleaned developer events and completed coding sessions.

It identifies:
- `message` events as Team Messages.
- `mention` events as Direct Mentions.

Only communication events occurring within a detected coding session are included.

### Calculated Metric
Minutes from session start are calculated using the communication event timestamp minus the session start timestamp.

### Sample Results

| Event | Category | Minutes from Start |
|---|---|---:|
| SL001 | Team Message | 15 |
| SL002 | Direct Mention | 45 |

### Output Files
- `context_switches.csv`
- `context_switches.parquet`

### Limitation
These events indicate potential context switches. They do not prove that coding activity stopped or measure the actual interruption duration.
Save all three files.

## Day 17 – Flow-State Metrics Calculation

### Processing Logic
The flow metrics module combines cleaned developer events, coding-session records and context-switch analysis.

### Calculated Metrics
- Session duration in minutes.
- Number of coding events.
- Number of potential context switches.
- Potential context switches per hour.

### Calculation
Potential context switches per hour:

`(Potential Context Switches / Session Duration in Minutes) * 60`

### Sample Results
|-----------------------------|-------------|
| Metric                      |   Result    |
|-----------------------------|-------------|
| Session duration            | 120 minutes |
| Coding events               | 3           |
| Potential context switches  | 2           |
| Potential switches per hour | 1.0         |
|-----------------------------|-------------|

### Output Files
- `flow_metrics.csv`
- `flow_metrics.parquet`

### Limitation
The calculated metrics describe recorded activity patterns. They do not directly measure psychological flow or actual uninterrupted coding time.