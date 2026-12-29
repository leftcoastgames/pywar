"""s34_aircraft.
CNA section 34.0: Aircraft capabilities by type, counters, reinforcements.
Case 34.1 through 34.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=34,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="aircraft",
    summary="Aircraft capabilities by type, counters, reinforcements",
    pages=(4, 5),
    cases=(
        Case(number="34.1", summary="Aircraft Capabilities", page=4),
        Case(number="34.2", summary="Fighters", page=4),
        Case(number="34.3", summary="Bombers", page=4),
        Case(number="34.4", summary="Flying Boats (Seaplanes)", page=4),
        Case(number="34.5", summary="Transports", page=4),
        Case(number="34.6", summary="Aircraft Capability Chart", page=5),
        Case(number="34.7", summary="Aircraft Counters", page=5),
        Case(number="34.8", summary="Airforce Reinforcements and Withdrawals", page=5),
    ),
)
