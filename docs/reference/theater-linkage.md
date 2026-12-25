# Theater linkage

Running CNA, WIE, and WITE as one war is the project's novel layer. The
games already share a tick; the work is in cadence, pools, and conflicts.

## The clock

- CNA: 111 turns of roughly one week, 1940–43.
- WIE/WITE: weekly turns, 1939–45 (the system's shared architecture).

One week-indexed master clock schedules every theater. Cross-theater
decisions fire at week and month boundaries; within a month, a theater
resolves its operational turns against the allocation fixed at the month
boundary, with an optional mid-month adjustment window.

## Phase graphs, not code

Each pack declares its own sequence of play as a DAG of stages and
impulses with decision windows marked. The campaign runner schedules each
theater's graph against the shared clock; it never hard-codes a turn.

## Pools and claims

The resources theaters compete for are explicit:

- shipping (the real WW2 bottleneck),
- airframes and air crews,
- divisions and replacements,
- production allocation and Lend-Lease.

A pool has a budget and claims. When claims exceed the budget, the
conflict becomes a decision point for the high-command roles.

## Overlap policies

The policy is pluggable because "negotiated overlaps" means different
things at different tables:

- `FixedPriorityPolicy` — a published priority order.
- `DicePolicy` — a seeded roll breaks ties.
- `HighCommandVotePolicy` — the relevant roles vote.
- `HumanNegotiationPolicy` — the players negotiate; the engine records the
  outcome.

## Guardrails

A historical baseline with a deviation budget keeps the merged simulation
plausible: Lend-Lease schedules, US division deployment, and shipping
tonnage start from history and may drift only within the budget. This is
what stops "America fully commits to Europe while also splitting for the
East" from silently becoming fantasy.

## Precedent

Hobby rules linking WIE with *War in the Pacific* exist in print — the
linking problem has been solved before, at table scale, without an
engine. The campaign layer is that logic made executable.
