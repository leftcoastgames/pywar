"""s49_fuel.
CNA section 49.0: Fuel consumption, transport, evaporation and spillage.
Case 49.1 through 49.3 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=49,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="fuel",
    summary="Fuel consumption, transport, evaporation and spillage",
    pages=(20, 20),
    cases=(
        Case(number="49.1", summary="Fuel Consumption Rates", page=20),
        Case(number="49.2", summary="Transportation of Fuel", page=20),
        Case(number="49.3", summary="Evaporation and Spillage", page=20),
    ),
)
