"""pywar.
A Python engine for SPI's monster wargames, linked into one WW2 simulation.
One kernel, many packs, one action protocol.
"""
from __future__ import annotations

from pywar.kernel.clock import GameClock
from pywar.kernel.journal import Journal

__version__ = "0.0.1"
__all__ = ["GameClock", "Journal", "__version__"]
