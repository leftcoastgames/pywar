"""s62_scenario_group_3_operation_crusader.
CNA section 62.0: The third scenario group.
Case 62.1 through 62.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=62,
    book=Book.AIR_LOGISTICS,
    part=Part.SCENARIOS,
    slug="scenario_group_3_operation_crusader",
    summary="The third scenario group",
    pages=(35, 37),
    cases=(
        Case(number="62.1", summary="General Description", page=35),
        Case(number="62.2", summary="Scenario Length and Duration", page=35),
        Case(number="62.3", summary="Commonwealth Forces", page=35),
        Case(number="62.4", summary="Axis Forces .", page=36),
        Case(number="62.5", summary="Construction at the Start of the Scenario", page=37),
        Case(number="62.6", summary="Air & Logistics Games Abstractions", page=37),
        Case(number="62.7", summary="Initiative", page=37),
        Case(number="62.8", summary="Victory Conditions", page=37),
    ),
)
