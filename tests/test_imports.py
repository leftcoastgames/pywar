"""tests that every package in the skeleton imports cleanly.
Produces: the regression assertions over the package.
Consumes: __future__, importlib, pytest.
"""
from __future__ import annotations

import importlib

import pytest

MODULES = [
    "pywar",
    "pywar.kernel.clock",
    "pywar.kernel.commands",
    "pywar.kernel.entities",
    "pywar.kernel.journal",
    "pywar.kernel.permissions",
    "pywar.kernel.rng",
    "pywar.kernel.space",
    "pywar.rules.air",
    "pywar.rules.combat",
    "pywar.rules.economy",
    "pywar.rules.logistics",
    "pywar.rules.movement",
    "pywar.rules.naval",
    "pywar.rules.options",
    "pywar.games.cna.catalog",
    "pywar.games.cna.ledger",
    "pywar.games.cna.toggles",
    "pywar.games.cna.common.s05_sequence_of_play",
    "pywar.games.cna.land.s06_capability_points",
    "pywar.games.cna.land.s07_initiative",
    "pywar.rules.victory",
    "pywar.rules.weather",
    "pywar.games.cna",
    "pywar.games.wie",
    "pywar.games.wite",
    "pywar.campaign.pools",
    "pywar.campaign.policies",
    "pywar.campaign.transfers",
    "pywar.runtime.phases",
    "pywar.runtime.scheduler",
    "pywar.api.actions",
    "pywar.api.observations",
    "pywar.agents.base",
    "pywar.agents.llm",
    "pywar.agents.scripted",
    "pywar.symbology.pack",
    "pywar.symbology.render",
]


@pytest.mark.parametrize("module", MODULES)
def test_module_imports(module: str) -> None:
    """Every module in the skeleton imports without error."""
    assert importlib.import_module(module) is not None
