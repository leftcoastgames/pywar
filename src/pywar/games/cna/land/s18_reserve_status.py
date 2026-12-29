"""s18_reserve_status.
CNA section 18.0: Which units may sit in reserve and what it changes.
Case 18.1 through 18.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=18,
    book=Book.LAND,
    part=Part.LAND,
    slug="reserve_status",
    summary="Which units may sit in reserve and what it changes",
    pages=(28, 28),
    cases=(
        Case(number="18.1", summary="Which Units May Be Placed in Reserve", page=28),
        Case(number="18.2", summary="Effects of Reserve Status", page=28),
    ),
)
