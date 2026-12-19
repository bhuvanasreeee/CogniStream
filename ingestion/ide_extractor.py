import json
import logging
from pathlib import Path

INPUT_FILE = Path("data/raw/ide_events.json")
OUTPUT_FILE = Path("data/processed/ide_extracted.json")

# Create logs directory
Path("logs").mkdir(parents=True, exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/ide_extraction.log"),
        logging.StreamHandler()
    ]
)


def extract_ide_events():
    try:
        with open(INPUT_FILE, "r") as file:
            events = json.load(file)

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(OUTPUT_FILE, "w") as file:
            json.dump(events, file, indent=4)

        logging.info("IDE extraction successful!")
        logging.info("Total events extracted: %d", len(events))
        logging.info("Output file: %s", OUTPUT_FILE)

    except Exception:
        logging.exception("IDE extraction failed!")
        raise


if __name__ == "__main__":
    extract_ide_events()