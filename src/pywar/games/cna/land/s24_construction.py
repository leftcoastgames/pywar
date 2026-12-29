"""s24_construction.
CNA section 24.0: Minefields, forts, roads, rail, air facilities, dumps.
Case 24.1 through 24.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=24,
    book=Book.LAND,
    part=Part.LAND,
    slug="construction",
    summary="Minefields, forts, roads, rail, air facilities, dumps",
    pages=(36, 38),
    cases=(
        Case(number="24.1", summary="How Construction Works", page=36),
        Case(number="24.2", summary="Adverse Effects on Construction", page=36),
        Case(number="24.3", summary="Constructing Minefields", page=36),
        Case(number="24.4", summary="Constructing Fortifications", page=36),
        Case(number="24.5", summary="Road Construction", page=36),
        Case(number="24.6", summary="Building and Repairing Railroads", page=37),
        Case(number="24.7", summary="Constructing Air Facilities (Air Game only)", page=37),
        Case(number="24.8", summary="Constructing Repair Facilities", page=37),
        Case(number="24.9", summary="Constructing Supply Dumps and", page=37),
    ),
)
