# Callboard art: board sprites and item icons (2 images)

Status: PROPOSED 3 Dec 2026. Kyle: "we can have the callboard in some spots so we can keep variety....same notice, yes.
Shall we get callboard sprites and item icons?"

Sixteen towns have a board. Every board shows the same notices, but each one looks like its own people built it.
Until a town's sprite arrives it stands as the Talrendis notice board (`assets/buildings/tl_notice_board.png`), and
`tools/build_callboard.py` picks the new one up on its own once it's sliced (`BOARD_ART`).

Send the attached reference with sheet A: `assets/buildings/tl_notice_board.png`, plus two or three town buildings
from the sheets the boards will stand beside (an Orgrimmar hut, an Undercity building, an Aurelion building).

---------------------------------------------------------------------
## SHEET A: 16 callboards and their props (4 x 4)

Save as `tools/icon_sheets/callboard_props.png`.

```
Generate ONE sprite sheet image, 2048x2048, a 4 columns x 4 rows grid = 16 separate prop sprites (each cell 512x512). Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single prop, centred in its own cell with a wide margin, not touching or overlapping its neighbours or the image edge. Match the attached reference props and buildings in style, camera angle, palette, outline and level of detail, at PROP scale: these stand in the same towns as those buildings. Painterly semi-realistic WoW Classic style, strong readable silhouette, soft dark outline, chunky simple shapes that stay legible at small size, soft lighting from the top-left. No ground, no dirt patch, no grass, no cast shadow, no people, no text, no letters, no numbers, no grid lines, no frames or borders. Any paper shows only faint scribbles or abstract lines, never readable writing. Never use magenta or pink anywhere on the props themselves.

Camera: isometric three-quarter view elevated about 45 degrees, every prop turned the same way (front toward the lower-right), the same as the reference.

Every callboard is the same idea built by different people: a wide notice board a little taller than a person, its face covered in pinned paper notices of different sizes, with a small roof or hood over the top so the rain doesn't get at them. Keep them all about the same size so they read as the same thing. Each one is clearly its own culture.

Row by row, left to right.

Row 1:
1. ORC CALLBOARD: rough dark timber planks lashed with rope on two thick posts, a spiked iron roof edge, a red cloth banner hanging down one side, a boar tusk nailed at each top corner.
2. FORSAKEN CALLBOARD: a gothic black iron frame with pointed arches and purple trim, a slate roof, a small green lantern hanging from one corner, notices pinned with iron nails.
3. AETHERIAN CALLBOARD: a slender board of white marble edged in pale gold, a curved gold canopy, a small floating blue crystal glowing above the canopy, notices held by thin silver clips.
4. DRUID CALLBOARD: a board grown from a living tree, two trunks curving up and meeting in a leafy arch, notices pinned with thorns, small glowing green moths resting on it.

Row 2:
5. FURBOLG CALLBOARD: a board of rough split logs between two carved totem poles with bear faces, knotted cords hanging off the frame, feathers and beads tied to the cords.
6. DWARF CALLBOARD: a heavy board of dark iron plates bolted to a stone frame, a little slate roof with a brass lantern, notices held under iron strips.
7. GOBLIN CALLBOARD: a board patched together from scrap metal sheets and riveted brass, a pipe running up one side ending in a small whistle, a crooked tin roof, a little gear stuck on the top.
8. LIQUIDATOR CALLBOARD: a board of weathered grey planks behind a short quarantine fence, beaked plague masks hanging on hooks along the bottom, a yellow-green warning lamp on top, small bone wards tied to the fence.

Row 3:
9. ARGENT CALLBOARD: a board of white stone and pale timber with a gold sun disc on its peak, a white and gold cloth hanging down each side, a small candle shelf along the bottom.
10. FRONTIER CALLBOARD: a sturdy plain timber board with frost on its roof and icicles on the edge, a wooden bucket of nails hanging off one post, a militia shield nailed to the top.
11. LASTLIGHT CALLBOARD: a pale weathered stone board with three small glass lamps hanging from a bar along its top, glowing warm gold, ivy-free and a little cracked.
12. WARDEN CALLBOARD: a board of pale stone set between two short iron posts, a length of heavy anchor chain draped across its top, a small anchor-shaped iron sign on the peak.

Row 4:
13. WRECK CALLBOARD: a ship's hatch cover propped up on two broken spars, notices pinned all over it, a coil of rope and a small ship's lantern hanging off one spar.
14. FIELD CALLBOARD (the portable one a player sets down): a small folding wooden A-frame board, waist high, notices pinned on its front, a little lantern hanging from the top and brass hinges, light enough to carry.
15. QUARTERMASTER'S COUNTER: a small trading counter of dark wood with a brass balance scale on top, a little stack of stamped tin tokens on one pan, a strongbox under the counter.
16. ORDER CRATES: two wooden crates and a sack stacked together, each crate with a paper order tag tied on with string, ready for collection beside a board.
```

Slice order (`assets/buildings/`), left to right, top to bottom:

| row | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | cb_board_orc | cb_board_forsaken | cb_board_aetherian | cb_board_druid |
| 2 | cb_board_furbolg | cb_board_dwarf | cb_board_goblin | cb_board_liquidator |
| 3 | cb_board_argent | cb_board_frontier | cb_board_lastlight | cb_board_warden |
| 4 | cb_board_wreck | cb_board_field | cb_quartermaster_counter | cb_order_crates |

Where they stand: Orgrimmar (orc), Undercity and the Bulwark (forsaken), Aurelion and Halcyon Rest (aetherian), Moonglade
(druid), Timbermaw Hold (furbolg), Cinderwharf and Onyxhollow (dwarf), Talrendis Landing (goblin), Ariden's Watch
(liquidator), Light's Hope Chapel (argent), the Pale Watch (frontier), Lastlight (lastlight), Keelstone (warden), the
Dawnspear Wreck (wreck). The field board is the mini callboard set down in the open world; the counter stands beside
each Callboard Quartermaster; the crates sit next to a board.

---------------------------------------------------------------------
## SHEET B: 48 callboard icons (8 x 6)

Save as `tools/icon_sheets/callboard_icons.png`. Row 1 is the callboard's own icons; rows 2 to 6 are the 54 things
the Open World notices ask you to bring back. Where several of those are the same kind of thing, they share one icon
and I hue-shift it when I slice (noted after each line).

```
Generate ONE sprite sheet image, 1536x1024, an 8 columns x 6 rows grid = 48 separate inventory item icons (each cell 192x170). Flat pure #FF00FF magenta background everywhere. Each icon is ONE single small object, centred in its own cell with a wide margin, not touching or overlapping its neighbours or the image edge. Painterly semi-realistic WoW Classic inventory-icon style: strong readable silhouette, soft dark outline, chunky simple shapes, consistent soft lighting from the top-left, seen from a slight 3/4 angle as a single item lying on its own (no hand, no bag, no ground, no cast shadow, no text, no letters, no numbers, no labels, no grid lines, no frames or borders). Any paper or parchment shows only faint squiggles or abstract lines, never readable writing. Natural, slightly weathered colours. Avoid magenta or pink inside any icon.

Row by row, left to right:

Row 1 (the callboard):
1. a stamped tin token with a notched rim and a pin-and-paper symbol pressed into its face, warm from handling
2. a small folding wooden A-frame notice board, folded flat with a carrying strap and brass hinges
3. a wooden crate tied with rope with a big paper order tag hanging off it
4. a small brass hourglass with pale blue sand, the sand running upward
5. a folded map with a red pin stuck through it
6. a smith's hammer crossed with a needle and thread
7. a small miner's pick crossed with a sprig of herbs
8. a round shield with a skull painted on it and a crack across it

Row 2 (jars, vials and lights):
9. a small corked glass vial of glowing green liquid
10. a squat lead-lined jar with a little glass window in its lid, sickly yellow-green glow inside
11. a wax-sealed clay jar with thick paste visible at the rim
12. a small corked glass vial of fine grey dust
13. a stoppered glass jar holding a drifting grey wisp of smoke
14. a glass sphere with a tiny thundercloud and a spark of lightning trapped inside
15. a small glowing mote of soft white light, like a firefly made of light
16. a small tin with its lid off and a glowing coal inside

Row 3 (stones and crystals):
17. a smooth rounded blue pebble with faint ripples of light on it
18. a cloudy splinter of crystal with a fine pattern scratched into it
19. a long thin crystal cut to a perfect point, pale blue
20. a clear glass-like splinter with a single raindrop frozen inside it
21. a jagged shard of black volcanic glass with a red glow deep inside
22. a knuckle of glassy orange slag, bright at its centre
23. a fist-sized lump of violet crystal, faceted, faintly glowing
24. a palm-sized crystal held in a small brass cage

Row 4 (scales, hides and treasures):
25. a single thick plate of reptile scale, dark grey, rough on top
26. a rolled animal hide tied with a leather cord
27. a single large pearl, dark with a faint sheen
28. a green-crusted brass ship's fitting with a barnacle or two on it
29. a heavy old brass gear, every tooth sharp
30. a tarnished silver brooch in an old elegant style, crusted with salt
31. a small sac of amber resin, glossy and sticky
32. a soft round mushroom cap glowing pale gold

Row 5 (letters and trinkets):
33. a folded letter sealed with red wax stamped with a flame
34. a folded letter covered in cramped faint scribbles, sealed with black wax
35. a slim sealed brass message tube with end caps
36. a curl of thin grey ash with a few glowing orange marks on it
37. a tarnished silver leaf-shaped pin
38. a string of knuckle bones around a lump of glowing green stone
39. a short iron branding iron with a sigil on its end glowing faintly green
40. a small finger bone wrapped neatly in a strip of clean linen

Row 6 (the rest):
41. a shard of dark grey bone, cold and jagged
42. a curled black horn with green light deep in its grain
43. a small cloth pouch of green-black ash, tied at the neck
44. a tight spool of grey silk thread
45. a scrap of grey lace you can almost see through
46. a short length of seasoned oak plank with a stamped mark on it
47. a tiny grey seed with a green tip, lying on its own
48. a small bundle of paper order slips tied with string
```

What each icon becomes (I hue-shift where marked):

| # | icon | used for |
|---|---|---|
| 1 | callboard_mark | the Callboard Mark (replaces the tinted placeholder) |
| 2 | mini_callboard | the mini callboard item |
| 3 | cb_bundle | bundles on the board |
| 4 | cb_tab_timewalk | the Timewalking tab |
| 5-8 | cb_tab_world, cb_tab_craft, cb_tab_gather, cb_tab_heroic | the board's tabs |
| 9 | vial_green | Sealed Fel Ichor; Sealed Fel Sample (darker) |
| 10 | lead_jar | Sealed Glowsac; Sealed Ooze Sample (grey) |
| 11 | sealed_jar | Sealed Cauldron Reagent; Sealed Fungal Sample (pale); Sealed Plague Sample (grey-green) |
| 12 | vial_dust | Vial of Plague-Dust |
| 13 | wisp_jar | Grey Wisp in a Glass |
| 14 | storm_cell | Storm Cell |
| 15 | mote | Mote of Wisp-Light; Anchorlight Mote (gold) |
| 16 | ember_tin | Living Ember; Old Forge Cinder (dimmer) |
| 17 | songstone | Songstone |
| 18 | ward_crystal | Spent Ward-Crystal |
| 19 | cut_crystal | Ascendancy Cut Crystal |
| 20 | time_shard | Time-Shard |
| 21 | vent_glass | Vent Glass |
| 22 | forge_slag | Bright Forge Slag |
| 23 | arcane_core | Humming Arcane Core |
| 24 | drone_core | Drone Core |
| 25 | scale | Ash-Dark Scale; Fireproof Scale (red); Seep-Proof Scale (pale grey); Azure Scale (blue) |
| 26 | hide | Lakeshore Hide (green); Plagued Hide (grey); Ash-Proof Pelt (dark); Clean Western Pelt (russet) |
| 27 | pearl | Black Pearl; Storm Pearl (blue-white) |
| 28 | brass_fitting | Wreck Brass Fitting; Barnacled Brass Fitting |
| 29 | gear | Fourth Anchor Gearing |
| 30 | highborne_silver | Drowned Highborne Silver |
| 31 | resin_sac | Hive Resin Sac |
| 32 | lantern_cap | Lantern Cap |
| 33 | scarlet_letter | Sealed Scarlet Orders; Scarlet Sealed Letter |
| 34 | cipher_letter | Shadow Council Letter |
| 35 | brass_tube | Column Orders |
| 36 | cinder_script | Scrap of Cinder-Script |
| 37 | ranger_badge | Tarnished Ranger Badge |
| 38 | bone_charm | Grosh'gok Charm |
| 39 | fel_brand | Haldarr Fel Brand |
| 40 | finger_bone | Finger Bone |
| 41 | bone_shard | Plague Bone Shard |
| 42 | jadefire_horn | Jadefire Horn |
| 43 | ash_pouch | Fel-Scorched Ash |
| 44 | silk_spool | Spool of Crypt Silk |
| 45 | phantom_lace | Scrap of Phantom Lace |
| 46 | plank | Seasoned Plank |
| 47 | living_seed | Living Seed |
| 48 | order_slips | the journal's Dailies tab, and crafting and gathering orders |

Slices go to `assets/icons/items/callboard/` (the item icons) and `assets/icons/ui/` (row 1).
