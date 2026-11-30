# The 29 Nov crafting expansion: icon sheets (CX1, CX2)

`docs/crafting_ah_expansion.md`. The 60 new consumables borrow the nearest existing icon until these land. One icon per
family; the tiers of a family share it.

Attach two or three existing consumable icons as the style reference (any `assets/icons/consumables/*.png`).

| Sheet | What | Image | Grid (cell) |
|---|---|---|---|
| CX1 | 8 icons: the trade kits | 768x384 | 4 x 2 (192) |
| CX2 | 10 icons: warding charms and warding dishes | 960x384 | 5 x 2 (192) |

## SHEET CX1: 8 icons (paste this whole block)

```
Generate ONE image, 768x384, a grid of 4 columns x 2 rows = 8 separate square game item icons, each about 185x185, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft item icon: painterly, rich colour, dramatic lighting, one clear object readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no people or faces.

Icons, row by row, left to right:
Row 1: 1 a small corked glass vial of murky green liquid with a fanged serpent's head pressed into the wax seal, a drop of venom on the glass; 2 a folded square of cream linen bound with twine around a bundle of fresh green herbs, a faint healing glow seeping through the cloth; 3 a palm-sized grey runestone carved with a glowing pale-gold rune of a broken chain, cracks of light running across it; 4 a small leather pouch spilling glittering violet-white enchanting dust, the dust swirling up in a soft arcane spiral.
Row 2: 5 a coiled leather strap with a brass buckle and a short wooden windlass rod through it, stitched edges, worn and practical; 6 a round brass engineering puck with rivets and a glowing blue crystal core, a faint hexagonal shield of light projected above it; 7 a pair of heavy riveted steel plate straps with leather buckles, crossed, gleaming on a dark anvil; 8 a smooth polished clear crystal stone with a single open eye-shaped light inside it, glowing bright white-blue.
```

| # | Icon | Family (consumable ids) |
|---|---|---|
| 1 | Anti-Venom | `alch_x29_antivenom_*` |
| 2 | Poultice | `tail_x29_poultice_*` |
| 3 | Hexbreaker Rune | `rune_x29_hexbreaker_*` |
| 4 | Unbinding Dust | `ench_x29_unbinding_*` |
| 5 | Tourniquet | `leat_x29_tourniquet_*` |
| 6 | Barrier Generator | `engi_x29_barrier_*` |
| 7 | Battle Brace | `blac_x29_brace_*` |
| 8 | Waking Stone | `jewe_x29_waking_*` |

## SHEET CX2: 10 icons (paste this whole block)

```
Generate ONE image, 960x384, a grid of 5 columns x 2 rows = 10 separate square game item icons, each about 185x185, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft item icon: painterly, rich colour, dramatic lighting, one clear object readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no people or faces.

Icons, row by row, left to right:
Row 1 (carved wooden charms on a leather cord, each glowing faintly in its colour): 1 a charm carved like a flame, warm orange-red glow; 2 a charm carved like a snowflake, icy blue glow; 3 a charm carved like a thorned vine wrapped in a ring, deep green glow; 4 a charm carved like a crescent moon over a closed eye, dusky purple glow; 5 a charm carved like a four-pointed star inside a circle, violet arcane glow.
Row 2 (hearty food in rustic bowls and plates): 6 a clay bowl of deep red chili with peppers and steam rising, embers glowing under the bowl; 7 a wooden bowl of pale golden broth with root vegetables, a curl of warm steam against a frosty rim; 8 a bowl of dark green leafy stew with sprigs of bitter herbs on top; 9 a thick slab of dark rye bread soaked in brown gravy with meat on a wooden trencher; 10 a small golden pie with a lattice crust, faint violet light leaking from the gaps in the crust.
```

| # | Icon | Family |
|---|---|---|
| 1 | Emberward Charm | `wood_x29_fire_charm_*` |
| 2 | Frostward Charm | `wood_x29_frost_charm_*` |
| 3 | Thornward Charm | `wood_x29_nature_charm_*` |
| 4 | Duskward Charm | `wood_x29_shadow_charm_*` |
| 5 | Spellward Charm | `wood_x29_arcane_charm_*` |
| 6 | Smoldering Chili | `meal_cooked_x29_fire_*` |
| 7 | Thawing Broth | `meal_cooked_x29_frost_*` |
| 8 | Bitterleaf Stew | `meal_cooked_x29_nature_*` |
| 9 | Blackbread Trencher | `meal_cooked_x29_shadow_*` |
| 10 | Spellward Pie | `meal_cooked_x29_arcane_*` |

The protection potions reuse the existing protection potion art.
