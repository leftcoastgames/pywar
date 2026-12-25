"""wite
War in the East, 1941-45 — the Eastern Front pack.
"""
from __future__ import annotations

from pathlib import Path

from pywar.games import GamePack

PACK = GamePack(
    slug="wite",
    title="War in the East, 1941-45",
    edition="SPI 1976 (2nd edition)",
    data_dir=Path("data/packs/wite"),
    logistics="trace",
)
