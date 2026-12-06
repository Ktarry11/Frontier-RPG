# Mulgore art prompts, Act 4: Bloodhoof

For `docs/mulgore_act4_plan.md`. Reuse first (Kyle, 5 Dec 2026: "lets try to reuse demons and props when possible...
Buildings should be only new props or some special demons"). Everything else is already drawn:
- **Ground:** Mulgore's ground (MG1, MG2, MN1).
- **Demons:** Narache's.
- **The bridgehead:** the war camp's kit (MW1).
- **The portal:** Velanthe's door, lit and unlit (`mw_sunreach_portal_*`).
- **The board:** the callboard's own.

So the new art is three sheets:
- **BH1:** Bloodhoof's own buildings under the eclipse, and what the capture leaves behind.
- **BH2:** the Hearth-Taker.
- **BK1:** the five keepsakes.

The look and the filter are Act 3's (`docs/mulgore_act3_art_prompts.md`): iron, chains, hooks, sewn hide, masks and
crimson growth, never blood, wounds or gore, painted in plain daylight colours.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| BH1 | 16 buildings and props: Bloodhoof under the eclipse | 2048x2048 | 4 x 4 (512 x 512) | magenta, **delivered and sliced 5 Dec 2026** |
| BH2 | the Hearth-Taker | 1024x1024 | 1 | magenta, **delivered and sliced 5 Dec 2026** |
| BK1 | five keepsake icons | 2560x512 | 5 x 1 (512 x 512) | magenta, **delivered and sliced 5 Dec 2026** |

**Style references (at most 3):**
- **BH1:** `assets/buildings/tau_great_lodge.png`, `assets/tiles/mulgore/landmarks/na_the_longhouse.png`,
  `assets/buildings/mw_palisade_tower.png`
- **BH2:** `assets/creatures/na_boss_midwife_of_hooks.png`, `assets/creatures/na_hookwright.png`,
  `assets/creatures/qg_unrested_brave.png`
- **BK1:** `assets/icons/collection/col_keepsake_first_span_bolt.png`

## SHEET BH1: 16 buildings and props, Bloodhoof under the eclipse (MAGENTA KEY)

```
Generate ONE sprite sheet image, 2048x2048, a 4 columns x 4 rows grid = 16 separate sprites, each cell 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single structure or object, centred in its own cell with a wide margin, not touching or overlapping its neighbours or the image edge. No ground, no grass patch, no dirt patch under it beyond its own footprint, no cast shadow, no glow halo bleeding onto the background, no people, no creatures, no text, no labels, no numbers, no grid lines, no frames, no borders. Never use magenta or pink anywhere on the objects: the corruption is deep crimson, purple-red and bruise colours, never magenta. Painterly semi-realistic World of Warcraft Classic style, richly detailed, 3/4 top-down view as used for a top-down RPG map, consistent soft lighting from the top-left, plain daylight colours, soft dark outline, chunky readable shapes. Dark fantasy: cruel, ritual supernatural horror, never cartoonish, wholly original. Nothing from our modern world.

Setting: BLOODHOOF, a tauren village of carved wooden lodges, hide yurts and tall totems behind a log palisade (tauren are huge horned bull-people), taken by demons under a long unnatural eclipse. The demons have grown into it: crimson growth through the wood, iron hooks and chains everywhere, and the village fires still burning.

Row 1 - THE WALLS: 1 Bloodhoof's great gate, two tall carved log doors shut fast, crimson growth woven through the timbers, iron hooks driven into them; 2 the same great gate blown open from outside, the timbers splintered inward and scorched black, twisted brass machine parts embedded in the wreck; 3 a straight section of log palisade, sharpened stakes, crimson growth bursting between the logs; 4 a palisade watchtower of logs and hide, its platform hung with chains and a torn tauren banner.

Row 2 - THE TOWN: 5 a tauren lodge of carved wood and painted hide, crimson growth pushing up through its roof; 6 a burnt-out tauren yurt, the frame charred, scraps of painted hide hanging; 7 a market stall of carved wood with a torn hide awning, iron hooks hanging over its empty counter; 8 an overturned market cart spilling baskets, pots and blankets.

Row 3 - THE CHIEFTAIN'S HALL: 9 the chieftain's great longhouse, very large and finely carved, its doors open on red firelight, demon iron banners of hooks and chains staked either side of the door; 10 a great carved wooden seat with kodo horns rising from its back, draped in chains and pale stitched hide, a ring of small fires burning round it; 11 a tall iron fire basket burning with a low dark red flame, stacked with old tauren carvings for fuel; 12 Bloodhoof's great totem, very tall and carved with many faces, split down its middle, a dull red light glowing out of the crack.

Row 4 - WHAT THE CAPTURE LEAVES: 13 a great siege engine of timber and brass burst apart from the inside, beams blown outward, cold pale-blue crystal shards scattered through the wreck; 14 a simple field cot under a plain grey tabard, a closed prayer book and a burnt-out candle laid on top; 15 a round iron seal plate set flush into cracked ground, a ring of heavy iron spikes hammered in round its rim, faint pale light in the seams; 16 a narrow split in the ground opening down into darkness, a rope ladder pegged at its lip.
```

Slices (`assets/tiles/mulgore/props/`):
- **The walls:** `bh_gate_shut`, `bh_gate_blown`, `bh_palisade`, `bh_watchtower`
- **The town:** `bh_grown_lodge`, `bh_burnt_yurt`, `bh_market_stall`, `bh_market_cart`
- **The chieftain's hall:** `bh_chieftain_hall`, `bh_horned_seat`, `bh_fire_basket`, `bh_split_totem`
- **What the capture leaves:** `bh_engine_wreck`, `bh_bertrands_cot`, `bh_seal_plate`, `bh_rift_split`

## SHEET BH2: the Hearth-Taker (MAGENTA KEY)

```
Generate ONE image, 1024x1024, a single creature sprite centred with a wide margin, on a flat pure #FF00FF magenta background everywhere. The creature is an enemy seen from a slight 3/4 top-down angle in an aggressive stance, never a calm portrait. No ground shadow, no ground plane, no text, no labels, and no magenta or pink anywhere in the art: the corruption is deep crimson, purple-red and bruise colours, never magenta. Painterly semi-realistic, World of Warcraft Classic art style, richly detailed, matching the attached references. Dark fantasy: cruel, ritual supernatural horror, never cartoonish, and wholly original. Show it through iron, chains, hooks, sewn hide, masks and crimson growth, never blood, wounds or gore.

THE HEARTH-TAKER, the demon that rules a captured tauren village from its chieftain's seat: huge and broad, hunched under a tall tauren chieftain's headdress of feathers and kodo horn that is far too ceremonial for it, a mantle of painted tauren hides and beads stitched together with iron wire, a pale iron mask with no face at all, embers glowing in its open chest like a hearth, one great hand holding a long iron poker hooked at the end, the other dragging a heavy chain hung with small carved tauren totems. It looks like it is pretending to be a chief.
```

Slice: `bh_boss_hearth_taker` (sheet `mulgore_bh2`).

## SHEET BK1: five keepsake icons (MAGENTA KEY)

One for each of the dead, in the Collection (`assets/icons/collection/`). Keepsakes, never gear.

```
Generate ONE image, 2560x512, a 5 columns x 1 row grid = 5 separate item icons, each cell 512x512, each item centred with a wide margin on a flat pure #FF00FF magenta background everywhere. No text, no labels, no frames, no borders, no grid lines, no shadow on the background, and no magenta or pink anywhere on the items. Painterly semi-realistic World of Warcraft Classic inventory icon style, richly detailed, soft lighting from the top-left, each item lying at a slight angle.

1 a thick bundle of folded letter pages wrapped in a square of oilskin, tied with string, the top page covered in careful handwriting, one corner folded over twice; 2 a well-worn brass spanner, its grip wrapped in leather, a small pale-blue crystal set in its head, polished bright from use; 3 a plain steel wristwatch with a cracked glass face and a worn leather strap, the hands stopped at half past three; 4 a small tauren carving knife with a bone handle beside a half-finished wooden kodo figure, only the head and front legs carved; 5 a small battered prayer book bound in grey leather, a silver sun symbol on its cover, a ribbon marker hanging out.
```

Slices (`assets/icons/collection/`): `col_keepsake_dannys_letter`, `col_keepsake_ottavins_spanner`,
`col_keepsake_sashas_watch`, `col_keepsake_hakans_knife`, `col_keepsake_bertrands_book`.
