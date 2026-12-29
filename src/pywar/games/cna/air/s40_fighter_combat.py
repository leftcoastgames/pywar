"""s40_fighter_combat.
CNA section 40.0: Pilots, CAP, scramble, strafing, flak suppression, night fighters.
Case 40.1 through 40.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=40,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="fighter_combat",
    summary="Pilots, CAP, scramble, strafing, flak suppression, night fighters",
    pages=(9, 11),
    cases=(
        Case(number="40.1", summary="Pilots", page=9),
        Case(number="40.2", summary="Combat Air Patrol (CAP)", page=9),
        Case(number="40.3", summary="Scramble", page=10),
        Case(number="40.4", summary="Scramble Table", page=10),
        Case(number="40.5", summary="Strafing", page=10),
        Case(number="40.6", summary="Strafing Procedures", page=10),
        Case(number="40.7", summary="Fighter Flak Suppression", page=10),
        Case(number="40.8", summary="Strafing Table", page=11),
        Case(number="40.9", summary="Night Fighters", page=11),
    ),
)
