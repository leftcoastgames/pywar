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

The version ladder, ruled 2026-12-30: 0.1.0 is the first human-playable
build; 0.2.0 is configurable seats, with the rules frozen at the 0.1.0
ruleset while the interfaces are built against them; 1.0.0 is CNA complete
and interfaces polished. Between 0.2.0 and 1.0.0 the work is content and
polish; after 1.0.0 come the other theaters.

## Now

- [ ] 0.1.0: Scenario Group 1 plays hotseat from the CLI (#34)
- [ ] the CNA game state over the kernel entities (#19)

## Next

- [ ] 0.2.0: configurable seats, players LLMs and bots together on any interface (#38)

## Later

### The road to 1.0.0: CNA complete, interfaces polished

The rules stay frozen through 0.2.0; after that the content arc extends
them toward all 65 sections, each case addressed by the ledger:

- Land depth: patrols and reconnaissance (16.0), the full organization
  rules beyond the scenario slice (19.0), engineers through prisoners
  (23.0 to 28.0), the Mediterranean fleet and Rommel (30.0, 31.0), and the
  land-only abstract rules hardened (32.0).
- The air game (33.0 to 47.0): aircraft, squadrons, missions, air combat,
  Malta, and the land-plus-air abstractions (47.0).
- The logistics game (48.0 to 58.0): fuel, ammunition, stores, water,
  trucks, ports, convoys. The game's thesis, and its own epic.
- Scenario groups 2 to 5 (61.0 to 64.0) and the 111-turn campaign.
- Fidelity debt: the September 1979 errata sheet diffed against the
  booklets case by case, the ambiguity register's remaining candidates
  resolved as their sections land, and the clone-and-read audit of the
  other implementations.
- Interface polish: the replay viewer, per-nation period symbology packs,
  and save compatibility across rules extensions.

### Beyond 1.0.0

- The second theater: War in Europe or War in the East as the next pack,
  proving the kernel against a second ruleset.
- The campaign layer: shared pools, off-board transfers, overlap policies.
- Spatial seat scoping, if the org-tree axis proves out.
