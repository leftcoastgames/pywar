# Rule ledger

The ledger maps every rulebook section to a module, a test, and a status.
It is how fidelity is measured and how a port survives years of
refactoring. No section is "done" because it was read; it is done when a
test proves it.

## Schema

| Column | Meaning |
|:---|:---|
| `id` | The rulebook's own section number, kept verbatim |
| `source` | Booklet and page range in the reference library |
| `module` | The `pywar.*` module that implements it |
| `test` | The test or fixture that proves it |
| `status` | `unmapped` → `mapped` → `implemented` → `verified` |
| `notes` | Interpretation choices, errata applied, open questions |

Status vocabulary:

- **unmapped** — no module assigned yet.
- **mapped** — a module owns it, no behavior yet.
- **implemented** — behavior exists, no proof.
- **verified** — a test or a recorded example play proves it.

## The WIE numbering spine

SPI's own booklet numbering is the ledger's spine, because it is already
the modular architecture this project needs:

| Range | Booklet | Maps to |
|:---|:---|:---|
| 1–18 | Standard Rules (shared by East and West) | `pywar.rules` — the kernel-adjacent systems |
| 19–43 | War in the West exclusive rules | the `wie` pack's western bindings |
| 44–66 | War in the East exclusive rules | the `wite` pack's eastern bindings |
| 67–77 | War in Europe combined-game rules | `pywar.campaign` — the linkage layer |

The standard rules are the shared kernel candidates; the theater
exclusive rules are pack overrides; the combined rules are the campaign
layer. The numbering proves the pack architecture was the publisher's own.

## The CNA structure

CNA's rulebook splits into a **Land Game** and an **Air and Logistics
Game**, each with its own sequence of play, plus scenarios and per-side
charts. The ledger keeps that split: land sections, air sections,
logistics sections, and scenario scripts as separate rows. The logistics
sections are the hardest and the most valuable — they are the fidelity
dial's tonnage implementation.

## Ambiguity register

CNA shipped under-playtested and has no verified complete playthrough;
any port will surface ambiguities. Each ambiguity gets a ledger row with:

- the section and the competing readings,
- the resolution policy applied (`raw text` / `designer intent` /
  `house errata`),
- the ruling date and the ruling's author,
- a test pinning the chosen behavior.

A ruleset version is stamped into every saved game so replays remain
valid across rulings.

## Worked example rows

| id | source | module | test | status | notes |
|:---|:---|:---|:---|:---|:---|
| 1–18 | WIE Standard Rules | `pywar.rules.movement` | `tests/test_movement.py` | unmapped | shared spine; port first |
| 44–66 | WIE East exclusive | `pywar.games.wite` | — | unmapped | RR repair units gate supply reach |
| 20 | CNA logistics (production) | `pywar.rules.logistics` | — | unmapped | tonnage implementation |
| 54.4 | CNA Axis railroad | `pywar.rules.logistics` | — | unmapped | capacity and conversion |
| — | CNA land game | `pywar.rules.combat` | — | unmapped | three land-combat systems |
