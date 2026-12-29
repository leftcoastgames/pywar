"""s47_abstract_logistics.
CNA section 47.0: The simplified supply rules for the land plus air game.
Case 47.1 through 47.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=47,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="abstract_logistics",
    summary="The simplified supply rules for the land plus air game",
    pages=(17, 19),
    cases=(
        Case(number="47.1", summary="Supply Units and Supply", page=17),
        Case(number="47.2", summary="Supply Expenditures", page=18),
        Case(number="47.3", summary="Movement of Supply Units", page=18),
        Case(number="47.4", summary="Availability of Supply Units", page=18),
        Case(number="47.5", summary="Motorization Points", page=18),
        Case(number="47.6", summary="Simplified Axis Naval Convoys", page=18),
        Case(number="47.7", summary="Bombardment of the Commonwealth Fleet", page=18),
        Case(number="47.8", summary="Stacking Modifications", page=18),
    ),
)
