"""s22_repair.
CNA section 22.0: Field, facility, and tank repair; the repair tables.
Case 22.1 through 22.8 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=22,
    book=Book.LAND,
    part=Part.LAND,
    slug="repair",
    summary="Field, facility, and tank repair; the repair tables",
    pages=(34, 35),
    cases=(
        Case(number="22.1", summary="Which Vehicles May Be Repaired", page=34),
        Case(number="22.2", summary="Field Repairs", page=34),
        Case(number="22.3", summary="Facility Repairs", page=35),
        Case(number="22.4", summary="Repairing Destroyed Tanks", page=35),
        Case(number="22.5", summary="Repaired Vehicles", page=35),
        Case(number="22.6", summary="The Desert Tank Delivery Organization", page=35),
        Case(number="22.7", summary="German Mobile Tank Repair Squad", page=35),
        Case(number="22.8", summary="Broken Down Vehicle Repair Table", page=35),
    ),
)
