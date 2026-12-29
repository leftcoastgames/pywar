"""s11_combat_system.
CNA section 11.0: Combat characteristics, CP costs, and strength calculation.
Case 11.1 through 11.3 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=11,
    book=Book.LAND,
    part=Part.LAND,
    slug="combat_system",
    summary="Combat characteristics, CP costs, and strength calculation",
    pages=(18, 19),
    cases=(
        Case(number="11.1", summary="Unit Combat Characteristics", page=19),
        Case(number="11.2", summary="Capability Point Expenditures for Combat", page=19),
        Case(number="11.3", summary="Calculation of Combat Strengths", page=19),
    ),
)
