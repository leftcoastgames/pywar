"""s29_weather.
CNA section 29.0: Weather determination and its kinds, with the tables.
Case 29.1 through 29.7 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=29,
    book=Book.LAND,
    part=Part.LAND,
    slug="weather",
    summary="Weather determination and its kinds, with the tables",
    pages=(41, 41),
    cases=(
        Case(number="29.1", summary="Weather Determination", page=41),
        Case(number="29.2", summary="Normal Weather", page=41),
        Case(number="29.3", summary="Hot Weather", page=41),
        Case(number="29.4", summary="Sandstorms", page=41),
        Case(number="29.5", summary="Rainstorms", page=41),
        Case(number="29.6", summary="Weather Table", page=41),
        Case(number="29.7", summary="Foul Weather Location Table", page=41),
    ),
)
