import json
import logging
from pathlib import Path

INPUT_FILE = Path("data/raw/slack_events.json")
OUTPUT_FILE = Path("data/processed/slack_extracted.json")

# Create logs directory
Path("logs").mkdir(parents=True, exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/slack_extraction.log"),
        logging.StreamHandler()
    ]
)


def extract_slack_events():
    try:
        with open(INPUT_FILE, "r") as file:
            events = json.load(file)

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(OUTPUT_FILE, "w") as file:
            json.dump(events, file, indent=4)

        logging.info("Slack extraction successful!")
        logging.info("Total events extracted: %d", len(events))
        logging.info("Output file: %s", OUTPUT_FILE)

    except Exception:
        logging.exception("Slack extraction failed!")
        raise


if __name__ == "__main__":
    extract_slack_events()