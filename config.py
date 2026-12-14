"""Settings read from the environment / a local .env file (never committed)."""
import os

from dotenv import load_dotenv

load_dotenv()


def get(name, default=""):
    """Return an environment value or default."""
    return os.getenv(name, default)
