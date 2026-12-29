"""cna.
The Campaign for North Africa, 1940-43: the pack and its section catalog.
One module per Major Section, one function per Case, every ambiguity a toggle.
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

GAME_TURNS = 111
OPERATIONS_STAGES_PER_TURN = 3
HEX_KILOMETRES = 8
