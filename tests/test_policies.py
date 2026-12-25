"""tests for the overlap policies.
Produces: the regression assertions over pywar.campaign.policies.
Consumes: __future__, pywar.campaign.policies.
"""
from __future__ import annotations

from pywar.campaign.policies import FixedPriorityPolicy


def test_fixed_priority_grants_in_order() -> None:
    """The earlier theater in the order is served first."""
    policy = FixedPriorityPolicy(order=("wie", "cna"))
    granted = policy.resolve({"cna": 60.0, "wie": 60.0}, budget=100.0)
    assert granted == {"wie": 60.0}
