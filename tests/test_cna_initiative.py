"""tests for CNA section 7.0, initiative.
Produces: the regression assertions over pywar.games.cna.land.s07_initiative.
Consumes: __future__, pywar.games.cna.land.s07_initiative, pywar.kernel.rng.
"""
from __future__ import annotations

from collections.abc import Iterator

from pywar.games.cna.land.s07_initiative import (
    determine_initiative,
    initiative_holder,
    initiative_total,
    player_order,
)
from pywar.kernel.rng import Rng

SIDES = ("Axis", "Commonwealth")


class ScriptedRng(Rng):
    """An Rng that yields a fixed script of dice instead of random ones."""

    def __init__(self, script: tuple[int, ...]) -> None:
        """Seed the stream with the dice it will hand out in order."""
        super().__init__(seed=0)
        self._script: Iterator[int] = iter(script)

    def roll(self, sides: int = 6) -> int:
        """Return the next scripted die."""
        return next(self._script)


def test_higher_throw_wins_the_initiative() -> None:
    """Rating plus one die each; the higher total takes the initiative (7.14).

    The rulebook's example: the Axis at 1 throws 4 for 5, the Commonwealth at 3
    throws 1 for 4, and the Axis takes the initiative.
    """
    assert initiative_total(1, 4) == 5
    assert initiative_total(3, 1) == 4
    rng = ScriptedRng((4, 1))  # sides roll in sorted order: Axis, then Commonwealth
    assert determine_initiative({"Axis": 1, "Commonwealth": 3}, rng) == "Axis"


def test_ties_are_thrown_again() -> None:
    """Equal totals are rethrown until one side leads (7.14)."""
    rng = ScriptedRng((3, 2, 1, 1))  # 5 against 5, then 3 against 4
    assert determine_initiative({"Axis": 2, "Commonwealth": 3}, rng) == "Commonwealth"


def test_rating_depends_on_the_date() -> None:
    """With the same dice, the side whose rating rose with the date now wins (7.13)."""
    late_war = ScriptedRng((2, 2))
    assert determine_initiative({"Axis": 1, "Commonwealth": 3}, late_war) == "Commonwealth"
    early_war = ScriptedRng((2, 2))
    assert determine_initiative({"Axis": 3, "Commonwealth": 1}, early_war) == "Axis"


def test_first_turn_holder_may_be_predetermined() -> None:
    """A scenario may name the first turn's holder without a throw (7.15)."""
    rng = ScriptedRng(())
    assert initiative_holder(1, {"Axis": 1, "Commonwealth": 3}, rng, "Commonwealth") == "Commonwealth"
    assert initiative_holder(2, {"Axis": 1, "Commonwealth": 3}, ScriptedRng((6, 1))) == "Axis"


def test_holder_chooses_first_or_last() -> None:
    """The holder is player A when it goes first and player B when it goes last (7.11, 7.16)."""
    assert player_order("Axis", SIDES, holder_first=True) == ("Axis", "Commonwealth")
    assert player_order("Axis", SIDES, holder_first=False) == ("Commonwealth", "Axis")
    assert player_order("Commonwealth", SIDES, holder_first=True) == ("Commonwealth", "Axis")


def test_initiative_is_decided_once_per_turn() -> None:
    """One decision serves all three operations stages; choosing order consumes no dice (7.12)."""
    rng = ScriptedRng((6, 1))
    holder = initiative_holder(1, {"Axis": 1, "Commonwealth": 3}, rng)
    choices = [player_order(holder, SIDES, holder_first=first) for first in (True, False, True)]
    assert holder == "Axis"
    assert [order[0] for order in choices] == ["Axis", "Commonwealth", "Axis"]
