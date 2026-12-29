"""tests for the CNA rules toggles.
Produces: the assertions tying the toggles to the catalog and the ambiguity register.
Consumes: __future__, pathlib, re, pywar.games.cna.catalog, pywar.games.cna.toggles.
"""
from __future__ import annotations

import re
from pathlib import Path

from pywar.games.cna import toggles
from pywar.games.cna.catalog import section
from pywar.rules.options import RuleOptions, ToggleKind

REGISTER = Path(__file__).resolve().parents[1] / "docs" / "reference" / "cna-ambiguity-register.md"


def test_toggle_ids_cite_a_real_section() -> None:
    """Every toggle's id opens with the section it interprets, and that section exists."""
    for toggle in toggles.TOGGLES:
        assert toggle.toggle_id.startswith(f"cna.{toggle.section}-"), toggle.toggle_id
        section(int(toggle.section.split(".")[0]))


def test_ambiguity_toggles_are_registered() -> None:
    """Every ambiguity toggle appears in the register and the register lists no stray toggle."""
    text = REGISTER.read_text(encoding="utf-8")
    registered = set(re.findall(r"`(cna\.\d+\.\d+-[a-z0-9-]+)`", text))
    ambiguities = {t.toggle_id for t in toggles.TOGGLES if t.kind is ToggleKind.AMBIGUITY}
    assert registered == ambiguities


def test_defaults_stamp_every_toggle() -> None:
    """The default option set stamps one id=value pair per registered toggle."""
    stamp = toggles.default_options().stamp()
    for toggle in toggles.TOGGLES:
        assert f"{toggle.toggle_id}={toggle.default}" in stamp


def test_games_in_play_selects_a_phase_graph_set() -> None:
    """The rule-set toggle offers the four combinations the rulebook describes."""
    options = RuleOptions.resolve(toggles.TOGGLES, {"cna.2.1-games-in-play": "land+logistics"})
    assert options.choice(toggles.GAMES_IN_PLAY) == "land+logistics"
