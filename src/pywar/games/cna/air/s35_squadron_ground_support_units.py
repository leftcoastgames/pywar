"""s35_squadron_ground_support_units.
CNA section 35.0: SGSU characteristics and squadron composition.
Case 35.1 through 35.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=35,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="squadron_ground_support_units",
    summary="SGSU characteristics and squadron composition",
    pages=(5, 6),
    cases=(
        Case(number="35.1", summary="SGSU Characteristics", page=5),
        Case(number="35.2", summary="Squadron Composition", page=6),
    ),
)
