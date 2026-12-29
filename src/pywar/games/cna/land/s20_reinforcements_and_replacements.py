"""s20_reinforcements_and_replacements.
CNA section 20.0: Arrivals, replacement points, production, withdrawals.
Case 20.1 through 20.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=20,
    book=Book.LAND,
    part=Part.LAND,
    slug="reinforcements_and_replacements",
    summary="Arrivals, replacement points, production, withdrawals",
    pages=(31, 32),
    cases=(
        Case(number="20.1", summary="Reinforcements", page=31),
        Case(number="20.2", summary="Replacement Points", page=31),
        Case(number="20.3", summary="Replacement Point Conversion Chart", page=31),
        Case(number="20.4", summary="How Replacement Points Are Used", page=31),
        Case(number="20.5", summary="Upgrading Armored Car Effectiveness", page=32),
        Case(number="20.6", summary="Axis Planned Replacement", page=32),
        Case(number="20.7", summary="Commonwealth Production", page=32),
        Case(number="20.8", summary="Commonwealth Mandatory Withdrawals", page=32),
        Case(number="20.9", summary="Voluntary Commonwealth Withdrawals", page=32),
    ),
)
