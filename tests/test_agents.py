"""tests for the agent contract and its scripted implementation.
Produces: the regression assertions over pywar.agents.scripted.
Consumes: __future__, pywar.agents.scripted, pywar.api.actions, pywar.api.observations.
"""
from __future__ import annotations

from pywar.agents.scripted import ScriptedAgent
from pywar.api.actions import LegalAction
from pywar.api.observations import Observation


def test_scripted_agent_plays_its_queue() -> None:
    """The scripted agent submits its queued action ids in order."""
    agent = ScriptedAgent(queue=("a2", "a1"))
    observation = Observation(principal_id="p1", decision_id="d1", visible={})
    legal = (
        LegalAction(action_id="a1", kind="move", params={}),
        LegalAction(action_id="a2", kind="move", params={}),
    )
    assert agent.choose(observation, legal).action_id == "a2"
    assert agent.choose(observation, legal).action_id == "a1"


def test_scripted_agent_falls_back_to_the_first_legal_action() -> None:
    """An empty script falls back to the first legal action."""
    agent = ScriptedAgent()
    observation = Observation(principal_id="p1", decision_id="d1", visible={})
    legal = (LegalAction(action_id="only", kind="move", params={}),)
    assert agent.choose(observation, legal).action_id == "only"
