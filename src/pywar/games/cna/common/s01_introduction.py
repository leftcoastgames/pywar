"""s01_introduction.
CNA section 1.0: Scope, scale, and the intended table.
The section carries commentary only; nothing here needs a translation.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Part, Section

SECTION = Section(
    number=1,
    book=Book.LAND,
    part=Part.COMMON,
    slug="introduction",
    summary="Scope, scale, and the intended table",
    pages=(4, 4),
)
