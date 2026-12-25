"""commands.
Every state change is a typed command: validated, journaled, replayable.
Agents submit the same commands as players; there is no backdoor.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol, runtime_checkable


@dataclass(frozen=True)
class CommandResult:
    """The outcome of an applied command."""

    command_id: str
    ok: bool
    message: str = ""


class CommandError(Exception):
    """Raised when a command is illegal in the current state."""


@runtime_checkable
class Command(Protocol):
    """A player- or agent-issued order the engine can validate and apply."""

    command_id: str

    def validate(self, state: Any) -> bool:
        """Return True when the command is legal in the given state."""
        ...

    def apply(self, state: Any) -> CommandResult:
        """Apply the command and report what it changed."""
        ...
