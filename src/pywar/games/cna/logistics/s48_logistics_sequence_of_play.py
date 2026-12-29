"""s48_logistics_sequence_of_play.
CNA section 48.0: How the logistics game inserts into the game-turn.
The section carries commentary only; nothing here needs a translation.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Part, Section

SECTION = Section(
    number=48,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="logistics_sequence_of_play",
    summary="How the logistics game inserts into the game-turn",
    pages=(19, 20),
)
