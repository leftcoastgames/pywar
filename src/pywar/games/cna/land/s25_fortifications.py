"""s25_fortifications.
CNA section 25.0: Fortification levels and their effects.
Case 25.1 through 25.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=25,
    book=Book.LAND,
    part=Part.LAND,
    slug="fortifications",
    summary="Fortification levels and their effects",
    pages=(38, 38),
    cases=(
        Case(number="25.1", summary="Fortification Levels", page=38),
        Case(number="25.2", summary="Effects of Fortifications", page=38),
    ),
)
