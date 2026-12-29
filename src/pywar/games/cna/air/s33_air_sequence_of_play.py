"""s33_air_sequence_of_play.
CNA section 33.0: How the air game inserts into the game-turn.
The section carries commentary only; nothing here needs a translation.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Part, Section

SECTION = Section(
    number=33,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="air_sequence_of_play",
    summary="How the air game inserts into the game-turn",
    pages=(3, 4),
)
