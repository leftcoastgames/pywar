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


def test_sequential_roll_reads_two_dice_as_digits() -> None:
    """A sequential roll lands in 11 to 66 with the larger die as the tens digit."""
    rng = Rng(seed=1940)
    for _ in range(200):
        result = rng.sequential_roll()
        tens, ones = divmod(result, 10)
        assert 1 <= ones <= 6
        assert 1 <= tens <= 6
        assert tens >= ones


def test_sequential_roll_is_reproducible() -> None:
    """The same seed yields the same sequential rolls in the same order."""
    left = Rng(seed=3).sequential_roll()
    right = Rng(seed=3).sequential_roll()
    assert left == right
