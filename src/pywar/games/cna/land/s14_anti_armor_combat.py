"""s14_anti_armor_combat.
CNA section 14.0: Anti-armor fire: participants, restrictions, damage, captured tanks.
Case 14.1 through 14.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=14,
    book=Book.LAND,
    part=Part.LAND,
    slug="anti_armor_combat",
    summary="Anti-armor fire: participants, restrictions, damage, captured tanks",
    pages=(21, 22),
    cases=(
        Case(
            number="14.1",
            summary="Which Units May Participate in Anti-Armor Combat",
            page=21,
        ),
        Case(number="14.2", summary="Restrictions on Anti-Armor Combat", page=21),
        Case(number="14.3", summary="Terrain Effects on Anti-Armor Fire", page=21),
        Case(number="14.4", summary="Assessing Anti-Armor Damage", page=22),
        Case(number="14.5", summary="Capturing Enemy Destroyed Tanks", page=22),
        Case(number="14.6", summary="Anti-Armor Combat Results Table", page=22),
    ),
)
