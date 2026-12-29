"""s44_malta.
CNA section 44.0: Malta's bases, the raids on it, and its invasion.
Case 44.1 through 44.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=44,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="malta",
    summary="Malta's bases, the raids on it, and its invasion",
    pages=(14, 15),
    cases=(
        Case(number="44.1", summary="The Maltese Airbases", page=14),
        Case(number="44.2", summary="Axis Air Raids on Malta", page=14),
        Case(number="44.3", summary="Invasion of Malta", page=15),
        Case(number="44.4", summary="Strategic Air Raids on Malta", page=15),
        Case(number="44.5", summary="Malta Air Facility Construction Table", page=15),
    ),
)
