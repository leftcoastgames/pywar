"""tests for the phase-graph scheduler.
Produces: the regression assertions over pywar.kernel.journal.
Consumes: pywar.kernel.journal, pywar.runtime.phases.
"""
from __future__ import annotations

from pywar.kernel.journal import Journal
from pywar.kernel.permissions import Role
from pywar.runtime.phases import DecisionPoint, PhaseGraph
from pywar.runtime.scheduler import run_until_decision


def test_stops_at_the_first_decision() -> None:
    """The runner suspends at the first stage that owns a decision."""
    point = DecisionPoint(decision_id="d1", kind="combat", role=Role.FRONT_LINE)
    graph = PhaseGraph(stages=("move", "combat", "end"), decisions=frozenset({point}))
    journal = Journal()
    assert run_until_decision(graph, journal) == point
    assert [entry.payload for entry in journal.entries()] == ["move", "combat"]


def test_returns_none_without_decisions() -> None:
    """A graph with no decision windows runs to its end."""
    graph = PhaseGraph(stages=("move", "end"))
    assert run_until_decision(graph, Journal()) is None
