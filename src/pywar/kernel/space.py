"""space.
The hex grid and its off-board boxes.
Locations are one type so a theater transfer is ordinary movement.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


@dataclass(frozen=True, order=True)
class HexCoord:
    """An axial-coordinate hex on a game map."""

    q: int
    r: int

    def distance(self, other: HexCoord) -> int:
        """Return the hex distance between this coordinate and another."""
        dq = self.q - other.q
        dr = self.r - other.r
        return (abs(dq) + abs(dr) + abs(dq + dr)) // 2


class Terrain(Enum):
    """The terrain classes a hex can carry."""

    CLEAR = "clear"
    ROUGH = "rough"
    DESERT = "desert"
    URBAN = "urban"
    ESCARPMENT = "escarpment"
    SEA = "sea"


@dataclass(frozen=True)
class Hex:
    """A map hex: its coordinate, its terrain, and who controls it."""

    coord: HexCoord
    terrain: Terrain
    controller: str | None = None


@dataclass(frozen=True)
class OffMapBox:
    """An off-board location: a port, a replacement pool, or another theater."""

    name: str
    kind: str


Location = Hex | OffMapBox
