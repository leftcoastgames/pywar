"""s27_desert_raiders_and_commandos.
CNA section 27.0: The LRDG, Sonderkommando, raids, Layforce, the SAS.
Case 27.1 through 27.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=27,
    book=Book.LAND,
    part=Part.LAND,
    slug="desert_raiders_and_commandos",
    summary="The LRDG, Sonderkommando, raids, Layforce, the SAS",
    pages=(38, 40),
    cases=(
        Case(number="27.1", summary="The Long Range Desert Group", page=38),
        Case(number="27.2", summary="Die Sonderkommando Almasy", page=38),
        Case(number="27.3", summary="How Desert Raiders Are Used", page=38),
        Case(number="27.4", summary="Spotting Desert Raiders", page=39),
        Case(number="27.5", summary="Raids", page=39),
        Case(number="27.6", summary="Raid on Rommel", page=39),
        Case(number="27.7", summary="Commandos: Layforce", page=39),
        Case(number="27.8", summary="Commandos: The Special Air Service Brigade", page=40),
        Case(number="27.9", summary="Desert Raider Raids Tables", page=40),
    ),
)
