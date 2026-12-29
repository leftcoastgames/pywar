"""s53_trucks_and_transport.
CNA section 53.0: First, second, and third line trucks; restrictions; abandonment.
Case 53.1 through 53.3 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=53,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="trucks_and_transport",
    summary="First, second, and third line trucks; restrictions; abandonment",
    pages=(22, 22),
    cases=(
        Case(number="53.1", summary="First, Second, and Third-Line Trucks", page=22),
        Case(number="53.2", summary="Restrictions on the Use of Trucks", page=22),
        Case(number="53.3", summary="Abandoned Vehicles", page=22),
    ),
)
