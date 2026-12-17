"""
Configuration Module

Stores API-related configuration.
UC7 - Load the simulated API key and configure request headers.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_URL = "https://jsonplaceholder.typicode.com"

TIMEOUT = 10

ENV_FILE = Path(__file__).resolve().parent.parent / ".env"


# UC7 - Configure request headers
def get_headers():
    load_dotenv(ENV_FILE, encoding="utf-8-sig")
    api_key = os.getenv("API_KEY", "").strip()

    if not api_key or api_key == "your_api_key_here":
        raise ValueError("Set API_KEY in your environment or .env file.")

    if not api_key.isascii() or any(not 33 <= ord(character) <= 126 for character in api_key):
        raise ValueError("API_KEY must contain printable ASCII characters without spaces.")

    return {
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
