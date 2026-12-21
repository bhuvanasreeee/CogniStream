
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

PROJECT_DIR = "/opt/airflow/cognistream"

default_args = {
    "owner": "cognistream",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=2),
}

with DAG(
    dag_id="cognistream_daily_extraction",
    default_args=default_args,
    description="Daily extraction of GitHub, Slack and IDE developer activity events",
    start_date=datetime(2026, 12, 15),
    schedule="@daily",
    catchup=False,
    tags=["cognistream", "extraction"],
) as dag:

    extract_github = BashOperator(
        task_id="extract_github_events",
        bash_command="python ingestion/github_extractor.py",
        cwd=PROJECT_DIR,
    )

    extract_slack = BashOperator(
        task_id="extract_slack_events",
        bash_command="python ingestion/slack_extractor.py",
        cwd=PROJECT_DIR,
    )

    extract_ide = BashOperator(
        task_id="extract_ide_events",
        bash_command="python ingestion/ide_extractor.py",
        cwd=PROJECT_DIR,
    )

    [extract_github, extract_slack, extract_ide]
