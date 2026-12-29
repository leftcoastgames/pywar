"""s41_bombing_missions.
CNA section 41.0: Land support, night bombing, bombardment, strategic raids, torpedoes.
Case 41.1 through 41.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=41,
    book=Book.AIR_LOGISTICS,
    part=Part.AIR,
    slug="bombing_missions",
    summary="Land support, night bombing, bombardment, strategic raids, torpedoes",
    pages=(11, 13),
    cases=(
        Case(number="41.1", summary="Restrictions on Bombers", page=11),
        Case(number="41.2", summary="Land Support Mission Procedure", page=11),
        Case(number="41.3", summary="Land Support Bombing Missions", page=11),
        Case(number="41.4", summary="Night Bombing Missions", page=12),
        Case(number="41.5", summary="Air Bombardment", page=12),
        Case(number="41.6", summary="Strategic bombing of the Axis naval convoys", page=12),
        Case(number="41.7", summary="Torpedoes", page=12),
        Case(number="41.8", summary="Bombing Tripoli", page=12),
        Case(number="41.9", summary="Pinned by Bombing", page=12),
    ),
)
