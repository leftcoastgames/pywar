"""s46_anti_aircraft.
CNA section 46.0: Flak units, restrictions, and the flak tables.
Case 46.1 through 46.4 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=46,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="anti_aircraft",
    summary="Flak units, restrictions, and the flak tables",
    pages=(17, 17),
    cases=(
        Case(number="46.1", summary="Flak/AA Units", page=17),
        Case(number="46.2", summary="Restrictions on Anti-Aircraft Fire", page=17),
        Case(number="46.3", summary="Anti-Aircraft Combat Results Table", page=17),
        Case(number="46.4", summary="Flak Adjustment Chart", page=17),
    ),
)
