"""s31_rommel.
CNA section 31.0: The Rommel counter.
The section carries commentary only; nothing here needs a translation.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Part, Section

SECTION = Section(
    number=31,
    book=Book.LAND,
    part=Part.LAND,
    slug="rommel",
    summary="The Rommel counter",
    pages=(42, 43),
)
