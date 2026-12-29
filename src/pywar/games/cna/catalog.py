"""catalog.
The CNA section catalog: every Major Section's module, collected and checked.
It is the machine twin of the generated ledger doc and the translation worklist.
"""
from __future__ import annotations

import importlib
import pkgutil
from typing import cast

from pywar.games.cna.ledger import Case, Section

PART_PACKAGES = ("common", "land", "air", "logistics", "scenarios")
TOTAL_SECTIONS = 65


def _load_sections() -> tuple[Section, ...]:
    sections: list[Section] = []
    for part in PART_PACKAGES:
        package = importlib.import_module(f"pywar.games.cna.{part}")
        for info in pkgutil.iter_modules(package.__path__):
            if not info.name.startswith("s"):
                continue
            module = importlib.import_module(f"{package.__name__}.{info.name}")
            sections.append(cast(Section, module.SECTION))
    return tuple(sorted(sections, key=lambda section: section.number))


SECTIONS: tuple[Section, ...] = _load_sections()


def section(number: int) -> Section:
    """Return the catalog entry for a Major Section number."""
    for entry in SECTIONS:
        if entry.number == number:
            return entry
    raise KeyError(f"CNA has no section {number}.0")


def case(address: str) -> Case:
    """Return the catalog entry for a case address such as "6.21"."""
    owner = section(int(address.split(".")[0]))
    for entry in owner.cases:
        if entry.number == address:
            return entry
    raise KeyError(f"CNA section {owner.address} lists no case {address}")


def total_cases() -> int:
    """Return how many cases the catalog lists across every section."""
    return sum(len(entry.cases) for entry in SECTIONS)
