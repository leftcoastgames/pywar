"""s23_engineers.
CNA section 23.0: Engineer units and their uses.
Case 23.1 through 23.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=23,
    book=Book.LAND,
    part=Part.LAND,
    slug="engineers",
    summary="Engineer units and their uses",
    pages=(35, 36),
    cases=(
        Case(number="23.1", summary="Engineer Units", page=35),
        Case(number="23.2", summary="Uses of Engineers", page=36),
    ),
)
