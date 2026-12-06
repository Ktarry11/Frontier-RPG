> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The Shardcut: art prompts (CS22 and CS23)

Kyle, 29 Nov 2026: "I'd love this zone to be gorgeous blues, purples, basically a gemstone sky map", "For the chasm we
can do the gilded canopy trick but with crystals", and "there should be some difference between north an south, a hue
shift, gemstone difference, something to set them apart". Same sheet limits as `caelora_start_art_prompts.md`: **never
more than 30 props in a sheet; tile sheets are filled to 36.** Both sheets here are full.

**The two halves:**
- **The North Shardcut (9-13) is SAPPHIRE AND AQUAMARINE:** deep blues, ice blue, cyan, silver-white highlights.
- **The South Shardcut (13-17) is AMETHYST AND ROSE QUARTZ:** violets, purples, lilac and soft rose, gold highlights.
- **Low Hoist** at the corner, where the seam turns, mixes the two.

What it covers, and why:

- **CS22, 30 props.** The gorge's floor is drawn as layers of crystal spires far below, the way the Gilded Canopy's drop
  is drawn as layers of treetops (`tools/make_gemstone_backdrop.py`). It's made from the crystal props we have today,
  which sit on mossy rock bases, so the layers come out with moss and boulders in them. Rows 1 and 2 are clean gem
  formations, no bases, in both palettes, for those layers and for the ground. Row 3 is crystal trees in both palettes,
  and rows 4 and 5 are the quarry: what the cutting crews and the bandits use.
- **CS23, 36 tiles.** Today the Shardcut borrows Underdark and Caelora tiles; these are its own, 12 sapphire, 12
  amethyst and 12 shared quarry tiles.

**References to attach (at most three):** `assets/tiles/sky/props/sk_crystal_spire.png` (the crystal style),
`assets/tiles/underdark/materials/ud_crystal_floor_v.png` and `assets/tiles/underdark/materials/ud_seam_floor.png` (the
tile style).

Slicing: props with `python3 tools/slice_building_sheet.py caelora_cs22 SHEET.png` (rows 1 and 2 go to
`assets/tiles/caelora/gems/` as `cs_gem_*`, the rest to `assets/tiles/caelora/props/`), tiles with
`python3 tools/slice_tile_sheet.py caelora_cs23 SHEET.png`, all in the order listed. Then
`tools/make_gemstone_backdrop.py` picks up the gems on its own, and the two ground sheets in `tools/bake_ashenvale.py`
(SHARDCUT_SHEET, SHARDCUT_SOUTH_SHEET) swap to the new tiles.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS22 | 30 props: gem formations, crystal trees, the quarry | 2048x1707 | 6 x 5 (341) | magenta |
| CS23 | 36 tiles: sapphire, amethyst, the quarry | 2048x2048 | 6 x 6 (341) | none |

---------------------------------------------------------------------
## SHEET CS22: 30 PROPS, THE SHARDCUT (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate prop sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each prop is ONE single object, centred in its own cell with a wide margin, standing upright and seen from a slight 3/4 top-down angle like a top-down RPG map, its base at the bottom of the cell. No ground plane, no cast shadow on the background, no text, no labels, no grid lines, and no magenta or pink anywhere in the art (rose quartz is a soft pale rose, never magenta). Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references, lighting from the top-left. Glows are painted as opaque soft colour, never transparent.

Setting: THE SHARDCUT, on CAELORA, the Aetherians' floating continent above the clouds: an island split by a great gorge, the crystal seam that every anchor in Caelora was cut from running down its walls. A gemstone landscape. The NORTH half is SAPPHIRE and AQUAMARINE (deep blue, ice blue, cyan, silver-white highlights); the SOUTH half is AMETHYST and ROSE QUARTZ (violet, purple, lilac, soft rose, gold highlights).

IMPORTANT for rows 1 and 2: these are PURE GEM FORMATIONS growing straight up out of nothing: NO rock base, NO moss, NO soil, NO grass, NO roots, only crystal, so they can be layered into a deep chasm.

Props, row by row, left to right:
Row 1, SAPPHIRE AND AQUAMARINE FORMATIONS (no base): 1 a tall cluster of deep blue sapphire spires, three of them, the tallest twice the others. 2 a fan of slim ice-blue aquamarine needles spraying outward. 3 a single huge hexagonal sapphire pillar, faceted, with a cracked top. 4 a low wide bed of small cyan crystals, many points. 5 a leaning pair of aquamarine spires crossed like blades. 6 a round geode-like burst of blue crystals pointing every way.
Row 2, AMETHYST AND ROSE QUARTZ FORMATIONS (no base): 7 a tall cluster of deep violet amethyst spires, three of them, the tallest twice the others. 8 a fan of slim lilac crystal needles spraying outward. 9 a single huge hexagonal amethyst pillar, faceted, with a cracked top. 10 a low wide bed of small pale rose quartz crystals. 11 a leaning pair of amethyst spires crossed like blades. 12 a round burst of violet and rose crystals pointing every way.
Row 3, CRYSTAL TREES: 13 a slender tree with a pale silver trunk and a crown of hanging blue crystal leaves like icicles. 14 a crooked tree grown out of sapphire, its branches ending in blue crystal points. 15 a small aquamarine sapling of glassy blue leaves. 16 a slender tree with a pale trunk and a crown of hanging violet crystal leaves. 17 a crooked tree grown out of amethyst, branches ending in violet points. 18 a small rose quartz sapling of glassy pale rose leaves.
Row 4, THE QUARRY: 19 a crystal-cutting saw rig, a big round saw blade on a wooden-and-brass frame, a half-cut block of blue crystal in it. 20 a stack of cut crystal blocks, square-sawn, bound with rope. 21 a tall wooden lift tower with a pulley wheel and a hanging basket. 22 a heavy two-wheeled haul cart loaded with raw violet crystal. 23 a cutters' tool rack: picks, wedges, mallets and a chisel. 24 a stone assay table with scales and a lamp, a few crystal samples laid out.
Row 5, THE QUARRY AND THE BANDITS: 25 a bunkhouse shed of planks and canvas on stilts, crystal dust on its roof. 26 a crystal lantern on a post, a blue cut crystal glowing in a brass cage. 27 a rough bandit tent of stolen tarps with a crystal-chip pennant. 28 a pile of spoil: broken crystal and rock rubble, a snapped pick in it. 29 a toppled crane arm lying broken. 30 a Gnawer-chewed crystal boulder, round holes bored through it, edges dull and grey where the crystal was eaten.
```

Slices (`caelora_cs22`): `cs_gem_sapphire_spires`, `cs_gem_aquamarine_fan`, `cs_gem_sapphire_pillar`,
`cs_gem_cyan_bed`, `cs_gem_aquamarine_blades`, `cs_gem_blue_burst`; `cs_gem_amethyst_spires`, `cs_gem_lilac_fan`,
`cs_gem_amethyst_pillar`, `cs_gem_rose_bed`, `cs_gem_amethyst_blades`, `cs_gem_violet_burst`; `cs_crystal_tree_blue`,
`cs_sapphire_tree`, `cs_aquamarine_sapling`, `cs_crystal_tree_violet`, `cs_amethyst_tree`, `cs_rose_sapling`;
`cs_crystal_saw_frame`, `cs_cut_block_stack`, `cs_lift_tower`, `cs_crystal_haul_cart`, `cs_cutters_rack`,
`cs_assay_table`; `cs_stilt_bunkhouse`, `cs_cut_crystal_lantern`, `cs_bandit_tarp_tent`, `cs_spoil_pile`,
`cs_toppled_crane`, `cs_gnawed_crystal_boulder`.

---------------------------------------------------------------------
## SHEET CS23: 36 TILES, THE SHARDCUT (paste this whole block)

```
Generate ONE image, 2048x2048, a grid of 6 columns x 6 rows = 36 separate square ground textures, each cell 341x341, every texture filling its whole cell edge to edge with no border and no gap. Each is a SEAMLESS, TILEABLE ground texture seen from directly overhead (top-down), for a 2D RPG map: no perspective, no horizon, no single big object in the middle, even detail across the whole square so it repeats without visible seams. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. No text, no labels, no grid lines.

Setting: THE SHARDCUT, a crystal quarry gorge on a floating continent above the clouds. A gemstone landscape. The NORTH half is SAPPHIRE and AQUAMARINE (deep blue, ice blue, cyan, silver-white highlights); the SOUTH half is AMETHYST and ROSE QUARTZ (violet, purple, lilac, soft rose, gold highlights). Keep every tile readable as walkable ground: rich colour, but not so bright or busy that characters disappear on it.

Tiles, row by row, left to right:
Row 1, NORTH, SAPPHIRE: 1 short blue-grey grass with tiny cyan crystal buds scattered through it. 2 blue-white crystal dust over dark stone. 3 dark slate rock with thin glowing sapphire veins. 4 sapphire gravel, small blue faceted chips. 5 frosty blue moss on stone. 6 a bed of aquamarine crystal points, packed, for bright patches.
Row 2, NORTH, MORE: 7 pale blue flagstones, worn, for the haul road. 8 cracked blue stone paving with silver inlay, for the camp. 9 blue sand of ground crystal. 10 icy blue heather, low and wind-combed. 11 dark blue rock rubble with a few crystal shards. 12 a sapphire cliff face, layered blue crystal strata, for walls.
Row 3, SOUTH, AMETHYST: 13 lavender heather, low and wind-combed, with tiny violet crystal buds. 14 violet crystal dust over dark stone. 15 dark slate rock with thin glowing amethyst veins. 16 amethyst gravel, small violet faceted chips. 17 lilac moss on stone. 18 a bed of amethyst crystal points, packed, for bright patches.
Row 4, SOUTH, MORE: 19 pale violet flagstones, worn, for the haul road. 20 cracked violet stone paving with gold inlay, for the camp. 21 soft rose sand of ground rose quartz. 22 short purple-grey grass with rose quartz pebbles. 23 dark violet rock rubble with a few crystal shards. 24 an amethyst cliff face, layered violet crystal strata, for walls.
Row 5, THE QUARRY: 25 a sawn crystal floor, smooth cut faces in squares, blue and violet mixed. 26 quarry spoil, broken crystal and grey rock mixed. 27 wooden plank decking for bridges and lift platforms, dusted with crystal. 28 Gnawer-eaten crystal: dull grey crystal with round bored holes and pale chitin flakes. 29 a cut-face quarry wall, flat sawn rock with chisel marks and a crystal seam, for walls. 30 trodden dirt with crystal glitter, for paths.
Row 6, THE QUARRY AND THE GORGE: 31 a mixed blue-and-violet geode floor, the two colours swirling together, for Low Hoist where the seam turns. 32 polished crystal paving with a gold compass inlay, tileable, for the camp square. 33 dark wet rock at a pool's edge, glints of blue. 34 a shallow pool of glowing cyan water over crystal. 35 a shallow pool of glowing violet water over crystal. 36 the chasm's edge rock, dark crystal-veined stone crumbling away, for the rims.
```

Slices (`caelora_cs23`, to `assets/tiles/caelora/ground/`): `cs_sapphire_grass`, `cs_sapphire_dust`, `cs_sapphire_veins`,
`cs_sapphire_gravel`, `cs_frost_moss`, `cs_aquamarine_bed`; `cs_blue_flagstones`, `cs_blue_silver_paving`, `cs_blue_sand`,
`cs_ice_heather`, `cs_blue_rubble`, `cs_wall_sapphire`; `cs_lavender_heather`, `cs_amethyst_dust`, `cs_amethyst_veins`,
`cs_amethyst_gravel`, `cs_lilac_moss`, `cs_amethyst_bed`; `cs_violet_flagstones`, `cs_violet_gold_paving`,
`cs_rose_sand`, `cs_rose_pebble_grass`, `cs_violet_rubble`, `cs_wall_amethyst`; `cs_sawn_crystal_floor`,
`cs_quarry_spoil`, `cs_crystal_decking`, `cs_gnawed_crystal`, `cs_wall_cut_face`, `cs_glitter_path`;
`cs_mixed_geode_floor`, `cs_compass_crystal_paving`, `cs_wet_blue_rock`, `cs_cyan_pool`, `cs_violet_pool`,
`cs_chasm_edge_rock`.


---------------------------------------------------------------------
## SHEET CS24: 36 CREATURES, THE SHARDCUT (paste this whole block)

Everything on the Shardcut that wears borrowed art today (`tools/build_shardcut_content.py`): the elementals the cutting
woke, the Splitstone crews, the golems, the six rares and the two cave bosses. **Not drawn again:** the Gnawers and the
crystal mites (CS13's family look, which the Dullmaw and the Seam-Eater follow).

**References to attach (at most three):** `assets/creatures/cs_salvage_brute.png`, `assets/creatures/cs_gnawer_climber.png`
and `assets/creatures/cs_shard_elemental_dim.png`.

Slicing: `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_cs24 --stage`, then rerun
`tools/build_shardcut_content.py` so the sprite rules pick up the new art.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS24 | 36 creatures: the Shardcut and its caves | 2048x2048 | 6 x 6 (341) | magenta |

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art (use violet and lilac, never pink). Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears, no wildlife.

Setting: THE SHARDCUT, on CAELORA, the AETHERIANS' floating continent above the clouds: a long island split by a deep gorge, its walls a great seam of crystal that every anchor in the sky was cut from. Quarry country: lifts, cranes, saws and spoil heaps. The north is sapphire and aquamarine, the south amethyst and violet. The crystal is going grey from inside where something eats its light. The Aetherians are tall and elegant, with pale blue-grey or bronze skin, softly glowing eyes and small natural crystal growths.

THE SPLITSTONE CREWS (numbers 7 to 10, 12, 13, 15, 16, 18 to 20, 26, 31, 32, 35) are quarry workers turned bandits, Aetherian men and women: dusty work leathers and canvas, rag masks over the mouth against crystal dust, picks, hammers, chisels and pry bars for weapons, stolen crystal offcuts tied at the belt, a jagged split-stone mark daubed on their gear.

Creatures, row by row, left to right:
Row 1, WHAT THE CUTTING WOKE (north, blue): 1 a LOOSE SHARDLING, a small drifting cluster of sapphire splinters held together by a ringing blue glow. 2 a LEDGE SHARD ELEMENTAL, a hulking figure of cut sapphire blocks, straight saw marks across its body, cracks along the cutting lines. 3 a WOKEN CUTTING, a slim blade-edged figure of freshly cut aquamarine, sharp all over, angry. 4 a SPOIL ELEMENTAL, a heavy lumbering figure of grey waste rock and crystal rubble, old bright crystal glinting deep inside. 5 a HEAP DUST DEVIL, a whirling column of glittering blue crystal grit with a vague face in the spin. 6 a SLAGGED CRYSTAL GOLEM, a golem of failed crystal blocks fused together, cloudy and flawed, glowing seams where they melted.
Row 2, THE CREWS ON THE ROAD: 7 a SPLITSTONE SCAB, a wiry crewman with a short pick and a sack of offcuts, crouched to run. 8 a SPLITSTONE CART-ROBBER, a masked crewwoman with a long knife, coil of cut cart-trace over her shoulder. 9 a SPLITSTONE BRUISER, a big crewman with a quarry hammer and a leather apron, shoulders like a crane. 10 a SPLITSTONE LOOKOUT, a lean crewman with a sling and a signal mirror, whistle on a cord. 11 a RUNAWAY HAULING GOLEM, a squat blue-crystal hauling golem with a broken harness and a cart-chain dragging behind it. 12 a SPLITSTONE TUNNELER, a stooped crewman in a leather cap with a candle stub on it, short pick, covered in mine dust.
Row 3, THE OLD WORKINGS AND THE SOUTH RIM: 13 a SPLITSTONE LAMP-MAN, a crewman holding up a flaring oil lamp and a flask of lamp oil, ready to throw. 14 a FLOODED SHARDLING, a dripping cluster of pale blue crystal shards, water running off it, cold mist round it. 15 a SPLITSTONE SENTRY, a crewwoman with a long pick-haft held like a spear and a signal mirror on her chest. 16 a TURNED CUTTER, an older cutter in a stained foreman's coat with a heavy chisel, a bitter face. 17 an ABANDONED SAW CONSTRUCT, an old brass-and-crystal cutting saw risen on four legs, a big circular crystal blade spinning. 18 a SPLITSTONE CUTTER, a strong crewman with a cutter's pick and violet crystal dust on his arms.
Row 4, THE CAMP AND THE BRIGHTVEIN (south, violet): 19 a SPLITSTONE FENCE, a sly well-fed crewman in a better coat, purse at the belt, a glowing charged violet shard in his hand. 20 a SPLITSTONE ENFORCER, a scarred crewwoman with a maul and a whip, a hard face. 21 a BOUND CRYSTAL GOLEM, an amethyst golem bound in heavy iron chains and shackles, straining against them. 22 a BRIGHTVEIN BURROWER, a large burrowing creature with pale grey-violet chitin like old bone, no eyes, a round grinding mouth glowing faint blue, digging claws, crystal dust caked in its joints. 23 a DULLED CRYSTAL ELEMENTAL, a crystal elemental gone grey and dull, the last violet light flickering at its core. 24 a FALLEN ANCHOR-STONE, a massive ancient carved crystal anchor-stone on stumpy rock legs, old cutter's marks on it, chain stubs hanging off.
Row 5, HOISTFALL AND THE SEAM HEART: 25 a HOISTFALL SHARD WRAITH, a thin icy figure of frost-covered violet facets riding a cold wind. 26 a SPLITSTONE WRECKER, a crewman with a wrecking bar and a rope-knife, cut bridge rope in his fist. 27 a GEODE GUARDIAN, a figure like a split-open geode, rough grey outside and lined with glittering amethyst points inside, fists of crystal. 28 a GREYING SHARDLING, a cluster of crystal shards half grey and half faintly glowing, its light failing. 29 OLD GLINT, a huge mother crystal mite, armoured in glittering blue crystal, a brood of tiny mites clinging to her back. 30 THE SPOIL KING, a towering heap of waste rock and old crystal with a crown of jagged bright crystal points, rubble pouring off it.
Row 6, RARES AND BOSSES: 31 HAULBREAKER SEFTON MARROW, a broad Aetherian road-gang boss in a toll-taker's coat, a heavy iron bar in his hands, stolen waybills stuffed in his belt. 32 TWO-TON BRISCA, an enormous Aetherian crew boss woman with a two-handed quarry hammer, arms like hawsers, a grin. 33 THE DULLMAW, a big Gnawer of pale grey-violet chitin, no eyes, a huge round mouth ringed with teeth, the crystal round its mouth gone grey and dull. 34 THE FALLING STONE, a colossal falling anchor-stone of ancient violet crystal, cracked and tumbling, wind streaming off it. 35 "CROWBAR" DUNN, a hard ex-foreman Aetherian man in a long quarry coat, soaked to the knees, a great iron crowbar over his shoulder, a lamp on his belt. 36 THE SEAM-EATER, a colossal Gnawer as wide as a cave, pale grey-violet chitin, no eyes, rows of round grinding mouths drinking blue and violet light out of the crystal round it, the crystal going grey where it touches.
```

Slices (creature ids, `caelora_cs24`): `sc_loose_shardling`, `sc_ledge_elemental`, `sc_woken_cutting`, `sc_spoil_elemental`, `sc_heap_dust_devil`, `sc_slagged_golem`, `sc_splitstone_scab`, `sc_cart_robber`, `sc_splitstone_bruiser`, `sc_splitstone_lookout`, `sc_runaway_golem`, `sc_splitstone_tunneler`, `sc_lamp_man`, `sc_flooded_shardling`, `sc_splitstone_sentry`, `sc_turned_cutter`, `sc_saw_construct`, `sc_splitstone_cutter`, `sc_splitstone_fence`, `sc_splitstone_enforcer`, `sc_bound_golem`, `sc_brightvein_burrower`, `sc_dulled_elemental`, `sc_fallen_anchor_stone`, `sc_shard_wraith`, `sc_splitstone_wrecker`, `sc_geode_guardian`, `sc_greying_shardling`, `sc_rare_old_glint`, `sc_rare_spoil_king`, `sc_rare_sefton_marrow`, `sc_rare_two_ton_brisca`, `sc_rare_dullmaw`, `sc_rare_falling_stone`, `sc_boss_crowbar_dunn`, `sc_boss_seam_eater`.

---------------------------------------------------------------------
## SHEET CB5: 8 COMBAT BACKGROUNDS, THE SHARDCUT (paste this whole block)

Today every Shardcut fight borrows the crystal set. These are its own: both halves, the two most-fought subzones on
each, and both caves. The Spoil Heaps fight on the North's backdrop and Hoistfall on the South's.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CB5 | 8 combat backgrounds: the Shardcut | 2816x768 | 4 x 2 (704x384) | none |

```
Generate ONE image, 2816x768, a grid of 4 columns x 2 rows = 8 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Setting: THE SHARDCUT, on CAELORA, the Aetherians' floating continent above the clouds: a long island split end to end by a deep gorge, its walls a great seam of crystal that every anchor in the sky was cut from. Quarry country of lifts, cranes, saws and spoil heaps. The NORTH half is SAPPHIRE and AQUAMARINE (deep blue, ice blue, cyan, silver-white); the SOUTH half is AMETHYST and VIOLET (purple, lilac, soft rose, gold). Far below the gorge's edge, layers of crystal spires fade down into blue or violet haze.

Backdrops, row by row, left to right:
Row 1, THE NORTH (blue): 1 A RIM OVER A CRYSTAL GORGE: blue-grey grass with cyan crystal buds, the edge of a vast gorge dropping away to one side into layers of sapphire spires far below, a wooden lift tower with a pulley at its lip, a rope bridge across to the far wall. 2 WORKED QUARRY LEDGES: a broad ledge cut into a sapphire cliff face, square-sawn blocks and saw marks in the wall, a crystal-cutting saw rig, stacked cut blocks, the gorge falling away past the edge. 3 A ROBBED HAUL ROAD: a rutted stone road along the gorge's rim, an overturned cart with spilled blue crystal blocks, a ragged bandit tarp in the rocks, lantern posts in the distance. 4 AN ABANDONED MINE LEVEL: a square-cut mine gallery with old timber props and rusted rails, a broken haul cart, a dark flooded section at one side with still cyan water, a single hanging lamp.
Row 2, THE SOUTH (violet): 5 A VIOLET RIM: lavender heather and amethyst gravel, the gorge's edge dropping away into layers of violet spires, an empty wooden lookout tower with a signal mirror, a torn banner on a pole. 6 A BANDIT CAMP IN OLD CUTTING SHEDS: plank-and-canvas sheds on stilts, stolen crates of violet crystal, a camp kettle over a fire, crude tarps and a split-stone mark daubed on a wall, a chained crystal golem's empty shackles. 7 A RICH CRYSTAL SEAM UNDER ATTACK: a towering wall of glowing amethyst seam, half of it gone dull and grey, round burrow holes bored into its base, chewed grey crystal on the ground. 8 THE HEART OF A CRYSTAL SEAM: a vast natural cavern lined with violet and blue crystal points, a geode chamber, the crystal going grey in a great ring round a dark, chewed pit at the centre.
```

Slices: `cb_north_shardcut`, `cb_cutting_ledges`, `cb_haul_road`, `cb_old_workings`; `cb_south_shardcut`,
`cb_splitstone_camp`, `cb_brightvein`, `cb_seam_heart`.

Wiring after slicing (`world/combat_backgrounds.py`): the North Shardcut (and the Spoil Heaps), the South Shardcut (and
Hoistfall) and the two caves swap from the crystal set to these; the Cutting Ledges, the Haul Road, the Splitstone Camp
and the Brightvein go in as subzone backdrops. Low Hoist is a town and has no fights.
