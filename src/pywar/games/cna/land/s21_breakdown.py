"""s21_breakdown.
CNA section 21.0: Vehicle breakdown: when, how, capture, and towing.
Case 21.1 through 21.6 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=21,
    book=Book.LAND,
    part=Part.LAND,
    slug="breakdown",
    summary="Vehicle breakdown: when, how, capture, and towing",
    pages=(32, 34),
    cases=(
        Case(number="21.1", summary="Which Units May Break Down", page=33),
        Case(number="21.2", summary="When Breakdown Occurs", page=33),
        Case(number="21.3", summary="How Breakdown Is Determined", page=33),
        Case(number="21.4", summary="Broken Down Vehicles", page=34),
        Case(number="21.5", summary="Capturing Broken Down Vehicles", page=34),
        Case(number="21.6", summary="Towing", page=34),
    ),
)
