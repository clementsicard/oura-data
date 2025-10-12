"""Module to load data in the dashboard."""

import datetime

import duckdb
import pandas as pd
import streamlit as st
from loguru import logger

from oura_data.api import requests


@st.cache_data(show_spinner=True)
def load_data() -> None:
    """Loads data into DuckDB."""
    activity_data = requests.get_activity_data(
        start_date="2025-01-01",
        end_date=datetime.date.today().isoformat(),
    )
    activity_data_df = requests.DailyActivity.build_dataframe(activity_data)
    logger.info(f"Loaded {len(activity_data_df):,} rows of data into DuckDB.")

    # Load into DuckDB.
    duckdb.sql("CREATE TABLE daily_activity AS SELECT * FROM activity_data_df")
    duckdb.sql("INSERT INTO daily_activity SELECT * FROM activity_data_df")


@st.cache_data(show_spinner=True)
def get_activity_data(
    start_date: datetime.date, end_date: datetime.date
) -> pd.DataFrame:
    """Returns activity data."""
    return duckdb.sql(
        f"""
        SELECT *
        FROM daily_activity
        WHERE day BETWEEN '{start_date}' AND '{end_date}'
        """  # noqa: S608
    ).df()
