"""rng.
Deterministic, seedable randomness with named streams.
Consumes: __future__, random.
"""
from __future__ import annotations

import random


class Rng:
    """A seeded random stream; a seed and a call order reproduce every roll."""

    def __init__(self, seed: int) -> None:
        """Bind the stream to a seed."""
        self._seed = seed
        self._random = random.Random(seed)

    def roll(self, sides: int = 6) -> int:
        """Return one die roll from the stream."""
        return self._random.randint(1, sides)

    def sequential_roll(self) -> int:
        """Roll two dice read as tens and ones, the larger die first (11 to 66)."""
        first = self.roll()
        second = self.roll()
        return max(first, second) * 10 + min(first, second)

    def seed(self) -> int:
        """Return the seed the stream started from."""
        return self._seed
