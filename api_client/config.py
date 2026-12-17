"""
Configuration Module

Stores API-related configuration.
UC7 - Load the simulated API key and configure request headers.
UC8 - Report invalid or missing API configuration.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

from api_client.exceptions import ConfigurationError

BASE_URL = "https://jsonplaceholder.typicode.com"

TIMEOUT = 10

ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


# UC7 - Configure request headers
def get_headers():
    # UC8 - Report unreadable configuration without showing its contents
    try:
        load_dotenv(ENV_FILE, encoding="utf-8-sig")
    except (OSError, UnicodeError):
        raise ConfigurationError("Could not read the .env file.") from None
    api_key = os.getenv("API_KEY", "").strip()

    if not api_key or api_key == "your_api_key_here":
        raise ConfigurationError("Set API_KEY in your environment or .env file.")

    if not api_key.isascii() or any(not 33 <= ord(character) <= 126 for character in api_key):
        raise ConfigurationError("API_KEY must contain printable ASCII characters without spaces.")

    return {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
