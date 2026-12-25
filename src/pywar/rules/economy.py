"""economy.
The production contract: resources, replacement pools, and allocation.
Consumes: __future__, typing.
"""
from __future__ import annotations

from typing import Protocol


class EconomySystem(Protocol):
    """The production rules a game pack binds into the engine."""

    def produce(self, nation: str) -> int:
        """Return the production points a nation generates this turn."""
        ...

    def replacements(self, nation: str) -> int:
        """Return the replacement points a nation generates this turn."""
        ...
