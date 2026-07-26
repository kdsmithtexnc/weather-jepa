"""Tests for the top-level Weather-JEPA package."""

import weather_jepa


def test_package_version() -> None:
    """The installed package exposes the governed development version."""
    assert weather_jepa.__version__ == "0.1.0.dev0"
