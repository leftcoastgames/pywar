"""ledger.
The CNA catalog's data types: booklets, parts, cases, and translation status.
Every rulebook address is data here so the ledger doc and the tests share one source.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, IntEnum, unique


class Book(Enum):
    """The physical rule booklets SPI shipped."""

    LAND = "land"
    AIR_LOGISTICS = "air-logistics"


class Part(Enum):
    """The game's own partition of its sections."""

    COMMON = "common"
    LAND = "land"
    AIR = "air"
    LOGISTICS = "logistics"
    SCENARIOS = "scenarios"


@unique
class Status(IntEnum):
    """How far a rule's translation has gone; a section rolls up to its weakest case."""

    UNMAPPED = 0
    MAPPED = 1
    IMPLEMENTED = 2
    VERIFIED = 3


@dataclass(frozen=True)
class Case:
    """One numbered case of a section and how far its translation has gone."""

    number: str
    summary: str
    page: int
    status: Status = Status.MAPPED
    test: str = ""
    notes: str = ""


@dataclass(frozen=True)
class Section:
    """One Major Section: its address, where it lives in the book, and its cases."""

    number: int
    book: Book
    part: Part
    slug: str
    summary: str
    pages: tuple[int, int]
    cases: tuple[Case, ...] = ()
    notes: str = ""

    @property
    def address(self) -> str:
        """Return the rulebook's own address for the section."""
        return f"{self.number}.0"

    @property
    def module(self) -> str:
        """Return the dotted path of the module that translates this section."""
        return f"pywar.games.cna.{self.part.value}.s{self.number:02d}_{self.slug}"

    @property
    def status(self) -> Status:
        """Roll the cases up: a section is only as far along as its weakest case."""
        if not self.cases:
            return Status.MAPPED
        return Status(min(case.status for case in self.cases))
