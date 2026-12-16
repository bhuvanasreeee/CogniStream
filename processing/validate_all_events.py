import json
from event_schema import validate_event

files = [
    "data/raw/github_events.json",
    "data/raw/slack_events.json",
    "data/raw/ide_events.json"
]

for file_path in files:
    with open(file_path, "r") as file:
        events = json.load(file)

    print("\nChecking:", file_path)

    for event in events:
        if validate_event(event):
            print(event["event_id"], "- Valid")
        else:
            print(event["event_id"], "- Invalid")