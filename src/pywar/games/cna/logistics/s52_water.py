"""s52_water.
CNA section 52.0: Wells, pipelines, oases, usage, shortage, the pasta rule, tables.
Case 52.1 through 52.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=52,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="water",
    summary="Wells, pipelines, oases, usage, shortage, the pasta rule, tables",
    pages=(21, 22),
    cases=(
        Case(number="52.1", summary="Wells", page=21),
        Case(number="52.2", summary="Water Pipelines", page=21),
        Case(number="52.3", summary="Oases", page=21),
        Case(number="52.4", summary="Water Usage Rates", page=21),
        Case(number="52.5", summary="Effects of Lack of Water", page=21),
        Case(number="52.6", summary="The Italian Pasta Rule", page=22),
        Case(number="52.7", summary="Water Availability Table", page=22),
        Case(number="52.8", summary="Poisoning and Sweetening Wells Table", page=22),
    ),
)
