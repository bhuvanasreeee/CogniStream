
from pathlib import Path
import polars as pl

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

EVENTS_FILE = DATA_DIR / "cleaned_developer_events.parquet"
SESSIONS_FILE = DATA_DIR / "coding_sessions.parquet"
CONTEXT_FILE = DATA_DIR / "context_switches.parquet"

CSV_OUTPUT = DATA_DIR / "flow_metrics.csv"
PARQUET_OUTPUT = DATA_DIR / "flow_metrics.parquet"

# Load datasets
events = pl.read_parquet(EVENTS_FILE)
sessions = pl.read_parquet(SESSIONS_FILE)
context_switches = pl.read_parquet(CONTEXT_FILE)

results = []

# Calculate metrics for every coding session
for session in sessions.iter_rows(named=True):
    developer_id = session["developer_id"]
    start_time = session["start_time"]
    end_time = session["end_time"]
    duration = session["duration_minutes"]

    session_events = events.filter(
        (pl.col("developer_id") == developer_id)
        & (pl.col("timestamp") >= start_time)
        & (pl.col("timestamp") <= end_time)
    )

    coding_event_count = session_events.filter(
        pl.col("event_type").is_in(
            ["coding_started", "code_edit", "coding_stopped"]
        )
    ).height

    switch_count = context_switches.filter(
        (pl.col("developer_id") == developer_id)
        & (pl.col("event_timestamp") >= start_time)
        & (pl.col("event_timestamp") <= end_time)
    ).height

    switch_frequency = (
        switch_count / duration
        if duration > 0
        else 0
    )

    results.append({
        "developer_id": developer_id,
        "session_start": start_time,
        "session_end": end_time,
        "session_duration_minutes": duration,
        "coding_event_count": coding_event_count,
        "potential_context_switches": switch_count,
        "potential_switches_per_hour": switch_frequency * 60,
        "activity_indicator": "Sample-based activity metrics",
    })

# Create output directory
DATA_DIR.mkdir(parents=True, exist_ok=True)

if results:
    metrics_df = pl.DataFrame(results)

    metrics_df.write_csv(CSV_OUTPUT)
    metrics_df.write_parquet(PARQUET_OUTPUT)

    print("\nFlow metrics calculation completed.")
    print("Sessions analyzed:", metrics_df.height)
    print("\nFlow metrics:")
    print(metrics_df)

    print("\nSaved files:")
    print(CSV_OUTPUT)
    print(PARQUET_OUTPUT)

else:
    print("No coding sessions available for analysis.")
