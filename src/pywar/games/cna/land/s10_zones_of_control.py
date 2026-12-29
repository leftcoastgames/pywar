"""s10_zones_of_control.
CNA section 10.0: Rigid active zones, their effects, and holding off.
Case 10.1 through 10.3 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=10,
    book=Book.LAND,
    part=Part.LAND,
    slug="zones_of_control",
    summary="Rigid active zones, their effects, and holding off",
    pages=(17, 18),
    cases=(
        Case(number="10.1", summary="Which Units Exert a Zone of Control", page=17),
        Case(number="10.2", summary="Effects of Zones of Control", page=18),
        Case(number="10.3", summary="ZOC Combat Requirements (Holding Off)", page=18),
    ),
)
