import json
import logging
from pathlib import Path

INPUT_FILE = Path("data/raw/github_events.json")
OUTPUT_FILE = Path("data/processed/github_extracted.json")

Path("logs").mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/github_extraction.log"),
        logging.StreamHandler()
    ]
)

def extract_github_events():
    try:
        with open(INPUT_FILE, "r") as file:
            events = json.load(file)

        OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(OUTPUT_FILE, "w") as file:
            json.dump(events, file, indent=4)

        logging.info("GitHub extraction successful!")
        logging.info("Total events extracted: %d", len(events))
        logging.info("Output file: %s", OUTPUT_FILE)

    except Exception:
        logging.exception("GitHub extraction failed!")
        raise


if __name__ == "__main__":
    extract_github_events()