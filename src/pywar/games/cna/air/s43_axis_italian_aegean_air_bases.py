"""s43_axis_italian_aegean_air_bases.
CNA section 43.0: Mediterranean bomber base requirements and restrictions.
Case 43.1 through 43.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=43,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="axis_italian_aegean_air_bases",
    summary="Mediterranean bomber base requirements and restrictions",
    pages=(13, 14),
    cases=(
        Case(number="43.1", summary="Axis Mediterranean Bomber Base Requirements", page=14),
        Case(number="43.2", summary="Mediterranean Base Restrictions andCapabilities", page=14),
    ),
)
