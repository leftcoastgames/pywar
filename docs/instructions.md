# instructions.md — Agent Rules for pywar

class: experimental library

gates: tests on, map on, comments on, a11y on, credits on

The universal law lives in `AGENTS.md` (the shared standards file this repo
symlinks): boot order, comment law, the gate, the deploy ritual, secret law,
memory duty, working agreements. This file adds pywar's specifics.

## Canon

- `docs/reference/architecture.md` — the layered design. The pack contract
  is law: a game is data plus rule bindings, never a second engine.
- `docs/reference/rule-ledger.md` — the ledger law, the translation process,
  and the WIE spine. The ledger is how fidelity is measured.
- `docs/reference/cna-rule-ledger.md` — the generated CNA ledger (one row per
  Major Section; regenerate with `python tools/cna_ledger.py`, checked in CI).
- `docs/reference/cna-ambiguity-register.md` and `cna-addenda.md` — every
  ambiguous rule with its shipped readings, and the in-booklet addenda.
- `docs/reference/clean-room-policy.md` — what may enter the repository.
  The policy is not advisory.
- `docs/reference/rules-source-manifest.md` — the reference library, with
  per-source provenance and the gaps still to close.
- `docs/reference/theater-linkage.md`, `agent-protocol.md`,
  `symbology-research.md` — the design notes for the three hard problems.
- `docs/ROADMAP.md` — the horizon; the issue tracker is the atoms.
- `docs/PROJECT_MAP.md` — the generated map (`python tools/projectmap.py
  --check` audits it in CI; regenerate with the same script).

## The check verb

```sh
./tools/check.sh
```

That is pytest, ruff, mypy, the project-map check, the CNA ledger check
(`tools/cna_ledger.py --check`), and the markdown a11y rules
(`tools/markdown_lint.py`); CI runs the same steps on 3.12 and 3.13.

## Repo-specific laws

- **Clean room.** Mechanics are re-implemented; rulebook prose, charts,
  scans, and artwork never enter the tree. See the policy doc.
- **Determinism.** Every die rolls through a seeded, named stream and every
  decision is journaled: a seed plus a command log reproduces a game
  exactly. Replay is the only safe way to refactor rules for years.
- **One engine, many packs.** `pywar.kernel` stays era-free; WW2 lives in
  the packs. A rule system is a protocol with swappable implementations.
- **Translate by address.** A rulebook Major Section is one module under the
  pack; a Case is one function; the rulebook's own worked examples are the
  tests. Status lives in the catalog next to the code, never in the doc.
- **Ambiguities ship both ways.** A rule whose text admits two readings
  becomes a `RuleToggle` with every reading and a default; the register and
  the toggles are tested against each other; the stamp goes into every save.
- **The reference library is private.** It lives in `.reference/`
  (git-ignored), never in the repository, and is never redistributed.
- **Gates.** `a11y` is on: the markdown a11y rules (`tools/markdown_lint.py`:
  alt text, heading order, links) audit the docs until the web surface
  exists; axe (the fleet pattern for the TS stack) replaces them when the
  web milestone lands.
