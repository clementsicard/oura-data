"""Oura API helpers and constants."""

import os
import sys

import requests
from loguru import logger

from oura_data.api.classes import DailyActivity

BASE_URL = "https://api.ouraring.com/v2/usercollection"


def _get_access_token() -> str:
    """Returns Oura API access token."""
    try:
        return os.environ["OURA_TOKEN"]
    except KeyError:
        logger.error("You need to set the OURA_TOKEN environment variable.")
        sys.exit(1)


def get_activity_data(start_date: str, end_date: str) -> list[DailyActivity]:
    """Queries the Oura API and returns DailyActivity objects."""
    url = f"{BASE_URL}/daily_activity"
    params = {
        "start_date": start_date,
        "end_date": end_date,
    }
    headers = {
        "Authorization": f"Bearer {_get_access_token()}",
    }
    response = requests.get(url=url, params=params, headers=headers, timeout=30)
    response.raise_for_status()

    response_json = response.json()
    return [DailyActivity.model_validate(a) for a in response_json["data"]]
