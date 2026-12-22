# CogniStream

**Developer Flow-State & Cognitive Load Analytics**

CogniStream is a data engineering and analytics project designed to analyse developer activity, estimate uninterrupted focus periods, identify workflow interruptions, and understand context-switching patterns through an interactive analytics dashboard.

The project combines developer activity data from GitHub, Slack, and IDE events to build a unified view of developer workflows.

## 1. Project Objectives

- Analyse developer activity and workflow interruptions.
- Measure uninterrupted focus periods.
- Identify context-switching patterns.
- Understand when and how developer workflows are interrupted.
- Calculate estimated flow-state and cognitive-load indicators.
- Present analytics through an interactive dashboard.

**Note:** Activity logs provide estimates of focus and interruptions. They do not directly measure a person's thoughts or psychological cognitive load.

## 2. Technology Stack
|-----------------------|------------------------------------------------------|
| Technology |          |      | Purpose |                                     |
|-----------------------|------------------------------------------------------|
| Python                |        Data extraction and processing                |
| Apache Airflow        |        Workflow orchestration and scheduling         |
| ClickHouse            |        Analytical database (planned)                 |
| Polars                |        Data transformation and analytics (planned)   |
| SQL                   |        Analytical queries                            |
| React                 |        Frontend development                          |
| Vite                  |        Frontend development server and build tool    |
| Tremor React          |        Dashboard components                          |
| Tailwind CSS          |        Frontend styling                              |
| Git and GitHub        |        Version control                               |
|-----------------------|------------------------------------------------------|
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

**Week 1 outcome:** Python-based mock event extraction, Airflow orchestration, and the initial React dashboard foundation are established.

### Current Implementation Status
|-------------------------------------------------------------------------------|
| Component                                  |            | Status |            |
|--------------------------------------------|----------------------------------|
| Python environment and project structure   |                        Completed |
| Common event schema and sample datasets    |                        Completed |
| GitHub extraction script                   |                        Completed |
| Slack extraction script                    |                        Completed |
| IDE extraction script                      |                        Completed |
| Apache Airflow setup                       |                        Completed |
| Daily extraction DAG                       | Implemented; manual run verified |
| React + Vite frontend                      |                        Completed |
| Tailwind CSS setup                         |                        Completed |
| Tremor React installation and test         |                        Completed |
| ClickHouse integration                     |                         Upcoming |
| Polars processing pipeline                 |                         Upcoming |
| Flow-state and context-switching analytics |                         Upcoming |
| FastAPI backend                            |                         Upcoming |
| Final interactive dashboard                |                         Upcoming |
|--------------------------------------------|----------------------------------|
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
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
├── docs/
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

### Python environment

From the project root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### React frontend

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

From the Airflow directory:

```powershell
cd airflow
docker compose up -d
```

Open:

```text
http://localhost:8080/
```

Airflow's local development login is `airflow`. Do not commit credentials or secret environment files.

## 7. Development Roadmap
|--------|----------------------------------------------------------------------|-----------|
| Week   | Focus                                                                |  Status   |
|--------|----------------------------------------------------------------------|-----------|
| Week 1 | Project foundation, mock extraction, Airflow and frontend setup      | Completed |
| Week 2 | ClickHouse, Polars, event storage and initial dashboard metrics      | Upcoming  |
| Week 3 | Flow-state analysis, context-switch detection and advanced analytics | Upcoming  |
| Week 4 | FastAPI integration, dashboard completion, testing and final review  | Upcoming  |
|--------|----------------------------------------------------------------------|-----------|
## 8. Repository and Development Practices

- Maintain meaningful GitHub commits for daily development.
- Keep configuration secrets out of version control.
- Verify components before marking them complete.
- Use mock data where external API access is unavailable.
- Document actual implementation progress and technical decisions.
- Prefer free and open-source tools wherever possible.

## 9. Current Project Status

**Development is in progress – Week 1 completed.**

The project currently has working mock activity extraction scripts, an Airflow orchestration foundation, and an initial React + Tremor frontend. The next phase focuses on analytical database integration, event processing, and dashboard metrics.

---

**CogniStream – Understanding Developer Workflow Through Data.**