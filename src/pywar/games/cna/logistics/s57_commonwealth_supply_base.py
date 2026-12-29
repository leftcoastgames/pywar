"""s57_commonwealth_supply_base.
CNA section 57.0: The Commonwealth's source of supply.
The section carries commentary only; nothing here needs a translation.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Part, Section

SECTION = Section(
    number=57,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="commonwealth_supply_base",
    summary="The Commonwealth's source of supply",
    pages=(29, 29),
)
