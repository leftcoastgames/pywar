"""policies.
The pluggable rules that resolve competing claims on a shared pool.
Consumes: __future__, collections.abc, dataclasses, typing.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Protocol


class OverlapPolicy(Protocol):
    """The rule that decides which theater's claim wins."""

    def resolve(self, claims: Mapping[str, float], budget: float) -> dict[str, float]:
        """Return the granted amount per theater for the given claims."""
        ...


@dataclass(frozen=True)
class FixedPriorityPolicy:
    """Grant claims in a fixed theater order until the budget runs out."""

    order: tuple[str, ...] = ()

    def resolve(self, claims: Mapping[str, float], budget: float) -> dict[str, float]:
        """Walk the priority order, granting each claim in full or not at all."""
        granted: dict[str, float] = {}
        remaining = budget
        for theater in self.order:
            want = claims.get(theater, 0.0)
            if want <= remaining:
                granted[theater] = want
                remaining -= want
        return granted
