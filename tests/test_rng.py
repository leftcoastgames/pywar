"""tests for the seeded random stream.
Produces: the regression assertions over pywar.kernel.rng.
Consumes: __future__, pywar.kernel.rng.
"""
from __future__ import annotations

from pywar.kernel.rng import Rng


def test_same_seed_same_rolls() -> None:
    """Two streams with one seed roll the same sequence."""
    left = Rng(seed=42)
    right = Rng(seed=42)
    assert [left.roll() for _ in range(10)] == [right.roll() for _ in range(10)]


def test_seed_is_reported() -> None:
    """The stream reports the seed it started from."""
    assert Rng(seed=7).seed() == 7
