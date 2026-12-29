"""s38_aircraft_maintenance.
CNA section 38.0: Rearming, refueling, refitting, and arming.
Case 38.1 through 38.4 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=38,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="aircraft_maintenance",
    summary="Rearming, refueling, refitting, and arming",
    pages=(7, 8),
    cases=(
        Case(number="38.1", summary="Rearming Aircraft", page=7),
        Case(number="38.2", summary="Refueling Aircraft", page=7),
        Case(number="38.3", summary="Refitting Aircraft", page=8),
        Case(number="38.4", summary="Arming Aircraft", page=8),
    ),
)
