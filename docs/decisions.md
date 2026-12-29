# decisions.md — pywar

Rulings with dates and the why. Append-only; supersessions noted inline.

| Date | Decision | Why |
|:---|:---|:---|
| 2026-12-25 | Adopt the shared LCG standards | one law across every repo; AGENTS.md symlinked, the gate named once |
| 2026-12-25 | Translate rule *systems*, not games | goals 1 (simultaneous theaters) and 5 (rule ports) are impossible with three siloed sub-packages; packs must compose |
| 2026-12-25 | One week-indexed master clock | CNA runs 111 weekly turns and the WIE/WITE system runs weekly turns too; the complexity is in the phase graphs, not the tick |
| 2026-12-25 | Decision points are the universal suspension primitive | one mechanism serves async play, queued turns, automated resolution, and agents |
| 2026-12-25 | Logistics is a fidelity dial (trace / tonnage / hybrid) | CNA's tonnage logistics must be portable into the other theaters; allocation is a player activity, not a modifier |
| 2026-12-25 | Clean-room reimplementation | mechanics are not copyrightable, expression is; no prose, scans, charts, or art in the tree |
| 2026-12-25 | Per-nation period symbology as presentation packs | the counter is the most visible fidelity surface; military symbols only, never political emblems |
| 2026-12-25 | GPL-3.0-or-later for code, CC-BY-SA-4.0 for docs/assets | fleet law (LAYOUT.md); the games' own IP is claimed nowhere |
| 2026-12-25 | The founding content lands through the PR flow | GitHub's README bootstrap is the only direct commit on `main`; protection from the first push (§9) |
| 2026-12-25 | The category reads experimental, not production | the owner's ruling: pre-alpha skeleton, nothing playable — production awaits the first playable pack |
| 2026-12-29 | Translate CNA by address: one module per Major Section, one function per Case | the owner's direction; the Case System already gives every rule a stable address, so fidelity becomes countable in the ledger |
| 2026-12-29 | Genuinely ambiguous rules ship every reading behind a rules toggle | the owner's direction; CNA has no verified playthrough, and a toggle keeps a replay valid when a ruling lands |
