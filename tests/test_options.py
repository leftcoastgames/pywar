"""tests for the rules toggles.
Produces: the regression assertions over pywar.rules.options.
Consumes: __future__, pytest, pywar.rules.options.
"""
from __future__ import annotations

import pytest

from pywar.rules.options import RuleOptions, RuleOptionsError, RuleToggle, ToggleKind

ROUNDING = RuleToggle(
    toggle_id="test.6.27-rounding",
    kind=ToggleKind.AMBIGUITY,
    section="6.27",
    question="How is an averaged cohesion level rounded?",
    options=("half-up", "half-away-from-zero", "half-even"),
    default="half-up",
)
GAMES = RuleToggle(
    toggle_id="test.games-in-play",
    kind=ToggleKind.OPTIONAL,
    section="2.1",
    question="Which rule sets are in play?",
    options=("land", "full"),
    default="full",
)
TOGGLES = (ROUNDING, GAMES)


def test_defaults_resolve_to_every_default() -> None:
    """Without overrides every toggle resolves to its default reading."""
    options = RuleOptions.resolve(TOGGLES)
    assert options.choice(ROUNDING) == "half-up"
    assert options.choice(GAMES) == "full"


def test_overrides_are_validated_and_applied() -> None:
    """An override picks a shipped reading and leaves the other toggles at default."""
    options = RuleOptions.resolve(TOGGLES, {"test.6.27-rounding": "half-even"})
    assert options.choice(ROUNDING) == "half-even"
    assert options.choice(GAMES) == "full"


def test_unknown_toggle_is_refused() -> None:
    """An override naming a toggle the game does not register is an error."""
    with pytest.raises(RuleOptionsError, match="unknown toggle"):
        RuleOptions.resolve(TOGGLES, {"test.no-such-toggle": "x"})


def test_unshipped_reading_is_refused() -> None:
    """An override naming a reading the toggle does not ship is an error."""
    with pytest.raises(RuleOptionsError, match="not a shipped reading"):
        RuleOptions.resolve(TOGGLES, {"test.games-in-play": "land+air"})


def test_toggle_must_offer_two_distinct_readings() -> None:
    """A toggle with a single reading or a repeating one is malformed."""
    with pytest.raises(RuleOptionsError, match="at least two readings"):
        RuleToggle("t", ToggleKind.AMBIGUITY, "1.0", "q", ("only",), "only")
    with pytest.raises(RuleOptionsError, match="readings repeat"):
        RuleToggle("t", ToggleKind.AMBIGUITY, "1.0", "q", ("a", "a"), "a")


def test_toggle_default_must_be_a_reading() -> None:
    """A toggle whose default is not among its readings is malformed."""
    with pytest.raises(RuleOptionsError, match="is not a reading"):
        RuleToggle("t", ToggleKind.AMBIGUITY, "1.0", "q", ("a", "b"), "c")


def test_stamp_is_ordered_and_stable() -> None:
    """The stamp sorts by toggle id and is identical for identical option sets."""
    left = RuleOptions.resolve((GAMES, ROUNDING))
    right = RuleOptions.resolve((ROUNDING, GAMES))
    assert left.stamp() == right.stamp()
    assert left.stamp() == (
        "test.6.27-rounding=half-up;test.games-in-play=full"
    )


def test_stamp_changes_with_a_ruling() -> None:
    """Two games that differ in one reading carry different stamps."""
    default = RuleOptions.resolve(TOGGLES)
    ruled = RuleOptions.resolve(TOGGLES, {"test.games-in-play": "land"})
    assert default.stamp() != ruled.stamp()


def test_choice_outside_the_option_set_is_refused() -> None:
    """Asking an option set about a toggle it was not built from is an error."""
    options = RuleOptions.resolve((ROUNDING,))
    with pytest.raises(RuleOptionsError, match="not part of this option set"):
        options.choice(GAMES)
