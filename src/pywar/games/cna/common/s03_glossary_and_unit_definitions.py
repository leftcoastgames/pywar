"""s03_glossary_and_unit_definitions.
CNA section 3.0: Terms, unit categories, headquarters, unit characteristics.
Case 3.1 through 3.5 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=3,
    book=Book.LAND,
    part=Part.COMMON,
    slug="glossary_and_unit_definitions",
    summary="Terms, unit categories, headquarters, unit characteristics",
    pages=(5, 7),
    cases=(
        Case(number="3.1", summary="Definitions of Terms", page=5),
        Case(number="3.2", summary="Unit Differentiation", page=5),
        Case(number="3.3", summary="Headquarters Units", page=6),
        Case(number="3.4", summary="Combat Units", page=6),
        Case(number="3.5", summary="Unit Characteristics", page=7),
    ),
)
