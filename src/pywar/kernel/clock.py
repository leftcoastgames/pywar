"""clock.
The master calendar and the week-indexed phase clock.
Every theater schedules against the same tick.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

WeekIndex = int


@dataclass(frozen=True)
class CalendarRange:
    """A scenario's calendar span, inclusive of both endpoints."""

    start: date
    end: date

    def weeks(self) -> int:
        """Return the number of week ticks the span covers."""
        return (self.end - self.start).days // 7 + 1


@dataclass(frozen=True)
class GameClock:
    """The week-indexed clock a scenario advances on."""

    week: WeekIndex
    epoch: date

    def advance(self, weeks: int = 1) -> GameClock:
        """Return a new clock moved forward by the given number of weeks."""
        return GameClock(week=self.week + weeks, epoch=self.epoch)

    def today(self) -> date:
        """Return the calendar date of the current week."""
        return self.epoch + timedelta(weeks=self.week)
