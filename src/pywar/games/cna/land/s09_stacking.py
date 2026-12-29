"""s09_stacking.
CNA section 9.0: Stacking points, unit equivalents, and the effects of crowding.
Case 9.1 through 9.4 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=9,
    book=Book.LAND,
    part=Part.LAND,
    slug="stacking",
    summary="Stacking points, unit equivalents, and the effects of crowding",
    pages=(16, 17),
    cases=(
        Case(number="9.1", summary="The Stacking Point System", page=16),
        Case(number="9.2", summary="Unit Equivalents", page=17),
        Case(number="9.3", summary="The Effects of Stacking", page=17),
        Case(number="9.4", summary="Unit Basic Stacking Point Values", page=17),
    ),
)
