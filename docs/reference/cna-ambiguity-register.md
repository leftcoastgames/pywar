# CNA ambiguity register

Every rule whose printed text admits more than one reading gets an entry here and a
rules toggle in `pywar/games.cna/toggles.py`. Both readings ship; the default is the
reading the engine uses until the owner rules; the toggle set is stamped into every
save so a ruling never invalidates a replay. Policy per entry: `raw text` (the printed
words, read literally), `designer intent` (section 65.0 and the addenda), or
`house errata` (the owner's ruling against the text).

Errata that are plain typos or bad cross-references are not ambiguities: they live in
the ledger notes and in [the addenda](cna-addenda.md).

`tests/test_cna_toggles.py` fails when an ambiguity toggle and this register drift
apart, so the two stay one list.

## Status vocabulary

- **open**: no ruling; the default stands.
- **ruled**: the owner has ruled; the default is the ruling and the date is recorded.

## Entries

### 6.27: rounding an averaged cohesion level

- Toggle: `cna.6.27-rounding` (kind: ambiguity, status: open).
- The text: when several largest units tie, their cohesion levels are averaged and
  rounded to the nearest whole number. The worked example lands on a non-half
  (three brigades averaging to minus two thirds, reported as minus one), so the
  text never shows what happens at a half, or which way a negative half goes.
- Reading A, `half-up` (default): halves go toward plus infinity; minus 2.5 becomes minus 2.
  The common table reading of "round up".
- Reading B, `half-away-from-zero`: halves go away from zero; minus 2.5 becomes minus 3.
  What most hand calculators do.
- Reading C, `half-even`: halves go to the even neighbour; minus 2.5 becomes minus 2
  and plus 0.5 becomes 0. What Python's own `round` does, and so what an
  unsuspecting port would silently do.
- Policy: `raw text`; the default is the table habit. Recommendation: rule A unless
  the owner prefers the calculator habit.
- Pinned by `tests/test_cna_capability_points.py::test_assault_cohesion_rounding_toggle`.

### 6.27: which measure makes a unit the largest

- Toggle: `cna.6.27-largest-unit` (kind: ambiguity, status: open).
- The text: the largest unit's cohesion prevails, "largest" glossed as organizational
  type (division, brigade, and so on) and then, in a parenthetical, as stacking points.
  The two disagree whenever a division is depleted (case 9.2 shrinks its stacking
  points) beside a full brigade.
- Reading A, `stacking-points` (default): the parenthetical governs; a depleted
  division can lose to a full brigade.
- Reading B, `organization-size`: the type governs; a division is always largest.
- Policy: `raw text`, two readings in one paragraph. Recommendation: rule A; the
  parenthetical reads as the operative instruction and it is the printed number on
  the counter.
- Pinned by `tests/test_cna_capability_points.py::test_assault_largest_measure_toggle`.

### 5.2: the phase letter I is skipped

- Not a toggle. The outline letters its operations phases A to L and goes from H to J.
  The letters are addresses, so the graph keeps them as printed and no phase I exists.
  Recorded in the ledger notes for 5.2.

### 6.24: the training cross-reference

- Not a toggle. The rest rule excepts units training and cites 18.3; training is
  17.3 (18.3 does not exist). Read as 17.3.

### 5.2: the breakdown cross-reference

- Not a toggle. The breakdown segment cites 2.10; breakdown is 21.0 (2.10 does not
  exist). Read as 21.2.

## Candidates from the 2026-12-29 research pass

The two community catalogs ([basmith7/cna](https://github.com/basmith7/cna),
148 numbered rulings, and [NJHarman's house
rules](https://friendorfoe.com/war/cfna/houserules/)) map most of the game's
ambiguities before we reach them. The rows below are the ones worth a toggle
when their section is translated; each becomes a toggle and a full entry at
that time. "Split" means the two catalogs disagree, which is the strongest
sign a rule is genuinely ambiguous.

| Cases | What is ambiguous | Readings | Disposition |
|:---|:---|:---|:---|
| 6.26, 17.5 | Is the collapse threshold a cohesion level of minus 26, or 26 accumulated disorganization points? | cohesion level (the specific rule) / accumulated points (17.5's wording) | raw text reads as cohesion level; no toggle unless the owner wants one |
| 8.24, 8.61, 8.62, 8.64 | When a unit counts as in contact and owes the break-off cost | at the start of any movement segment / only its own / continuously while in a zone | toggle on translating 8.6 |
| 8.72 to 8.77 | What one rail stack may carry, and whether the land and logistics games agree | may mix units and supplies / one or the other / fixed load | toggle on translating 8.7 and 54.3; the two games answer differently |
| 8.53 | Whether the "not stacked with friendly combat units" clause binds the whole never-react list or only truck convoys | convoys only / whole list | toggle on translating 8.5 |
| 12.33, 14.0 | Whether terrain shifts apply to the target side or only the non-phasing side | target side / non-phasing side | toggle on translating 12.3 |
| 14.32, 14.33 | Hex shifts versus hexside shifts in anti-armor fire | catalogs split | toggle on translating 14.3 |
| 15.82, 15.29 | Whether a defender who commits nothing may stop short of a full retreat | must retreat in full / may stop short / may not | catalogs split; toggle on translating 15.8 |
| 15.79, 17.4 | Printed gaps in the close assault table and the morale table (unprinted cells) | the September 1979 sheet closes 15.79; 17.4 at cohesion minus four, roll 56 is still open (minus two / minus three / zero) | toggle on translating 17.4 |
| 15.55 | The designer concedes he does not understand his own case | skip it / literal | designer intent: skip; record, no toggle |
| 43 fuel (49.3, 49.14, 29.3) | Whether fuel in vehicles' own tanks evaporates | included / excluded / excluded from hot weather only | catalogs split; toggle on translating 49.3 |
| 52.6 | The pasta rule: due once per game-turn or per delivery, and how long its CPA limit lasts | once per turn, limit all turn / once per turn, ends on receipt / per delivery | toggle on translating 52.6 |
| 52.13 to 52.17 | How many draws per well per stage | one per well / one per unit / unlimited in cities | sheet rules a one depletes; rest open |
| 30.15, 30.23 | The Commonwealth fleet's operating range: "100 sea hexes" or a printed hex row, which disagree | range governs, row misprinted (as xx24) / row xx29 governs | catalogs split; toggle on translating 30.2 |
| 55.12, 55.25, 60.7 | Tobruk's port efficiency: 5, 7 or 10 across chart, rules, and scenarios | chart governs / level 5 / blocked level | toggle on translating 55.0 |
| 31.0 | Rommel: own counter or the DAK headquarters, where he starts, who gets the bonus | several | toggle on translating 31.0 |
| 29.1, 29.61 | Season boundaries: the chart is printed backwards and the sheet's two entries give different edges | 3rd week of March to 2nd of June / 4th week of March to end of 3rd of June | toggle on translating 29.0; a conflict inside the official sheet |
| 32.0 as a whole | The abstract land-only rules were never tested; about 35 community rulings were needed to make them run | literal / community-repaired | not a toggle: a roadmap fact. The full game is the canonical target |

## Not found

No community source uses "searchlight", "boiler water", or a "prepared
attack" as CNA terms; the land combat systems are barrage (12.0), anti-armor
(14.0), and close assault (15.0), with probes, overruns, and holding off.
