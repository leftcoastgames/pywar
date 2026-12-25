"""movement.
The movement contract: allowances, terrain costs, legal destinations.
Consumes: __future__, typing, pywar.kernel.space.
"""
from __future__ import annotations

from typing import Protocol

from pywar.kernel.space import HexCoord


class MovementSystem(Protocol):
    """The movement rules a game pack binds into the engine."""

    def movement_allowance(self, unit_id: str) -> int:
        """Return the unit's movement allowance for the current turn."""
        ...

    def move_cost(self, origin: HexCoord, destination: HexCoord) -> int:
        """Return the cost of crossing one hex boundary."""
        ...

    def legal_destinations(self, unit_id: str) -> frozenset[HexCoord]:
        """Enumerate every hex the unit may reach this turn."""
        ...
