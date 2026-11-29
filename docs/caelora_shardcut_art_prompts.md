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
