"""s04_game_equipment.
CNA section 4.0: Maps, counters, charts, arrival system, log sheets.
Case 4.1 through 4.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=4,
    book=Book.LAND,
    part=Part.COMMON,
    slug="game_equipment",
    summary="Maps, counters, charts, arrival system, log sheets",
    pages=(7, 11),
    cases=(
        Case(number="4.1", summary="The Game-Maps", page=7),
        Case(number="4.2", summary="The Counters", page=7),
        Case(number="4.3", summary="Charts and Tables", page=9),
        Case(number="4.4", summary="Organization and Arrival System", page=9),
        Case(number="4.5", summary="Log Sheets", page=10),
        Case(number="4.6", summary="Inventory of Game Parts", page=11),
    ),
)
