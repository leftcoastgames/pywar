"""render.
The SVG composer: semantics in, counters and map markers out.
Consumes: __future__, pywar.symbology.pack.
"""
from __future__ import annotations

from pywar.symbology.pack import SymbolPack


def glyph_for(pack: SymbolPack, branch: str) -> str:
    """Return the glyph name for a branch, falling back to NATO."""
    return branch if branch in pack.glyphs else f"nato-{branch}"
