"""logistics.
The logistics contract: sources, capacities, demand, and allocation.
Trace, tonnage, and hybrid implementations bind behind one protocol.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


class LogisticsSystem(Protocol):
    """The supply rules a game pack binds into the engine."""

    def is_in_supply(self, unit_id: str) -> bool:
        """Return True when the unit can trace or draw supply this tick."""
        ...

    def allocate(self, unit_id: str, tons: float) -> bool:
        """Assign tonnage to a unit; False when the system cannot cover it."""
        ...


@dataclass
class TraceLogistics:
    """WIE/WITE-style supply: supplied when a unit traces to a source."""

    sources: frozenset[str] = frozenset()
    traced: set[str] = field(default_factory=set)

    def is_in_supply(self, unit_id: str) -> bool:
        """Return True when the unit traced to a source this tick."""
        return unit_id in self.traced

    def allocate(self, unit_id: str, tons: float) -> bool:
        """Record a trace instead of tonnage; the amount is advisory only."""
        del tons
        self.traced.add(unit_id)
        return True


@dataclass
class TonnageLogistics:
    """CNA-style supply: tonnage stocks are consumed against demand."""

    stock: float = 0.0
    allocated: dict[str, float] = field(default_factory=dict)

    def is_in_supply(self, unit_id: str) -> bool:
        """Return True when the unit received any tonnage this tick."""
        return self.allocated.get(unit_id, 0.0) > 0.0

    def allocate(self, unit_id: str, tons: float) -> bool:
        """Draw tonnage from the stockpile; False when stock cannot cover it."""
        if tons > self.stock:
            return False
        self.stock -= tons
        self.allocated[unit_id] = self.allocated.get(unit_id, 0.0) + tons
        return True
