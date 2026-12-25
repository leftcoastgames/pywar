"""phases.
The declarative sequence of play and its decision windows.
The sequence is data, never code.
"""
from __future__ import annotations

from dataclasses import dataclass

from pywar.kernel.permissions import Role


@dataclass(frozen=True)
class DecisionPoint:
    """A suspension in the phase graph: a role must choose before play resumes."""

    decision_id: str
    kind: str
    role: Role
    options: frozenset[str] = frozenset()


@dataclass(frozen=True)
class PhaseGraph:
    """A game's sequence of play as a directed acyclic graph of stages."""

    stages: tuple[str, ...]
    decisions: frozenset[DecisionPoint] = frozenset()

    def decision_at(self, stage: str) -> DecisionPoint | None:
        """Return the decision point waiting at a stage, if any."""
        for point in self.decisions:
            if point.kind == stage:
                return point
        return None
