"""s39_missions.
CNA section 39.0: Mission kinds, combined missions, aborts, night missions.
Case 39.1 through 39.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=39,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="missions",
    summary="Mission kinds, combined missions, aborts, night missions",
    pages=(8, 9),
    cases=(
        Case(number="39.1", summary="Missions in General", page=8),
        Case(number="39.2", summary="Combined Missions", page=9),
        Case(number="39.3", summary="Voluntarily Aborted Missions", page=9),
        Case(number="39.4", summary="Night Missions", page=9),
        Case(number="39.5", summary="Aircraft Mission Summary", page=9),
    ),
)
