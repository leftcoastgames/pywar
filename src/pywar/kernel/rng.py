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

    def seed(self) -> int:
        """Return the seed the stream started from."""
        return self._seed
