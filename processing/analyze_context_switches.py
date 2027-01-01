
from pathlib import Path
import polars as pl

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

EVENTS_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_developer_events.parquet"
)

SESSIONS_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "coding_sessions.parquet"
)

OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
CSV_OUTPUT = OUTPUT_DIR / "context_switches.csv"
PARQUET_OUTPUT = OUTPUT_DIR / "context_switches.parquet"

# Load datasets
events = pl.read_parquet(EVENTS_FILE)
sessions = pl.read_parquet(SESSIONS_FILE)

# Select communication events
communication_events = events.filter(
    pl.col("event_type").is_in(["message", "mention"])
)

results = []

# Match communication events to coding sessions
for session in sessions.iter_rows(named=True):
    developer_id = session["developer_id"]
    start_time = session["start_time"]
    end_time = session["end_time"]

    matching_events = communication_events.filter(
        (pl.col("developer_id") == developer_id)
        & (pl.col("timestamp") >= start_time)
        & (pl.col("timestamp") <= end_time)
    ).sort("timestamp")

    for event in matching_events.iter_rows(named=True):
        minutes_from_start = (
            event["timestamp"] - start_time
        ).total_seconds() / 60

        results.append({
            "developer_id": developer_id,
            "event_id": event["event_id"],
            "event_type": event["event_type"],
            "event_timestamp": event["timestamp"],
            "session_start": start_time,
            "session_end": end_time,
            "minutes_from_session_start": minutes_from_start,
            "context_switch_category": (
                "Direct Mention"
                if event["event_type"] == "mention"
                else "Team Message"
            ),
            "classification": "Potential Context Switch",
        })

# Save results
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

if results:
    result_df = pl.DataFrame(results)

    result_df.write_csv(CSV_OUTPUT)
    result_df.write_parquet(PARQUET_OUTPUT)

    print("\nContext-switch analysis completed.")
    print("Potential context switches:", result_df.height)
    print("\nAnalysis results:")
    print(result_df)

    print("\nSaved files:")
    print(CSV_OUTPUT)
    print(PARQUET_OUTPUT)

else:
    print("No communication events found inside coding sessions.")
