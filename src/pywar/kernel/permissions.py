"""permissions.
Principals, staff roles, and the scopes that decide who may act and see what.
Consumes: __future__, dataclasses, enum.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Role(Enum):
    """A command role in a nation's staff tree."""

    NATIONAL_COMMAND = "national-command"
    THEATER_CINC = "theater-cinc"
    LOGISTICS = "logistics"
    REAR_AREA = "rear-area"
    AIR = "air"
    NAVAL = "naval"
    FRONT_LINE = "front-line"


@dataclass(frozen=True)
class Principal:
    """A player or agent occupying one role on one side."""

    principal_id: str
    side: str
    role: Role


@dataclass(frozen=True)
class Permission:
    """One scoped grant: an action kind and the scope it covers."""

    action: str
    scope: str


def can(principal: Principal, granted: frozenset[Permission], action: str, scope: str) -> bool:
    """Return True when the principal's grants cover the action and scope."""
    del principal  # the grant set is the authority; the principal identifies the actor
    return Permission(action=action, scope=scope) in granted
