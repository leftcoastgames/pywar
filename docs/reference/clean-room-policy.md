# Clean-room policy

Game mechanics are not copyrightable; expression is. This repository
reproduces mechanics and creates its own expression. The policy is not
advisory.

## The six rules

1. **Mechanics in, prose out.** Re-implement what a rule does. Never copy
   rulebook text into code, comments, docs, or tests.
2. **Reference library is private.** Source material lives in
   `.reference/` (git-ignored), outside the repository, and is never
   redistributed. Team members read it to understand; the tree carries
   only our own words.
3. **Functional data with provenance.** Chart values, orders of battle,
   and CRT numbers are facts: transcribe them, and record per-value
   provenance (source, page, date) in the ledger. Prose descriptions of
   what a chart means are rewritten.
4. **No scans, ever.** No counter art, map scans, chart images, or
   rulebook pages enter the tree — including from VASSAL modules, whose
   counter art is copyrighted.
5. **Third-party code keeps its license.** MIT-licensed hobby projects may
   be consulted and credited; their transcribed rulebook excerpts may not
   enter our tree. Never relicense third-party work.
6. **Symbols are redrawn.** Historical tactical symbols are redrawn as
   original vector paths from public-domain manuals. Military symbols
   only: no swastikas, SS runes, or fasces — banned in Germany under
   StGB §86a and a distribution problem everywhere.

## Attribution

- Credit the games' designers in the README and the docs; name the
  publishers accurately.
- Keep SPI's titles out of the package and product naming. "War in the
  East" also collides with an unrelated computer wargame title; use
  descriptive module slugs and titles.
- State the non-affiliation plainly: unofficial, non-commercial, no
  rights claimed.

## Review checklist for every change

- [ ] No rulebook prose in the diff (grep for quoted passages).
- [ ] No image or PDF assets added.
- [ ] Every transcribed value has a ledger row with provenance.
- [ ] Third-party code, if any, is credited and license-compatible.
- [ ] Symbols are our own paths, and contain no political emblems.

## Why this is safe

Functional symbology, rule mechanics, and factual data (orders of battle,
chart values) are not protected expression; the rulebook's wording,
charts as published, artwork, and trademarks are. A clean-room
reimplementation with original expression and no redistributed assets is
the pragmatic path — the alternative (licensing) is unavailable for a
catalog that has passed through successor publishers.
