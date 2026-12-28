# pywar

A Python engine for SPI's monster wargames (North Africa, War in Europe,
War in the East) as one WW2 simulation.

**Install:** `pip install pywar`, the current release on
[PyPI](https://pypi.org/project/pywar/).

[![PyPI Version](https://img.shields.io/pypi/v/pywar?style=for-the-badge&logo=pypi&logoColor=white)](https://pypi.org/project/pywar/)
[![Documentation Status](https://readthedocs.org/projects/pywar/badge/?version=latest)](https://pywar.readthedocs.io/en/latest/)

Entry: the [design docs](docs/reference/architecture.md); start with the
architecture, then the rule ledger.

Status: experimental · skeleton (pre-alpha, nothing playable yet)

## CI/CD

<!-- Put the exact commands to CI/CD the repo here. -->

    ./tools/check.sh

### Bootstrap

The law symlinks (`AGENTS.md` → `../standards/AGENTS.md`, `.clinerules` →
`AGENTS.md`) resolve when this repo sits beside `standards/` in the
projects tree. Unpacked elsewhere, recreate them:

```sh
ln -s ../standards/AGENTS.md AGENTS.md
ln -s AGENTS.md .clinerules
```

## Usage

    src/pywar/        the engine: kernel, rules, games, campaign, runtime, api, agents
    data/packs/       per-game pack manifests (maps, OOBs, CRT data as data)
    docs/             the memory bank + the reference set (architecture, sources, policy)
    tests/            the gate's tests
    tools/            check.sh and the project map generator

The design law in one line: translate rule *systems*, not games. Every
game is a pack of data plus rule bindings over one shared kernel.

## Credits

Third-party assets keep their own license (documented in LICENSE.ASSETS).

AI tooling: [GLM](https://z.ai) by z-ai: code and tooling assistance throughout.

Special thanks to Simulations Publications, Inc. (SPI): the monster
wargames (North Africa, War in Europe, War in the East) whose mechanics
pywar re-implements as a clean-room engine.

## Licenses

All code is GPL-3.0-or-later.  All creative work made by LCG is CC-BY-SA-4.0.
