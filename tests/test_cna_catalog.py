"""tests for the CNA section catalog.
Produces: the structural assertions over pywar.games.cna.catalog and its section modules.
Consumes: __future__, importlib, pathlib, pywar.games.cna.catalog, pywar.games.cna.ledger.
"""
from __future__ import annotations

import importlib
from pathlib import Path

import pytest

from pywar.games.cna.catalog import SECTIONS, case, section, total_cases
from pywar.games.cna.ledger import Book, Part, Status

ROOT = Path(__file__).resolve().parents[1]
PART_RANGES: dict[Part, tuple[int, int]] = {
    Part.COMMON: (1, 5),
    Part.LAND: (6, 32),
    Part.AIR: (33, 47),
    Part.LOGISTICS: (48, 58),
    Part.SCENARIOS: (59, 65),
}
BOOK_PARTS: dict[Book, tuple[Part, ...]] = {
    Book.LAND: (Part.COMMON, Part.LAND),
    Book.AIR_LOGISTICS: (Part.AIR, Part.LOGISTICS, Part.SCENARIOS),
}


def test_catalog_covers_every_major_section() -> None:
    """Sections 1.0 through 65.0 are all present, each exactly once."""
    assert [entry.number for entry in SECTIONS] == list(range(1, 66))


@pytest.mark.parametrize("part", list(PART_RANGES))
def test_parts_partition_the_sections(part: Part) -> None:
    """The game's own partition holds: which section numbers belong to which part."""
    lo, hi = PART_RANGES[part]
    numbers = [entry.number for entry in SECTIONS if entry.part == part]
    assert numbers == list(range(lo, hi + 1))


def test_books_own_their_parts() -> None:
    """Each booklet carries the parts it was printed with."""
    for entry in SECTIONS:
        assert entry.part in BOOK_PARTS[entry.book]


def test_every_section_module_matches_its_record() -> None:
    """The module path a record derives is the module the record was imported from."""
    for entry in SECTIONS:
        module = importlib.import_module(entry.module)
        assert module.SECTION is entry, entry.module
        assert entry.module.endswith(f"s{entry.number:02d}_{entry.slug}")


def test_every_case_belongs_to_its_section() -> None:
    """A case number opens with its section number and sits inside the section's pages."""
    for entry in SECTIONS:
        for row in entry.cases:
            assert row.number.split(".")[0] == str(entry.number), (entry.address, row.number)
            assert entry.pages[0] <= row.page <= entry.pages[1], (entry.address, row.number)


def test_verified_cases_name_a_test_that_exists() -> None:
    """No case is verified without a test id whose file and function both exist."""
    for entry in SECTIONS:
        for row in entry.cases:
            if row.status is not Status.VERIFIED:
                continue
            assert "::" in row.test, (row.number, row.test)
            path, name = row.test.split("::", 1)
            test_file = ROOT / path
            assert test_file.exists(), (row.number, path)
            assert f"def {name}(" in test_file.read_text(encoding="utf-8"), (row.number, name)


def test_section_status_is_its_weakest_case() -> None:
    """A section rolls up to the lowest status among its cases."""
    weak = section(6)
    assert weak.cases[-1].status is Status.UNMAPPED
    assert weak.status is Status.UNMAPPED
    done = section(5)
    assert all(row.status is Status.VERIFIED for row in done.cases)
    assert done.status is Status.VERIFIED


def test_lookup_by_address() -> None:
    """Sections and cases resolve by their rulebook addresses."""
    assert section(52).slug == "water"
    assert case("6.27").page == 13
    assert case("52.6").summary == "The Italian Pasta Rule"
    with pytest.raises(KeyError):
        section(66)
    with pytest.raises(KeyError):
        case("6.99")


def test_catalog_lists_the_tables_of_contents() -> None:
    """The catalog carries at least the primary cases both booklets' contents pages list."""
    assert total_cases() >= 320
