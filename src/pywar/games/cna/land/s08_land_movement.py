"""s08_land_movement.
CNA section 8.0: Continual movement, terrain, reaction, breaking off, rail, trucks.
Case 8.1 through 8.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=8,
    book=Book.LAND,
    part=Part.LAND,
    slug="land_movement",
    summary="Continual movement, terrain, reaction, breaking off, rail, trucks",
    pages=(13, 16),
    cases=(
        Case(number="8.1", summary="How to Move Units", page=13),
        Case(number="8.2", summary="The Concept of Continual Movement", page=14),
        Case(number="8.3", summary="Terrain Effects on Movement", page=14),
        Case(number="8.4", summary="Special Terrain Effects on Movement", page=14),
        Case(number="8.5", summary="Reaction", page=14),
        Case(number="8.6", summary="Breaking Off", page=15),
        Case(number="8.7", summary="Rail Movement of Land Units", page=15),
        Case(number="8.8", summary="Tripoli and Tunisia", page=16),
        Case(number="8.9", summary="Motorized Units/Trucks", page=16),
    ),
)
