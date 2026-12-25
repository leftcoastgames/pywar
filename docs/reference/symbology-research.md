# Symbology research

Period-accurate national tactical symbols as presentation packs: German
units drawn in German symbols, Soviet in Soviet, and so on, with modern
NATO as a universal fallback.

## What survives, per nation

| Nation | Best primary source | Status |
|:---|:---|:---|
| Germany | US Army *German Military Symbols* (1943), compiled from the HDv/DV manual system | Public domain (US Government work) |
| USA | FM 21-30 *Conventional Signs, Military Symbols, and Abbreviations* (15 Oct 1943) | Public domain |
| Soviet | War Dept *Handbook on USSR Military Forces*, Ch. XII (TM 30-430) — documents RKKA symbology, including the flipped color convention (friendly red, enemy blue) | Public domain |
| British | *Staff Duties in the Field*, military symbols chapter | Crown copyright expired; scan needed |
| Italy | Italian wartime regulations; Niehorster's Regio Esercito pages as leads | Thinnest coverage; needs Italian-language digging |

Findings worth keeping:

- The German system descends from WWI General Staff plotting conventions
  and is the richest and most alien; it encodes arm of service as the
  glyph and echelon as glyph size. It needs a curated subset, not a full
  transcription.
- FM 21-30 is the direct ancestor of NATO APP-6/MIL-STD-2525, so the US
  pack looks nearly NATO by construction. The visual drama is German vs
  Soviet vs British.
- Soviet conventions are genuinely different: echelon markers are
  pennants and flags, and the friendly/enemy colors are inverted relative
  to US usage.
- British map symbology and British formation signs (the divisional
  patches) are different things; the patches are skin flavor, not the
  symbol.

## Legal posture

Historical tactical symbology is functional and redrawn as our own vector
paths. Military symbols yes (Balkenkreuz, House of Savoy shield, red
star); political emblems never (swastika, SS runes, fasces) — banned in
Germany under StGB §86a and a distribution problem everywhere.

## Implementation

Symbology is a presentation pack, parallel to the rule packs. State stores
`branch`, `echelon`, `formation`, `nationality`; the renderer maps
semantics → nation pack → SVG. Agents never see symbols.

```
symbology/
  germany-1943/   pack.yaml · glyphs.svg · frames.svg
  usa-1943/       ...
  soviet-1942/    ...
  british-1942/   ...
  italy-1940/     ...
  nato-fallback/  ...
```

Five decisions:

1. **Ontology first.** Enumerate what our games need (roughly 20–30
   arm-of-service glyphs and a handful of echelon frames); any missing
   glyph falls back to NATO per symbol.
2. **Draw glyphs, generate counters.** A glyph library composes
   combinatorially with frames and values; each nation has a counter
   layout template. Authentic symbology, standardized game-data layout.
3. **One terrain model, many skins.** Terrain geometry is shared truth;
   palette, borders, textures, typography, grid designators, and date
   formats are per-nation skin.
4. **A period-document replay mode.** The same AAR renders as a German
   Lagekarte, a Soviet operational map, or a US staff map. Fog-of-war
   renders as each staff tradition drew estimated enemy positions.
5. **Level of detail per zoom.** Period symbols do not survive a mobile
   screen; every pack carries `full` / `compact` / `micro` variants.
