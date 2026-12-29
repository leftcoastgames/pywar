"""s63_scenario_group_4_el_alamein.
CNA section 63.0: The fourth scenario group.
Case 63.1 through 63.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=63,
    book=Book.AIR_LOGISTICS,
    part=Part.SCENARIOS,
    slug="scenario_group_4_el_alamein",
    summary="The fourth scenario group",
    pages=(37, 41),
    cases=(
        Case(number="63.1", summary="General Description", page=37),
        Case(number="63.2", summary="Scenario Length and Duration", page=37),
        Case(number="63.3", summary="Commonwealth Forces", page=37),
        Case(number="63.4", summary="Axis Forces", page=39),
        Case(number="63.5", summary="Special Rules", page=40),
        Case(number="63.6", summary="Initiative", page=40),
        Case(number="63.7", summary="Construction", page=40),
        Case(number="63.8", summary="Air & Logistics Games Abstractions", page=40),
        Case(number="63.9", summary="Victory Conditions", page=40),
    ),
)
