# dev_log.md — pywar

Append-only. Dated entries: what changed and why — evidence, not law.

## 2026-12-25 — the skeleton cut

- Cut the repository skeleton to the LCG standards: universal dotfiles,
  the `docs/` memory bank, the `src/` layout, CI (`check` + the fleet's
  reusable gates), and the pack manifests.
- Landed the reference set from the design research: the layered
  architecture, the rule-source manifest, the clean-room policy, the rule
  ledger schema, the theater-linkage and agent-protocol notes, the
  symbology research, and the glossary.
- The kernel spine is typed and importable but deliberately thin: clock,
  hex space, entities, commands, journal, RNG, permissions, plus protocol
  stubs for every rule system and the campaign layer.

## 2026-12-25 — the repo is registered

- Founding shape: GitHub's README bootstrap is the only direct commit on
  `main`; the skeleton lands through the PR flow (issue #2 → branch → PR →
  rebase-merge), under protection from the first push.
- Registered on the three planes: github (leftcoastgames/pywar — settings
  mirroring pykrieg, topic `production`, the five custom labels, matrix-aware
  required checks), the private pull mirror, and PyPI (pending trusted
  publisher: `release.yml`, no environment — the project is created on the
  first `v*` publish).
- One self-hosted runner joined the fleet compose for this repo; the docs
  site is imported on Read the Docs (slug `pywar`).
- `pyproject.toml` moved to the PEP 639 license form (`license` +
  `license-files`, no license classifier) so the release build is clean.

## 2026-12-25 — v0.0.1 shipped to PyPI

- First release: `v0.0.1` cut on `main` with `release.sh`, published by
  `release.yml` via trusted publishing — project created at
  <https://pypi.org/project/pywar/> on this publish.
- The first cut failed at PyPI's upload validation: `Topic ::
  Scientific/Engineering :: Simulation` is not a trove classifier (twine
  check does not validate classifiers, so the local dry-run missed it).
  The trusted publisher authenticated fine — the 400 was pure metadata.
  Nothing published, so the tag and release were deleted and `v0.0.1`
  re-cut on the one-line fix (PR #4); validated every classifier against
  the `trove-classifiers` package.
- Post-publish checks: `release.sh verify v0.0.1` (tag–manifest agree),
  both distributions on files.pythonhosted.org, GitHub Release assets
  attached, and a fresh-venv `pip install pywar` imports the kernel spine.

## 2026-12-29 — the CNA translation scaffold (#16)

- Research pass: fetched the spigames.net CNA set (land rules, air and
  logistics rules, scenarios, three chart sets, log sheets, the 134 MB
  all-in-one scan); archive.org is unreachable from the sandbox. The scans
  are image-only, so both rule booklets (95 pages) were OCR'd locally and
  indexed: every Major Section and Case with its page.
- Findings recorded in the sources manifest: the in-booklet ADDENDA (18
  rule addenda by case, the unlisted section 3.6 on limited intelligence,
  the counter addenda), the real credits, and the 1978/1979 date split.
- `pywar.rules.options`: `RuleToggle` / `RuleOptions` with validation and a
  canonical stamp; `pywar.kernel` gains the sequential die roll and the
  rear-area role.
- `pywar.games.cna`: the catalog (65 sections, 342 cases), one module per
  section across five part packages, and the first hand translations: 5.0
  (sequence of play as a phase graph), 6.0 (capability points and cohesion,
  every case a function, the worked examples as tests), 7.0 (initiative).
- Two ambiguity toggles seeded (6.27 rounding, 6.27 largest-unit measure),
  the register and the addenda docs, the generated ledger and its gate leg.
- Research sweeps: the errata sweep found the official September 1979 sheet
  (about 130 items by case) plus the Moves 57 index, the works-in-progress
  columns, and three 1980 reviews; the community sweep mapped 83 ambiguities
  from basmith7/cna's 148 numbered rulings and NJHarman's house rules, and
  confirmed no verified full-campaign completion exists. Both are folded
  into the sources manifest, the addenda doc, and the ambiguity register.
  The clone-and-read sweep of other implementations failed on API quota and
  is still owed.
- Not done: the chart data (6.3, 7.2) awaits transcription; the WIE ledger
  stays hand-written; BGG, CSW, Reddit and archive.org need a manual pass.
