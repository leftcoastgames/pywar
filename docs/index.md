# pywar — documentation

A Python engine for SPI's monster wargames — *The Campaign for North
Africa*, *War in Europe*, *War in the East* — linked into one WW2
simulation with role-scoped play and an agent API.

**Status:** skeleton. Nothing is playable yet; the kernel spine, the pack
contract, and the reference set exist so the first real session has law to
work under.

## Where to start

| Document | What it is |
|:---|:---|
| [instructions.md](instructions.md) | The repo's rules: class, canon, the one check verb |
| [reference/architecture.md](reference/architecture.md) | The layered design and the pack contract |
| [reference/rule-ledger.md](reference/rule-ledger.md) | Every rule section mapped to a module and a test |
| [reference/rules-source-manifest.md](reference/rules-source-manifest.md) | The reference library and its provenance |
| [reference/clean-room-policy.md](reference/clean-room-policy.md) | What may enter this repo and what never does |
| [reference/theater-linkage.md](reference/theater-linkage.md) | Running three games as one war |
| [reference/agent-protocol.md](reference/agent-protocol.md) | Agents acting exactly as players do |
| [reference/symbology-research.md](reference/symbology-research.md) | Period-accurate national symbol sets |
| [ROADMAP.md](ROADMAP.md) | The horizon (the issue tracker is the atoms) |
| [decisions.md](decisions.md) | Rulings, dated, with the why |
| [dev_log.md](dev_log.md) | What changed and why — evidence, not law |

## The one-line design

Translate rule *systems*, not games: one game-agnostic kernel, composable
rule systems, and each game as a pack of data plus rule bindings.
