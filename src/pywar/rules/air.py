"""air.
The air contract: missions, range, basing, and maintenance.
Consumes: __future__, typing.
"""
from __future__ import annotations

from typing import Protocol


class AirSystem(Protocol):
    """The air rules a game pack binds into the engine."""

    def mission_capable(self, unit_id: str) -> bool:
        """Return True when the air unit can fly a mission this turn."""
        ...

    def range(self, unit_id: str) -> int:
        """Return the unit's mission radius in hexes."""
        ...
