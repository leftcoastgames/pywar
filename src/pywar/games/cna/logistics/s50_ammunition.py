"""s50_ammunition.
CNA section 50.0: Ammunition consumption and its rates.
Case 50.1 through 50.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=50,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="ammunition",
    summary="Ammunition consumption and its rates",
    pages=(20, 21),
    cases=(
        Case(number="50.1", summary="Consumption of Ammunition", page=20),
        Case(number="50.2", summary="Ammunition Consumption Rates Chart", page=21),
    ),
)
