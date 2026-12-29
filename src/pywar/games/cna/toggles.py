"""toggles.
The CNA rules toggles: every reading an ambiguous rule ships with, and its default.
Ambiguity toggles mirror the ambiguity register; option toggles select rule sets.
"""
from __future__ import annotations

from pywar.rules.options import RuleOptions, RuleToggle, ToggleKind

GAMES_IN_PLAY = RuleToggle(
    toggle_id="cna.2.1-games-in-play",
    kind=ToggleKind.OPTIONAL,
    section="2.1",
    question="Which rule sets are in play for this game?",
    options=("land", "land+air", "land+logistics", "full"),
    default="full",
)

COHESION_ROUNDING = RuleToggle(
    toggle_id="cna.6.27-rounding",
    kind=ToggleKind.AMBIGUITY,
    section="6.27",
    question="How is an averaged cohesion level rounded to a whole number?",
    options=("half-up", "half-away-from-zero", "half-even"),
    default="half-up",
)

LARGEST_UNIT = RuleToggle(
    toggle_id="cna.6.27-largest-unit",
    kind=ToggleKind.AMBIGUITY,
    section="6.27",
    question="Which measure decides the largest unit in an assault?",
    options=("stacking-points", "organization-size"),
    default="stacking-points",
)

TOGGLES: tuple[RuleToggle, ...] = (GAMES_IN_PLAY, COHESION_ROUNDING, LARGEST_UNIT)


def default_options() -> RuleOptions:
    """Return the option set with every toggle at its default reading."""
    return RuleOptions.resolve(TOGGLES)
