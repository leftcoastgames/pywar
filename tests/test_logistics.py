"""tests for the logistics implementations.
Produces: the regression assertions over pywar.rules.logistics.
Consumes: __future__, pywar.rules.logistics.
"""
from __future__ import annotations

from pywar.rules.logistics import TonnageLogistics, TraceLogistics


def test_tonnage_consumes_stock() -> None:
    """Allocating tonnage draws it from the stockpile."""
    logistics = TonnageLogistics(stock=100.0)
    assert logistics.allocate("1st Armoured", 40.0) is True
    assert logistics.stock == 60.0
    assert logistics.is_in_supply("1st Armoured") is True


def test_tonnage_refuses_what_it_cannot_cover() -> None:
    """A demand beyond the stockpile is refused."""
    logistics = TonnageLogistics(stock=10.0)
    assert logistics.allocate("1st Armoured", 11.0) is False
    assert logistics.is_in_supply("1st Armoured") is False


def test_trace_marks_the_unit() -> None:
    """A trace allocation marks the unit as supplied."""
    logistics = TraceLogistics()
    assert logistics.allocate("7th Armoured", 0.0) is True
    assert logistics.is_in_supply("7th Armoured") is True
