"""Tests for the main function."""

from oura_data.main import main


def test_1() -> None:
    """Test that the main function does not raise an AssertionError."""
    main()

    assert True
