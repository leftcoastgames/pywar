"""s28_prisoners.
CNA section 28.0: Prisoner care, guards, escapes, and captured equipment.
Case 28.1 through 28.3 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=28,
    book=Book.LAND,
    part=Part.LAND,
    slug="prisoners",
    summary="Prisoner care, guards, escapes, and captured equipment",
    pages=(40, 41),
    cases=(
        Case(number="28.1", summary="The Care and Feeding of Prisoners", page=40),
        Case(number="28.2", summary="Guards and Escapes", page=40),
        Case(number="28.3", summary="Captured Equipment", page=40),
    ),
)
