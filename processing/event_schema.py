# Common event structure for CogniStream

REQUIRED_FIELDS = [
    "event_id",
    "developer_id",
    "source",
    "event_type",
    "timestamp",
    "details"
]

def validate_event(event):
    for field in REQUIRED_FIELDS:
        if field not in event:
            return False
    return True