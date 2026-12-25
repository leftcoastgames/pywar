"""journal.
The append-only record of every decision, die, and rule outcome.
A seed plus a command log reproduces a game exactly.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class JournalEntry:
    """One recorded event: its sequence number, kind, and payload."""

    seq: int
    kind: str
    payload: str


class Journal:
    """An append-only log: the replay source and the audit trail."""

    def __init__(self) -> None:
        """Start an empty journal."""
        self._entries: list[JournalEntry] = []

    def record(self, kind: str, payload: str) -> JournalEntry:
        """Append one entry and return it."""
        entry = JournalEntry(seq=len(self._entries), kind=kind, payload=payload)
        self._entries.append(entry)
        return entry

    def entries(self) -> list[JournalEntry]:
        """Return the log as a list, oldest first."""
        return list(self._entries)

    def __len__(self) -> int:
        """Return the number of recorded entries."""
        return len(self._entries)
