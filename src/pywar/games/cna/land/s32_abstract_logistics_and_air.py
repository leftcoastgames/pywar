"""s32_abstract_logistics_and_air.
CNA section 32.0: The simplified supply, convoy, and air rules for the land-only game.
Case 32.1 through 32.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=32,
    book=Book.LAND,
    part=Part.LAND,
    slug="abstract_logistics_and_air",
    summary="The simplified supply, convoy, and air rules for the land-only game",
    pages=(43, 47),
    cases=(
        Case(number="32.1", summary="Supply Units and Supply", page=43),
        Case(number="32.2", summary="Supply Expenditures", page=43),
        Case(number="32.3", summary="Movement of Supply Units", page=43),
        Case(number="32.4", summary="Availability of Supply Units", page=43),
        Case(number="32.5", summary="Motorization Points", page=44),
        Case(number="32.6", summary="Simplified Axis Naval Convoys", page=44),
        Case(number="32.7", summary="Bombardment of the Commonwealth Fleet", page=44),
        Case(number="32.8", summary="Anti-Air Unit Modifications", page=44),
        Case(number="32.9", summary="Road and Track Stacking Modification", page=45),
    ),
)
