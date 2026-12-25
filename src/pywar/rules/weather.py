"""weather.
The weather contract: seasons, storms, mud, and their effects.
Consumes: __future__, enum, typing.
"""
from __future__ import annotations

from enum import Enum
from typing import Protocol


class Weather(Enum):
    """The weather states a theater can be in."""

    CLEAR = "clear"
    MUDDY = "muddy"
    SNOW = "snow"
    STORM = "storm"


class WeatherSystem(Protocol):
    """The weather rules a game pack binds into the engine."""

    def forecast(self, week: int) -> Weather:
        """Return the weather state for the given week."""
        ...
