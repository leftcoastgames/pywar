"""s64_scenario_group_5_the_campaign.
CNA section 64.0: The full campaign scenario.
Case 64.1 through 64.7 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=64,
    book=Book.AIR_LOGISTICS,
    part=Part.SCENARIOS,
    slug="scenario_group_5_the_campaign",
    summary="The full campaign scenario",
    pages=(41, 42),
    cases=(
        Case(number="64.1", summary="Introduction", page=41),
        Case(number="64.2", summary="Scenario Length", page=41),
        Case(number="64.3", summary="Initial Deployments", page=41),
        Case(number="64.4", summary="Initiative", page=41),
        Case(number="64.5", summary="Special Rules/Adjustments", page=41),
        Case(number="64.6", summary="Air & Logistics Games Abstractions", page=41),
        Case(number="64.7", summary="Victory conditions", page=41),
    ),
)
