# Roadmap

The dev flow (AGENTS.md §7) is a one-way street: brainstorm docs
(unstandardized, kebab-case, made as needed) → this file (the standardized
map) → feature issues (the atoms) → a feature branch
(`standards/tools/pr.sh start <issue>` names and links it) → PR (the flow
gate) → main.

Issues are the atoms; this file is the map. Every unchecked Now/Next line
carries its issue — `(#N)` — and health.sh fails a line whose issue is
missing or closed. When the closing PR merges, the line checks off (`[x]`)
in that same PR. Later is the unenforced parking lot: prose allowed, issue
refs optional.

## Now

- [x] Scaffold the CNA translation: catalog, toggles, first translated sections (#16)

<!-- The skeleton is cut. The first working session opens the issues under
     Next, links them here, and moves the first one into Now. -->

## Next

<!-- - [ ] kernel tracer bullet: clock, hex space, journal, one full decision cycle (#N) -->
<!-- - [ ] the WIE rule ledger: sections 1-77 mapped to modules and tests (#N) -->
<!-- - [ ] CNA vertical slice: one small scenario, full tonnage logistics (#N) -->

## Later

- The campaign layer: week-aligned clocks, shared pools, transfers between
  theaters, and negotiated-overlap policies.
- Roles and the action protocol: decision points routed by staff role,
  observations scoped by fog-of-war, agents submitting the same actions as
  players.
- The web view: async play, queued turns, replay viewer, per-nation
  symbology packs.
- Expansion: War in the Pacific and the other theaters; Napoleonic and
  American Civil War packs on the same kernel.
