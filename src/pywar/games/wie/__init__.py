"""wie.
War in Europe, 1939-45 — the combined European theater.
Consumes: __future__, pathlib, pywar.games.
"""
from __future__ import annotations

from pathlib import Path

from pywar.games import GamePack

PACK = GamePack(
    slug="wie",
    title="War in Europe, 1939-45",
    edition="SPI 1976",
    data_dir=Path("data/packs/wie"),
    logistics="trace",
)
