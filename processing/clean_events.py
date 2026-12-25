
import json
from pathlib import Path

import polars as pl


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

INPUT_FILES = [
    PROCESSED_DIR / "github_extracted.json",
    PROCESSED_DIR / "slack_extracted.json",
    PROCESSED_DIR / "ide_extracted.json",
]

OUTPUT_FILE = PROCESSED_DIR / "cleaned_developer_events.parquet"

REQUIRED_FIELDS = [
    "event_id",
    "developer_id",
    "source",
    "event_type",
    "timestamp",
    "details",
]


def load_events():
    all_events = []

    for file_path in INPUT_FILES:
        with open(file_path, "r", encoding="utf-8") as file:
            events = json.load(file)

        if not isinstance(events, list):
            raise ValueError(f"Expected a list of events in {file_path.name}")

        for event in events:
            if not isinstance(event, dict):
                raise ValueError(f"Invalid event in {file_path.name}")

            missing = [
                field for field in REQUIRED_FIELDS
                if field not in event or event[field] is None
            ]

            if missing:
                raise ValueError(
                    f"Missing fields {missing} in {file_path.name}"
                )

            event = event.copy()
            event["details"] = json.dumps(
                event["details"],
                ensure_ascii=False
            )

            all_events.append(event)

    return all_events


def clean_events():
    print("Starting Polars event processing...")

    events = load_events()

    df = pl.DataFrame(events)

    # Convert timestamp strings into datetime values
    df = df.with_columns(
        pl.col("timestamp").str.to_datetime(strict=True)
    )


    # Remove duplicate event IDs
    original_count = df.height

    df = df.unique(
        subset=["event_id"],
        keep="first",
        maintain_order=True
    )

    duplicates_removed = original_count - df.height

    print("Duplicate events removed:", duplicates_removed)

    # Sort events by timestamp
    df = df.sort("timestamp")

    # Save the cleaned dataset
    df.write_parquet(OUTPUT_FILE)

    print("\nEvent processing completed!")
    print("Total cleaned events:", df.height)
    print("\nEvents by source:")

    print(
        df.group_by("source")
        .agg(pl.len().alias("total_events"))
        .sort("source")
    )

    print("\nSaved cleaned dataset to:", OUTPUT_FILE)


if __name__ == "__main__":
    clean_events()
