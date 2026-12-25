"""entities.
The counter-level model: units, their stat blocks, and their formation.
Stat blocks are schema'd per game pack, not fixed fields.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field

from pywar.kernel.space import Location

StatBlock = Mapping[str, float]


@dataclass(frozen=True)
class UnitType:
    """A unit's branch and echelon — the semantics symbology renders from."""

    branch: str
    echelon: str


@dataclass
class Unit:
    """A counter on the map: identity, type, stats, location, and supply."""

    unit_id: str
    nationality: str
    type: UnitType
    stats: StatBlock
    location: Location
    supply_state: str = "supplied"
    attachments: tuple[str, ...] = field(default_factory=tuple)
