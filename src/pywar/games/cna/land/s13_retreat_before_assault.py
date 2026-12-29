"""s13_retreat_before_assault.
CNA section 13.0: Who may decline assault and how the retreat works.
Case 13.1 through 13.2 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=13,
    book=Book.LAND,
    part=Part.LAND,
    slug="retreat_before_assault",
    summary="Who may decline assault and how the retreat works",
    pages=(21, 21),
    cases=(
        Case(number="13.1", summary="Which Units May Retreat Before Assault", page=21),
        Case(number="13.2", summary="How to Retreat Before Assault", page=21),
    ),
)
