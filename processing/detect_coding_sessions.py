
from pathlib import Path
import polars as pl

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_developer_events.parquet"
)

OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
PARQUET_OUTPUT = OUTPUT_DIR / "coding_sessions.parquet"
CSV_OUTPUT = OUTPUT_DIR / "coding_sessions.csv"

# Load and sort developer events
events = pl.read_parquet(INPUT_FILE).sort(
    ["developer_id", "timestamp"]
)

sessions = []
active_sessions = {}

for event in events.iter_rows(named=True):
    developer_id = event["developer_id"]
    event_type = event["event_type"]
    timestamp = event["timestamp"]

    if event_type == "coding_started":
        if developer_id in active_sessions:
            print(
                f"Warning: Previous session for {developer_id} "
                "has no matching stop event."
            )

        active_sessions[developer_id] = {
            "start_time": timestamp,
            "potential_context_switches": 0,
        }

    elif (
        event_type in ["message", "mention"]
        and developer_id in active_sessions
    ):
        active_sessions[developer_id][
            "potential_context_switches"
        ] += 1

    elif event_type == "coding_stopped":
        if developer_id not in active_sessions:
            print(
                f"Warning: Stop event without start for {developer_id}."
            )
            continue

        session = active_sessions.pop(developer_id)
        start_time = session["start_time"]

        duration_minutes = (
            timestamp - start_time
        ).total_seconds() / 60

        sessions.append({
            "developer_id": developer_id,
            "start_time": start_time,
            "end_time": timestamp,
            "duration_minutes": duration_minutes,
            "potential_context_switches":
                session["potential_context_switches"],
            "session_status": "completed",
        })

# Report sessions without a matching stop event
for developer_id, session in active_sessions.items():
    print(
        f"Warning: Incomplete coding session for {developer_id}."
    )

# Create output directory if necessary
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Create and save results
if sessions:
    result = pl.DataFrame(sessions)

    result.write_parquet(PARQUET_OUTPUT)
    result.write_csv(CSV_OUTPUT)

    print("\nCoding session detection completed.")
    print("Sessions detected:", result.height)
    print(result)

    print("\nSaved files:")
    print(PARQUET_OUTPUT)
    print(CSV_OUTPUT)

else:
    print("No completed coding sessions were detected.")
