"""s30_mediterranean_fleet.
CNA section 30.0: Commonwealth warships: bombardment, damage, transport, chariots.
Case 30.1 through 30.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=30,
    book=Book.LAND,
    part=Part.LAND,
    slug="mediterranean_fleet",
    summary="Commonwealth warships: bombardment, damage, transport, chariots",
    pages=(41, 42),
    cases=(
        Case(number="30.1", summary="Commonwealth Naval Counters", page=41),
        Case(number="30.2", summary="Off-Shore Bombardment", page=41),
        Case(number="30.3", summary="Attacking Ships and Their Repair", page=42),
        Case(number="30.4", summary="The Italian 10th Light Flotilla: Chariot Raids", page=42),
        Case(number="30.5", summary="Naval Transport of Troops", page=42),
        Case(number="30.6", summary="Commonwealth Fleet", page=42),
    ),
)
