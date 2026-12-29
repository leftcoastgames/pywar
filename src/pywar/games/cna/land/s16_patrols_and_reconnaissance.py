"""s16_patrols_and_reconnaissance.
CNA section 16.0: Patrols, dummy formations, and reconnaissance results.
Case 16.1 through 16.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=16,
    book=Book.LAND,
    part=Part.LAND,
    slug="patrols_and_reconnaissance",
    summary="Patrols, dummy formations, and reconnaissance results",
    pages=(26, 27),
    cases=(
        Case(number="16.1", summary="Which Units May Patrol", page=26),
        Case(number="16.2", summary="Restrictions on Patrolling", page=26),
        Case(number="16.3", summary="Patrol Losses", page=26),
        Case(number="16.4", summary="Dummy Tank Formations", page=26),
        Case(number="16.5", summary="Results of Patrols", page=27),
        Case(number="16.6", summary="Patrol Survival Table", page=27),
        Case(number="16.7", summary="Reconnaissance Table", page=27),
        Case(number="16.8", summary="Objective Loss Table", page=27),
    ),
)
