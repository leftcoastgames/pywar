"""tests for the week-indexed clock.
Produces: the regression assertions over pywar.kernel.clock.
Consumes: __future__, datetime, pywar.kernel.clock.
"""
from __future__ import annotations

from datetime import date

from pywar.kernel.clock import CalendarRange, GameClock


def test_range_counts_weeks() -> None:
    """A seven-day inclusive span covers exactly one week tick."""
    span = CalendarRange(start=date(1940, 6, 10), end=date(1940, 6, 16))
    assert span.weeks() == 1


def test_clock_advances_weeks() -> None:
    """Advancing a clock moves both the index and the calendar date."""
    clock = GameClock(week=0, epoch=date(1940, 6, 10))
    later = clock.advance(2)
    assert later.week == 2
    assert later.today() == date(1940, 6, 24)
