"""scheduler.
The runner that advances a phase graph until a decision point suspends it.
Consumes: __future__, pywar.kernel.journal, pywar.runtime.phases.
"""
from __future__ import annotations

from pywar.kernel.journal import Journal
from pywar.runtime.phases import DecisionPoint, PhaseGraph


def run_until_decision(graph: PhaseGraph, journal: Journal) -> DecisionPoint | None:
    """Advance the graph stage by stage; stop at the first decision window."""
    for stage in graph.stages:
        journal.record("phase", stage)
        point = graph.decision_at(stage)
        if point is not None:
            return point
    return None
