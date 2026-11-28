# The Caelora start route: art prompts (eleven sheets)

Kyle, 28 Nov 2026: "Try to cover art for all the zones at once", "Only based on what we don't have", "a cave is a cave",
"Go for at least 10 prompts of what you need. So we can get more houses or props for the 1-24 plan." Sheet limits:
**never more than 30 props, 24 buildings or 36 creatures in a sheet; tile sheets are filled to 36.** One pack for all
five maps of the Aetherian start route (`claude/white_expanse_brief.md`): **the White Expanse** (1-6), **the Shattered
Reaches** (6-11), **the Gilded Canopy** (10-16), **the Lenswold** (15-20) and **the Crownlands** (18-24).

**What we don't draw again:** cave ground (the caves use `cistern`, `hollow_geode`, `caves`, `damp_dungeons`,
`worldtree` roots and `sepulcher`), the existing sky ground (`assets/tiles/sky/ground`), and creatures we already own
(cloud rays, gust sprites, golden stags, sky hares, sky eels, rift crawlers, crystal shardlings and elementals, moss
tortoises, harpies, wraiths, spectres, rot treants, spiders, book flocks, the Ascendancy army). Recolours cover near
misses (the Chaff-King rare from `scarecrow_golem`). **No waterfall sprites** anywhere.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS1 | 36 outdoor ground and wall tiles | 2048x2048 | 6 x 6 (341) | none |
| CS2 | 36 town and interior tiles | 2048x2048 | 6 x 6 (341) | none |
| CS3 | 30 props: the White Expanse | 2048x1707 | 6 x 5 (341) | magenta |
| CS4 | 30 props: the Shattered Reaches | 2048x1707 | 6 x 5 (341) | magenta |
| CS5 | 30 props: the Gilded Canopy | 2048x1707 | 6 x 5 (341) | magenta |
| CS6 | 30 props: the Lenswold and the Crownlands | 2048x1707 | 6 x 5 (341) | magenta |
| CS7 | 30 town and cave props | 2048x1707 | 6 x 5 (341) | magenta |
| CS8 | 24 buildings: Halcyon Reach and the White Expanse | 2048x3072 | 4 x 6 (512) | magenta |
| CS9 | 24 buildings: the Reaches, the Canopy, the Lenswold, the Crownlands | 2048x3072 | 4 x 6 (512) | magenta |
| CS10 | 36 creatures: new kinds, rares and bosses | 2048x2048 | 6 x 6 (341) | magenta |
| CS11 | 36 creatures: more kinds for every zone | 2048x2048 | 6 x 6 (341) | magenta |

**References to attach (at most three):** tiles `assets/tiles/sky/ground/sk_spring_grass.png` and
`assets/tiles/sky/ground/sk_white_stone.png`; props `assets/tiles/sky/props/sk_ancient_arch.png` and
`assets/buildings/ae_fountain.png`; buildings `assets/buildings/ae_house_small.png` and
`assets/buildings/ae_trainers_hall.png`; creatures `assets/creatures/ae_crystal_golem.png` and
`assets/creatures/crystal_shardling_1.png`.

Slicing: tiles with `python3 tools/slice_tile_sheet.py caelora_csN SHEET.png` (sets added as sheets land), props and
buildings with `python3 tools/slice_building_sheet.py caelora_csN SHEET.png`, creatures with
`PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_csN --stage`, in the order listed.

---------------------------------------------------------------------
## SHEET CS1: 36 OUTDOOR GROUND AND WALL TILES (paste this whole block)

```
Generate ONE image, 2048x2048, a 6 columns x 6 rows grid = 36 separate SQUARE TILES, each about 341x341, each one filling its whole cell edge to edge. Every tile must be SEAMLESSLY TILEABLE on all four sides: anything crossing an edge continues exactly on the opposite edge. A thin dark gutter between tiles. Rows 1 to 5 are GROUND seen from directly above; row 6 holds four WALL faces seen straight on plus two ground tiles. No objects standing up, no shadows of objects, no characters, no text, no labels. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references, even lighting with no baked vignette or border.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: white marble, ivory and gold, blue crystal in the earth, golden grass, a sea of cloud under a bright sun.

Tiles, row by row, left to right:
Row 1, THE WELLSTONE AND THE BREAK: 1 WELLSTONE WATER, glowing pale blue, very clear, light rippling up from below. 2 a DIMMING wellstone pool, the water gone cloudy grey-blue, its glow faint and patchy. 3 FISSURED EARTH where an island is splitting: golden-brown earth broken by dark cracks, white cloud visible far below through the widest. 4 an OLD BRIDGE DECK of great marble slabs with gold inlay, rust-stained and pitted. 5 LOW CLOUD lying flat over stone like thick ground mist, stone faintly showing through. 6 a CRYSTAL CANAL bed, shallow clear turquoise water over white tile with thin gold edging.
Row 2, THE WHITE EXPANSE: 7 golden meadow grass with small blue crystal shards poking through. 8 tilled golden-brown field earth in neat furrows with young pale-gold sprouts. 9 white terrace paving of ivory slabs with thin gold seams, worn smooth. 10 a pale cart track worn through golden grass. 11 a shallow clear stream over white pebbles. 12 a flower meadow of tiny white and blue flowers in pale gold grass.
Row 3, THE SHATTERED REACHES: 13 storm-flattened grey-green grass with loose stones. 14 a trampled emergency camp floor of mud, grass and scattered planks. 15 rain-dark grey stone with shallow puddles. 16 cracked ivory paving with grass in the cracks and gold flecks. 17 rubble of broken white marble and gold-inlay fragments. 18 lightning-scorched stone, black streaks across pale rock.
Row 4, THE GILDED CANOPY: 19 a thick forest floor of fallen golden leaves. 20 soft emerald moss with tiny gold flowers. 21 a walkway of pale fitted planks with gold nails. 22 a glowing turquoise forest pool. 23 golden petals scattered over honey-amber earth. 24 SICK leaf litter, the gold leaves gone grey-brown and dull.
Row 5, THE LENSWOLD AND THE CROWNLANDS: 25 a GEOMETRIC GARDEN of clipped pale-green turf in squares divided by thin white stone lines. 26 a LIBRARY MOSAIC of worn deep-blue and gold tiles in a star pattern. 27 polished white marble with silver star inlays. 28 deep blue stone paving with thin cyan crystal lines. 29 rich long golden grassland of the heartlands. 30 a white-stone avenue of large slabs with gold edging.
Row 6, WALLS AND THE LAST GROUND: 31 WALL: white marble blocks with a gold band, seen straight on. 32 WALL: cracked white marble with green vines climbing it. 33 WALL: deep blue and silver college stonework with fine cyan rune lines. 34 WALL: living golden bark, the side of a colossal tree. 35 a sun-temple court of gold-veined white marble. 36 a garrison yard of packed pale sand and stone.
```

Slices (`caelora_cs1`): `cs_wellstone_water`, `cs_wellstone_dim`, `cs_fissure_earth`, `cs_old_bridge_deck`,
`cs_low_cloud`, `cs_crystal_canal`; `cs_crystal_grass`, `cs_sprout_furrows`, `cs_terrace_paving`, `cs_cart_track`,
`cs_pebble_stream`, `cs_flower_meadow`; `cs_storm_grass`, `cs_camp_floor`, `cs_wet_stone`, `cs_paving_cracked`,
`cs_marble_rubble`, `cs_scorched_stone`; `cs_gold_leaf_floor`, `cs_emerald_moss`, `cs_plank_walk`, `cs_turquoise_pool`,
`cs_petal_earth`, `cs_sick_leaves`; `cs_geometric_turf`, `cs_library_mosaic`, `cs_star_marble`, `cs_blue_rune_paving`,
`cs_gold_grassland`, `cs_white_avenue`; `cs_wall_marble_gold`, `cs_wall_marble_vines`, `cs_wall_college`,
`cs_wall_gold_bark`, `cs_sun_court`, `cs_garrison_yard`.

---------------------------------------------------------------------
## SHEET CS2: 36 TOWN AND INTERIOR TILES (paste this whole block)

```
Generate ONE image, 2048x2048, a 6 columns x 6 rows grid = 36 separate SQUARE TILES, each about 341x341, each one filling its whole cell edge to edge. Every tile must be SEAMLESSLY TILEABLE on all four sides: anything crossing an edge continues exactly on the opposite edge. A thin dark gutter between tiles. Rows 1 to 4 are FLOORS seen from directly above; rows 5 and 6 are WALL faces seen straight on. No objects standing up, no furniture, no shadows of objects, no characters, no text, no labels. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references, even lighting with no baked vignette or border.

Setting: the towns and building interiors of CAELORA, the AETHERIANS' floating continent: white marble, ivory, pale gold, blue crystal. Two scholar houses take in Earth people: THE HOUSE OF OPEN HANDS (warm, green and gold) and THE HOUSE OF THE QUIET LENS (cool, silver and blue).

Tiles, row by row, left to right:
Row 1, TOWN SQUARES: 1 a town plaza of white and pale gold cobbles in a gentle fan pattern. 2 a market square of large ivory flags with thin blue crystal joints. 3 a path of stepping stones set in short golden grass. 4 white gravel garden path, fine and raked. 5 a flowerbed of mixed gold, white and blue flowers, dense. 6 a mossy courtyard of old ivory flags, softened with age.
Row 2, INTERIOR FLOORS: 7 an inn floor of warm honey-coloured planks with gold nails. 8 polished white marble floor with a thin gold grid. 9 THE OPEN HANDS floor: warm cream stone with a repeating green and gold leaf border pattern. 10 THE QUIET LENS floor: cool pale blue stone with fine silver circles. 11 a patchwork floor of many different rugs laid edge to edge, mismatched colours and weaves, an Earthborn bunkhouse. 12 a kitchen floor of small cream and terracotta tiles.
Row 3, INTERIOR FLOORS: 13 a long sky-blue carpet runner with a gold border, tileable lengthwise and across. 14 a deep green carpet with a gold vine pattern. 15 a silver-grey carpet with a fine blue lens pattern. 16 a training hall floor of pale sprung wood marked with faded circles. 17 a cellar of rough grey flagstones. 18 a stable or roost floor of straw over pale planks.
Row 4, INTERIOR FLOORS: 19 a library floor of dark polished wood. 20 a laboratory floor of white tile with faint cyan stains. 21 a temple floor of white marble with a gold sun pattern. 22 a treehouse floor of curved living wood planks. 23 a worn, cracked marble floor with dust in the cracks, an abandoned hall. 24 a vault floor of heavy silver-grey stone blocks.
Row 5, INTERIOR WALLS: 25 white plaster wall with a gold trim band. 26 warm wood panelling with carved leaf details. 27 cool blue study wall with silver pinstripes. 28 a wall of built-in bookshelves, blue and gold spines. 29 a wall with a tall arched crystal window, pale light through it. 30 an Earthborn wall with pinned paper notes, drawings and cloth hung on white plaster, nothing readable.
Row 6, MORE WALLS: 31 rough cellar stone wall. 32 a kitchen wall of cream tiles with copper pots' outlines worn into them. 33 a temple wall of white marble with gold sun reliefs. 34 a wall of living golden bark with a carved window. 35 a damaged wall of cracked white marble with patched planks. 36 a vault wall of silver and blue stone with rune lines.
```

Slices (`caelora_cs2`): `cs_plaza_cobbles`, `cs_market_flags`, `cs_stepping_stones`, `cs_white_gravel`,
`cs_flowerbed`, `cs_mossy_courtyard`; `cs_inn_planks`, `cs_marble_grid`, `cs_open_hands_floor`, `cs_quiet_lens_floor`,
`cs_patchwork_rugs`, `cs_kitchen_tiles`; `cs_carpet_sky`, `cs_carpet_green`, `cs_carpet_silver`, `cs_training_floor`,
`cs_cellar_flags`, `cs_roost_straw`; `cs_library_wood`, `cs_lab_tile`, `cs_temple_sun_floor`, `cs_treehouse_floor`,
`cs_abandoned_marble`, `cs_vault_floor`; `cs_wall_plaster_gold`, `cs_wall_wood_panel`, `cs_wall_study_blue`,
`cs_wall_bookshelves`, `cs_wall_crystal_window`, `cs_wall_earthborn_notes`; `cs_wall_cellar`, `cs_wall_kitchen`,
`cs_wall_temple_sun`, `cs_wall_bark_window`, `cs_wall_patched`, `cs_wall_vault`.

---------------------------------------------------------------------
## SHEET CS3: 30 PROPS, THE WHITE EXPANSE (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a slight 3/4 top-down angle, consistent lighting from the top-left. No ground patch under anything, no cast shadow, no people, no text, no writing, no grid lines, no frames, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. NO waterfalls of any kind.

Setting: THE WHITE EXPANSE, the peaceful farming frontier at the north of CAELORA, the AETHERIANS' floating continent: pale golden grass, white-stone terraces, small farms and shrines, blue crystal in the earth; ivory, pale gold and soft blue under a warm sun. The land's water comes from a WELLSTONE, a great crystal spring, and it is quietly failing.

Sprites, row by row, left to right:
Row 1, THE WELLSTONE: 1 the WELLSTONE, bright: a tall faceted pale-blue crystal in a round white marble basin with a gold rim, clear water welling up round it, glowing strongly. 2 the same wellstone DIMMING, its glow weak, the water low and cloudy. 3 the same wellstone CRACKED, a dark fracture through the crystal, barely lit. 4 a small field wellstone on a stone post feeding a little channel. 5 a white marble water channel section with a gold lip. 6 a crystal pump-stone, a small brass and crystal engine by a trough.
Row 2, FIELDS: 7 a row of sky-wheat, tall pale gold stalks. 8 a patch of blue-leafed sky cabbages. 9 a golden haystack, neat and round. 10 a stook of sky-wheat sheaves tied with blue cord. 11 a hay cart of pale wood with white wheels. 12 a wheelbarrow of pale wood with a white wheel, full of gold fruit.
Row 3, FARM LIFE: 13 a stack of wicker baskets of gold fruit. 14 a beehive shaped like a little white domed shrine. 15 a white stone feeding trough. 16 a pale wood farm gate with gold hinges. 17 a scarecrow in a faded blue Aetherian robe with a crystal for a face. 18 a white stone farm wall section with a gold cap.
Row 4, SHRINES AND MONUMENTS: 19 a small open shrine, four slim white columns under a gold dome with a candle inside. 20 a wayside altar with a gold sun disc and flower offerings. 21 a weathered statue of a robed Aetherian scholar, worn smooth. 22 a tall old monument stone carved with faded gold script, unreadable. 23 a broken white marble arch, one side standing, overgrown with flowers. 24 a flower box planter of white stone spilling gold flowers.
Row 5, PATHS AND EDGES: 25 a gold-capped waymarker stone. 26 a small white stone footbridge. 27 a tall Aetherian signpost of white wood with three blank arrow boards. 28 a stone bench under a little vine pergola. 29 an island-edge railing of white stone balusters, a short section. 30 a crystal lantern on a white stone post, softly lit.
```

Slices (`caelora_cs3`): `cs_wellstone_bright`, `cs_wellstone_dim`, `cs_wellstone_cracked`, `cs_field_wellstone`,
`cs_water_channel`, `cs_pump_stone`; `cs_sky_wheat`, `cs_sky_cabbage`, `cs_haystack`, `cs_wheat_stook`, `cs_hay_cart`,
`cs_wheelbarrow`; `cs_fruit_baskets`, `cs_shrine_hive`, `cs_stone_trough`, `cs_farm_gate`, `cs_scarecrow`,
`cs_farm_wall`; `cs_open_shrine`, `cs_wayside_altar`, `cs_scholar_statue`, `cs_monument_stone`, `cs_flower_arch`,
`cs_flower_box`; `cs_waymarker`, `cs_footbridge`, `cs_signpost`, `cs_pergola_bench`, `cs_edge_railing`,
`cs_crystal_lantern`.

---------------------------------------------------------------------
## SHEET CS4: 30 PROPS, THE SHATTERED REACHES (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a slight 3/4 top-down angle, consistent lighting from the top-left. No ground patch under anything, no cast shadow, no people, no text, no writing, no grid lines, no frames, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. NO waterfalls of any kind.

Setting: THE SHATTERED REACHES, a fractured frontier of CAELORA, the AETHERIANS' floating continent, where whole pieces of land have broken away: jagged islands over cloud chasms, broken marble bridges and great chains, abandoned watchtowers, exposed crystal, emergency settlements. Weathered ivory, muted gold, crystal blue, grey-white cloud and storm blue: beautiful but dangerous.

Sprites, row by row, left to right:
Row 1, BROKEN BRIDGES AND CHAINS: 1 the snapped end of a great marble bridge with gold inlay, a jagged break. 2 a massive iron chain anchor post with a broken chain hanging from it. 3 a heap of huge chain links in rubble. 4 a tilted bridge pylon with a cracked crystal on top. 5 a fallen gold-inlaid bridge railing section. 6 a rope and plank emergency footbridge segment.
Row 2, CRACKING GROUND: 7 a jagged rock outcrop split down the middle. 8 a crystal vein bursting out of grey rock, bright blue. 9 a crystal cluster gone dark and cracked. 10 a slab of island rock heaved upward and tilted. 11 a small floating chunk of rock with grass on top, hovering. 12 a storm-grey boulder with lichen.
Row 3, ABANDONED POSTS: 13 a toppled small white watchtower lying on its side. 14 a broken crystal signal-pylon. 15 a rusted gold standard with a torn blue banner. 16 a collapsed guard's lean-to. 17 a scattered pile of old white-gold Aetherian armour plates. 18 an overturned supply cart with a broken wheel.
Row 4, THE EMERGENCY SETTLEMENT: 19 a patched canvas shelter on poles, blue and grey. 20 a cooking fire ringed with marble chunks, a kettle hanging. 21 a stack of salvaged marble blocks. 22 a plank sign with a crystal lamp tied to it, no writing. 23 a pile of salvage: brass gears, crystal shards and torn cloth. 24 a brass storm-collector rod on a stone base, crackling faintly.
Row 5, STORM AND RUIN: 25 a lightning-scorched dead tree with silver bark. 26 a wind-bent pine, thin and stubborn. 27 a half-buried Aetherian machine of brass and crystal, cracked. 28 a collapsed white stone cottage corner. 29 a cracked memorial stone with many carved names, candles at its foot. 30 a broken wellstone basin, its crystal gone.
```

Slices (`caelora_cs4`): `cs_bridge_snap`, `cs_chain_anchor`, `cs_chain_pile`, `cs_tilted_pylon`, `cs_fallen_railing`,
`cs_rope_bridge`; `cs_split_outcrop`, `cs_crystal_burst`, `cs_crystal_dark`, `cs_heaved_slab`, `cs_floating_chunk`,
`cs_storm_boulder`; `cs_toppled_tower`, `cs_broken_signal`, `cs_torn_standard`, `cs_collapsed_leanto`, `cs_armour_pile`,
`cs_overturned_cart`; `cs_patched_shelter`, `cs_camp_kettle`, `cs_salvaged_blocks`, `cs_lamp_sign`, `cs_salvage_pile`,
`cs_storm_rod`; `cs_scorched_tree`, `cs_wind_pine`, `cs_buried_engine`, `cs_cottage_ruin`, `cs_name_memorial`,
`cs_empty_basin`.

---------------------------------------------------------------------
## SHEET CS5: 30 PROPS, THE GILDED CANOPY (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a slight 3/4 top-down angle, consistent lighting from the top-left. No ground patch under anything, no cast shadow, no people, no text, no writing, no grid lines, no frames, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. NO waterfalls of any kind.

Setting: THE GILDED CANOPY, the sacred golden forests of CAELORA, the AETHERIANS' floating continent: colossal golden-leafed trees older than the Aetherians, roots across the islands, hanging gardens, glowing turquoise pools, tree shrines and crystal lanterns in the branches. Gold, honey amber, emerald, ivory and turquoise: enchanted and sacred, and beginning to sicken.

Sprites, row by row, left to right:
Row 1, THE GREAT TREES: 1 the base of a COLOSSAL golden tree, only its foot fits, roots flowing out. 2 a great golden tree, whole and towering, glowing canopy. 3 a great golden tree turning sick, brown leaves falling. 4 a young golden tree on a root mound. 5 a fallen giant branch with gold leaves still on it. 6 a hollow golden trunk you could walk into, dark inside.
Row 2, ROOTS AND UNDERGROWTH: 7 a huge arching root forming a natural bridge. 8 a knot of golden roots around a stone. 9 a giant gold fern. 10 a cluster of glowing turquoise mushrooms. 11 a bush of golden flowers with small floating light motes. 12 a crystal growth wrapped in golden roots.
Row 3, SHRINES: 13 a tree shrine: a small white marble altar built into a root, candles and gold leaves. 14 a carved wooden spirit post with gold leaf and crystal eyes. 15 a white marble bench curved round a trunk. 16 an offering bowl of turquoise water on a pedestal. 17 a ring of standing white stones laced with gold vines. 18 a white marble pool rim, a ring of it, around glowing turquoise water.
Row 4, WALKWAYS AND HANGING THINGS: 19 a wooden walkway platform segment with gold rope rails. 20 a rope ladder hanging from above, gold-capped. 21 a hanging garden basket overflowing with flowers. 22 a crystal lantern on a curved branch hook. 23 a woven pod house, one room, hanging on chains. 24 a pulley lift basket of wicker and gold.
Row 5, THE SICKNESS: 25 a rotten stump oozing dark sap. 26 a patch of grey withered ferns. 27 a white column strangled by a black vine. 28 a broken tree shrine, cracked and dark. 29 a dead branch crashed through a walkway platform. 30 a nest of a giant sky-bird in a branch fork.
```

Slices (`caelora_cs5`): `cs_colossal_trunk`, `cs_great_tree`, `cs_sick_tree`, `cs_young_tree`, `cs_fallen_branch`,
`cs_hollow_trunk`; `cs_root_bridge`, `cs_root_knot`, `cs_gold_fern`, `cs_glow_mushrooms`, `cs_mote_bush`,
`cs_root_crystal`; `cs_tree_shrine`, `cs_spirit_post`, `cs_sanctuary_bench`, `cs_offering_bowl`, `cs_stone_ring`,
`cs_pool_rim`; `cs_walk_platform`, `cs_rope_ladder`, `cs_hanging_garden`, `cs_branch_lantern`, `cs_pod_house`,
`cs_lift_basket`; `cs_rot_stump`, `cs_withered_ferns`, `cs_black_vine`, `cs_broken_shrine`, `cs_crashed_walkway`,
`cs_bird_nest`.

---------------------------------------------------------------------
## SHEET CS6: 30 PROPS, THE LENSWOLD AND THE CROWNLANDS (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a slight 3/4 top-down angle, consistent lighting from the top-left. No ground patch under anything, no cast shadow, no people, no text, no writing, no grid lines, no frames, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. NO waterfalls of any kind.

Setting: CAELORA, the AETHERIANS' floating continent. Rows 1 to 3 are THE LENSWOLD, the old heart of Aetherian learning, still lived in, its oldest institutions shut: observatories, floating libraries, crystal laboratories, geometric gardens, astronomical instruments; white marble, deep blue, silver, pale gold and cyan. Rows 4 and 5 are THE CROWNLANDS, the grand heartlands round the capital: golden grasslands, white avenues, terraced gardens, crystal waterways, statues, noble estates; white, gold, sky blue and turquoise, majestic.

Sprites, row by row, left to right:
Row 1, INSTRUMENTS: 1 a great brass orrery of crystal planets on a marble plinth. 2 a hanging silver astronomical ring. 3 a tall lens telescope on a gold tripod. 4 a crystal sundial with star markings. 5 a lectern holding a huge open book with glowing pages. 6 a floating stack of books held up by a faint cyan glow.
Row 2, STUDY: 7 a scholar's long desk crowded with scrolls, crystal lenses and an ink pot. 8 a crystal laboratory bench with glass vessels and a glowing core. 9 a sealed white marble vault door with silver locks. 10 a cracked crystal lens the size of a cartwheel. 11 a crate of old scrolls, dusty, lid half off. 12 a shuttered academy gate, white marble, chained, old gold leaf.
Row 3, GROUNDS: 13 a clipped hedge in a perfect cube. 14 a spiral topiary in a white marble tub. 15 a white marble fountain with a crystal star at its centre. 16 a statue of an ancient magister holding up a lens. 17 a stone bench carved with constellations. 18 a crystal waterway lock gate of brass and marble.
Row 4, THE CROWNLANDS: 19 a tall gold-capped avenue column with a crystal lamp. 20 a grand statue of an armoured Aetherian guardian with spear and shield. 21 a monumental tiered fountain of white and gold. 22 a white marble planter overflowing with gold flowers. 23 a manicured golden tree in a marble tub. 24 a noble estate gate of wrought gold and white stone, closed.
Row 5, THE ROAD TO THE CAPITAL: 25 a gold-leaf hedge maze corner. 26 a row of tall slim dark-green sky cypresses. 27 a white milestone with a gold sun, marking the road to the capital. 28 a crystal transport plinth, a round marble platform with a hovering crystal. 29 a supply cart under a sky-blue awning. 30 a ceremonial banner pole with a long sky-blue and gold banner.
```

Slices (`caelora_cs6`): `cs_orrery`, `cs_star_ring`, `cs_lens_telescope`, `cs_crystal_sundial`, `cs_glowing_book`,
`cs_floating_books`; `cs_scholar_desk`, `cs_lab_bench`, `cs_vault_door_white`, `cs_broken_lens`, `cs_scroll_crate`,
`cs_chained_gate`; `cs_cube_hedge`, `cs_spiral_topiary`, `cs_star_fountain`, `cs_magister_lens_statue`, `cs_star_bench`,
`cs_lock_gate`; `cs_avenue_column_lamp`, `cs_guardian_statue`, `cs_tiered_fountain`, `cs_marble_planter`, `cs_tub_tree`,
`cs_estate_gate`; `cs_hedge_maze`, `cs_cypress_row`, `cs_capital_milestone`, `cs_transport_plinth`, `cs_supply_cart`,
`cs_banner_pole`.

---------------------------------------------------------------------
## SHEET CS7: 30 TOWN AND CAVE PROPS (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single object, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a slight 3/4 top-down angle, consistent lighting from the top-left. No ground patch under anything, no cast shadow, no people, no text, no writing, no grid lines, no frames, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. NO waterfalls of any kind.

Setting: the towns of CAELORA's quiet north, the AETHERIANS' floating continent, where two scholar houses take in Earth people who arrived from nowhere and don't know why. THE HOUSE OF OPEN HANDS: warm, green and gold, an open palm emblem. THE HOUSE OF THE QUIET LENS: cool, silver and blue, a round lens emblem. White marble, ivory, gold and soft blue crystal. Row 5 is underground, in the old marble waterworks under a town and a crystal cave.

Sprites, row by row, left to right:
Row 1, THE TWO HOUSES: 1 a tall green and gold banner with an OPEN PALM emblem. 2 a tall silver and blue banner with a round LENS emblem. 3 a scholar's notetaking desk under a small awning, open notebooks. 4 a glass specimen case on legs holding crystal samples and a small Earth wristwatch. 5 a brass and crystal measuring post with height marks. 6 a chalkboard on an easel covered in diagrams, nothing readable.
Row 2, EARTHBORN TOUCHES: 7 a washing line of mismatched clothes, a knitted jumper among Aetherian robes. 8 a little garden plot with flowers in a tidy row and a hand-carved marker. 9 a board pinned with many paper notes and small drawings, nothing readable. 10 a ring of mismatched chairs around a fire bowl. 11 a stack of old trunks and bags from many different places. 12 a little wooden memorial with candles, flowers and small keepsakes left on it.
Row 3, THE MARKET: 13 a fruit stall with gold and blue fruit under a white awning. 14 a cloth stall with rolls of silk in blue, ivory and gold. 15 a crystal seller's stall with glittering shards on velvet. 16 a bakery cart with round loaves and a crystal warmer. 17 a tea kiosk with a brass urn and small cups. 18 an herb stall with drying bundles, an Earthborn healer's.
Row 4, THE YARD AND THE INN: 19 a straw training dummy in a blue Aetherian tabard. 20 a spell practice pedestal holding a small glowing crystal. 21 a cadet's armour stand with light white and gold armour. 22 an inn signpost with a crystal lantern and a carved bed shape, no words. 23 a gold birdcage on a stand with a little crystal bird inside. 24 a barrel of sky-cider with a brass tap.
Row 5, UNDERGROUND: 25 the HEART of the wellstone: a huge cracked blue crystal rising from deep dark water. 26 a shelf of measuring instruments and sealed notebooks hidden under a tarp. 27 an ancient brass valve wheel on a marble pipe. 28 a brass and marble sluice gate, half open. 29 a crystal pillar gone dark at its heart, a sickly grey core showing. 30 a crust of tiny crystal-mite eggs on a rock.
```

Slices (`caelora_cs7`): `cs_open_hands_banner`, `cs_quiet_lens_banner`, `cs_notetaking_desk`, `cs_specimen_case`,
`cs_measuring_post`, `cs_chalkboard`; `cs_washing_line`, `cs_earthborn_garden`, `cs_note_board`, `cs_mismatched_chairs`,
`cs_trunk_stack`, `cs_keepsake_memorial`; `cs_fruit_stall`, `cs_silk_stall`, `cs_crystal_stall`, `cs_bakery_cart`,
`cs_tea_kiosk`, `cs_herb_stall`; `cs_cadet_dummy`, `cs_spell_pedestal`, `cs_cadet_armour`, `cs_inn_signpost`,
`cs_crystal_birdcage`, `cs_cider_barrel`; `cs_wellstone_heart`, `cs_hidden_instruments`, `cs_valve_wheel`,
`cs_sluice_gate`, `cs_crystal_grey_core`, `cs_mite_eggs`.

---------------------------------------------------------------------
## SHEET CS8: 24 BUILDINGS, HALCYON REACH AND THE WHITE EXPANSE (paste this whole block)

```
Generate ONE sprite sheet image, 2048x3072, a 4 columns x 6 rows grid = 24 separate BUILDINGS, each cell 512x512. Flat pure #FF00FF magenta background everywhere. Each building is ONE complete structure, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a 3/4 top-down angle like a classic RPG town, the front facing the viewer, consistent lighting from the top-left. No ground patch, no cast shadow, no people, no text, no signs with writing, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references.

Setting: HALCYON REACH and the farms of THE WHITE EXPANSE, the peaceful northern frontier of CAELORA, the AETHERIANS' floating continent, where two scholar houses take in Earth people they find. White marble and ivory walls, pale gold roofs and trim, soft blue crystal in lamps and windows, graceful and modest rather than grand. Every building must read as a clearly DIFFERENT design.

Buildings, row by row, left to right:
Row 1, THE HEART OF TOWN: 1 THE INN, a welcoming two-storey white house with a gold roof, wide porch and crystal lanterns. 2 THE HALL OF THE HOUSE OF OPEN HANDS, an airy white hall with open arched doors, warm light inside, green vines, a gold open-palm emblem over the door. 3 THE HALL OF THE HOUSE OF THE QUIET LENS, an elegant closed white hall with tall narrow blue glass windows and a round silver lens emblem over the door, neat and cold. 4 THE WELLHOUSE, a round open pavilion of white columns under a gold dome sheltering the town's wellstone.
Row 2, SERVICES: 5 THE TRAINERS' HALL, a long white building with a covered training porch. 6 THE EARTHBORN LODGE, a long low white bunkhouse, each small window with a mismatched personal touch: a flowerpot, a hung cloth, a carved bird. 7 a GENERAL STORE, white with a gold awning and crates by the door. 8 a CRYSTAL FORGE, an Aetherian smithy of white stone with a glowing blue crystal hearth and brass chimney.
Row 3, SERVICES: 9 an HERBALIST'S house with a glass-roofed garden room. 10 a TAILOR'S shop with bolts of blue and gold silk in its window. 11 a small VAULT, a squat white building with a silver door, the town's bank. 12 a SKY ROOST, an open-sided tower with perches for winged mounts.
Row 4, HOMES: 13 a small white cottage with a gold roof and a flower box. 14 a white cottage with a round crystal window and a little porch. 15 a white cottage with a vine-covered wall and a blue door. 16 a two-storey white townhouse with a gold balcony.
Row 5, HOMES AND FARMS: 17 a narrow tall townhouse with a crystal-lit rooftop terrace. 18 an Aetherian FARMHOUSE of white stone with a pale gold roof and a crystal chimney lamp. 19 a larger farmhouse with a walled yard and an orchard gate. 20 a white WINDMILL with pale gold sails.
Row 6, THE EDGES OF THE EXPANSE: 21 a round white GRANARY with a gold conical roof. 22 a long white BARN with wide doors. 23 a small white LOOKOUT POST on an island edge, a lamp at its top. 24 THE BRIDGE GATEHOUSE, an old white and gold gatehouse arch at the start of a great stone bridge, a crack running up one side.
```

Slices (`caelora_cs8`): `cs_halcyon_inn`, `cs_open_hands_hall`, `cs_quiet_lens_hall`, `cs_wellhouse`;
`cs_trainers_hall`, `cs_earthborn_lodge`, `cs_general_store`, `cs_crystal_forge`; `cs_herbalist_house`,
`cs_tailor_shop`, `cs_town_vault`, `cs_sky_roost`; `cs_cottage_flowerbox`, `cs_cottage_round_window`,
`cs_cottage_vines`, `cs_balcony_townhouse`; `cs_terrace_townhouse`, `cs_farmhouse`, `cs_walled_farmhouse`,
`cs_windmill`; `cs_granary`, `cs_barn`, `cs_edge_lookout`, `cs_bridge_gatehouse`.

---------------------------------------------------------------------
## SHEET CS9: 24 BUILDINGS, THE REACHES, THE CANOPY, THE LENSWOLD AND THE CROWNLANDS (paste this whole block)

```
Generate ONE sprite sheet image, 2048x3072, a 4 columns x 6 rows grid = 24 separate BUILDINGS, each cell 512x512. Flat pure #FF00FF magenta background everywhere. Each building is ONE complete structure, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a 3/4 top-down angle like a classic RPG town, the front facing the viewer, consistent lighting from the top-left. No ground patch, no cast shadow, no people, no text, no signs with writing, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Every building must read as a clearly DIFFERENT design.

Setting: CAELORA, the AETHERIANS' floating continent. Rows 1 and 2 are THE SHATTERED REACHES, a fractured frontier where land has broken away: weathered ivory, muted gold, storm blue, emergency repairs. Rows 3 and 4 are THE GILDED CANOPY, sacred golden forests: living wood, white marble sanctuaries round ancient golden trees. Row 5 is THE LENSWOLD, the old heart of learning, its oldest colleges shut: white marble, deep blue, silver, cyan. Row 6 is THE CROWNLANDS, the grand heartlands round the capital: white, gold and sky blue, monumental.

Buildings, row by row, left to right:
Row 1, THE SHATTERED REACHES: 1 an EMERGENCY HALL, an old white stone hall patched with timber and canvas, lamps lit. 2 a damaged white fort KEEP, one tower broken off, still in use. 3 a REFUGEE LONGHOUSE of salvaged marble and planks. 4 a half-collapsed WATCHTOWER, its top open to the sky, a lantern still hung on what's left.
Row 2, THE SHATTERED REACHES: 5 a SALVAGE WORKSHOP of brass, crystal and scrap under a canvas roof. 6 a cracked CRYSTAL PYLON station, a round building with its great crystal split. 7 a patched white cottage, half its roof replaced with planks. 8 a RESCUE POST, a small white building with a blue lamp and a stretcher rack outside.
Row 3, THE GILDED CANOPY: 9 a LIVING TREE TEMPLE grown from the base of a giant golden tree, doors in its roots, white marble steps. 10 a TREEHOUSE INN, a broad wooden house on a platform in a golden tree, rope bridges leaving it. 11 a HANGING HOUSE, round and woven, hung from a giant branch on chains. 12 a white marble SANCTUARY curved around an ancient golden trunk, gold leaf on its arches.
Row 4, THE GILDED CANOPY: 13 a golden OBSERVATORY platform on stilts among branches, a small brass telescope on top. 14 a TEMPLE KEEPERS' LODGE of pale wood with a moss roof. 15 a ROOT HOUSE, a home dug under an arching golden root with round windows. 16 a canopy SHOP built round a trunk, a counter of pale wood and hanging lanterns.
Row 5, THE LENSWOLD: 17 a marble COLLEGE WING with huge arched blue windows and a gold-domed bell tower. 18 a SHUTTERED COLLEGE in the same grand style but closed: boarded windows, chained doors, vines climbing it. 19 a CRYSTAL RESEARCH HALL of glass and white marble with a glowing crystal roof. 20 a STARGAZERS' TOWER, slim and tall with an open observation crown.
Row 6, THE CROWNLANDS: 21 a NOBLE ESTATE manor of white and gold with a columned front and terraced steps. 22 a SUN TEMPLE, a great white temple with a golden sun disc above its doors. 23 a GARRISON FORT guarding the capital's approach, white walls, gold-capped towers, sky-blue banners. 24 a grand AVENUE GATEHOUSE over a white road, gold statues either side.
```

Slices (`caelora_cs9`): `cs_emergency_hall`, `cs_damaged_keep`, `cs_refugee_longhouse`, `cs_open_watchtower`;
`cs_salvage_workshop`, `cs_cracked_pylon_station`, `cs_patched_cottage`, `cs_rescue_post`; `cs_tree_temple`,
`cs_treehouse_inn`, `cs_hanging_house`, `cs_trunk_sanctuary`; `cs_branch_observatory`, `cs_keepers_lodge`,
`cs_root_house`, `cs_canopy_shop`; `cs_college_wing`, `cs_shuttered_college`, `cs_research_hall`,
`cs_stargazer_tower`; `cs_noble_manor`, `cs_sun_temple`, `cs_garrison_fort`, `cs_avenue_gatehouse`.

---------------------------------------------------------------------
## SHEET CS10: 36 CREATURES, RARES AND BOSSES (paste this whole block)

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: golden meadows and white stone, broken storm-swept islands, sacred golden forests, old colleges of learning, and grand heartlands of white and gold. The Aetherians are tall, elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

Creatures, row by row, left to right:
Row 1, THE WHITE EXPANSE: 1 a CRYSTAL-MITE, a beetle-like crawler with a shell of blue crystal, shown large. 2 a crystal-mite MOTHER, bigger, her back cracked and glowing. 3 an old Aetherian WORKER GOLEM, squat white stone with a farm-tool arm, its eye glowing red where it should be blue. 4 a rusted cistern PUMP-GUARDIAN, a brass and marble construct with valve-wheel hands. 5 a STORM ROC chick, big as a man, grey and gold, beak open. 6 a CHASM SKITTER, a long-limbed grey insect with translucent wings, clinging to a rock edge.
Row 2, THE SHATTERED REACHES: 7 a RUBBLE ELEMENTAL of broken marble and gold inlay held together by blue light. 8 a RIFT-JACKAL, a lean grey dog-like beast with crystal growths along its back. 9 an Aetherian SALVAGE BANDIT, hooded, brass goggles, a hooked staff. 10 a FALLEN-RING SPECTRE, the ghost of an Aetherian in fine old robes, grieving and furious. 11 a GOLDEN GROVE TREANT sapling, a small walking golden tree, angry. 12 a ROOT CRAWLER, a giant beetle with a bark shell and root-like legs.
Row 3, THE GILDED CANOPY: 13 a THORNWING, a big emerald dragonfly with gold thorned wings. 14 a SILK-WEAVER, a huge golden spider with amber-striped legs. 15 a HOLLOW SHADE, a dark shape of dead leaves and shadow with two pale eyes. 16 an ARCHIVE SENTINEL, a tall white marble construct with a crystal lens for a face and a book-shaped shield. 17 a LOOSE LENS, a floating crystal lens circled by brass rings, firing light. 18 a VAULT WARDEN, a heavy silver and blue construct carrying a huge key as a weapon.
Row 4, THE LENSWOLD: 19 an INKWYRM, a serpent of living black ink with gold eyes. 20 a FAILED EXPERIMENT, a lumpy creature of crystal and flesh, sad and dangerous. 21 a ROGUE SCHOLAR, an Aetherian in torn blue robes, hands crackling with cyan light. 22 a CLOCKWORK OWL of brass and crystal, wings spread. 23 a MIRROR SHADE, a figure of shattered mirror-glass reflecting light. 24 a ROYAL SKYHOUND, a lean elegant hound with a gold collar, gone feral.
Row 5, THE CROWNLANDS, RARES: 25 a HEARTLAND GRIFFON, white and gold, wild. 26 OLD GOLDENHORN, a giant ancient golden stag with crystal antlers. 27 GLOOMTAIL, a huge dark cloud ray with lightning in its wings. 28 THE BRIDGE-BREAKER, a massive rubble elemental of bridge stone and hanging chain. 29 THE GOLDEN WEAVER, a giant spider wrapped in gold thread. 30 PROFESSOR OF NOTHING, a rogue scholar wreathed in floating torn pages and wild light.
Row 6, BOSSES AND THE LAST RARE: 31 THE WELLSTONE'S WARDEN, an ancient marble and crystal construct with a cracked crystal core in its chest. 32 THE CRYSTAL QUEEN, a huge crystal-mite queen crowned with glowing shards. 33 THE ROOTMOTHER, a colossal blighted golden treant, its canopy rotting. 34 THE LAST LIBRARIAN, a towering archive construct with books chained to its body. 35 THE GILDED COMMANDER, an Aetherian officer in ornate white-gold armour with a winged helm and crystal sword. 36 SUNMANE, a huge white griffon with a mane of golden light.
```

Slices (creature ids, `caelora_cs10`): `cs_crystal_mite`, `cs_mite_mother`, `cs_worker_golem`, `cs_pump_guardian`,
`cs_roc_chick`, `cs_chasm_skitter`; `cs_rubble_elemental`, `cs_rift_jackal`, `cs_salvage_bandit`, `cs_ring_spectre`,
`cs_grove_treant`, `cs_root_crawler`; `cs_thornwing`, `cs_silk_weaver`, `cs_hollow_shade`, `cs_archive_sentinel`,
`cs_loose_lens`, `cs_vault_warden`; `cs_inkwyrm`, `cs_failed_experiment`, `cs_rogue_scholar`, `cs_clockwork_owl`,
`cs_mirror_shade`, `cs_royal_skyhound`; `cs_heartland_griffon`, `cs_rare_goldenhorn`, `cs_rare_gloomtail`,
`cs_rare_bridge_breaker`, `cs_rare_golden_weaver`, `cs_rare_professor_nothing`; `cs_boss_wellstone_warden`,
`cs_boss_crystal_queen`, `cs_boss_rootmother`, `cs_boss_last_librarian`, `cs_boss_gilded_commander`, `cs_rare_sunmane`.

---------------------------------------------------------------------
## SHEET CS11: 36 MORE CREATURES, LEVELS 1-24 (paste this whole block)

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: golden meadows and white stone, broken storm-swept islands over cloud, sacred golden forests, old colleges of learning, and grand heartlands of white and gold. The Aetherians are tall, elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

Creatures, row by row, left to right:
Row 1, THE WHITE EXPANSE: 1 a golden-bellied CLOUD RAY gliding low, long whip tail. 2 a WIND SPRITE, a small swirl of pale air with two bright eyes and wisp arms. 3 a MEADOW STRIDER, a long-legged pale heron-like bird with a crest of blue feathers. 4 a CRYSTAL TORTOISE, a slow tortoise whose shell is a growth of blue crystal. 5 a cistern WATER WISP, a glowing pale-blue blob of living water. 6 a DIM SHARD ELEMENTAL, floating crystal shards gone cloudy grey at the core, angry.
Row 2, OLD CONSTRUCTS AND THE CLOUD: 7 an old Aetherian FIELD SENTRY, a slim construct of white marble and brass with a crystal eye. 8 a floating MAINTENANCE ORB with little brass arms, sparking. 9 a CLOUD CRAWLER, a pale many-legged thing of mist and bone climbing over an edge. 10 a MIST LURKER, a grey eel-like body of fog with a jagged mouth. 11 a CLOUD HARPY, ragged grey feathers and storm-coloured wings. 12 a STORM IMP, a small crackling creature of dark cloud and lightning.
Row 3, THE SHATTERED REACHES: 13 a VAPOUR WRAITH, a hooded shape of cold white mist with glowing eyes. 14 an Ascendancy DESERTER, a tall Aetherian in battered white-gold armour with a crystal spear. 15 a RIFT-JACKAL ALPHA, bigger than the pack, crystal spines down its back. 16 an adult STORM ROC, grey and gold, wings spread wide. 17 a SALVAGE BRUTE, a big Aetherian scavenger in scrap-plate armour with a wrench-hammer. 18 a FALLEN-RING MATRON, the ghost of a noble Aetherian woman in a high-collared gown.
Row 4, THE GILDED CANOPY: 19 a GOLDLEAF SPRITE, a small winged forest spirit of gold leaves and light. 20 a CANOPY LYNX, sleek golden fur, tufted ears, emerald eyes. 21 a ROTBARK TREANT, a large treant with brown dying leaves and black sap. 22 a BLIGHT GRUB, fat and pale, glowing faintly sick green. 23 a WITHER MOTH, a huge grey moth shedding dull dust. 24 a SAP-MAD STAG, a golden stag with amber sap matted in its coat, eyes wild.
Row 5, THE LENSWOLD: 25 a BOOKSWARM, a fluttering mass of loose pages with glowing script. 26 an ARCANE ECHO, a translucent ghost of an Aetherian scholar casting a spell. 27 a RUNE GOLEM, squat stone covered in glowing cyan runes. 28 a STAR WISP, a small floating ball of silver starlight with trailing motes. 29 an INK-THRALL, an Aetherian student half drowned in living black ink. 30 a LENS-BLIND WANDERER, an Aetherian whose crystal growths have overgrown his eyes, staff raised.
Row 6, THE CROWNLANDS AND THE CAVES: 31 a GILDED SERPENT, a long golden snake from the crystal canals. 32 an Ascendancy OUTRIDER on a saddled cloud ray. 33 a SKYHOUND PACKLEADER, a scarred royal hound in a broken gold collar. 34 a CRYSTAL DRONE, a winged crystal-mite, servant of a queen. 35 a WARDEN'S THRALL, a small marble construct with a cracked crystal lamp for a head. 36 a ROOT-SPAWN, a knot of living golden root with grasping tendrils, from under a great tree.
```

Slices (creature ids, `caelora_cs11`): `cs_cloud_ray_gold`, `cs_wind_sprite`, `cs_meadow_strider`, `cs_crystal_tortoise`,
`cs_water_wisp`, `cs_shard_elemental_dim`; `cs_field_sentry`, `cs_maintenance_orb`, `cs_cloud_crawler`, `cs_mist_lurker`,
`cs_cloud_harpy`, `cs_storm_imp`; `cs_vapour_wraith`, `cs_deserter`, `cs_rift_jackal_alpha`, `cs_storm_roc`,
`cs_salvage_brute`, `cs_ring_matron`; `cs_goldleaf_sprite`, `cs_canopy_lynx`, `cs_rotbark_treant`, `cs_blight_grub`,
`cs_wither_moth`, `cs_sap_stag`; `cs_bookswarm`, `cs_arcane_echo`, `cs_rune_golem`, `cs_star_wisp`, `cs_ink_thrall`,
`cs_lens_blind`; `cs_gilded_serpent`, `cs_outrider`, `cs_skyhound_leader`, `cs_crystal_drone`, `cs_warden_thrall`,
`cs_root_spawn`.

---------------------------------------------------------------------
## After the sheets

The White Expanse is built first, on existing art, and the new pieces swap in as the sheets land (CS1, CS3, CS7, CS8
and the first rows of CS10 and CS11 matter first). If a later zone's brief needs something these don't cover, it goes
into whatever sheet is next, within the sheet limits.

---------------------------------------------------------------------
## SHEET CS12: 36 TILES, THE REDOS AND MORE GROUND (paste this whole block)

Delivered 28 Nov 2026, all eleven sheets, sliced. Nine of the tiles came back drawn in perspective or as one framed
picture instead of a flat repeating surface (CS1's wellstone water, dimming pool, fissured earth, old bridge deck,
terrace paving, pebble stream, turquoise pool and white avenue, and CS2's gravel path), so they can't tile. They're
redrawn here, flat from directly above, and the sheet is filled to 36 with ground the later zones will want.

```
Generate ONE image, 2048x2048, a 6 columns x 6 rows grid = 36 separate SQUARE GROUND TILES, each about 341x341, each one filling its whole cell edge to edge. Every tile must be SEAMLESSLY TILEABLE on all four sides: anything crossing an edge continues exactly on the opposite edge. STRICTLY TOP-DOWN, as seen from directly overhead like a map: no perspective, no vanishing point, no horizon, no lines converging, no framed pool or rim, no single centred object. Each tile is a flat repeating surface that could be laid a hundred times in a row with no seam. A thin dark gutter between tiles. No characters, no text, no labels. Painterly semi-realistic, World of Warcraft Classic art style, even lighting with no vignette or border.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: white marble, ivory and gold, blue crystal in the earth, golden grass, a sea of cloud under a bright sun.

Tiles, row by row, left to right:
Row 1, THE REDOS: 1 glowing pale-blue wellstone water, an even ripple pattern all over, no centre. 2 cloudy grey-blue water with a faint patchy glow, an even surface, no rim. 3 golden-brown earth crazed with thin dark cracks, slivers of white cloud showing in a few of them, the cracks running off every edge. 4 large white marble slabs with thin gold inlay lines in a square grid, flat from above. 5 ivory terrace paving of rectangular slabs in a running bond, thin gold seams, flat from above. 6 clear shallow water over white pebbles, an even surface, no banks.
Row 2, THE REDOS AND THE SHATTERED REACHES: 7 glowing turquoise water, an even surface, no rocks or rim. 8 a white-stone avenue of big square slabs with gold edging in a grid, flat from above. 9 fine raked white gravel in straight parallel lines. 10 grey island rock split by long fissures. 11 storm-dark wet grass flattened in one direction. 12 broken gold-inlaid marble chips mixed into grey grit.
Row 3, THE SHATTERED REACHES: 13 pale ash-grey ground with blue crystal splinters. 14 trampled camp mud with straw. 15 weathered grey-white stone with yellow lichen. 16 shattered paving with grass and crystal growing through. 17 loose scree of white stone. 18 cracked mud drying in plates.
Row 4, THE GILDED CANOPY: 19 golden moss carpet with tiny white flowers. 20 deep honey-amber leaf litter. 21 tangled thin golden roots over dark loam, running off every edge. 22 soft fern-green forest floor with gold petals. 23 woven plank decking with gold rope lashings, flat from above. 24 blighted grey leaf litter with black threads of rot.
Row 5, THE LENSWOLD: 25 blue and silver star-patterned floor tiles in a repeating grid. 26 polished white marble with cyan rune circles in a repeating pattern. 27 clipped lawn with a fine diamond of white stone lines. 28 dusty dark blue slate. 29 old academy flagstones, worn and mossy. 30 silver-veined white marble.
Row 6, THE CROWNLANDS: 31 lush golden grassland with a few poppies. 32 sky-blue glazed tiles with gold borders in a grid. 33 a sun-mosaic floor of gold and ivory tiles in a repeating pattern. 34 manicured turf, short and even. 35 honey-coloured sandstone paving. 36 white river sand with tiny gold flecks.
```

Slices (`caelora_cs12`): `cs_wellstone_water`, `cs_wellstone_dim`, `cs_fissure_earth`, `cs_old_bridge_deck`,
`cs_terrace_paving`, `cs_pebble_stream`; `cs_turquoise_pool`, `cs_white_avenue`, `cs_raked_gravel`, `cs_fissured_rock`,
`cs_storm_wet_grass`, `cs_inlay_grit`; `cs_ash_splinters`, `cs_camp_straw`, `cs_lichen_stone`, `cs_overgrown_paving`,
`cs_white_scree`, `cs_cracked_mud`; `cs_gold_moss_flowers`, `cs_amber_litter`, `cs_root_tangle`, `cs_fern_floor`,
`cs_rope_decking`, `cs_blight_litter`; `cs_star_tiles`, `cs_rune_circle_marble`, `cs_diamond_lawn`, `cs_blue_slate`,
`cs_academy_flags`, `cs_silver_marble`; `cs_poppy_grassland`, `cs_glazed_tiles`, `cs_sun_mosaic`, `cs_manicured_turf`,
`cs_sandstone_paving`, `cs_gold_sand`.
