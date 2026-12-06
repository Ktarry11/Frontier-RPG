# Mulgore art prompts, Act 6: the West

For `docs/mulgore_act6_plan.md`. Reuse first (Kyle, 5 Dec 2026: "Buildings should be only new props or some special
demons"). Already drawn:
- **Ground:** Mulgore's (MG1, MG2, MN1). The mine's inside uses the Gullet's cave ground.
- **Demons and the dead:** Narache's and the quillboar ground's.
- **Harpies:** `harpy_*`, `wt_blighted_harpy`, `wt_harpy_windcaller`.
- **Goblins:** `st_venture_*`, `goblin_overseer`.
- **Kodo:** `qg_boneknit_kodo`, `na_patchwork_kodo`.
- **Tauren camp kit:** `mu_hide_frame`, `mu_pm_torn_tent`, `mu_overturned_cart`, and so on.
- **The repaired palisade:** the war camp's (MW1).

**Pits are land, not props** (Kyle, 6 Dec 2026): the Bael'dun shaft is sunk into the ground through the map's
`elevation()`, the way Narache's pits are. The props only dress its rim.

So the new art is five sheets:
- **WM1:** Western Mulgore's places, plus the two choice swaps.
- **WM2:** inside the Venture mine.
- **WM3:** the Windfury matriarch.
- **WM4:** the thing under Bael'dun.
- **WK1:** three icons.

The look and the filter are Act 3's: iron, chains, hooks, sewn hide, masks and crimson growth. Never blood, wounds or
gore. Plain daylight colours.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| WM1 | 16 places and props: Western Mulgore | 2048x2048 | 4 x 4 (512 x 512) | magenta, **delivered and sliced 6 Dec 2026** |
| WM2 | 4 props: inside the Venture mine | 1024x1024 | 2 x 2 (512 x 512) | magenta, **delivered and sliced 6 Dec 2026** |
| WM3 | the Windfury matriarch | 1024x1024 | 1 | magenta, **delivered and sliced 6 Dec 2026** |
| WM4 | the thing under Bael'dun | 1024x1024 | 1 | magenta, **delivered and sliced 6 Dec 2026** |
| WK1 | three icons | 1536x512 | 3 x 1 (512 x 512) | magenta, **delivered and sliced 6 Dec 2026** |

**Style references (at most 3):**
- **WM1:** `assets/tiles/mulgore/props/bh_grown_lodge.png`, `assets/tiles/mulgore/props/bh_seal_plate.png`,
  `assets/tiles/mulgore/props/mu_qb_longhouse.png`
- **WM2:** `assets/tiles/mulgore/props/bh_bertrands_cot.png`, `assets/tiles/mulgore/props/bh_market_cart.png`
- **WM3:** `assets/creatures/harpy_matriarch.png`, `assets/creatures/na_boss_midwife_of_hooks.png`,
  `assets/creatures/bh_boss_hearth_taker.png`
- **WM4:** `assets/creatures/na_unfinished_hulk.png`, `assets/creatures/na_boss_midwife_of_hooks.png`,
  `assets/creatures/bh_boss_hearth_taker.png`
- **WK1:** `assets/icons/collection/col_keepsake_first_span_bolt.png`

## SHEET WM1: 16 places and props, Western Mulgore (MAGENTA KEY)

```
Generate ONE sprite sheet image, 2048x2048, a 4 columns x 4 rows grid = 16 separate sprites, each cell 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single structure or object, centred in its own cell with a wide margin, not touching or overlapping its neighbours or the image edge. No ground, no grass patch, no dirt patch under it beyond its own footprint, no cast shadow, no glow halo bleeding onto the background, no people, no creatures, no text, no labels, no numbers, no grid lines, no frames, no borders. Never use magenta or pink anywhere on the objects: the corruption is deep crimson, purple-red and bruise colours, never magenta. Painterly semi-realistic World of Warcraft Classic style, richly detailed, 3/4 top-down view as used for a top-down RPG map, consistent soft lighting from the top-left, plain daylight colours, soft dark outline, chunky readable shapes. Dark fantasy: cruel, ritual supernatural horror, never cartoonish, wholly original.

Setting: the western plains and mountains of a tauren homeland (tauren are huge horned bull-people) under a long unnatural eclipse. A goblin mining company's mine, an abandoned dwarven dig, a tauren well camp and harpy cliffs, all grown through with crimson growth, iron hooks and chains.

Row 1 - THE GOBLIN MINE: 1 a mine entrance cut into a rock face, a heavy timber frame, the opening barricaded with welded scrap plates and a slit to look through, a painted goblin trade-company crest of a coin and a pick above it; 2 a goblin shack of corrugated scrap and planks, a stovepipe smoking, crates stacked against it; 3 a mine cart on a short length of rail, heaped with dark ore and twisted scrap metal; 4 a tall rusted drilling rig with a small steam engine, pistons and pipes, still running, steam leaking from its joints.

Row 2 - THE DWARVEN DIG: 5 a timber scaffold of ladders and walkways on the lip of a pit, dwarven rope and pulleys, crimson growth climbing its legs; 6 a broken dwarven winch crane, its iron chain running down into darkness and snapped; 7 a collapsed dwarven canvas tent, survey crates and brass instruments spilled out; 8 a heap of dug-out spoil, broken rock and dark ore, dwarven picks and shovels stuck in it, crimson growth creeping over the top.

Row 3 - THE WELL AND THE PLAINS: 9 a tauren water well, a wide ring of fitted stone with a hide canopy on carved poles over it, a rope ladder down, small totems and water skins round the rim; 10 a tauren hide lean-to with a cookfire ring of stones and a drying rack; 11 a kodo pen of lashed logs, empty, old kodo bones wrapped in hide laid inside; 12 a wrecked kodo-drawn wagon on its side, wheels broken, crates and sacks spilled, iron hooks driven into its boards.

Row 4 - THE RIDGE, AND WHAT THE CHOICES LEAVE: 13 a harpy aerie on top of a narrow rock spire, a huge nest of branches, feathers, bones and rusted chain; 14 a great flat-topped boulder carved with tauren hunting figures and kodo, deep crimson cracks splitting through the carvings; 15 a tall arcane doorway of white stone and gold set with a ring of floating crystal shards, burning very bright gold and red, its light much stronger than an ordinary portal; 16 a single tall iron seal stake hammered into the ground, heavy chains hanging from its head and padlocked, small iron plates riveted round its foot, faint pale light in the seams.
```

Slices (`assets/tiles/mulgore/props/`):
- **The goblin mine:** `wm_mine_entrance`, `wm_scrap_shack`, `wm_ore_cart`, `wm_drill_rig`
- **The dwarven dig:** `wm_dig_scaffold`, `wm_broken_winch`, `wm_dig_tent`, `wm_spoil_heap`
- **The well and the plains:** `wm_wildmane_well`, `wm_hide_lean_to`, `wm_kodo_pen`, `wm_ravaged_wagon`
- **The ridge, and what the choices leave:**
  - `wm_harpy_aerie`, `wm_kodo_rock`.
  - `wm_door_burning`, the hand-over swap for Velanthe's door. Check it against `mw_sunreach_portal_lit`, and redo it if
    it reads as a different door.
  - `wm_seal_stake`, the bury swap: a ring of them goes round the pit's rim (appears after the bury quest).

## SHEET WM2: 4 props, inside the Venture mine (MAGENTA KEY)

```
Generate ONE sprite sheet image, 1024x1024, a 2 columns x 2 rows grid = 4 separate sprites, each cell 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object or small group of furniture, centred in its own cell with a wide margin, not touching its neighbours or the image edge. No floor, no cast shadow, no people, no creatures, no text, no labels, no grid lines, no borders. Never use magenta or pink anywhere on the objects. Painterly semi-realistic World of Warcraft Classic style, richly detailed, 3/4 top-down view as used for a top-down RPG map, soft lighting from the top-left, plain daylight colours, soft dark outline. Dark, quiet and sad, never cartoonish, wholly original.

Setting: deep inside a goblin mine where people have hidden for three years.

1 a row of three bunk beds knocked together from scrap and planks, two made up with blankets, one stripped bare to the boards; 2 a goblin foreman's desk of crates and a plank, a heavy leather-bound ledger lying open on it, a lantern, an inkpot and a small neat stack of coins; 3 a sleeping corner of worn bedrolls on the rock, a dented work helmet with a lamp on its brow, a bright orange work vest hanging from a peg hammered into the wall, a child's drawing pinned beside it; 4 a heavy iron door set into the rock, barred from this side, scratches worn into the stone round its frame.
```

Slices (`assets/tiles/mulgore/props/`): `wm_bunks`, `wm_gazziks_desk`, `wm_miners_corner`, `wm_iron_door`

## SHEET WM3: the Windfury matriarch (MAGENTA KEY)

```
Generate ONE image, 1024x1024, a single creature sprite centred with a wide margin, on a flat pure #FF00FF magenta background everywhere. The creature is an enemy seen from a slight 3/4 top-down angle in an aggressive stance, never a calm portrait. No ground shadow, no ground plane, no text, no labels, and no magenta or pink anywhere in the art: the corruption is deep crimson, purple-red and bruise colours, never magenta. Painterly semi-realistic, World of Warcraft Classic art style, richly detailed, matching the attached references. Dark fantasy: cruel, ritual supernatural horror, never cartoonish, and wholly original. Show it through iron, chains, hooks, feathers, bone and crimson growth, never blood, wounds or gore.

THE WINDFURY MATRIARCH, queen of a harpy clan warped by a long eclipse: a tall, gaunt harpy, a woman's upper body with huge ragged wings and taloned bird legs, half her feathers fallen away to show pale bone-like ridges and crimson growth beneath, like a carrion bird. She wears a crown of rusted chain and small bird skulls, iron hooks are threaded through her wing-feathers like jewellery, and her talons are long and black. She screams with her wings flung wide, as if calling the flock down.
```

Slice: `assets/creatures/wm_boss_windfury_matriarch.png`

## SHEET WM4: the thing under Bael'dun (MAGENTA KEY)

```
Generate ONE image, 1024x1024, a single creature sprite centred with a wide margin, on a flat pure #FF00FF magenta background everywhere. The creature is an enemy seen from a slight 3/4 top-down angle in an aggressive stance, never a calm portrait. No ground shadow, no ground plane, no text, no labels, and no magenta or pink anywhere in the art: the corruption is deep crimson, purple-red and bruise colours, never magenta. Painterly semi-realistic, World of Warcraft Classic art style, richly detailed, matching the attached references. Dark fantasy: cruel, ritual supernatural horror, never cartoonish, and wholly original. Show it through iron, rock, crystal, chains and crimson growth, never blood, wounds or gore.

THE THING UNDER THE DIG, once a human mine geologist, remade by demons at the bottom of a dig shaft into something huge: a towering hunched figure grown out of rock and crimson growth, with dark ore and pale crystal veins running through it like a cross-section of the earth. One arm has become a great rock hammer, the other a long iron pick fused to the bone. A dented work helmet with a dead lamp is still on its head, far too small now, and the shreds of a bright orange work vest hang from its shoulders. It drags broken mine-cart chains behind it. It should look like a person you could almost still recognise.
```

Slice: `assets/creatures/wm_boss_the_thing_under_baeldun.png`

## SHEET WK1: three icons (MAGENTA KEY)

```
Generate ONE image, 1536x512, a 3 columns x 1 row grid = 3 separate square item icons, each cell 512x512, on a flat pure #FF00FF magenta background everywhere. Each icon is ONE object, centred and filling most of its cell, not touching its neighbours. No text, no labels, no borders, no frames. Never use magenta or pink on the objects. Painterly semi-realistic World of Warcraft Classic inventory icon style, richly detailed, soft lighting from the top-left, a soft dark outline, readable at small sizes.

1 ECLIPSE SCRAP: a fistful of twisted dark metal scrap fused with veins of crimson growth and a chip of pale crystal; 2 GAZZIK'S LEDGER: a thick leather-bound account book closed with a brass clasp, a pen tucked in its strap, many small paper slips sticking out of its pages; 3 THE MINERS' KEEPSAKE: a dented work-helmet lamp, its glass cracked, tied with a loop of bright orange cloth.
```

Slices:
- `assets/icons/materials/eclipse_scrap.png`
- `assets/icons/quest_items/gazziks_ledger.png` (a quest item)
- `assets/icons/collection/col_keepsake_miners_lamp.png`
