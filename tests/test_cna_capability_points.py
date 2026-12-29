"""tests for CNA section 6.0, the capability point and cohesion system.
Produces: the regression assertions over pywar.games.cna.land.s06_capability_points.
Consumes: __future__, pytest, pywar.games.cna, pywar.rules.options.
"""
from __future__ import annotations

import pytest

from pywar.games.cna.land.s06_capability_points import (
    Combatant,
    apply_disorganization,
    apply_reorganization,
    assault_cohesion,
    disorganization_for_losses,
    disorganization_for_overspend,
    effective_allowance,
    formation_allowance,
    formation_cohesion,
    is_disorganized,
    motorized_allowance,
    overspend,
    points_left,
    rest_reorganization,
    round_cohesion,
    surrenders_on_contact,
    victory_reorganization,
)
from pywar.games.cna.toggles import COHESION_ROUNDING, LARGEST_UNIT, default_options
from pywar.rules.options import RuleOptions

# The rulebook's worked examples name these units; the numbers are theirs.
RNF_CPA = 8
MEDIUM_TRUCK_CPA = 20


def test_gun_listed_at_zero_counts_as_ten_except_to_move() -> None:
    """A gun unit printed with a zero allowance has ten points for everything but movement (6.11)."""
    assert effective_allowance(0, gun_unit=True, moving=False) == 10
    assert effective_allowance(0, gun_unit=True, moving=True) == 0
    assert effective_allowance(15, gun_unit=True, moving=True) == 15
    assert effective_allowance(0, gun_unit=False) == 0


def test_overspend_counts_only_what_exceeds_the_allowance() -> None:
    """Only the points beyond the allowance count; unused points never go negative (6.13)."""
    assert overspend(18, 15) == 3
    assert overspend(15, 15) == 0
    assert overspend(4, 15) == 0


def test_points_spent_in_both_portions_count_once() -> None:
    """Points spent during the opponent's portion count against the same stage (6.14).

    The example battalion has eight points and spends six retreating before assault
    during the enemy's portion; two remain when its own portion begins.
    """
    spent_retreating = 6
    assert points_left(spent_retreating, RNF_CPA) == 2
    assert overspend(spent_retreating, RNF_CPA) == 0


def test_formation_moves_at_its_slowest_members_allowance() -> None:
    """A parent formation's allowance is its lowest member's (6.15)."""
    assert formation_allowance([10, 20, 25, 30]) == 10
    assert formation_allowance([8]) == 8


def test_carried_infantry_assumes_the_trucks_allowance() -> None:
    """Infantry carried by trucks uses the trucks' allowance; other arms keep theirs (6.17)."""
    assert motorized_allowance(RNF_CPA, MEDIUM_TRUCK_CPA, infantry=True) == MEDIUM_TRUCK_CPA
    assert motorized_allowance(RNF_CPA, None, infantry=True) == RNF_CPA
    assert motorized_allowance(25, MEDIUM_TRUCK_CPA, infantry=False) == 25
    assert motorized_allowance(12, MEDIUM_TRUCK_CPA, infantry=True) == 12


def test_each_point_over_the_allowance_earns_one_disorganization_point() -> None:
    """Every point over the allowance is one disorganization point; heavy losses cost three (6.21)."""
    assert disorganization_for_overspend(18, 15) == 3
    assert disorganization_for_overspend(15, 15) == 0
    assert disorganization_for_losses(10, 7) == 3
    assert disorganization_for_losses(10, 8) == 0
    assert disorganization_for_losses(0, 0) == 0


def test_disorganization_lands_at_once() -> None:
    """Disorganization points apply before the assault they fund is resolved (6.22).

    The example: cohesion minus two, five points moving then five assaulting on an
    allowance of eight: two over, so minus four is used for the assault's morale.
    """
    used = 5 + 5
    earned = disorganization_for_overspend(used, RNF_CPA)
    assert earned == 2
    assert apply_disorganization(-2, earned) == -4


def test_reorganization_is_capped_at_plus_ten() -> None:
    """Reorganization points lift cohesion toward a ceiling of plus ten (6.23)."""
    assert apply_reorganization(-3, 5) == 2
    assert apply_reorganization(8, 5) == 10
    assert apply_reorganization(0, 0) == 0


def test_rest_never_lifts_a_unit_above_zero() -> None:
    """A stage without spending earns five points, but rest stops at zero (6.24)."""
    assert rest_reorganization(0, -1) == 0
    assert rest_reorganization(0, -7) == -2
    assert rest_reorganization(0, 2) == 2
    assert rest_reorganization(3, -7) == -7
    assert rest_reorganization(0, -7, training=True) == -7


def test_victorious_assault_earns_three_points() -> None:
    """Emptying the defender's hex by the assault itself earns three points (6.24)."""
    assert victory_reorganization(True, True, True) == 3
    assert victory_reorganization(True, True, False) == 0
    assert victory_reorganization(True, False, True) == 0
    assert victory_reorganization(False, True, True) == 0


def test_disorganized_units_surrender_on_contact() -> None:
    """At minus twenty-six a unit cannot act and gives up when an enemy combat unit is adjacent (6.26)."""
    assert is_disorganized(-26)
    assert is_disorganized(-30)
    assert not is_disorganized(-25)
    assert surrenders_on_contact(-26, True)
    assert not surrenders_on_contact(-26, False)
    assert not surrenders_on_contact(-25, True)


def test_assault_uses_the_largest_units_cohesion() -> None:
    """Three brigades at minus four, minus one, and plus three fight at minus one (6.27)."""
    brigades = (
        Combatant("1st", -4, 3, "brigade"),
        Combatant("2nd", -1, 3, "brigade"),
        Combatant("3rd", 3, 3, "brigade"),
    )
    assert assault_cohesion(brigades, default_options()) == -1


def test_assault_cohesion_follows_the_largest_unit() -> None:
    """A division's cohesion prevails over the brigades beside it, without averaging (6.27)."""
    mixed = (
        Combatant("division", -4, 5, "division"),
        Combatant("brigade", 3, 3, "brigade"),
    )
    assert assault_cohesion(mixed, default_options()) == -4


@pytest.mark.parametrize(
    ("cohesions", "expected"),
    [
        ((-1, 2), {"half-up": 1, "half-away-from-zero": 1, "half-even": 0}),
        ((-3, -2), {"half-up": -2, "half-away-from-zero": -3, "half-even": -2}),
    ],
)
def test_assault_cohesion_rounding_toggle(
    cohesions: tuple[int, int], expected: dict[str, int]
) -> None:
    """Two largest units at a half split resolve differently under each rounding reading (6.27)."""
    units = tuple(
        Combatant(f"b{i}", cohesion, 3, "brigade") for i, cohesion in enumerate(cohesions)
    )
    for mode, value in expected.items():
        options = RuleOptions.resolve(
            (COHESION_ROUNDING, LARGEST_UNIT), {COHESION_ROUNDING.toggle_id: mode}
        )
        assert assault_cohesion(units, options) == value


def test_round_cohesion_rejects_an_unknown_mode() -> None:
    """A rounding reading the toggle does not ship is refused."""
    with pytest.raises(ValueError, match="unknown rounding mode"):
        round_cohesion(0.5, "floor")


def test_assault_largest_measure_toggle() -> None:
    """A depleted division and a full brigade disagree on which is largest (6.27)."""
    units = (
        Combatant("depleted division", -4, 2, "division"),
        Combatant("full brigade", 3, 3, "brigade"),
    )
    by_stacking = RuleOptions.resolve(
        (COHESION_ROUNDING, LARGEST_UNIT), {LARGEST_UNIT.toggle_id: "stacking-points"}
    )
    by_org = RuleOptions.resolve(
        (COHESION_ROUNDING, LARGEST_UNIT), {LARGEST_UNIT.toggle_id: "organization-size"}
    )
    assert assault_cohesion(units, by_stacking) == 3
    assert assault_cohesion(units, by_org) == -4


def test_formation_cohesion_follows_the_largest_member() -> None:
    """A parent formation's cohesion is its largest member's, as in an assault (6.28)."""
    members = (
        Combatant("hq", 0, 0, "division"),
        Combatant("brigade", 2, 3, "brigade"),
        Combatant("battalion", -5, 1, "battalion"),
    )
    assert formation_cohesion(members, default_options()) == 2


def test_each_units_cohesion_is_tracked_on_its_own() -> None:
    """Computing an assault's cohesion reads the units and changes none of them (6.29)."""
    units = (
        Combatant("1st", -4, 3, "brigade"),
        Combatant("2nd", -1, 3, "brigade"),
    )
    assault_cohesion(units, default_options())
    assert [unit.cohesion for unit in units] == [-4, -1]


def test_assault_without_units_is_refused() -> None:
    """An assault with no combatants has no cohesion to report."""
    with pytest.raises(ValueError, match="at least one unit"):
        assault_cohesion((), default_options())
