# Rules source manifest

The reference library's catalog: what exists, where, and what it feeds.
Nothing here enters the repository (see the clean-room policy). The
library itself lives in `.reference/`.

## Primary rules corpus

| Game | Source | Provides | Status |
|:---|:---|:---|:---|
| CNA | [spigames.net downloads](https://www.spigames.net/rules_downloads.htm) | Rules, Land Rules, Air Rules, Scenarios, Charts (both / Commonwealth / Axis), Log Sheets, counter and map scans | Free; community resource |
| CNA | [archive.org scan](https://archive.org/details/campaign-for-north-africa) | Full rulebook and board scan | Free |
| WIE | spigames.net (same page) | Standard Rules 1–18, West 19–43, East 44–66, combined 67–77, Errata, Charts, counters, nine map sections | Free |
| WITE | spigames.net (same page) | 1st Edition rules (1974), 2nd Ed exclusive rules (1976), East 44–66, maps F–H, counters | Free |
| WitW | spigames.net (same page) | Exclusive rules, West 19–43, maps, charts, counters | Free |
| WITP | spigames.net (same page) | Rules, errata, "Rules Amplified", scenarios, and three articles linking WIE with WITP | Free; linking precedent |

Notes:

- **WITE edition matters.** The 2nd edition is the WIE-compatible
  lineage; the 1st edition is a distinct, simpler game worth keeping for
  archaeology, not linkage.
- **Errata lineages.** WIE has decades of errata; Decision Games' 1999
  reprint is a second textual lineage worth acquiring so interpretations
  can be diffed. CNA's errata corpus is thin because it shipped
  under-playtested — the ambiguity register matters most there.
- **CNA's own structure.** Land Game and Air/Logistics Game, each with its
  own sequence of play, plus scenarios and per-side charts and log
  sheets. The log sheets are the player-facing logistics UI; they map
  directly onto our decision screens.

## Secondary sources

| Source | Provides | Status |
|:---|:---|:---|
| BoardGameGeek file sections | Additional scans; a Jan 2026 thread pointing to a Ruby digital transcription of the CNA rules | Cloudflare-walled from automation; manual pass needed |
| VASSAL module library | WITE modules for both editions; a CNA module (completeness uncertain); WIE implied by forum activity | Play-reference and scans only; never assets |
| Cyberboard gameboxes | Unconfirmed | Low priority given VASSAL coverage |

## Other implementations (prior art, not sources of text)

| Project | Stack | What it is | Mine | Avoid |
|:---|:---|:---|:---|:---|
| [MasonWatts/cna-sim](https://github.com/MasonWatts/cna-sim) | Rust, MIT | Full CNA engine: land, air, naval, tonnage logistics, chart-verified OOBs, 492 tests, JSONL replay, MCP harness for LLM players | Architecture (authoritative engine, command boundary, seeded RNG, replay); chart/OOB transcriptions as provenance-checked facts | Its reproduced rulebook excerpts |
| [dills122/sandtable](https://github.com/dills122/sandtable) | C# | CNA adaptation where the computer handles the bookkeeping | Logistics-decision UI design | License check before any reuse |
| [gyng/campaign-for-the-world](https://github.com/gyng/campaign-for-the-world) | Rust→WASM, TS, MIT | Real-time adaptation of CNA's supply system; MCP server for AI players | MCP tool design; the "taken vs adapted" disclosure pattern | Its adapted rules text |
| [rcmportella/SPICombat](https://github.com/rcmportella/SPICombat) | Python | Generic SPI-inspired framework, not a faithful port | Little | — |

The strongest signal from this research: two independent hobby projects
already validated the agent-API design (observe / list legal actions /
submit plan / end phase) and the authoritative-engine shape.

## Gaps to close

- Manual pass over BGG file sections (CNA, WIE) and the Ruby digital
  rules thread.
- Verify the CNA "Air Rules" download is the complete Air/Logistics
  booklet, not an excerpt.
- Acquire the Decision Games 1999 WIE reprint rules as a second lineage.
- Confirm whether a WIE VASSAL module exists.

## Provenance ledger

Every transcribed value points back to a source, a page, and a date. The
ledger is append-only; a value without provenance is not a fact, it is a
guess.
