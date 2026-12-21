# Day 6 – Apache Airflow Setup and Daily Extraction Pipeline

**Date:** 20–21 December 2026  
**Project:** CogniStream

## 1. Objective

Set up Apache Airflow using Docker Compose and create a daily workflow to automate GitHub, Slack, and IDE developer activity event extraction.

## 2. Environment Setup

- Installed Docker Desktop and Docker Compose.
- Configured Docker Desktop with the WSL2 backend.
- Downloaded the official Apache Airflow 3.4.1 Docker Compose configuration.
- Configured the Airflow environment and initialized its metadata database.
- Started the Airflow services, including the API server, scheduler, DAG processor, triggerer, PostgreSQL, Redis, and worker.

## 3. Project Directory Integration

Mounted the CogniStream project directory inside the Airflow containers at:

`/opt/airflow/cognistream`

Verified that the scheduler container could access all three ingestion scripts.

## 4. Daily Extraction DAG

Created:

`airflow/dags/cognistream_daily_extraction.py`

DAG ID: `cognistream_daily_extraction`

Schedule: `@daily`

The DAG contains three extraction tasks:

1. `extract_github_events`
2. `extract_slack_events`
3. `extract_ide_events`

Each task executes its corresponding Python extraction script.

## 5. Execution and Verification

- Successfully initialized the Airflow database.
- Confirmed that the CogniStream DAG was detected by Airflow.
- Unpaused the DAG and triggered a manual run.
- Verified that the DAG run completed with the `success` state.
- Confirmed that all three processed JSON files were generated:
  - `github_extracted.json`
  - `slack_extracted.json`
  - `ide_extracted.json`
- Confirmed that all three extraction log files were generated:
  - `github_extraction.log`
  - `slack_extraction.log`
  - `ide_extraction.log`

## 6. Outcome

Apache Airflow is configured and running with a working daily extraction DAG. The workflow successfully executes the existing GitHub, Slack, and IDE mock extraction scripts and generates processed JSON files and logs.

**Day 6 Status: Completed – Airflow orchestration and manual DAG execution verified.**