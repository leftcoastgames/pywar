"""s19_organization_and_reorganization.
CNA section 19.0: Assignment, attachment, rebuilding, ad hoc formations.
Case 19.1 through 19.9 live here; the catalog records their translation status.
"""
from __future__ import annotations

from pywar.games.cna.ledger import Book, Case, Part, Section

SECTION = Section(
    number=19,
    book=Book.LAND,
    part=Part.LAND,
    slug="organization_and_reorganization",
    summary="Assignment, attachment, rebuilding, ad hoc formations",
    pages=(28, 31),
    cases=(
        Case(
            number="19.1",
            summary="Difference Between Assigned* and *Attached Units",
            page=28,
        ),
        Case(number="19.2", summary="Unit Assignments", page=29),
        Case(number="19.3", summary="Formation Organization Chart", page=29),
        Case(number="19.4", summary="Restrictions on Attachment and Detachment", page=29),
        Case(number="19.5", summary="Maximum Attachment Chart", page=30),
        Case(number="19.6", summary="Rebuilding Depleted Units", page=30),
        Case(number="19.7", summary="Axis Battle Groups", page=30),
        Case(number="19.8", summary="Forming Ad Hoc Axis Anti-Tank Batteries", page=30),
        Case(
            number="19.9",
            summary="Augmenting Commonwealth battalions with anti-tank",
            page=30,
        ),
    ),
)
