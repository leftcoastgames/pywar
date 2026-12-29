"""s59_scenario_introduction.
CNA section 59.0: How scenarios are organized and read; initial strengths and supply.
Case 59.1 through 59.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=59,
    book=Book.AIR_LOGISTICS,
    part=Part.SCENARIOS,
    slug="scenario_introduction",
    summary="How scenarios are organized and read; initial strengths and supply",
    pages=(29, 30),
    cases=(
        Case(number="59.1", summary="Scenario Organization", page=29),
        Case(number="59.2", summary="How to Read the Scenario Set-Ups", page=29),
        Case(number="59.3", summary="Initial Air Strengths", page=30),
        Case(number="59.4", summary="Initial Truck Strengths", page=30),
        Case(number="59.5", summary="Initial Supply", page=30),
        Case(number="59.6", summary="Abstract Logistics and Air", page=30),
    ),
)
