#!/usr/bin/env bash
# check.sh — the repo's one gate: tests, lint, types, the map, the ledger, a11y docs.
# CI runs these same steps; nothing lands until they are green.
set -euo pipefail
cd "$(dirname "$0")/.."

if ! python -c "import pywar" 2>/dev/null; then
  python -m pip install -e ".[dev]"
fi

python -m pytest tests/ -p no:cacheprovider
ruff check .
python -m mypy src/
python tools/projectmap.py --check
python tools/cna_ledger.py --check
python tools/markdown_lint.py
