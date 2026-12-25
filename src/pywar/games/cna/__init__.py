"""cna.
The Campaign for North Africa, 1940-43 — the logistics stress test.
Consumes: __future__, pathlib, pywar.games.
"""
from __future__ import annotations

from pathlib import Path

from pywar.games import GamePack

PACK = GamePack(
    slug="cna",
    title="The Desert War, 1940-43",
    edition="SPI 1978",
    data_dir=Path("data/packs/cna"),
    logistics="tonnage",
)
