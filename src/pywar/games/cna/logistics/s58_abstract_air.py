"""s58_abstract_air.
CNA section 58.0: The simplified air rules for the land plus logistics game.
Case 58.1 through 58.4 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=58,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="abstract_air",
    summary="The simplified air rules for the land plus logistics game",
    pages=(29, 29),
    cases=(
        Case(number="58.1", summary="Effects on Axis Naval Units", page=29),
        Case(number="58.2", summary="Commonwealth Fleet Bombardment", page=29),
        Case(number="58.3", summary="Effect on Supplies", page=29),
        Case(number="58.4", summary="Effect on Trucks", page=29),
    ),
)
