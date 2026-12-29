"""s36_air_facilities.
CNA section 36.0: Airfields, strips, basins, alighting areas, off-map bases.
Case 36.1 through 36.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=36,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="air_facilities",
    summary="Airfields, strips, basins, alighting areas, off-map bases",
    pages=(6, 7),
    cases=(
        Case(number="36.1", summary="Airfields", page=6),
        Case(number="36.2", summary="Air Landing Strips", page=6),
        Case(number="36.3", summary="Flying Boat Basins", page=7),
        Case(number="36.4", summary="Flying Boat Alighting Areas", page=7),
        Case(number="36.5", summary="Off-Map Air Facilities", page=7),
    ),
)
