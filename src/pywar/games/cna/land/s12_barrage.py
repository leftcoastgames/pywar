"""s12_barrage.
CNA section 12.0: Artillery combat: positions, targets, terrain, facilities, results.
Case 12.1 through 12.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=12,
    book=Book.LAND,
    part=Part.LAND,
    slug="barrage",
    summary="Artillery combat: positions, targets, terrain, facilities, results",
    pages=(19, 21),
    cases=(
        Case(number="12.1", summary="Artillery Positions", page=20),
        Case(number="12.2", summary="Target Selection", page=20),
        Case(
            number="12.3",
            summary="Effects of Terrain and Other Restrictions on Barrage",
            page=20,
        ),
        Case(number="12.4", summary="Explanation of Artillery Barrage Results", page=20),
        Case(number="12.5", summary="Barrage Against Facilities", page=20),
        Case(number="12.6", summary="Artillery Barrage Table", page=21),
    ),
)
