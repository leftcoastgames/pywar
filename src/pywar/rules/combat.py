"""combat.
The combat contract: odds, dice, results, and losses.
Consumes: __future__, dataclasses, typing, pywar.kernel.rng.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from pywar.kernel.rng import Rng


@dataclass(frozen=True)
class CombatResult:
    """The outcome of one resolved combat: the roll, the line, the losses."""

    roll: int
    line: str
    attacker_loss: int
    defender_loss: int


class CombatSystem(Protocol):
    """The combat rules a game pack binds into the engine."""

    def resolve(self, attack: int, defense: int, rng: Rng) -> CombatResult:
        """Resolve one attack at the given strengths and return the result."""
        ...
