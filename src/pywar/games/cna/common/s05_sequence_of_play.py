"""s05_sequence_of_play.
CNA section 5.0: the game-turn, its operations stages, and the land-only outline.
The sequence is data: a phase graph per rule set, built from the outline's phases.
"""
from __future__ import annotations

from dataclasses import dataclass

from pywar.games.cna.ledger import Book, Case, Part, Section, Status
from pywar.kernel.permissions import Role
from pywar.runtime.phases import DecisionPoint, PhaseGraph

OPERATIONS_STAGES: tuple[int, ...] = (1, 2, 3)
OPERATIONS_STAGE_DAYS: tuple[int, int] = (2, 3)
# The outline's stages I and II are initiative and convoys; the operations stages are III to V.
STAGE_NUMERALS: dict[int, str] = {1: "III", 2: "IV", 3: "V"}
TURN_END_STAGE = "VI"


@dataclass(frozen=True)
class Phase:
    """One lettered phase of an operations stage and the staff role that acts in it."""

    letter: str
    summary: str
    role: Role | None
    decision: str = ""


# The outline letters its phases A to L but skips I; the letters are kept as printed.
LAND_OPERATIONS_PHASES: tuple[Phase, ...] = (
    Phase("A", "The initiative holder declares whether he goes first or last",
          Role.THEATER_CINC, "initiative-declaration"),
    Phase("B", "The initiative holder rolls for weather", None),
    Phase("C", "Reorganization, construction, and training segments",
          Role.FRONT_LINE, "organization"),
    Phase("D", "Scheduled reinforcements, replacements, and ammunition arrive", None),
    Phase("E", "The Commonwealth assigns its ships and repairs them",
          Role.NAVAL, "fleet-assignment"),
    Phase("F", "The phasing player designates reserves", Role.REAR_AREA, "reserve-designation"),
    Phase("G", "Movement, breakdown, combat, and reserve release",
          Role.FRONT_LINE, "movement-and-combat"),
    Phase("H", "Second and third line trucks, prisoners, and guards move",
          Role.LOGISTICS, "truck-convoy"),
    Phase("J", "The Commonwealth moves units and supply by rail",
          Role.LOGISTICS, "rail-movement"),
    Phase("K", "Towing and maintenance", Role.REAR_AREA, "repair"),
    Phase("L", "Patrols, when the phasing player did not assault",
          Role.FRONT_LINE, "patrol"),
)

TURN_STAGES: tuple[str, ...] = ("I", "II.A", "II.B")


def turn_opening_stages() -> tuple[str, ...]:
    """Return the stages run once per game-turn, before any operations stage (5.2)."""
    return TURN_STAGES


def operations_stage_phases() -> tuple[str, ...]:
    """Return the phase letters of one operations stage, in outline order (5.2)."""
    return tuple(phase.letter for phase in LAND_OPERATIONS_PHASES)


def stage_label(operations_stage: int, letter: str) -> str:
    """Return the graph label of one phase: the stage numeral, a dot, the phase letter."""
    return f"{STAGE_NUMERALS[operations_stage]}.{letter}"


def _decisions() -> frozenset[DecisionPoint]:
    points: set[DecisionPoint] = set()
    for label in ("II.A", "II.B"):
        points.add(DecisionPoint(label, label, Role.LOGISTICS, frozenset({"plan"})))
    for stage in OPERATIONS_STAGES:
        for phase in LAND_OPERATIONS_PHASES:
            if phase.decision and phase.role is not None:
                label = stage_label(stage, phase.letter)
                points.add(DecisionPoint(label, label, phase.role, frozenset({phase.decision})))
    return frozenset(points)


def land_game_graph() -> PhaseGraph:
    """Build the land-only sequence of play (5.2) as a phase graph over one game-turn."""
    stages: list[str] = list(TURN_STAGES)
    for stage in OPERATIONS_STAGES:
        stages.extend(stage_label(stage, phase.letter) for phase in LAND_OPERATIONS_PHASES)
    stages.append(TURN_END_STAGE)
    return PhaseGraph(stages=tuple(stages), decisions=_decisions())


def phase_at(label: str) -> Phase | None:
    """Return the phase description behind an operations-stage label, else None."""
    numeral, _, letter = label.partition(".")
    if numeral not in STAGE_NUMERALS.values():
        return None
    for phase in LAND_OPERATIONS_PHASES:
        if phase.letter == letter:
            return phase
    return None


SECTION = Section(
    number=5,
    book=Book.LAND,
    part=Part.COMMON,
    slug="sequence_of_play",
    summary="The game-turn, its operations stages, and the land-only outline",
    pages=(11, 12),
    cases=(
        Case(
            number="5.1",
            summary="The game-turn and its three operations stages",
            page=11,
            status=Status.VERIFIED,
            test="tests/test_cna_sequence_of_play.py::test_turn_has_three_operations_stages",
        ),
        Case(
            number="5.2",
            summary="The land-only game-turn sequence outline",
            page=11,
            status=Status.VERIFIED,
            test="tests/test_cna_sequence_of_play.py::test_land_graph_walks_every_phase_of_every_stage",
        ),
    ),
    notes="The outline skips phase letter I (H to J); the letters are kept as printed.",
)
