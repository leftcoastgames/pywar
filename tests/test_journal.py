"""tests for the append-only journal.
Produces: the regression assertions over pywar.kernel.journal.
Consumes: __future__, pywar.kernel.journal.
"""
from __future__ import annotations

from pywar.kernel.journal import Journal


def test_entries_keep_their_order() -> None:
    """Sequence numbers rise with each recorded entry."""
    journal = Journal()
    first = journal.record("phase", "move")
    second = journal.record("phase", "combat")
    assert (first.seq, second.seq) == (0, 1)
    assert len(journal) == 2
    assert [entry.payload for entry in journal.entries()] == ["move", "combat"]
