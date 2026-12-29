"""s61_scenario_group_2_the_desert_fox.
CNA section 61.0: The second scenario group.
Case 61.1 through 61.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=61,
    book=Book.AIR_LOGISTICS,
    part=Part.SCENARIOS,
    slug="scenario_group_2_the_desert_fox",
    summary="The second scenario group",
    pages=(33, 35),
    cases=(
        Case(number="61.1", summary="General Description", page=33),
        Case(number="61.2", summary="Scenario Length and Duration", page=33),
        Case(number="61.3", summary="Commonwealth Forces", page=33),
        Case(number="61.4", summary="Axis Forces", page=34),
        Case(number="61.5", summary="Initiative", page=34),
        Case(
            number="61.6",
            summary="Construction on the Map at the Start of the Game",
            page=34,
        ),
        Case(number="61.7", summary="Air & Logistics Games Abstractions", page=34),
        Case(number="61.8", summary="Victory Conditions", page=35),
    ),
)
