"""s54_supply_coordination.
CNA section 54.0: Supply dumps, truck characteristics, the railroad, equivalent weights.
Case 54.1 through 54.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=54,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="supply_coordination",
    summary="Supply dumps, truck characteristics, the railroad, equivalent weights",
    pages=(22, 27),
    cases=(
        Case(number="54.1", summary="Supply Dumps", page=22),
        Case(number="54.2", summary="Truck Characteristics Chart", page=27),
        Case(number="54.3", summary="The Commonwealth Railroad", page=27),
        Case(number="54.4", summary="Axis Use of the Commonwealth Railroad", page=27),
        Case(number="54.5", summary="Equivalent Weights Chart", page=27),
    ),
)
