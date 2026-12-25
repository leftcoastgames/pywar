"""transfers.
Orders that move assets between theaters through off-board boxes.
Consumes: __future__, dataclasses.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TransferOrder:
    """An order to move an asset from one theater to another."""

    asset: str
    origin: str
    destination: str
    weeks: int
