"""s02_how_to_play.
CNA section 2.0: Orientation: setup, the staff split, playing time.
Case 2.1 through 2.4 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=2,
    book=Book.LAND,
    part=Part.COMMON,
    slug="how_to_play",
    summary="Orientation: setup, the staff split, playing time",
    pages=(4, 5),
    cases=(
        Case(
            number="2.1",
            summary="Organization of the Rules and How They Should Be Read",
            page=4,
        ),
        Case(number="2.2", summary="How the Game Is Set Up", page=4),
        Case(number="2.3", summary="How to Run a Game of CNA", page=4),
        Case(number="2.4", summary="Playing Time", page=4),
    ),
)
