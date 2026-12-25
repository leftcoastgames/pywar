# Agent protocol

Agents act exactly as players do: same action schema, same validation,
same journal, same permissions. There is no agent backdoor.

## The decision point

The runner advances a phase graph until it reaches a decision point
addressed to a role, then checkpoints, persists, notifies, and waits. A
decision point carries:

- `decision_id` — stable identity for the journal and the client,
- `kind` — the decision family (movement, allocation, transfer, ...),
- `role` — the staff role that owns it,
- `options` — the legal actions, enumerated by the engine.

## Legal actions are enumerated

The engine computes the legal action set and hands it to the client. For
an LLM this collapses the action space from "emit plausible JSON" to
"choose among N parameterized options" — the difference between a demo
and an agent that plays a 300-turn campaign. Validation is trivial
because the engine already knows the answer.

## Observations are scoped

An observation is what one principal can see: own forces, intelligence
estimates of the enemy, logistics state, pending decisions. Fog-of-war is
a property of the observation, not a filter the client applies. Role
scopes compose: a logistics officer sees supply state the front-line
commander does not.

## Deadlines make async work

Decision points carry deadlines. A human can take a day; an LLM can take
minutes; neither blocks the campaign. Long strings of rule resolution
between decisions run autonomously — that is the same mechanism as
automated runs and queued turns.

## Agent tiers

- **Decision agents** — choose among the legal actions of one decision
  point (scripted, heuristic, LLM).
- **Strategic agents** — plan over a window of decision points; later, RL
  policies trained against the victory scoring.

## Precedent

cna-sim runs LLM players through an MCP harness with four fog-safe tools:
observe, list legal actions, submit a plan, end phase. That design is the
reference for our adapter; the engine core stays free of I/O and the
model call lives outside it.
