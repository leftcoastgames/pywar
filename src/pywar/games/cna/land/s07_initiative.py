"""s07_initiative.
CNA section 7.0: who chooses to act first in each operations stage.
One die plus a dated rating per side decides it once per game-turn.
"""
from __future__ import annotations

from collections.abc import Mapping

from pywar.games.cna.ledger import Book, Case, Part, Section, Status
from pywar.kernel.rng import Rng

TESTS = "tests/test_cna_initiative.py"


def initiative_total(rating: int, die: int) -> int:
    """Return one side's initiative throw: its rating plus one die (7.14)."""
    return rating + die


def determine_initiative(ratings: Mapping[str, int], rng: Rng) -> str:
    """Return the side that wins the initiative for a game-turn, ties thrown again (7.14)."""
    if not ratings:
        raise ValueError("initiative needs at least one side")
    while True:
        totals = {side: initiative_total(ratings[side], rng.roll()) for side in sorted(ratings)}
        best = max(totals.values())
        winners = [side for side, total in totals.items() if total == best]
        if len(winners) == 1:
            return winners[0]


def initiative_holder(
    turn: int, ratings: Mapping[str, int], rng: Rng, first_turn_holder: str | None = None
) -> str:
    """Return the initiative holder for a turn; a scenario may fix the first turn (7.15)."""
    if turn == 1 and first_turn_holder is not None:
        return first_turn_holder
    return determine_initiative(ratings, rng)


def player_order(holder: str, sides: tuple[str, str], holder_first: bool) -> tuple[str, str]:
    """Return (player A, player B): the holder picks per stage to go first or last (7.11, 7.16)."""
    other = sides[1] if holder == sides[0] else sides[0]
    return (holder, other) if holder_first else (other, holder)


def _case(number: str, summary: str, page: int, test: str) -> Case:
    """Build a verified case row pointing at the test that proves it."""
    return Case(
        number=number, summary=summary, page=page, status=Status.VERIFIED, test=f"{TESTS}::{test}"
    )


SECTION = Section(
    number=7,
    book=Book.LAND,
    part=Part.LAND,
    slug="initiative",
    summary="Who chooses to act first in each operations stage",
    pages=(13, 14),
    cases=(
        _case("7.1", "The mechanics of initiative", 13, "test_higher_throw_wins_the_initiative"),
        _case("7.11", "The holder chooses to move first or last in each stage", 13,
              "test_holder_chooses_first_or_last"),
        _case("7.12", "Initiative is decided once per game-turn and kept for its three stages", 13,
              "test_initiative_is_decided_once_per_turn"),
        _case("7.13", "Each side's rating depends on the date", 13,
              "test_rating_depends_on_the_date"),
        _case("7.14", "One die plus the rating each; the higher total wins; ties rethrow", 13,
              "test_higher_throw_wins_the_initiative"),
        _case("7.15", "A scenario may fix the first turn's holder", 13,
              "test_first_turn_holder_may_be_predetermined"),
        _case("7.16", "The first mover is player A and the other is player B", 13,
              "test_holder_chooses_first_or_last"),
        Case(number="7.2", summary="Initiative ratings chart", page=13, status=Status.UNMAPPED,
             notes="The dated ratings are chart data awaiting transcription with provenance."),
    ),
)
