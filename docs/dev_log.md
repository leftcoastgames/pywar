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
