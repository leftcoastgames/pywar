"""victory.
The victory contract: objectives, scoring, and sudden death.
Consumes: __future__, typing.
"""
from __future__ import annotations

from typing import Protocol


class VictorySystem(Protocol):
    """The victory rules a game pack binds into the engine."""

    def score(self, nation: str) -> int:
        """Return the nation's current victory score."""
        ...

    def decided(self) -> bool:
        """Return True when the scenario has reached a decision."""
        ...
