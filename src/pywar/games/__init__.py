"""games.
The game packs: identity, data location, and rule bindings.
A pack is data plus configuration — never a second engine.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GamePack:
    """A game's identity, edition, and the bindings it selects."""

    slug: str
    title: str
    edition: str
    data_dir: Path
    logistics: str
