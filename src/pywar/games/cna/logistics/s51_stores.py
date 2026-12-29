"""s51_stores.
CNA section 51.0: Stores usage and the effects of shortage.
Case 51.1 through 51.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=51,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="stores",
    summary="Stores usage and the effects of shortage",
    pages=(21, 21),
    cases=(
        Case(number="51.1", summary="Usage of Stores", page=21),
        Case(number="51.2", summary="Effects of Lack of Stores", page=21),
    ),
)
