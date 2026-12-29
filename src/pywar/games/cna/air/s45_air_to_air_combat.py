"""s45_air_to_air_combat.
CNA section 45.0: Fighter combat, screened planes, kills, recovery, extended range.
Case 45.1 through 45.7 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=45,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="air_to_air_combat",
    summary="Fighter combat, screened planes, kills, recovery, extended range",
    pages=(15, 17),
    cases=(
        Case(number="45.1", summary="How and When Air-to-Air Combat Occurs", page=16),
        Case(number="45.2", summary="Fighter vs Fighter", page=16),
        Case(number="45.3", summary="Fighter vs non-Fighter (Screened Planes)", page=16),
        Case(number="45.4", summary="Maneuver Adjustment Chart", page=16),
        Case(number="45.5", summary="Tacair Kill Table", page=16),
        Case(number="45.6", summary="Plane and Pilot Recovery", page=16),
        Case(number="45.7", summary="Extended Range", page=17),
    ),
)
