# Rules source manifest

The reference library's catalog: what exists, where, and what it feeds.
Nothing here enters the repository (see the clean-room policy). The
library itself lives in `.reference/` (git-ignored). Every row below was
fetched by the 2026-12-29 research pass unless marked otherwise.

## Primary rules corpus: CNA

| Source | Files | Provides | Status |
|:---|:---|:---|:---|
| [spigames.net downloads](https://www.spigames.net/rules_downloads.htm) | `PDFv10/CNA_LandGameRules.pdf` (47 pages), `PDFv10/CNA_AirGameRules.pdf` (48 pages), `PDFv10/CNA_Scenarios_DupFromAirRules.pdf` (20), `PDFv10/CNA_ChartsBothPlayers.pdf` (16), `PDFv10/CNA_ChartsCWPlayer.pdf` (32), `PDFv10/CNA_ChartsAxisPlayer.pdf` (36), `PDFv10/CNA_Charts_LogSheets.pdf` (2), `PDFv12/CNALogs1PersPage.pdf`, counters and maps; `PDFv2/CampaignNorthAfrica.pdf` is the all-in-one scan (134 MB) | Rules, scenarios, charts, log sheets | Free; image-only scans with no text layer. The site returns 403 to browser user agents and 200 to `python-urllib` |
| [archive.org scan](https://archive.org/details/campaign-for-north-africa) | 191 pages, OCR text on the site | Full rulebook and board scan | Free; unreachable from the automation sandbox (no route), so the spigames set is the working copy |

Facts established from the booklets (2026-12-29):

- The rules carry a 1979 copyright; the counter sheets carry 1978. SPI's own
  page dates publication to June 1979. The pack manifest's `SPI 1978` is
  defensible either way.
- Design by Richard Berg; development by Martin Goldberger; physical system
  and graphics by Redmond A. Simonsen; rules editing by Brad Hessel. The idea
  was Simonsen's and Jim Dunnigan assigned the project (section 65.0).
- The Land Game booklet ends with two pages of ADDENDA (clarifications and
  additions by case address) and a counter addenda list; the Air and
  Logistics booklet has none. See [cna-addenda.md](cna-addenda.md).
- Section 3.6 (limited intelligence) exists only as an addendum; the table of
  contents never lists it. It is the rulebook basis for fog-of-war scoping in
  the observation layer.
- Section 65.0 (designer's notes) is the `designer intent` source for rulings.
- OCR index of both booklets: every Major Section and Case with its page. The
  catalog's `page` values come from it.

### Two errata lineages

| Source | What it is | Status |
|:---|:---|:---|
| In-booklet ADDENDA, Land booklet pp. 45-47 | 18 rule addenda by case, one new section (3.6), counter addenda | Primary text; see [cna-addenda.md](cna-addenda.md) |
| [Campaign for North Africa Errata, as of September 1979](https://www.spigames.net/db_pages/ERR_CampaignforNorthAfrica.pdf) (4 pages, about 130 items by case; covers maps, 3.0 to 30.59, 32.0, 34.72 to 46.4, 49.1 to 59.45, and the scenarios) | The standalone sheet SPI mailed on request; the [Moves 57 addenda index](https://www.spigames.net/PDFv11/KnownErrataMoves57.pdf) lists it. Transcript mirror at [Wargame Academy](http://www.wargameacademy.org/CNA/CNA_errata.html) (Kula, Strategy Gaming Society) | Official SPI. Caveat: both copies descend from one fan retype (shared typos), so numbers must be checked against a scan before they are hard-coded. A scan most likely sits in BGG's file section (blocked; manual pass) |

Rules of thumb the sheet establishes: several charts are right while the
rule text is wrong (35.23, 46.4, 52.13, 55.11); the abstract rules of
section 32.0 were never tested and are an afterthought in the designer's
own words; a handful of cases reverse the printed text outright (8.86,
20.72, 10.3).

### Contemporary press

| Source | Provides | Status |
|:---|:---|:---|
| Thomas Pratuch, "The Endless Sand", *Moves* 49 (Feb/Mar 1980), pp. 15-16 ([scan](http://www.wargameacademy.org/ARTICLES/CNA-Moves-n49-p15-fm1980.pdf)) | Survey; confirms the in-booklet addenda; asks for one master sequence of play | Fetched, image-only |
| Bob Campbell, *Phoenix* 24 (Mar/Apr 1980), pp. 9-14 ([scan](https://www.spigames.net/PDFv8/CNA_P24.pdf)) | Review; flags 8.23 as ambiguous; reproduces the land and logistics sequences | Fetched, image-only |
| John Kula, *Simulacrum* 1(2), July 1998, pp. 40-43 ([scan](https://grognard.com/scans/CampaignforNASimulacrum.pdf)) | Retrospective; addenda were four letter pages | Fetched, image-only |
| SPI works-in-progress columns on CNA, S&T 54, 62-71, 75 and *Moves* 30, 33-42 ([compiled](https://www.spigames.net/PDFv9/WIP_CNA_Done.pdf)) | Berg, Hessel, Goldberger during development | Fetched |
| *Fire & Movement* 21, 60, 69; Palmer; Freeman; S&T 78 p. 37 (Goldberg errata column) | Reviews and one more errata column | Citation only; not obtained |

### Editions lineage

- **SPI original (1979).** Two physical states exist: booklets that already
  include the addenda, and the standalone September 1979 sheet.
- **TSR era.** No evidence of a reprint or rule revision after the 1982
  acquisition (not verified either way).
- **Decision Games "North African Campaign".** A streamlined remake, in
  play-testing in late 2024 and on pre-order in 2026 per Wikipedia. No
  "changes from the original" list was obtained; it is not a second textual
  lineage until then.

## Community rulings and house rules

| Source | Provides | Status |
|:---|:---|:---|
| [basmith7/cna](https://github.com/basmith7/cna) ("Living Rules") | 148 numbered rulings and 25 recorded variants, each with problem, options, decision, rationale, and the SPI case numbers; a companion engine switches options by ruling number | Fetched in full. CC-BY-SA restatement: consult and cite, never copy its text |
| [NJHarman house rules](https://friendorfoe.com/war/cfna/houserules/) (2022-2025) | About 60 tagged items (reminder, correction, clarification, interpretation, change, addition), a [note on 8.23](https://blog.friendorfoe.com/2025/07/campaign-for-north-africa-rules.html), and a dates-to-remember list | Fetched in full. Does not cite the official addenda |
| [CNA Play Group](https://cna-group.proboards.com/board/2/rules) | Rules board, 8 threads | Board list fetched; threads blocked by a bot challenge |
| [Wargame Academy CNA pages](http://www.wargameacademy.org/CNA/) | Article index, errata mirror, "only one published edition" | Fetched |

The two community catalogs disagree with each other in four places (anti-
armor terrain shifts, a defender who commits nothing, the fleet's range,
whether fuel in tanks evaporates), which is itself evidence that those four
are true ambiguities. See the [ambiguity register](cna-ambiguity-register.md).

## Playthroughs and press about them

| Who | Where | Status |
|:---|:---|:---|
| u/Jacob_Universe and schoolfriends (13 players, 2017 on) | Reddit r/hexandcounter thread 6r645b | Self-reported round 96 of 111 in January 2026; no completion |
| War With a Mate (Taeger and Purcell, Newcastle) | warwithamate.co.uk; BBC 2026-09-26, Guardian 2026-10-31, NYT 2026-09-18, Wargamer 2026-08-05 | Practice run ended in a draw; full campaign began 30 Oct 2026; explicit no-AI policy |
| Berg interviews | Kotaku 2017 (relayed), *Guns Dice and Butter* ep. 9 (2012) | The pasta rule was a joke; the designer never completed a playthrough |

No verified full-campaign completion exists.

## Primary rules corpus: WIE family

| Game | Source | Provides | Status |
|:---|:---|:---|:---|
| WIE | spigames.net (same page) | Standard Rules 1-18, West 19-43, East 44-66, combined 67-77, Errata, Charts, counters, nine map sections | Free |
| WITE | spigames.net (same page) | 1st Edition rules (1974), 2nd Ed exclusive rules (1976), East 44-66, maps F-H, counters | Free |
| WitW | spigames.net (same page) | Exclusive rules, West 19-43, maps, charts, counters | Free |
| WITP | spigames.net (same page) | Rules, errata, "Rules Amplified", scenarios, and three articles linking WIE with WITP | Free; linking precedent |

Notes:

- **WITE edition matters.** The 2nd edition is the WIE-compatible
  lineage; the 1st edition is a distinct, simpler game worth keeping for
  archaeology, not linkage.
- **Errata lineages.** WIE has decades of errata; Decision Games' 1999
  reprint is a second textual lineage worth acquiring so interpretations
  can be diffed.

## Other implementations (prior art, not sources of text)

| Project | Stack | What it is | Mine | Avoid |
|:---|:---|:---|:---|:---|
| [MasonWatts/cna-sim](https://github.com/MasonWatts/cna-sim) | Rust, MIT | Full CNA engine with JSONL replay and an MCP harness for LLM players | Authoritative engine, command boundary, seeded RNG, replay; chart/OOB transcriptions as provenance-checked facts | Its reproduced rulebook excerpts |
| [basmith7/cna-engine](https://github.com/basmith7/cna-engine) | with basmith7/cna | Engine whose options are switched by ruling number | The ruling format (problem, options, decision) and ruling-numbered switches: the same idea as our toggles | Its CC-BY-SA text |
| [khallmark/campaign_for_north_africa](https://github.com/khallmark/campaign_for_north_africa) | Rust to WASM | Hot-seat engine; README records its CRT-gap ruling | Chart-gap rulings as cross-checks | none |
| [dills122/sandtable](https://github.com/dills122/sandtable) | C# | CNA adaptation where the computer handles the bookkeeping | Logistics-decision UI design | License check before any reuse |
| [gyng/campaign-for-the-world](https://github.com/gyng/campaign-for-the-world) | Rust to WASM, TS, MIT | Real-time adaptation of CNA's supply system; MCP server for AI players | MCP tool design; the "taken vs adapted" disclosure pattern | Its adapted rules text |
| Dwemer-Dynamics/CNA, Protocol314/CNA-AI, zeiglerbd5, Maurdekye/neo-sandtable, mellace2304/enjoyable-cna | mixed | 2026 LLM-staff experiments (two five-officer staffs, war councils) | Role split designs | none |
| njharman/cfna_cpp, Blu3wolf/CNA-Assistant | C++, 2020 | Tracker and an old engine | little | none |
| VASSAL module v2.1.0 (Mitch Guthrie, 2021) | VASSAL | Vector map redraw, hex geometry | Play reference only | never assets |
| [rcmportella/SPICombat](https://github.com/rcmportella/SPICombat) | Python | Generic SPI-inspired framework, not a faithful port | Little | none |

The clone-and-read sweep of these repositories did not complete (API
quota); the rows above come from the community sweep and the earlier
design research. None was audited by this project yet.

## Blocked from automation (manual pass needed)

BoardGameGeek (files and forums), Reddit (works only through a pull
mirror), ConsimWorld (login), Decision Games, archive.org and the Wayback
Machine, ProBoards (bot challenge), grognard.com listings, and the audio
of War With a Mate's rules episodes.

## Gaps to close

- Diff the September 1979 sheet against the booklet scans, case by case, and
  fold each item into the ledger notes as its section is translated.
- Find a scan of the original sheet (BGG files) to verify the retyped numbers.
- Transcribe the chart data with provenance: capability point cost table
  (6.3), initiative ratings (7.2), and the rest of the Charts and Tables booklet.
- Audit the implementations above (the sweep that failed).
- Acquire the Decision Games 1999 WIE reprint rules as a second lineage.

## Provenance ledger

Every transcribed value points back to a source, a page, and a date. The
ledger is append-only; a value without provenance is not a fact, it is a
guess.
