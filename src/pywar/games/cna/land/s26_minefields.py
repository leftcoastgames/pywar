"""s26_minefields.
CNA section 26.0: Minefield types and their effects.
Case 26.1 through 26.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=26,
    book=Book.LAND,
    part=Part.LAND,
    slug="minefields",
    summary="Minefield types and their effects",
    pages=(38, 38),
    cases=(
        Case(number="26.1", summary="Types of Minefields", page=38),
        Case(number="26.2", summary="Effects of Minefields", page=38),
    ),
)
