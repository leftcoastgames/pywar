"""tests for CNA section 5.0, the sequence of play.
Produces: the regression assertions over pywar.games.cna.common.s05_sequence_of_play.
Consumes: __future__, pywar.games.cna.common.s05_sequence_of_play, pywar.kernel.permissions.
"""
from __future__ import annotations

from pywar.games.cna.common.s05_sequence_of_play import (
    OPERATIONS_STAGES,
    land_game_graph,
    operations_stage_phases,
    phase_at,
    stage_label,
    turn_opening_stages,
)
from pywar.kernel.permissions import Role

STAGE_NUMERALS = {1: "III", 2: "IV", 3: "V"}


def test_turn_has_three_operations_stages() -> None:
    """A game-turn splits into three operations stages of two to three days each (5.1)."""
    assert OPERATIONS_STAGES == (1, 2, 3)
    assert turn_opening_stages() == ("I", "II.A", "II.B")


def test_land_graph_walks_every_phase_of_every_stage() -> None:
    """The land-only outline: opening stages, three operations stages, the closing stage (5.2)."""
    graph = land_game_graph()
    letters = operations_stage_phases()
    expected: list[str] = ["I", "II.A", "II.B"]
    for stage in OPERATIONS_STAGES:
        expected.extend(f"{STAGE_NUMERALS[stage]}.{letter}" for letter in letters)
    expected.append("VI")
    assert list(graph.stages) == expected


def test_phase_letters_are_kept_as_printed() -> None:
    """The outline skips the letter I after H; the graph keeps the printed letters (5.2)."""
    letters = operations_stage_phases()
    assert "I" not in letters
    assert letters[-4:] == ("H", "J", "K", "L")
    assert stage_label(3, "G") == "V.G"


def test_player_phases_are_decision_points() -> None:
    """Every phase a staff role acts in suspends the runner for that role (5.2)."""
    graph = land_game_graph()
    for stage in OPERATIONS_STAGES:
        movement = graph.decision_at(stage_label(stage, "G"))
        assert movement is not None and movement.role == Role.FRONT_LINE
        convoy = graph.decision_at(stage_label(stage, "H"))
        assert convoy is not None and convoy.role == Role.LOGISTICS
        assert graph.decision_at(stage_label(stage, "B")) is None
    assert graph.decision_at("II.A") is not None
    assert graph.decision_at("VI") is None


def test_phase_at_resolves_a_label() -> None:
    """A graph label maps back to its phase description; turn-level stages have none."""
    movement = phase_at("IV.G")
    assert movement is not None and movement.letter == "G"
    assert phase_at("II.A") is None
