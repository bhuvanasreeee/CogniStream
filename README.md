# CogniStream

**Developer Flow-State & Cognitive Load Analytics**

CogniStream is a data engineering and analytics project designed to analyse developer activity, estimate uninterrupted focus periods, identify workflow interruptions, and understand context-switching patterns through an interactive analytics dashboard.

The project combines developer activity data from GitHub, Slack, and IDE events to build a unified view of developer workflows.

## 1. Project Objectives

- Analyse developer activity and workflow interruptions.
- Estimate uninterrupted focus periods.
- Identify context-switching patterns.
- Understand when and how developer workflows are interrupted.
- Calculate estimated flow-state and cognitive-load indicators.
- Present analytics through an interactive dashboard.

**Note:** Activity logs provide estimates of focus and interruptions. They do not directly measure a person's thoughts or psychological cognitive load.

## 2. Technology Stack
|----------------|-------------------------------------------|------------------------------------------|
| Technology     |                Purpose                    |          Status                          |
|----------------|-------------------------------------------|------------------------------------------|
| Python         | Data extraction and processing            |        Implemented                       |     
| Apache Airflow | Workflow orchestration and scheduling     |Implemented;scheduled reliability testing |
| ClickHouse     | Analytical database                       |   installed and configured               |
| Polars         | Data transformation and analytics         |          Upcoming                        |
| SQL            | Analytical queries                        |     Initial queries tested               |
| React          | Frontend development                      |         Implemented                      |
| Vite           | Frontend development server and build tool|         Implemented                      |
| Tremor React   | Dashboard components                      |       Installed and tested               |
| Tailwind CSS   | Frontend styling                          |          Configured                      |
| FastAPI        | Backend API                               |           Upcoming                       |
| Git and GitHub | Version control                           |          Implemented                     |
|----------------|-------------------------------------------|------------------------------------------|
## 3. Project Architecture

The planned data flow is:

1. **Data Sources:** Mock GitHub, Slack, and IDE activity events.
2. **Data Extraction:** Python scripts extract activity events.
3. **Orchestration:** Apache Airflow schedules and coordinates extraction.
4. **Data Processing:** Polars and SQL clean and transform event data.
5. **Analytical Storage:** ClickHouse stores structured activity events and analytical results.
6. **Backend API:** FastAPI provides aggregated analytics to the frontend.
7. **Dashboard:** React and Tremor display developer activity and flow-state analytics.

## 4. Implementation Progress

### Week 1 – Project Foundation and Data Extraction

**Days 1–7 | 15–22 December 2026**

- Created the GitHub repository and project structure.
- Set up the Python virtual environment and dependencies.
- Created project configuration and environment example files.
- Designed a common developer activity event schema.
- Created sample GitHub, Slack, and IDE event datasets.
- Implemented Python extraction scripts for all three sources.
- Added extraction logging and output generation.
- Installed and configured Apache Airflow using Docker Compose.
- Created the daily extraction DAG.
- Verified successful manual execution of the extraction workflow.
- Created the React application using Vite.
- Configured Tailwind CSS.
- Installed Tremor React and verified a sample dashboard card.

**Week 1 Outcome:** Python-based mock event extraction, Airflow orchestration, and the initial React dashboard foundation were established.

### Week 2 – Database Setup and Event Storage

**Days 8–14 | 22–28 December 2026**

#### Day 8 – ClickHouse Database Setup

- Configured ClickHouse using Docker Compose.
- Created `database/docker-compose.yml`.
- Started and verified the ClickHouse server.
- Created the `cognistream` database.
- Verified the installed ClickHouse version.
- Successfully tested database connectivity using SQL.
- Configured persistent Docker volume storage.

#### Day 9 – Developer Activity Event Schema

- Created the unified `developer_events` table in ClickHouse.
- Defined six columns: event_id, developer_id, source, event_type, timestamp, and details.
- Used the MergeTree storage engine.
- Configured the sorting key as `(developer_id, timestamp, event_id)`.
- Inserted seven sample developer activity events.
- Stored sample events from GitHub, Slack, and IDE sources.
- Verified inserted records using SQL SELECT queries.
- Executed SQL aggregation to count events by source.

**Day 9 Sample Event Distribution**
|--------|-------------------------|
| Source | Number of Events        |
|--------|-------------------------|
| GitHub |        2                |
| IDE    |        3                |
| Slack  |        2                |
| Total  |        7                |
|--------|-------------------------|

#### Day 10 – Polars Event Cleaning and Transformation

- Verified the Polars installation.
- Inspected the extracted GitHub, Slack and IDE JSON files.
- Created `processing/clean_events.py`.
- Combined the three extracted event datasets using Polars.
- Validated required event fields.
- Converted nested details objects into JSON strings.
- Converted timestamps into datetime values.
- Removed duplicate event IDs.
- Sorted events chronologically.
- Saved the cleaned dataset as a Parquet file.
- Verified the output using Polars.

**Day 10 Outcome:**
Successfully processed seven sample developer activity events using Polars.

**Output:** `data/processed/cleaned_developer_events.parquet`

- GitHub: 2 events
- Slack: 2 events
- IDE: 3 events
- Duplicate events removed: 0
### Day 11 – Load Cleaned Events into ClickHouse

- Connected the Python application to ClickHouse using clickhouse-connect.
- Configured the ClickHouse password through the local .env file.
- Created the developer_events_cleaned table.
- Loaded cleaned developer event data from the Parquet file.
- Verified that 7 records were available in ClickHouse.
- Confirmed source distribution: GitHub – 2, IDE – 3, Slack – 2.
- Implemented duplicate checking using event IDs to prevent repeated inserts.

### Day 12 – Developer Analytics Dashboard
- Improved the React dashboard with a custom responsive design.
- Added colourful KPI cards for total events, unique developers, GitHub, IDE and Slack.
- Integrated Recharts for data visualization.
- Added an Events by Source bar chart.
- Added an Event Distribution pie chart.
- Created a Developer Activity Summary with coding, communication and repository activity indicators.
- Verified the production build successfully.
Note: Dashboard metrics currently use the verified sample event dataset. Live API integration is pending.

### Day 13 – Dashboard Validation

- Verified ClickHouse event counts by source.
- Validated all seven event types.
- Verified coding, communication and repository activity metrics.
- Added Developer Event Types visualization.
- Improved dashboard chart spacing.
- Successfully tested the production build.
### Day 14 – Week 3  Review

- Verified the ClickHouse `developer_events_cleaned` table schema.
- Confirmed 7 total events and 1 unique developer.
- Verified source distribution: GitHub (2), IDE (3), Slack (2).
- Reviewed the React dashboard and analytics charts.
- Successfully completed the frontend production build.
- Confirmed that live FastAPI integration remains pending.

**Week 3 Status:** Database setup, event processing, data loading and dashboard development completed and validated.

### Day 15 – Coding Session Detection
- Defined initial coding-session and context-switch detection rules.
- Implemented Python and Polars-based session detection.
- Detected one completed coding session lasting 120 minutes.
- Identified two potential context switches.
- Generated CSV and Parquet session outputs.
- Verified the generated results.

### Day 16 – Context-Switching Analysis
- Implemented context-switch analysis using Python and Polars.
- Identified communication events within coding sessions.
- Classified team messages and direct mentions separately.
- Calculated elapsed time from session start.
- Generated and verified CSV and Parquet reports.

### Day 17 – Flow-State Metrics
- Implemented flow metrics calculation using Python and Polars.
- Calculated coding-session duration and coding event counts.
- Calculated potential context-switch frequency per hour.
- Generated CSV and Parquet reports.
- Verified the calculated results.

|--------------------------------------------|------------------------------------------------------|
| Component                                  |     Status                                           |
|--------------------------------------------|------------------------------------------------------|
| Python environment and project structure   |    Completed                                         |
| Common event schema and sample datasets    |    Completed                                         |
| GitHub extraction script                   |    Completed                                         |
| Slack extraction script                    |    Completed                                         |  
| IDE extraction script                      |    Completed                                         |
| Apache Airflow setup                       |    Completed                                         |
| Daily extraction DAG                       |Implemented;manual run verified,scheduled reliability |
| React + Vite frontend                      |    Completed                                         |
| Tailwind CSS setup                         |    Completed                                         |
| Tremor React installation and test         |    Completed                                         |  
| ClickHouse installation and configuration  |    Completed                                         |
| ClickHouse database creation               |    Completed                                         |
| Developer activity event table             |    Completed                                         | 
| Sample event insertion and SQL verification|    Completed                                         |   
| Polars processing pipeline                 |     Upcoming                                         |  
| Loading cleaned data into ClickHouse       |     Upcoming                                         |   
| Initial dashboard metrics                  |     Upcoming                                         |
| Flow-state and context-switching analytics |     Upcoming                                         |  
| FastAPI backend                            |     Upcoming                                         |  
| Final interactive dashboard                |     Upcoming                                         |
|--------------------------------------------|------------------------------------------------------|
## 5. Project Structure

```text
CogniStream/
│
├── airflow/
│   ├── dags/
│   ├── config/
│   ├── logs/
│   └── plugins/
│
├── backend/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── docker-compose.yml
│
├── docs/
│   ├── development_log.md
│   └── technical_design.md
│
├── frontend/
│   ├── public/
│   └── src/
│
├── ingestion/
├── logs/
├── processing/
├── tests/
│
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 6. Running the Project

### Python Environment

From the project root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### React Frontend

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open the local Vite URL shown in the terminal, normally:

```text
http://localhost:5173/
```

### Apache Airflow

From the project root:

```powershell
cd airflow
docker compose up -d
```

Open:

```text
http://localhost:8080/
```

The default local development login is `airflow`. Do not commit credentials or secret environment files.

### ClickHouse Database

From the project root:

```powershell
docker compose -f database/docker-compose.yml up -d
```

Verify the ClickHouse container:

```powershell
docker ps
```

Check the database:

```powershell
docker exec cognistream-clickhouse clickhouse-client --query "SHOW DATABASES"
```

Check the developer activity event table:

```powershell
docker exec cognistream-clickhouse clickhouse-client --database cognistream --query "SELECT * FROM developer_events"
```

ClickHouse HTTP interface:

```text
http://localhost:8123
```

Stop ClickHouse when it is not required:

```powershell
docker compose -f database/docker-compose.yml down
```

This command stops the container without deleting its persistent database volume.

## 7. Development Roadmap
|--------|----------------------------------------------------------------------|-------------|
| Week   |                            Focus                                     |   Status    |
|--------|----------------------------------------------------------------------|-------------|
| Week 1 | Project foundation, mock extraction, Airflow and frontend setup      | Completed   |
| Week 2 | ClickHouse, Polars, event storage and initial dashboard metrics      | In Progress |
| Week 3 | Flow-state analysis, context-switch detection and advanced analytics | Upcoming    |
| Week 4 | FastAPI integration, dashboard completion, testing and final review  | Upcoming    |
|--------|----------------------------------------------------------------------|-------------|
### Remaining Development Tasks

**Week 2**
- Implement Polars-based JSON event cleaning and transformation.
- Load cleaned developer activity events into ClickHouse.
- Build initial dashboard metric cards.
- Test the extraction, processing and storage workflow.
- Prepare the mid-review presentation.

**Week 3**
- Develop uninterrupted flow-session detection.
- Analyse event sequences and session boundaries using SQL and Polars.
- Detect context switching between development activities.
- Calculate flow-state and developer friction indicators.
- Build analytical charts and integrate the results.

**Week 4**
- Develop the FastAPI backend.
- Connect FastAPI to ClickHouse.
- Create API endpoints for aggregated analytics.
- Integrate the API with the React frontend.
- Polish the dashboard and improve loading performance.
- Perform end-to-end testing.
- Prepare the final project review.

## 8. Repository and Development Practices

- Maintain meaningful GitHub commits for daily development.
- Keep configuration secrets out of version control.
- Verify components before marking them completed.
- Use mock data where external API access is unavailable.
- Document actual implementation progress and technical decisions.
- Prefer free and open-source tools wherever possible.
- Maintain a clear separation between raw data, processed data, database storage, backend services, and frontend components.

## 9. Current Project Status

**Development is in progress – Week 1 completed, Week 2 in progress.**

The project currently includes working mock activity extraction scripts, an Apache Airflow orchestration foundation, an initial React + Tremor frontend, and a configured ClickHouse analytical database.

The unified `developer_events` table has been created and tested with seven sample GitHub, Slack, and IDE activity records.

The next phase focuses on Polars-based event cleaning, transformation, and loading data into ClickHouse for analytics.

---

**CogniStream – Understanding Developer Workflow Through Data.**