"""s37_flight.
CNA section 37.0: The mechanics, restrictions, and ranges of flight.
Case 37.1 through 37.4 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=37,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="flight",
    summary="The mechanics, restrictions, and ranges of flight",
    pages=(7, 7),
    cases=(
        Case(number="37.1", summary="The Mechanics of Flight", page=7),
        Case(number="37.2", summary="Restrictions on Flight", page=7),
        Case(number="37.3", summary="Emergency Flight", page=7),
        Case(number="37.4", summary="Distance Charts", page=7),
    ),
)
