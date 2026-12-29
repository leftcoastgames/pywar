"""s55_ports_and_supply.
CNA section 55.0: Port capacity, blocked harbors, the efficiency chart.
Case 55.1 through 55.3 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=55,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="ports_and_supply",
    summary="Port capacity, blocked harbors, the efficiency chart",
    pages=(27, 28),
    cases=(
        Case(number="55.1", summary="Port Capacity and Use", page=27),
        Case(number="55.2", summary="Blocking Harbors", page=27),
        Case(number="55.3", summary="Port Capacity and Efficiency Level Chart", page=28),
    ),
)
