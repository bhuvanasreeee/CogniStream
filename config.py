
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project configuration
PROJECT_NAME = os.getenv("PROJECT_NAME", "CogniStream")
APP_ENV = os.getenv("APP_ENV", "development")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# Data directory
DATA_DIR = os.getenv("DATA_DIR", "data/raw")

# Data source modes
GITHUB_MODE = os.getenv("GITHUB_MODE", "mock")
SLACK_MODE = os.getenv("SLACK_MODE", "mock")
IDE_MODE = os.getenv("IDE_MODE", "mock")


def display_config():
    print("CogniStream Configuration")
    print("-------------------------")
    print("Project:", PROJECT_NAME)
    print("Environment:", APP_ENV)
    print("Log Level:", LOG_LEVEL)
    print("Data Directory:", DATA_DIR)
    print("GitHub Mode:", GITHUB_MODE)
    print("Slack Mode:", SLACK_MODE)
    print("IDE Mode:", IDE_MODE)


if __name__ == "__main__":
    display_config()
