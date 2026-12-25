"""naval.
The naval contract: convoys, escorts, interception, and port capacity.
Consumes: __future__, typing.
"""
from __future__ import annotations

from typing import Protocol


class NavalSystem(Protocol):
    """The naval rules a game pack binds into the engine."""

    def convoy_capacity(self, lane: str) -> int:
        """Return the tonnage a sea lane can carry this turn."""
        ...

    def intercept(self, lane: str) -> bool:
        """Return True when an interception occurs on the lane this turn."""
        ...
