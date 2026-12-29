"""s06_capability_points.
CNA section 6.0: Capability Point Allowance, Cohesion, and their costs.
Every Case is a function; the rulebook's own worked examples are the tests.
"""
from __future__ import annotations

import math
from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from pywar.games.cna.ledger import Book, Case, Part, Section, Status
from pywar.games.cna.toggles import COHESION_ROUNDING, LARGEST_UNIT
from pywar.rules.options import RuleOptions

GUN_ZERO_ALLOWANCE = 10
INFANTRY_ALLOWANCE_CEILING = 10
REST_POINTS = 5
VICTORY_POINTS = 3
LOSS_DISORGANIZATION = 3
LOSS_THRESHOLD = 0.30
MAX_COHESION = 10
DISORGANIZED_COHESION = -26
TESTS = "tests/test_cna_capability_points.py"

ORG_SIZE_RANK: dict[str, int] = {
    "company": 1,
    "battalion": 2,
    "regiment": 2,
    "brigade": 3,
    "division": 4,
}


def effective_allowance(listed: int, gun_unit: bool = False, moving: bool = False) -> int:
    """Return a unit's usable allowance; a gun listed at zero has ten except to move (6.11)."""
    if gun_unit and listed == 0 and not moving:
        return GUN_ZERO_ALLOWANCE
    return listed


def overspend(used: int, allowance: int) -> int:
    """Return the capability points used beyond one stage's allowance (6.13, 6.14)."""
    return max(0, used - allowance)


def points_left(used: int, allowance: int) -> int:
    """Return the points a unit may still spend this stage before it disorganizes (6.14)."""
    return max(0, allowance - used)


def formation_allowance(member_allowances: Iterable[int]) -> int:
    """Return a parent formation's allowance: that of its slowest member (6.15)."""
    return min(member_allowances)


def motorized_allowance(own: int, truck_allowance: int | None, infantry: bool) -> int:
    """Return the allowance of infantry carried by trucks: the trucks' own (6.17)."""
    if infantry and truck_allowance is not None and own <= INFANTRY_ALLOWANCE_CEILING:
        return truck_allowance
    return own


def disorganization_for_overspend(used: int, allowance: int) -> int:
    """Return the disorganization points earned for exceeding the allowance in a stage (6.21)."""
    return overspend(used, allowance)


def disorganization_for_losses(points_before: int, points_after: int) -> int:
    """Return the points for losses in one close assault: three at thirty percent or more (6.21)."""
    if points_before <= 0:
        return 0
    lost = points_before - points_after
    if lost / points_before >= LOSS_THRESHOLD:
        return LOSS_DISORGANIZATION
    return 0


def apply_disorganization(cohesion: int, points: int) -> int:
    """Return the cohesion level after disorganization points land, at once and uncapped (6.22)."""
    return cohesion - points


def apply_reorganization(cohesion: int, points: int) -> int:
    """Return the cohesion level after reorganization points land, never above plus ten (6.23)."""
    return min(cohesion + points, MAX_COHESION)


def rest_reorganization(used: int, cohesion: int, training: bool = False) -> int:
    """Return the cohesion after resting a stage; rest never lifts a unit above zero (6.24)."""
    if used > 0 or training:
        return cohesion
    return max(cohesion, min(cohesion + REST_POINTS, 0))


def victory_reorganization(participated: bool, defender_vacated: bool, by_assault: bool) -> int:
    """Return the points for a close assault that emptied the defender's hex by itself (6.24)."""
    if participated and defender_vacated and by_assault:
        return VICTORY_POINTS
    return 0


def is_disorganized(cohesion: int) -> bool:
    """Return True at minus twenty-six or worse: no moving, attacking, or defending (6.26)."""
    return cohesion <= DISORGANIZED_COHESION


def surrenders_on_contact(cohesion: int, enemy_combat_adjacent: bool) -> bool:
    """Return True when a disorganized unit with an enemy combat unit adjacent gives up (6.26)."""
    return is_disorganized(cohesion) and enemy_combat_adjacent


@dataclass(frozen=True)
class Combatant:
    """One unit taking part in a close assault, with the two measures of its size."""

    unit_id: str
    cohesion: int
    stacking_points: int
    org_size: str


def round_cohesion(value: float, mode: str) -> int:
    """Round an average to a whole number under one of the shipped rounding readings (6.27)."""
    if mode == "half-up":
        return math.floor(value + 0.5)
    if mode == "half-away-from-zero":
        return int(math.copysign(math.floor(abs(value) + 0.5), value))
    if mode == "half-even":
        return int(round(value))
    raise ValueError(f"unknown rounding mode {mode!r}")


def assault_cohesion(units: Sequence[Combatant], options: RuleOptions) -> int:
    """Return the cohesion an assault is fought at: its largest unit's, ties averaged (6.27)."""
    if not units:
        raise ValueError("an assault needs at least one unit")
    measure = options.choice(LARGEST_UNIT)
    if measure == "stacking-points":
        sizes = [unit.stacking_points for unit in units]
    else:
        sizes = [ORG_SIZE_RANK[unit.org_size] for unit in units]
    largest = max(sizes)
    leaders = [
        unit.cohesion for unit, size in zip(units, sizes, strict=True) if size == largest
    ]
    if len(leaders) == 1:
        return leaders[0]
    return round_cohesion(sum(leaders) / len(leaders), options.choice(COHESION_ROUNDING))


def formation_cohesion(units: Sequence[Combatant], options: RuleOptions) -> int:
    """Return a parent formation's cohesion level: its largest member's, as in an assault (6.28)."""
    return assault_cohesion(units, options)


def _case(number: str, summary: str, page: int, test: str) -> Case:
    """Build a verified case row pointing at the test that proves it."""
    return Case(
        number=number, summary=summary, page=page, status=Status.VERIFIED, test=f"{TESTS}::{test}"
    )


SECTION = Section(
    number=6,
    book=Book.LAND,
    part=Part.LAND,
    slug="capability_points",
    summary="Capability Point Allowance, Cohesion, and their costs",
    pages=(12, 13),
    cases=(
        _case("6.1", "How the CPA system works", 12,
              "test_points_spent_in_both_portions_count_once"),
        _case("6.11", "A gun listed at zero has ten points except for movement", 12,
              "test_gun_listed_at_zero_counts_as_ten_except_to_move"),
        Case(number="6.12", summary="Every action costs points from the cost table", page=12,
             status=Status.UNMAPPED),
        _case("6.13", "The allowance is the points usable in a stage without disorganizing", 12,
              "test_overspend_counts_only_what_exceeds_the_allowance"),
        _case("6.14", "Points spent in either player's portion count against the one stage", 12,
              "test_points_spent_in_both_portions_count_once"),
        _case("6.15", "A parent formation moves at its slowest member's allowance", 12,
              "test_formation_moves_at_its_slowest_members_allowance"),
        Case(number="6.16", summary="Unused points neither carry over nor transfer", page=12,
             status=Status.IMPLEMENTED,
             notes="The model is stage-scoped; no carry-over or transfer state exists."),
        _case("6.17", "Carried infantry assumes the trucks' allowance", 12,
              "test_carried_infantry_assumes_the_trucks_allowance"),
        _case("6.2", "Cohesion", 13, "test_disorganization_lands_at_once"),
        _case("6.21", "Each point over the allowance and heavy losses earn disorganization", 13,
              "test_each_point_over_the_allowance_earns_one_disorganization_point"),
        _case("6.22", "Disorganization lowers cohesion at once", 13,
              "test_disorganization_lands_at_once"),
        _case("6.23", "Reorganization lifts cohesion, capped at plus ten", 13,
              "test_reorganization_is_capped_at_plus_ten"),
        _case("6.24", "Rest and victorious assaults earn reorganization points", 13,
              "test_rest_never_lifts_a_unit_above_zero"),
        Case(number="6.25", summary="Cohesion shifts morale in a close assault", page=13,
             status=Status.MAPPED, notes="The shift itself is the morale table in 17.2."),
        _case("6.26", "At minus twenty-six a unit is disorganized and surrenders on contact", 13,
              "test_disorganized_units_surrender_on_contact"),
        _case("6.27", "An assault is fought at its largest unit's cohesion, ties averaged", 13,
              "test_assault_uses_the_largest_units_cohesion"),
        _case("6.28", "A parent formation's cohesion follows its largest member", 13,
              "test_formation_cohesion_follows_the_largest_member"),
        _case("6.29", "Each unit's cohesion is still tracked on its own", 13,
              "test_each_units_cohesion_is_tracked_on_its_own"),
        Case(
            number="6.3", summary="Capability point cost summary", page=13, status=Status.UNMAPPED
        ),
    ),
    notes="6.3 and 6.12 are the cost chart; its values await transcription with provenance. "
    "The training cross-reference in 6.24 prints as 18.3 and means 17.3. Official errata 8.73 "
    "(1979 sheet) forfeits rest points for units that moved by rail; apply with 8.7. Errata 15.88 "
    "confirms the minus-26 threshold of 6.26 against 17.5's wording.",
)
