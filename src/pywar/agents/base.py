"""base.
The agent contract: an agent acts exactly as a player does.
Consumes: __future__, typing, pywar.api.actions, pywar.api.observations.
"""
from __future__ import annotations

from typing import Protocol

from pywar.api.actions import Action, LegalAction
from pywar.api.observations import Observation


class Agent(Protocol):
    """A player or program that chooses among the engine's legal actions."""

    def choose(self, observation: Observation, legal: tuple[LegalAction, ...]) -> Action:
        """Pick one legal action for the observation."""
        ...
