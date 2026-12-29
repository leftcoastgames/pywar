"""s42_non_combat_missions.
CNA section 42.0: Transfer, reconnaissance, transport, airdrop, convoy search.
Case 42.1 through 42.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=42,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="non_combat_missions",
    summary="Transfer, reconnaissance, transport, airdrop, convoy search",
    pages=(13, 13),
    cases=(
        Case(number="42.1", summary="Transfer Missions", page=13),
        Case(number="42.2", summary="Reconnaissance Missions", page=13),
        Case(number="42.3", summary="Transport Missions", page=13),
        Case(number="42.4", summary="Airdrop Missions (Paratroops)", page=13),
        Case(number="42.5", summary="Naval Convoy Reconnaissance Missions", page=13),
    ),
)
