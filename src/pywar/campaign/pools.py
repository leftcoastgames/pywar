"""pools.
The shared strategic resources theaters compete for.
Consumes: __future__, dataclasses.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ResourcePool:
    """A strategic pool with a budget and the claims against it."""

    name: str
    budget: float
    claims: dict[str, float] = field(default_factory=dict)

    def remaining(self) -> float:
        """Return the budget not yet claimed."""
        return self.budget - sum(self.claims.values())

    def claim(self, theater: str, amount: float) -> bool:
        """Claim an amount for a theater; False when the pool cannot cover it."""
        if amount > self.remaining():
            return False
        self.claims[theater] = self.claims.get(theater, 0.0) + amount
        return True
