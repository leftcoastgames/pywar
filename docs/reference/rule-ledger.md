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
| `status` | `unmapped` -> `mapped` -> `implemented` -> `verified` |
| `cases` | How many cases sit at each status |
| `notes` | Interpretation choices, errata applied, open questions |

Status vocabulary:

- **unmapped**: no behavior, and no plan beyond the address.
- **mapped**: a module owns it; the case is listed with its page.
- **implemented**: behavior exists, no proof.
- **verified**: a test or a recorded example play proves it.

A section rolls up to its weakest case. A case may carry `verified` only when
the test named in its row exists; `tests/test_cna_catalog.py` enforces that.

## Where the ledgers live

- **CNA**: generated from code. The catalog (`pywar/games/cna/catalog.py`)
  collects one `SECTION` record per Major Section module; `tools/cna_ledger.py`
  renders it to [cna-rule-ledger.md](cna-rule-ledger.md) and `--check`s in
  the gate. Status is maintained next to the code that earns it, never in the
  document.
- **WIE / WITE**: hand rows below until those packs get a catalog.

## The translation process (one case at a time)

1. Locate the case in the catalog (`pywar.games.cna.catalog.case("8.3")`).
2. Read it in the private reference library, never from memory.
3. Write the function in its section module: one function per case, the case
   number in the docstring, our own words, the rulebook's worked examples as
   the test fixtures.
4. If the text admits two readings, register a toggle in
   `pywar/games/cna/toggles.py`, add the entry to the
   [ambiguity register](cna-ambiguity-register.md), and test both readings.
5. Apply any [addendum](cna-addenda.md) that touches the case.
6. Move the catalog row to `verified` with the test id; regenerate the ledger.
7. Never copy rulebook prose into code, comments, docs, or tests.

## The WIE numbering spine

SPI's own booklet numbering is the ledger's spine, because it is already
the modular architecture this project needs:

| Range | Booklet | Maps to |
|:---|:---|:---|
| 1-18 | Standard Rules (shared by East and West) | `pywar.rules`: the kernel-adjacent systems |
| 19-43 | War in the West exclusive rules | the `wie` pack's western bindings |
| 44-66 | War in the East exclusive rules | the `wite` pack's eastern bindings |
| 67-77 | War in Europe combined-game rules | `pywar.campaign`: the linkage layer |

The standard rules are the shared kernel candidates; the theater
exclusive rules are pack overrides; the combined rules are the campaign
layer. The numbering proves the pack architecture was the publisher's own.

Worked rows:

| id | source | module | test | status | notes |
|:---|:---|:---|:---|:---|:---|
| 1-18 | WIE Standard Rules | `pywar.rules.movement` | `tests/test_movement.py` | unmapped | shared spine; port first |
| 44-66 | WIE East exclusive | `pywar.games.wite` | none | unmapped | RR repair units gate supply reach |

## The CNA structure

CNA numbers its Major Sections 1.0 to 65.0 across the whole game: 1 to 5
orientation and sequence of play, 6 to 32 the Land Game, 33 to 47 the Air
Game, 48 to 58 the Logistics Game, 59 to 65 the scenarios. Each Major Section
is one module under `pywar/games/cna/<part>/sNN_<slug>.py`; each Case is one
function. The booklets ship as two files (Land Game Rules; Air and Logistics
Games Rules and Scenarios) and the catalog records both the booklet and the
game's own partition.

Play modes select which sections are live: the Land Game alone uses the
abstract sections 32.0 (logistics and air), Land plus Air uses 47.0
(abstract logistics), Land plus Logistics uses 58.0 (abstract air), and the
full game uses 33.0 to 58.0. The `cna.2.1-games-in-play` toggle records the
choice.

## Ambiguity register

CNA shipped under-playtested and has no verified complete playthrough; any
port will surface ambiguities. Each ambiguity gets a
[register entry](cna-ambiguity-register.md) with the section, the competing
readings, the resolution policy (`raw text` / `designer intent` /
`house errata`), the ruling date and author, and a rules toggle that ships
every reading with a default. `tests/test_cna_toggles.py` fails when the
register and the toggles drift apart.

A ruleset stamp (every toggle id with its chosen reading, from
`pywar.rules.options.RuleOptions.stamp()`) is journaled into every saved game
so replays remain valid when a ruling changes a default.
