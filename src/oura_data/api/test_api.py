"""Tests for api.py."""

from unittest.mock import MagicMock, patch

from oura_data.api.requests import get_activity_data


@patch("requests.get")
@patch("oura_data.api.requests._get_access_token")
def test_get_activity_data(
    mock_get_access_token: MagicMock,
    mock_get: MagicMock,
) -> None:
    """Tests that get_activity_data returns a list of DailyActivity objects."""
    mock_get_access_token.return_value = "MOCK_TOKEN"
    mock_response = MagicMock()
    mock_response.json.return_value = {
        "data": [
            {
                "id": "string",
                "class_5_min": "string",
                "score": 0,
                "active_calories": 0,
                "average_met_minutes": 0,
                "contributors": {
                    "meet_daily_targets": 0,
                    "move_every_hour": 0,
                    "recovery_time": 0,
                    "stay_active": 0,
                    "training_frequency": 0,
                    "training_volume": 0,
                },
                "equivalent_walking_distance": 0,
                "high_activity_met_minutes": 0,
                "high_activity_time": 0,
                "inactivity_alerts": 0,
                "low_activity_met_minutes": 0,
                "low_activity_time": 0,
                "medium_activity_met_minutes": 0,
                "medium_activity_time": 0,
                "met": {
                    "interval": 0,
                    "items": [0],
                    "timestamp": "2019-08-24T14:15:22Z",
                },
                "meters_to_target": 0,
                "non_wear_time": 0,
                "resting_time": 0,
                "sedentary_met_minutes": 0,
                "sedentary_time": 0,
                "steps": 0,
                "target_calories": 0,
                "target_meters": 0,
                "total_calories": 0,
                "day": "2019-08-24",
                "timestamp": "2019-08-24T14:15:22Z",
            }
        ],
        "next_token": "string",
    }
    mock_get.return_value = mock_response

    activities = get_activity_data("2019-08-24", "2019-08-25")
    assert len(activities) == 1
    assert activities[0].id == "string"
