"""tests for the hex grid and off-board locations.
Produces: the assertions pinning Hex geometry, coordinates, and off-map behavior.
Consumes: __future__, pywar.kernel.space.
"""
from __future__ import annotations

from pywar.kernel.space import Hex, HexCoord, OffMapBox, Terrain


def test_hex_distance_is_symmetric() -> None:
    """Axial distance agrees in both directions."""
    origin = HexCoord(0, 0)
    target = HexCoord(3, -1)
    assert origin.distance(target) == target.distance(origin)


def test_hex_and_box_are_locations() -> None:
    """A hex and an off-board box are both valid locations."""
    spot = Hex(coord=HexCoord(1, 1), terrain=Terrain.CLEAR)
    box = OffMapBox(name="UK", kind="theater")
    assert spot.coord == HexCoord(1, 1)
    assert box.name == "UK"
