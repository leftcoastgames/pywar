"""s15_close_assault.
CNA section 15.0: Close assault: participants, combined arms, morale, casualties, probes.
Case 15.1 through 15.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=15,
    book=Book.LAND,
    part=Part.LAND,
    slug="close_assault",
    summary="Close assault: participants, combined arms, morale, casualties, probes",
    pages=(22, 26),
    cases=(
        Case(number="15.1", summary="Which Units May Participate in Close Assault", page=22),
        Case(number="15.2", summary="How Close Assault Occurs", page=23),
        Case(number="15.3", summary="Terrain Effects on Close Assault", page=23),
        Case(number="15.4", summary="Combined Arms Effect on Assault", page=23),
        Case(
            number="15.5",
            summary="Effect of Assaulting Force Organizational Size on Close Assault",
            page=23,
        ),
        Case(number="15.6", summary="Effects of Morale on Close Assault", page=24),
        Case(
            number="15.7",
            summary="How to Use the Close Assault Combat Results Table",
            page=24,
        ),
        Case(number="15.8", summary="Determining Casualties", page=24),
        Case(number="15.9", summary="Probes", page=25),
    ),
)
