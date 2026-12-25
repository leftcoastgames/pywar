"""tests for the shared resource pools.
"""
from __future__ import annotations

from pywar.campaign.pools import ResourcePool


def test_claim_within_budget() -> None:
    """A claim the pool can cover is granted and recorded."""
    pool = ResourcePool(name="shipping", budget=100.0)
    assert pool.claim("wie", 40.0) is True
    assert pool.remaining() == 60.0


def test_claim_over_budget_is_refused() -> None:
    """A claim the pool cannot cover is refused and changes nothing."""
    pool = ResourcePool(name="shipping", budget=10.0)
    assert pool.claim("cna", 11.0) is False
    assert pool.claims == {}
