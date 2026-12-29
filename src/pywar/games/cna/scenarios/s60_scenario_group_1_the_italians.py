"""s60_scenario_group_1_the_italians.
CNA section 60.0: The first scenario group: forces, abstractions, victory.
Case 60.1 through 60.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=60,
    book=Book.AIR_LOGISTICS,
    part=Part.SCENARIOS,
    slug="scenario_group_1_the_italians",
    summary="The first scenario group: forces, abstractions, victory",
    pages=(30, 33),
    cases=(
        Case(number="60.1", summary="General Description", page=30),
        Case(number="60.2", summary="Scenario Length", page=30),
        Case(number="60.3", summary="Axis Forces", page=31),
        Case(number="60.4", summary="Commonwealth Forces", page=31),
        Case(number="60.5", summary="Air Facilities", page=32),
        Case(number="60.6", summary="Initiative", page=32),
        Case(
            number="60.7",
            summary="Construction on the Map at the Start of the Game",
            page=32,
        ),
        Case(number="60.8", summary="First Scenario Group Victory Conditions", page=32),
        Case(number="60.9", summary="Air & Logistics Games Abstractions", page=32),
    ),
)
