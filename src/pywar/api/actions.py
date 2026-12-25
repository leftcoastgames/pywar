"""actions.
The action protocol: the typed orders players and agents submit.
Consumes: __future__, collections.abc, dataclasses.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class LegalAction:
    """One legal move the engine offers at a decision point."""

    action_id: str
    kind: str
    params: Mapping[str, str]


@dataclass(frozen=True)
class Action:
    """A submitted order: the legal action chosen, by whom, for which decision."""

    decision_id: str
    action_id: str
    principal_id: str
