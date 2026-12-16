import json
from event_schema import validate_event

# Read sample event
with open("data/raw/sample_event.json", "r") as file:
    event = json.load(file)

# Validate event
if validate_event(event):
    print("Event validation successful!")
    print("Event ID:", event["event_id"])
    print("Source:", event["source"])
    print("Event Type:", event["event_type"])
else:
    print("Event validation failed!")