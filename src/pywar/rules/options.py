"""options.
Rules toggles: the readings an ambiguous rule ships with, behind one switch.
The chosen set is the ruleset stamp a save carries so replays outlive a ruling.
"""
from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from enum import Enum


class ToggleKind(Enum):
    """Why a rule ships with more than one reading."""

    AMBIGUITY = "ambiguity"
    OPTIONAL = "optional"


class RuleOptionsError(ValueError):
    """Raised for an unknown toggle or a choice a toggle does not offer."""


@dataclass(frozen=True)
class RuleToggle:
    """One rule with several shipped readings; exactly one of them is the default."""

    toggle_id: str
    kind: ToggleKind
    section: str
    question: str
    options: tuple[str, ...]
    default: str

    def __post_init__(self) -> None:
        """Refuse a toggle that offers one reading, repeats one, or defaults outside them."""
        if len(self.options) < 2:
            raise RuleOptionsError(f"{self.toggle_id}: a toggle offers at least two readings")
        if len(set(self.options)) != len(self.options):
            raise RuleOptionsError(f"{self.toggle_id}: readings repeat")
        if self.default not in self.options:
            raise RuleOptionsError(f"{self.toggle_id}: default {self.default!r} is not a reading")


@dataclass(frozen=True)
class RuleOptions:
    """A frozen choice per toggle; the stamp that goes into every save."""

    choices: tuple[tuple[str, str], ...]

    @classmethod
    def resolve(
        cls, toggles: Iterable[RuleToggle], overrides: Mapping[str, str] | None = None
    ) -> RuleOptions:
        """Build the option set for the toggles, validating every override against its toggle."""
        known = {toggle.toggle_id: toggle for toggle in toggles}
        wanted = dict(overrides or {})
        for toggle_id in wanted:
            if toggle_id not in known:
                raise RuleOptionsError(f"unknown toggle {toggle_id!r}")
        resolved: list[tuple[str, str]] = []
        for toggle_id, toggle in sorted(known.items()):
            choice = wanted.get(toggle_id, toggle.default)
            if choice not in toggle.options:
                raise RuleOptionsError(f"{toggle_id}: {choice!r} is not a shipped reading")
            resolved.append((toggle_id, choice))
        return cls(choices=tuple(resolved))

    def choice(self, toggle: RuleToggle) -> str:
        """Return the chosen reading for the toggle."""
        for toggle_id, value in self.choices:
            if toggle_id == toggle.toggle_id:
                return value
        raise RuleOptionsError(f"toggle {toggle.toggle_id!r} is not part of this option set")

    def stamp(self) -> str:
        """Return the canonical ruleset stamp: sorted id=value pairs, semicolon-joined."""
        return ";".join(f"{toggle_id}={choice}" for toggle_id, choice in self.choices)
