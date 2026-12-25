# Pack data

Each game is a pack: maps, orders of battle, charts, and scenario scripts as
data, plus a manifest naming the rule bindings it selects. Code lives in
`src/pywar`; nothing here is executable.

Rule systems are swappable by binding — a pack may run CNA's tonnage
logistics or WIE's trace supply over the same kernel. See
`docs/reference/architecture.md`.
