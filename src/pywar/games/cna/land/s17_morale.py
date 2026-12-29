"""s17_morale.
CNA section 17.0: Basic morale, its adjustments, training, and voluntary surrender.
Case 17.1 through 17.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=17,
    book=Book.LAND,
    part=Part.LAND,
    slug="morale",
    summary="Basic morale, its adjustments, training, and voluntary surrender",
    pages=(27, 28),
    cases=(
        Case(number="17.1", summary="Unit Basic Morale Ratings", page=27),
        Case(number="17.2", summary="Adjustments to Basic Morale Ratings", page=27),
        Case(number="17.3", summary="Training", page=27),
        Case(number="17.4", summary="Morale Modification Table", page=28),
        Case(number="17.5", summary="Voluntary Surrender of Units", page=28),
        Case(number="17.6", summary="Training Chart", page=28),
    ),
)
