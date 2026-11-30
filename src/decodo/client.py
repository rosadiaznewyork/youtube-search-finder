"""Shared HTTP plumbing for the Decodo Web Data API.

https://data.decodo.com/v1
"""

import os
from typing import Any

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://data.decodo.com/v1"
API_KEY = os.environ.get("DECODO_API_KEY")

JSON = dict[str, Any]


class DecodoError(Exception):
    pass


def request(
    method: str,
    path: str,
    json: JSON | None = None,
    params: JSON | None = None,
) -> JSON:
    if not API_KEY:
        raise DecodoError("DECODO_API_KEY is not set (check your .env file)")

    response = requests.request(
        method,
        f"{BASE_URL}{path}",
        headers={
            "Accept": "application/json",
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json=json,
        params=params,
        timeout=60,
    )
    if not response.ok:
        raise DecodoError(f"{method} {path} -> {response.status_code}: {response.text[:500]}")
    return response.json()
