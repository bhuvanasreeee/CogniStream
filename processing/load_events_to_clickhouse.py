
import os
from pathlib import Path

import polars as pl
import clickhouse_connect
from dotenv import load_dotenv


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_developer_events.parquet"
)

# Load environment variables
load_dotenv(PROJECT_DIR / ".env")

# ClickHouse connection
client = clickhouse_connect.get_client(
    host="127.0.0.1",
    port=8123,
    username="default",
    password=os.getenv("CLICKHOUSE_PASSWORD"),
    database="cognistream",
)

TABLE_NAME = "developer_events_cleaned"


def load_events():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Parquet file not found: {INPUT_FILE}")

    print("Reading cleaned Parquet dataset...")

    df = pl.read_parquet(INPUT_FILE)
    print("Records found:", df.height)

    records = df.rows()

    if not records:
        print("No records to load.")
        return

    # Insert only event IDs not already present
    existing_ids = set(
        client.query(
            f"SELECT event_id FROM {TABLE_NAME}"
        ).result_rows
    )
    existing_ids = {row[0] for row in existing_ids}

    new_records = [
        row for row in records if row[0] not in existing_ids
    ]

    if new_records:
        client.insert(
            TABLE_NAME,
            new_records,
            column_names=df.columns,
        )

    print("Data loading completed.")
    print("New records inserted:", len(new_records))
    print("Already existing records skipped:", len(records) - len(new_records))


if __name__ == "__main__":
    try:
        load_events()
    finally:
        client.close()

