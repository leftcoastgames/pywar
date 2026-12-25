"""scripted.
A deterministic agent that replays a fixed choice sequence.
Consumes: __future__, collections, pywar.api.actions, pywar.api.observations.
"""
from __future__ import annotations

from collections import deque

from pywar.api.actions import Action, LegalAction
from pywar.api.observations import Observation


class ScriptedAgent:
    """An agent that submits queued action ids in order."""

    def __init__(self, queue: tuple[str, ...] = ()) -> None:
        """Seed the script with the action ids it will submit."""
        self._queue: deque[str] = deque(queue)

    def choose(self, observation: Observation, legal: tuple[LegalAction, ...]) -> Action:
        """Submit the next scripted action id, or the first legal one."""
        if self._queue:
            action_id = self._queue.popleft()
        else:
            action_id = legal[0].action_id if legal else ""
        return Action(
            decision_id=observation.decision_id,
            action_id=action_id,
            principal_id=observation.principal_id,
        )
