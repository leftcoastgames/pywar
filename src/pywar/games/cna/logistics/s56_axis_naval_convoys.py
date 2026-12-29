"""s56_axis_naval_convoys.
CNA section 56.0: Shipping lanes, convoys, coastal shipping, the capacity tables.
Case 56.1 through 56.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=56,
    book=Book.AIR_LOGISTICS,
    part=Part.LOGISTICS,
    slug="axis_naval_convoys",
    summary="Shipping lanes, convoys, coastal shipping, the capacity tables",
    pages=(28, 29),
    cases=(
        Case(number="56.1", summary="The Shipping Lanes", page=28),
        Case(number="56.2", summary="Shipping by Convoy", page=28),
        Case(number="56.3", summary="Axis Coastal Shipping", page=28),
        Case(number="56.4", summary="Axis Naval Convoy Level Chart", page=29),
        Case(number="56.5", summary="Axis Convoy Capacity Table", page=29),
    ),
)
