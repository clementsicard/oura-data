"""Useful classes to store API responses."""

import datetime

import pandas as pd
import pydantic as pyd


class Contributors(pyd.BaseModel):
    """Contributors class."""

    meet_daily_targets: int | None = None
    move_every_hour: int | None = None
    recovery_time: int | None = None
    stay_active: int | None = None
    training_frequency: int | None = None
    training_volume: int | None = None


class Met(pyd.BaseModel):
    """Met class."""

    interval: float
    items: list[float]
    timestamp: datetime.datetime


class DailyActivity(pyd.BaseModel):
    """Daily activity class."""

    id: str
    class_5_min: str | None = None
    score: int | None = None
    active_calories: int
    average_met_minutes: float
    contributors: Contributors
    equivalent_walking_distance: int
    high_activity_met_minutes: int
    high_activity_time: int
    inactivity_alerts: int
    low_activity_met_minutes: int
    low_activity_time: int
    medium_activity_met_minutes: int
    medium_activity_time: int
    met: Met
    meters_to_target: int
    non_wear_time: int
    resting_time: int
    sedentary_met_minutes: int
    sedentary_time: int
    steps: int
    target_calories: int
    target_meters: int
    total_calories: int
    day: datetime.date
    timestamp: datetime.datetime

    @classmethod
    def build_dataframe(cls, activities: list["DailyActivity"]) -> pd.DataFrame:
        """Builds a pandas DataFrame from a list of DailyActivity objects."""
        return pd.DataFrame([vars(a) for a in activities])
