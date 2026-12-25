"""pack.
A nation's symbol pack: its glyphs, frames, palette, and counter layout.
Consumes: __future__, dataclasses.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class SymbolPack:
    """One nation's presentation pack: identity plus its rendering assets."""

    slug: str
    nation: str
    era: str
    glyphs: frozenset[str] = frozenset()
    palette: dict[str, str] = field(default_factory=dict)
