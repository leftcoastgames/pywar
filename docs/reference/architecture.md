# Architecture

## The thesis

Translate rule *systems*, not games. A rulebook chapter becomes a module
with a narrow interface and a test; a game becomes a pack of data plus
rule bindings over one shared kernel. The failure mode this avoids is
three siloed sub-packages that cannot share a clock, a supply system, or
an action protocol — which is exactly what simultaneous theaters and rule
ports require.

SPI's own publication history is the precedent: *War in Europe* is a
revised *War in the East* plus *War in the West*, sharing one Standard
Rules book with theater-specific rulebooks layered on top.

## Layers

| Layer | Package | Owns | Must not |
|:---|:---|:---|:---|
| L0 kernel | `pywar.kernel` | clock, hex space, entities, commands, journal, RNG, permissions | contain WW2 or any era assumption |
| L1 rules | `pywar.rules` | movement, combat, logistics, air, naval, economy, weather, victory — protocols plus implementations | know which game is running |
| L2 packs | `pywar.games` + `data/packs/` | maps, OOBs, charts, scenario scripts, rule bindings, parameter values | contain a second engine |
| L3 campaign | `pywar.campaign` | shared pools, transfers, overlap policies, cross-theater scoring | override a theater's local resolution silently |
| L4 interfaces | `pywar.api`, `pywar.runtime`, `pywar.agents`, `pywar.web` | action protocol, decision scheduler, observation views, server | bypass the command boundary |

### L0 — kernel

- **Clock.** A week-indexed master clock with a calendar epoch. Both CNA
  (111 turns of roughly one week, 1940–43) and the WIE/WITE system (weekly
  turns) schedule against the same tick.
- **Space.** Axial hex coordinates, terrain, and off-board boxes as
  first-class locations. Inter-theater transfer is ordinary movement
  between off-board boxes; that is the keystone of the campaign layer.
- **Entities.** Units carry a schema'd stat block, not fixed fields: CNA
  tracks water and fuel in tons, WIE tracks divisional supply state.
- **Commands.** Every mutation is a typed command: validated, journaled,
  replayable. Agents submit the same commands as players.
- **Journal.** Append-only record of every decision, die, and rule
  outcome. The replay source and the audit trail.
- **RNG.** Seeded, named streams; a seed plus a call order reproduces
  every roll.
- **Permissions.** Principals, staff roles, and scopes: who may act, and
  who may see what.

### L1 — rule systems

Each system is a protocol plus swappable implementations plus a parameter
binding. The hardest and most important is logistics:

- `TraceLogistics` — WIE/WITE-style path tracing to a supply source.
- `TonnageLogistics` — CNA-style fuel/water/food/ammo in tons, with
  trucks, ports, rail, depots, and per-tick consumption.
- `HybridLogistics` — tonnage at theater level, trace at tactical level.

The contract is defined in flows and capacities, not rules: sources,
edges, capacities, per-tick demand, allocation decisions, effects. In CNA
allocation is a core player activity — the trucks are the game — so
logistics exposes its own decision points rather than sitting downstream
as a modifier.

### L2 — packs

A pack is data plus configuration: map, terrain, OOB, scenario scripts,
CRT data, parameter values, and a declared **phase graph** — a DAG of
stages and impulses with decision windows marked. The sequence of play is
data, not code; that single decision makes automated resolution runs and
nested theater scheduling tractable.

### L3 — campaign

- **Pools.** Shared strategic resources (shipping, airframes, divisions,
  production, Lend-Lease) with budgets and claims.
- **Transfers.** Units, air, and naval assets move between theaters via
  off-board boxes.
- **Overlap policies.** When two theaters claim the same resource in the
  same window, the conflict is a decision point; a pluggable policy
  resolves it (fixed priority, dice, high-command vote, human
  negotiation).
- **Guardrails.** A historical baseline with a deviation budget keeps the
  merged simulation plausible instead of drifting into fantasy.

### L4 — interfaces

The action protocol is the product: a versioned, schema'd command set,
engine-enumerated legal actions, role-scoped observations, and decision
deadlines. Humans, LLMs, and future RL policies all use the same door.

## The five load-bearing decisions

1. **One clock, many phase graphs.** The tick is shared; each pack
   declares its own sequence of play against it.
2. **Decision points are the universal suspension primitive.** The runner
   advances until it reaches one, checkpoints, persists, notifies, waits.
   Everything else — CRT rolls, consumption, replacements, weather — runs
   autonomously.
3. **Logistics is a fidelity dial**, not a rule set.
4. **Roles are first-class and permission-scoped.** CNA itself specifies
   five per side: C-in-C, Logistics, Rear Area, Air, Front-line.
5. **Determinism and replay from day one.** Replay is the only safe way
   to refactor rules for years.

## Goals → mechanisms

| Goal | Mechanism |
|:---|:---|
| 1. Simultaneous theaters | week-indexed clock, phase graphs, shared pools, off-board-box transfers, overlap policies |
| 2. Agents as players | one action schema, enumerated legal actions, scoped observations, decision deadlines |
| 3. Scoped roles | role tree, permission scopes, decision routing, override-with-friction |
| 4. Web, async, queued, automated | decision-point scheduler + checkpointing; the UI is another client |
| 5. Rule ports | protocols with swappable implementations; packs as bindings; logistics fidelity dial |
| 6. Other wars | era-free kernel; Napoleonic and ACW are new packs |

## What the skeleton contains

Typed, importable stubs for every layer above: the kernel is real but
thin, each rule system is a protocol, the campaign primitives exist as
dataclasses, the scheduler runs a phase graph to its first decision, and
the agent contract is a protocol with a scripted implementation. Nothing
is playable; the shape is the deliverable.

## Failure modes to avoid

- The kernel grows a WW2 assumption ("a turn is a month", "supply is
  fuel") — era belongs in packs.
- Logistics is built as a modifier first; player agency cannot be
  retrofitted.
- The sequence of play lives in code instead of a declared graph.
- Symbology leaks into game state; symbols are presentation, state stores
  semantics (branch, echelon, formation).
- Agents get a backdoor around command validation.
- A pack grows its own engine because the kernel was too thin to bind.
