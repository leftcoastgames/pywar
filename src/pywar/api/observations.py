"""observations.
The role-scoped, fog-filtered view a player or agent receives.
Consumes: __future__, collections.abc, dataclasses.
"""
from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class Observation:
    """What one principal can see of the state at one decision point."""

    principal_id: str
    decision_id: str
    visible: Mapping[str, str]
