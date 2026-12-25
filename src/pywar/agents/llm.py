"""llm.
The LLM agent adapter — the model call lives outside the engine core.
Consumes: __future__, typing, pywar.api.actions, pywar.api.observations.
"""
from __future__ import annotations

from typing import Protocol

from pywar.api.actions import Action, LegalAction
from pywar.api.observations import Observation


class Chooser(Protocol):
    """A callable that maps an observation and its legal actions to a choice."""

    def __call__(self, observation: Observation, legal: tuple[LegalAction, ...]) -> Action:
        """Return the chosen action."""
        ...


class LlmAgent:
    """An agent whose chooser is injected; the core stays free of I/O."""

    def __init__(self, chooser: Chooser) -> None:
        """Bind the agent to a chooser callable."""
        self._chooser = chooser

    def choose(self, observation: Observation, legal: tuple[LegalAction, ...]) -> Action:
        """Delegate the choice to the injected chooser."""
        return self._chooser(observation, legal)
