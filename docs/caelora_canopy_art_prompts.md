# The Caelora route, part two: art prompts (CS13 to CS18, CB1 and CB2)

Kyle, 28 Nov 2026: "Need anything? Backgrounds? Additional particle effects? Props, monsters, etc?", then "Yeah, try to
fill up the prompt sheets so its actually worth it though". Same sheet limits as `caelora_start_art_prompts.md`:
**never more than 30 props, 24 buildings or 36 creatures in a sheet; tile sheets are filled to 36.** Every sheet here is
full.

What it covers, and why:

- **CS13, the Gnawers and the Shattered Reaches' stand-ins.** The Gnawers, the Severed Vein's boss and the Hanging Deep's
  five bosses all wear borrowed art today (`tools/build_shattered_reaches_content.py`), and so do a handful of the
  Reaches' rares and trash. The last two rows are the Canopy's two caves.
- **CS14, the Gilded Canopy's roster.** The brief's four enemy kinds (the beasts grown huge, the walking growth, the
  Ascendancy's fellers, the Gnawers) and the zone's rares. The Canopy's content is written against these names.
- **CS15, 30 props** for the Glimmerpools, Rootmother's Hollow, the Felling Camp and Loftwood.
- **CS16, 36 tree crowns from directly above.** The Canopy's drop is layers of forest now, not cloud (Kyle: "So it looks
  like layers of trees"). Today the layers are stacked side-view tree sprites, so trunks show through. Crowns drawn from
  above get composed into the layers by `tools/make_canopy_backdrop.py`, and they can serve as treetops on any sky map.
- **CS17, 36 tiles:** forest seen from far above, the two caves' floors and walls, Loftwood's boards, the Gnawers'
  workings, and walls for the route's next dungeons.
- **CS18, 24 more creatures** for the White Expanse and the Reaches' stand-ins that didn't fit CS13, and spares for the
  Lenswold.
- **CB1 and CB2, 16 combat backgrounds** for the whole route, eight a sheet. Every Caelora fight borrows the generic
  `sky`, `crystal` or `fantasy_forest` packs today.

**What we don't draw again:** anything in `assets/creatures/cs_*` (CS10 and CS11 landed), the Rootmother (CS10, #33),
the canopy lynx, sap stag, thornwing, silk-weaver, wither moth, grove and rotbark treants, root crawler and root spawn
(CS10 and CS11), and particles (we have glowing seeds, sap drops, gold petals and bubbles).

**References to attach (at most three):** creatures `assets/creatures/cs_canopy_lynx.png` and
`assets/creatures/cs_boss_rootmother.png`; props `assets/tiles/caelora/props/cs_root_knot.png` and
`assets/tiles/caelora/props/cs_glow_mushrooms.png`; tiles `assets/tiles/caelora/ground/cs_root_tangle.png` and
`assets/tiles/caelora/ground/cs_gold_moss_flowers.png`; crowns `assets/tiles/sky/props/sk_gold_tree.png` (for the
colour only: the crowns are drawn from above).

Slicing: creatures with `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_csN --stage`,
props and crowns with `python3 tools/slice_building_sheet.py caelora_csN SHEET.png`, tiles with
`python3 tools/slice_tile_sheet.py caelora_csN SHEET.png`, all in the order listed.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS13 | 36 creatures: the Gnawers, the Reaches, the Canopy's caves | 2048x2048 | 6 x 6 (341) | magenta |
| CS14 | 36 creatures: the Gilded Canopy | 2048x2048 | 6 x 6 (341) | magenta |
| CS15 | 30 props: the Canopy's caves, the Felling Camp, Loftwood | 2048x1707 | 6 x 5 (341) | magenta |
| CS16 | 36 tree crowns seen from directly above | 2048x2048 | 6 x 6 (341) | magenta |
| CS17 | 36 tiles: forest from above, caves, Loftwood, Gnawers, walls | 2048x2048 | 6 x 6 (341) | none |
| CS18 | 24 creatures: the Expanse and the Reaches, Lenswold spares | 2048x1365 | 6 x 4 (341) | magenta |
| CB1, CB2 | 8 combat backgrounds a sheet | 2816x768 | 4 x 2 (704x384) | none |

---------------------------------------------------------------------
## SHEET CS13: 36 CREATURES, THE GNAWERS, THE REACHES AND THE CANOPY'S CAVES (paste this whole block)

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: golden meadows and white stone, broken storm-swept islands, sacred golden forests. The Aetherians are tall, elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

THE GNAWERS are something that has climbed up from far below the cloud and is eating the crystal anchors that hold the islands up. They all share one look so they read as one family: pale grey-violet chitin like old bone, no eyes at all, a round mouth ringed with rows of crystal-grinding teeth that glow faint blue from the crystal they've eaten, segmented bodies, hooked legs made for clinging to rock and chain, and blue crystal dust caked in their joints. They should feel alien to the bright golden world: wrong, hungry, patient. Not insects from our world, not spiders.

Creatures, row by row, left to right:
Row 1, THE GNAWERS: 1 a GNAWER SCOUT, small and fast, long thin legs, its round mouth open. 2 a GNAWER DRONE, the common worker, dog-sized, heavy jaws, crystal dust spilling from its mouth. 3 a GNAWER SPITTER, a swollen glowing throat sac, rearing back to spit blue-green acid. 4 a GNAWER BURROWER, low and broad with a plated head like a shovel and digging claws. 5 a TETHER GNAWER, big, clamped onto a length of heavy chain with hooked legs, gnawing the links. 6 a CHAIN CRAWLER, a long many-segmented Gnawer that coils round chain and rock like a centipede.
Row 2, WHAT CAME UP, AND THEIR GREAT ONES: 7 a CLOUDBORN SHADE, a tall thin shape of grey-violet mist from under the cloud with a Gnawer's round glowing mouth where a face should be. 8 a CLOUD LURKER, a heavy shelled thing that hides under island edges, a hood of pale chitin and long feelers. 9 THE ROOT-GNAWER, a huge Gnawer as big as a cart, its whole front a grinding round maw full of blue crystal, half its shell crusted with crystal it's eaten. 10 BROOD-MOTHER SKARN, an enormous swollen Gnawer queen, her back covered in pale egg sacs, small Gnawers clinging to her. 11 THE UNDERJAW, a colossal thing from below the cloud: a vast round jaw of crystal teeth set in grey-violet flesh, long hooked tendrils reaching up out of a swirl of dark cloud. The biggest and most frightening sprite on the sheet. 12 CHAINSNAPPER, a rare Gnawer, long-bodied and scarred, its jaws a pair of huge serrated crystal shears.
Row 3, THE HANGING DEEP: 13 a VEYL SALVAGER, an Aetherian scavenger in patched leather and a rope harness, a pry-bar and a sack of salvage. 14 a SALVAGE LOOKOUT, a lean hooded Aetherian with a brass spyglass on a strap and a short crossbow. 15 FOREMAN CORVIN ASH, a big broad Aetherian foreman in a scrap-plate apron and goggles, a heavy iron crowbar over his shoulder, barking orders. 16 OLD GALEWING, a huge old storm roc, grey and gold with storm-dark wingtips, crackling with static, a cracked bronze bell-rope tangled round one leg. 17 an ANCHOR GOLEM, a squat old Aetherian construct of white stone bound in bronze bands, a blue crystal heart, chain wrapped round its fists. 18 an ANCHOR TENDER, a floating bronze-and-crystal maintenance construct with three jointed arms holding tools.
Row 4, THE REACHES: 19 THE ANCHOR-WARDEN, a towering ancient construct of white marble and bronze holding a huge anchor-chain as a weapon, a crystal shield arm, its eye a dimming blue lamp. 20 MOTHER THUNDERBEAK, a huge storm harpy matriarch with a crest of grey and gold feathers, lightning in her talons. 21 THE SUNDERED WARDEN, a broken Aetherian guardian construct split down the middle, held together by crackling blue light, still fighting. 22 a PYLON SENTINEL, a slim Aetherian guard in white enamel plate with a crystal-tipped glaive, faded blue cloak. 23 an ARC ORB, a floating crystal sphere in a cage of bronze rings, lightning arcing between them. 24 a VEIN BURROWER, a Gnawer burrower crusted all over in grown blue crystal from living in the crystal vein.
Row 5, THE GLIMMERPOOLS: 25 LANTERNJAW, a huge fat toad-like beast as big as a wagon, warty grey-green skin, a glowing blue-white lure on a stalk over a gaping mouth full of needle teeth, its belly glowing from the sap it's drunk. 26 a GLOW-TOAD, a dog-sized toad with glowing teal spots along its back. 27 a SAP LEECH, a long fat leech of glossy amber, glowing gold inside. 28 a GLIMMER NEWT, a slim newt with see-through skin and a glowing blue spine. 29 a POOL CRAYFISH, a big pale crayfish with glowing blue joints and heavy claws. 30 a LANTERN MOTH, a large pale moth whose wings glow soft blue-white.
Row 6, ROOTMOTHER'S HOLLOW: 31 a HEARTWOOD BEETLE, a big beetle with a polished golden wood-grain shell. 32 a ROOT STRANGLER, a walking knot of thick golden roots with long grasping root-arms and no face. 33 a SAP WRAITH, a drifting spirit of glowing amber sap, dripping, with a hollow face. 34 a GNAWER ROOT-BORER, a long Gnawer coiled through a section of golden root, chewing its way up. 35 a ROOTMOTHER'S THRALL, a golden root-creature bent and blackened at the tips where the Gnawers' bite has spread into it, eyes of faint blue crystal. 36 a GNAWER CLIMBER, a Gnawer with extra-long hooked legs scaling a root wall, dripping crystal dust.
```

Slices (creature ids, `caelora_cs13`): `cs_gnawer_scout`, `cs_gnawer_drone`, `cs_gnawer_spitter`, `cs_gnawer_burrower`,
`cs_tether_gnawer`, `cs_chain_crawler`; `cs_cloudborn_shade`, `cs_cloud_lurker`, `cs_boss_root_gnawer`,
`cs_boss_brood_mother_skarn`, `cs_boss_underjaw`, `cs_rare_chainsnapper`; `cs_veyl_salvager`, `cs_salvage_lookout`,
`cs_boss_corvin_ash`, `cs_boss_old_galewing`, `cs_anchor_golem`, `cs_anchor_tender`; `cs_boss_anchor_warden`,
`cs_rare_mother_thunderbeak`, `cs_rare_sundered_warden`, `cs_pylon_sentinel`, `cs_arc_orb`, `cs_vein_burrower`;
`cs_boss_lanternjaw`, `cs_glow_toad`, `cs_sap_leech`, `cs_glimmer_newt`, `cs_pool_crayfish`, `cs_lantern_moth`;
`cs_heartwood_beetle`, `cs_root_strangler`, `cs_sap_wraith`, `cs_gnawer_root_borer`, `cs_rootmother_thrall`,
`cs_gnawer_climber`.

---------------------------------------------------------------------
## SHEET CS14: 36 CREATURES, THE GILDED CANOPY (paste this whole block)

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

Setting: THE GILDED CANOPY on CAELORA, the Aetherians' floating continent: a sacred forest of colossal golden-leaved trees on islands above the clouds. Since the great World Tree touched the continent the forest has been growing far too fast. The animals have grown huge and strange, with gold leaves and moss growing in their fur, amber sap in their coats and bark on their backs. The plants have started to walk. The Ascendancy, the Aetherians' imperial army in white enamel and gold, has come to cut the golden wood for its engines. Palette: honey gold, amber, emerald, deep bark brown, with touches of turquoise.

Creatures, row by row, left to right:
Row 1, THE BEASTS GROWN HUGE: 1 a GIANT CANOPY SQUIRREL as big as a wolf, red-gold fur, gold leaves growing in its tail, cheeks stuffed, teeth bared. 2 a GOLDBACK APE, a heavy ape with a mantle of gold moss across its shoulders, knuckling forward. 3 a HONEYWING WASP the size of a dog, amber and black, dripping golden venom from its sting. 4 a BARK-CHEWER BEETLE, a huge beetle with a shell grown over with real bark and moss, mandibles like saws. 5 a BOUGH PYTHON, a thick green-gold python coiled to strike, leaves stuck to its scales. 6 a SURGE-BLOATED TOAD, a huge swollen golden toad, gold flowers sprouting from its warts.
Row 2, MORE BEASTS: 7 a GOLD-CREST BOAR, a big tusked boar with a ridge of golden leaves down its spine. 8 a GREAT CANOPY OWL, a huge tufted owl with gold and brown plumage, wings raised, talons out. 9 an AMBER MANTIS, a tall praying mantis of glossy amber, blade arms raised. 10 a THORNBACK HEDGEHOG as big as a pony, golden thorns instead of spines. 11 a CANOPY GECKO, a long gold-green lizard clinging upside down, its frilled neck spread. 12 a MOSSHORN ELK, a big elk with moss and small gold flowers growing on its huge antlers, head lowered to charge.
Row 3, THE WALKING GROWTH: 13 a VINE STRANGLER, a walking mass of knotted green-gold vines in a rough man shape, whip-vines lashing. 14 a THORN BRAMBLE, a rolling tangle of thorned golden brambles with a cluster of glowing seed-eyes. 15 a BLOOM HORROR, a giant walking flower on root legs, its gold petals opening round a ring of thorny teeth. 16 a MOSS GOLEM, a heavy shambling body of stone covered in thick emerald moss and tiny gold flowers. 17 a SEEDPOD SWARM, a cloud of glowing golden seedpods with little leaf wings, buzzing as one. 18 a POLLEN WISP, a drifting puff of glowing gold pollen with a faint face.
Row 4, MORE GROWTH: 19 a STRANGLER FIG, a treant made of fig roots still wrapped round a broken white marble column it's pulled up. 20 a MOSSBACK ELDER, a very old huge treant, slow, a garden of moss and ferns on its back. 21 a SPORECAP WALKER, a man-high mushroom on root legs, golden cap, puffing spores. 22 a GOLD SAPLING, a small quick sapling running on root feet, a few gold leaves, furious. 23 a BARK HULK, a hulking brute of overlapping bark plates with huge fists of knotted wood. 24 an IVY LURKER, a flat shape of green-gold ivy peeling itself off a tree trunk with long grabbing tendrils.
Row 5, THE ASCENDANCY'S FELLING CREW: 25 an ASCENDANCY FELLER, a tall Aetherian soldier-lumberjack in white enamel half-plate with gold trim, a long-hafted axe with a glowing blue crystal blade. 26 a FELLING OVERSEER, an Aetherian officer in a white-and-gold coat and a plumed helm, a baton and a ledger, sneering. 27 a SAP TAPPER, an Aetherian in a leather apron with brass sap tanks on his back and a tapping spike. 28 a SAWBLADE CONSTRUCT, a white-and-gold Aetherian machine on four legs with a big spinning round saw blade, blue crystal core. 29 a HAULING GOLEM, a big white stone construct with chains over its shoulders, built to drag felled trunks. 30 a FELLING CAMP WARDEN, an Aetherian guard with a heavy crystal-tipped crossbow and a tower shield.
Row 6, THE RARES AND THE SANCTUARY: 31 OLD BARKJAW, a rare: a colossal bark-chewer beetle as big as a cart, ancient, its shell overgrown with a small grove. 32 THE STRANGLER QUEEN, a rare: a towering vine strangler crowned with huge gold blossoms, long vines trailing behind her. 33 SAPFANG, a rare: a huge canopy lynx with amber sap crusted into gleaming armour on its shoulders and fangs dripping gold. 34 OVERSEER VALEN, a rare: a tall cold Aetherian commander in ornate white-gold felling armour with a two-handed crystal greataxe. 35 a VINE-CHOKED GUARDIAN, an old Aetherian sanctuary guardian construct of white marble, half strangled by golden vines that are moving it like a puppet. 36 a SANCTUARY SHADE, the faint ghost of an old Aetherian keeper in leaf-green robes, tangled in vines, wailing.
```

Slices (creature ids, `caelora_cs14`): `cs_canopy_squirrel`, `cs_goldback_ape`, `cs_honeywing_wasp`, `cs_bark_chewer`,
`cs_bough_python`, `cs_bloated_toad`; `cs_goldcrest_boar`, `cs_canopy_owl`, `cs_amber_mantis`, `cs_thornback_hedgehog`,
`cs_canopy_gecko`, `cs_mosshorn_elk`; `cs_vine_strangler`, `cs_thorn_bramble`, `cs_bloom_horror`, `cs_moss_golem`,
`cs_seedpod_swarm`, `cs_pollen_wisp`; `cs_strangler_fig`, `cs_mossback_elder`, `cs_sporecap_walker`, `cs_gold_sapling`,
`cs_bark_hulk`, `cs_ivy_lurker`; `cs_asc_feller`, `cs_asc_overseer`, `cs_asc_sap_tapper`, `cs_sawblade_construct`,
`cs_hauling_golem`, `cs_asc_camp_warden`; `cs_rare_old_barkjaw`, `cs_rare_strangler_queen`, `cs_rare_sapfang`,
`cs_rare_overseer_valen`, `cs_vine_choked_guardian`, `cs_sanctuary_shade`.

---------------------------------------------------------------------
## SHEET CS15: 30 PROPS, THE CANOPY'S CAVES, THE FELLING CAMP AND LOFTWOOD (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1707, a 6 columns x 5 rows grid = 30 separate prop sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each prop is ONE single object, centred in its own cell with a wide margin, standing upright and seen from a slight 3/4 top-down angle like a top-down RPG map, its base at the bottom of the cell. No ground plane, no cast shadow on the background, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references, lighting from the top-left. Glows are painted as opaque soft colour, never transparent.

Setting: THE GILDED CANOPY on CAELORA, a sacred forest of colossal golden trees growing far too fast on islands above the clouds; under it a grotto of glowing pools and the root system of the fastest-growing tree; the Ascendancy's logging camp; and LOFTWOOD, a village of platforms hung in the branches of one colossal golden tree. Palette: honey gold, amber, emerald, deep bark brown, glowing turquoise and blue-white in the caves.

Props, row by row, left to right:
Row 1, THE GLIMMERPOOLS: 1 a cluster of glowing turquoise sap-crystal growing from wet rock. 2 a tall dripping sap stalactite-and-stalagmite column, glowing gold where the drips run. 3 a patch of glowing blue-white lily pads with closed glowing buds. 4 a hanging curtain of glowing teal moss on a rock lip. 5 a tall lantern fungus, a thin stalk with a glowing blue cap. 6 a stepped cream-coloured travertine lip with water spilling over its ridges, glowing teal.
Row 2, ROOTMOTHER'S HOLLOW: 7 a section of giant golden root wall, a tangle of roots as thick as a man. 8 a natural archway of two great roots grown together over a gap. 9 THE ROOT HEART: a huge knot of roots wrapped round a glowing amber heart of sap, pulsing, the centrepiece of a boss chamber. 10 a thick root gone black and rotten where it's been chewed, round bite marks glowing faint blue. 11 a round Gnawer burrow hole in the earth, ringed with crystal dust and broken rootlets. 12 a cocoon woven of fine golden rootlets hanging from a root.
Row 3, ROOTMOTHER'S HOLLOW AND THE FELLING CAMP: 13 a small pool of glossy amber sap in a ring of roots. 14 a fallen Pruner's gear: long shears, a lantern and a satchel left on a root. 15 a big crystal-powered steam saw rig, a frame of white-and-gold metal with a huge round blade and a glowing blue core. 16 a neat stack of freshly cut golden logs, chained. 17 a cart loaded with brass-bound sap barrels. 18 the stump of a felled giant golden tree, a clean saw cut across it showing gold growth rings.
Row 4, THE FELLING CAMP AND LOFTWOOD: 19 a log sledge with a chained trunk on it. 20 an Ascendancy felling banner on a pole, white with a gold sunburst over a crossed axe. 21 a crystal-powered winch with a drum of heavy chain. 22 timber crates under an oiled canvas tarp, roped down. 23 a rope-bridge railing post with a small glowing lantern hung from it. 24 a hanging basket planter of gold flowers on a rope.
Row 5, LOFTWOOD: 25 a swing hung from a bough on two ropes, a plank seat. 26 a carved keepers' totem post with a leaf crest and ribbons. 27 a big wooden pulley wheel and rope frame for the tree lift. 28 wind chimes made of thin gold leaves and little wooden tubes. 29 a rack of drying herbs and gold leaves on a wooden frame. 30 a small woven-branch shrine to the tree with candles and offerings of fruit.
```

Slices (`caelora_cs15`): `cs_sap_crystal_cluster`, `cs_sap_column`, `cs_glow_lilies`, `cs_glow_moss_curtain`,
`cs_lantern_fungus`, `cs_travertine_lip`; `cs_root_wall`, `cs_root_arch`, `cs_root_heart`, `cs_gnawed_root`,
`cs_gnawer_burrow`, `cs_root_cocoon`; `cs_amber_sap_pool`, `cs_pruner_gear`, `cs_crystal_saw_rig`, `cs_gold_log_stack`,
`cs_sap_barrel_cart`, `cs_felled_stump`; `cs_log_sledge`, `cs_felling_banner`, `cs_crystal_winch`, `cs_tarp_crates`,
`cs_rope_rail_lantern`, `cs_hanging_planter`; `cs_bough_swing`, `cs_keepers_totem`, `cs_lift_pulley`,
`cs_leaf_chimes`, `cs_herb_drying_rack`, `cs_branch_shrine`.

---------------------------------------------------------------------
## SHEET CS16: 36 TREE CROWNS SEEN FROM DIRECTLY ABOVE (paste this whole block)

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is the CROWN OF ONE TREE (or one small clump of crowns grown together) seen from DIRECTLY OVERHEAD, a bird's-eye view looking straight down, like a tree on a satellite map: a rounded mass of leaves with NO trunk, NO roots and NO ground visible, lit from the top-left so the crown has a bright side and a shaded side, with soft self-shadow between the leaf clumps. Each crown is centred in its cell with a wide margin and does not touch its neighbours or the edge. Irregular natural outlines, never perfect circles. No cast shadow on the background, no text, no labels, no grid lines, no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style.

Setting: a sacred forest of colossal golden-leaved trees on CAELORA, seen from high above, the kind of view you'd get looking down off a branch hundreds of feet up. Palette: honey gold, amber, warm yellow, emerald, olive, with some rust and red-gold.

Crowns, row by row, left to right:
Row 1, BIG GOLDEN CROWNS: six large broad crowns of golden leaves, each a different outline and a slightly different gold, from pale yellow-gold to deep amber.
Row 2, SMALLER GOLDEN CROWNS: six smaller rounded golden crowns, tighter and denser, a few with a single bough sticking out.
Row 3, GOLD AND GREEN: six crowns mixing gold and emerald leaves, a couple mostly green with gold edges, one olive with gold patches.
Row 4, WEEPING GOLD: six weeping-willow crowns from above, a starburst of long hanging gold fronds spreading from the centre, each different.
Row 5, IN BLOOM AND TURNING: two crowns covered in small white and gold blossoms, two red-gold autumn crowns, one crown with turquoise-glowing fruit, one sparse young crown with gaps between its branches.
Row 6, THE COLOSSAL AND THE CLUMPED: two huge colossal crowns that fill most of their cells, deep gold with darker hollows; two clumps of three crowns grown into each other; one clump of two, gold and green; one crown with a pale mist caught in its top.
```

Slices (`caelora_cs16`): `cs_crown_gold_a`, `cs_crown_gold_b`, `cs_crown_gold_c`, `cs_crown_gold_d`, `cs_crown_gold_e`,
`cs_crown_gold_f`; `cs_crown_small_a`, `cs_crown_small_b`, `cs_crown_small_c`, `cs_crown_small_d`, `cs_crown_small_e`,
`cs_crown_small_f`; `cs_crown_mixed_a`, `cs_crown_mixed_b`, `cs_crown_mixed_c`, `cs_crown_mixed_d`, `cs_crown_mixed_e`,
`cs_crown_mixed_f`; `cs_crown_weeping_a`, `cs_crown_weeping_b`, `cs_crown_weeping_c`, `cs_crown_weeping_d`,
`cs_crown_weeping_e`, `cs_crown_weeping_f`; `cs_crown_bloom_a`, `cs_crown_bloom_b`, `cs_crown_autumn_a`,
`cs_crown_autumn_b`, `cs_crown_fruit`, `cs_crown_young`; `cs_crown_colossal_a`, `cs_crown_colossal_b`,
`cs_crown_clump3_a`, `cs_crown_clump3_b`, `cs_crown_clump2`, `cs_crown_misty`. Then
`tools/make_canopy_backdrop.py` builds the three layers from these instead of the side-view trees.

---------------------------------------------------------------------
## SHEET CS17: 36 TILES, FOREST FROM ABOVE, THE CAVES, LOFTWOOD, THE GNAWERS AND WALLS (paste this whole block)

```
Generate ONE image, 2048x2048, a 6 columns x 6 rows grid = 36 separate SQUARE GROUND TILES, each about 341x341, each one filling its whole cell edge to edge. Every tile must be SEAMLESSLY TILEABLE on all four sides: anything crossing an edge continues exactly on the opposite edge. STRICTLY TOP-DOWN, as seen from directly overhead like a map: no perspective, no vanishing point, no horizon, no lines converging, no framed pool or rim, no single centred object. Each tile is a flat repeating surface that could be laid a hundred times in a row with no seam. A thin dark gutter between tiles. No characters, no text, no labels. Painterly semi-realistic, World of Warcraft Classic art style, even lighting with no vignette or border.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: a sacred forest of colossal golden trees, a grotto of glowing pools, the roots of a giant tree, a village hung in the branches, the alien Gnawers' tunnels, and white marble halls.

Tiles, row by row, left to right:
Row 1, A FOREST SEEN FROM FAR ABOVE (as if looking down from a branch hundreds of feet up; every crown small, packed edge to edge): 1 dense golden treetops, no gaps. 2 mixed gold and emerald treetops. 3 golden treetops half lost in a pale gold-green haze, soft and far away. 4 the dark forest floor seen far below through the canopy, deep shadow, ferns and fallen gold leaves. 5 red-gold autumn treetops. 6 golden treetops with a few tiny meadow clearings between them.
Row 2, THE GLIMMERPOOLS: 7 wet blue-grey pool stone, smooth and glistening. 8 cream travertine with fine wavy flow ridges, flat from above. 9 glowing teal cave moss. 10 dark rock crusted with glowing gold sap. 11 dripping lichen-streaked cave rock, a WALL surface, darker. 12 dark wet earth flecked with tiny glowing blue specks.
Row 3, ROOTMOTHER'S HOLLOW: 13 a floor of thick golden roots woven tightly together. 14 polished heartwood with curving growth rings, flat from above. 15 deep furrowed tree bark, a WALL surface. 16 glossy amber sap pooled thinly over wood. 17 blackened rotting root wood with round blue-glowing bite marks. 18 dark loam threaded with fine gold rootlets.
Row 4, LOFTWOOD: 19 broad bark-edged platform planks with knots, running one way. 20 a lattice floor of woven living branches. 21 thatch of overlapping big gold leaves. 22 polished honey-coloured heartwood boards. 23 old mossy boards with gold flowers in the cracks. 24 rope netting stretched tight over planks.
Row 5, THE GNAWERS' WORKINGS: 25 grey rock bored through with smooth round holes. 26 ground covered in pale blue crystal dust and grit. 27 pale grey-violet chitin flakes and shed husks. 28 blue crystal chewed down to stubs in grey rock. 29 grey stone etched with spiralling Gnawer tooth marks. 30 grey-violet slime over dark stone, faintly glowing blue.
Row 6, WALLS FOR THE ROUTE'S NEXT DUNGEONS (each a WALL surface): 31 white marble block wall with thin gold seams. 32 a library wall of old bookshelves packed with spines. 33 a palace wall of gold-leafed panels and white pilasters. 34 a crystal vault wall of blue crystal blocks. 35 ivory brick in a running bond. 36 ruined marble wall, cracked, with ivy.
```

Slices (`caelora_cs17`): `cs_far_canopy_gold`, `cs_far_canopy_mixed`, `cs_far_canopy_haze`, `cs_far_forest_floor`,
`cs_far_canopy_autumn`, `cs_far_canopy_clearings`; `cs_pool_stone`, `cs_travertine`, `cs_glow_moss`, `cs_sap_rock`,
`cs_wall_lichen_drip`, `cs_glowspeck_earth`; `cs_woven_roots`, `cs_heartwood_rings`, `cs_wall_deep_bark`, `cs_sap_glaze`,
`cs_rot_root`, `cs_rootlet_loam`; `cs_platform_planks`, `cs_branch_lattice`, `cs_leaf_thatch`, `cs_heartwood_boards`,
`cs_mossy_boards`, `cs_rope_net`; `cs_bored_rock`, `cs_crystal_dust`, `cs_chitin_litter`, `cs_chewed_crystal`,
`cs_tooth_etched_stone`, `cs_gnawer_slime`; `cs_wall_white_marble`, `cs_wall_bookshelves`, `cs_wall_palace_gold`,
`cs_wall_crystal_vault`, `cs_wall_ivory_brick`, `cs_wall_ruined_marble`.

---------------------------------------------------------------------
## SHEET CS18: 24 CREATURES, THE EXPANSE, THE REACHES AND SPARES FOR THE LENSWOLD (paste this whole block)

```
Generate ONE sprite sheet image, 2048x1365, a 6 columns x 4 rows grid = 24 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

Setting: CAELORA, the AETHERIANS' floating continent above the clouds: golden meadows and white stone, broken storm-swept islands over cloud, sacred golden forests, old colleges of learning. The Aetherians are tall, elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

Creatures, row by row, left to right:
Row 1, THE SHATTERED REACHES: 1 a SPANFALL HARPY, a young harpy with pale grey and gold feathers, screeching. 2 a GALE SPRITE, a swirl of wind with a bright core and little whirling arms, bigger and wilder than a breeze. 3 a STORMREACH HARPY, a dark storm harpy with sparking feathers and torn wings. 4 a SPARK IMP, a tiny crackling blue imp of static. 5 a LOWMERE LOOTER, a ragged Aetherian scavenger with a stolen ornate lamp and a knife. 6 a MOURNING SPECTRE, the grey ghost of an Aetherian holding a broken lantern, weeping.
Row 2, THE SHATTERED REACHES: 7 a VAPOUR HAUNT, a cold white mist shaped like a drowned sailor with a coil of rope. 8 a RUIN SHADE, a shadow cast by nothing, crouched among broken stone. 9 a CRACKED RUNE GOLEM, a squat rune golem cracked open, cyan light leaking from the splits. 10 a SPLINTER SHARD, a jagged spinning cluster of blue crystal splinters. 11 a MIST PROWLER, a lean grey cat-like beast made half of fog, eyes glowing white. 12 a STORM HARPY, a big harpy with storm-blue wings and a crest of lightning-white feathers.
Row 3, THE WHITE EXPANSE AND THE CISTERN: 13 a GLASSWATER CRAB, a big crab with a clear crystal shell. 14 a MEADOW HARE grown wild, big as a dog, white and gold, kicking. 15 a GOLDEN DRAKELING, a small gold dragon-like lizard with crystal wing-fins. 16 a CISTERN EEL, a long pale eel glowing blue along its sides. 17 a SLUICE CONSTRUCT, a stocky brass-and-marble machine with sluice-gate arms. 18 a SHARDLIGHT BAT, a bat with crystal-veined wings that glow.
Row 4, SPARES FOR THE LENSWOLD: 19 a PAGE GOLEM, a shambling figure built of stacked books and loose pages. 20 a LENS WARDEN, a floating ring of crystal lenses round a bright eye. 21 a QUILLWING, a bird whose feathers are writing quills dripping ink. 22 an ESCAPED HOMUNCULUS, a small grey-skinned lab creature with crystal growths and a cracked collar. 23 a STARCHART SPECTRE, a ghost made of drifting constellation lines. 24 a BRASS ORRERY CONSTRUCT, a walking orrery of brass rings and glowing crystal planets.
```

Slices (creature ids, `caelora_cs18`): `cs_spanfall_harpy`, `cs_gale_sprite`, `cs_stormreach_harpy`, `cs_spark_imp`,
`cs_lowmere_looter`, `cs_mourning_spectre`; `cs_vapour_haunt`, `cs_ruin_shade`, `cs_cracked_rune_golem`,
`cs_splinter_shard`, `cs_mist_prowler`, `cs_storm_harpy`; `cs_glasswater_crab`, `cs_meadow_hare`, `cs_golden_drakeling`,
`cs_cistern_eel`, `cs_sluice_construct`, `cs_shardlight_bat`; `cs_page_golem`, `cs_lens_warden`, `cs_quillwing`,
`cs_escaped_homunculus`, `cs_starchart_spectre`, `cs_orrery_construct`.

---------------------------------------------------------------------
## SHEETS CB1 AND CB2: 16 COMBAT BACKGROUNDS FOR THE CAELORA ROUTE (8 a sheet, 4 x 2)

Kyle, 28 Nov 2026: "For the background you can do 4x2 you know - so 8 per prompt". These are the pictures behind a
fight (`assets/backgrounds/<folder>/`, picked by `world/combat_backgrounds.py` from the zone or subzone you're fighting
in). Every Caelora fight borrows `sky`, `crystal` or `fantasy_forest` today. Two sheets, eight each, sliced 4 x 2 into
`assets/backgrounds/caelora/` under the names listed (`tools/slice_background_sheets.py` gets a 4 x 2 mode when they
land).

**Priority:** CB1 first (the Canopy and its caves are on it, the zone being built now).

---------------------------------------------------------------------
### SHEET CB1: THE GILDED CANOPY, ITS CAVES, AND THE REACHES' UNDERGROUND (paste this whole block)

```
Generate ONE image, 2816x768, a grid of 4 columns x 2 rows = 8 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Setting: CAELORA, the Aetherians' floating continent above the clouds: white marble and gold, blue crystal, a sacred forest of colossal golden trees growing far too fast.

Backdrops, row by row, left to right:
Row 1: 1 A FOREST OF COLOSSAL GOLDEN TREES: trunks wider than houses rising out of frame, gold leaves drifting down through shafts of sunlight, a floor of gold leaf litter and emerald moss, a mossy branch-bridge crossing behind, a gap showing more treetops far below. 2 AN IMPERIAL LOGGING CAMP in the golden forest: a white-and-gold crystal-powered saw rig, stacks of cut gold logs, felled giant stumps, white banners with a gold sunburst, wood chips over the moss. 3 A WHITE MARBLE SANCTUARY BEING SWALLOWED BY FOREST: broken columns wrapped in golden vines and roots, a cracked dome with a tree growing through it, moss over the steps, green-gold light. 4 WHERE THE ROOTS BREAK THE SURFACE: huge golden roots heaving out of torn earth, some blackened and chewed with round bite marks glowing faint blue, crystal dust on the ground, a colossal trunk behind.
Row 2: 5 A GROTTO OF GLOWING POOLS: stepped cream terraces of water glowing turquoise and blue-white, wet stone, glowing lily pads and lantern fungi, roots coming down through the roof, all the light coming from the water. 6 DEEP INSIDE THE ROOTS OF A GIANT TREE: walls and ceiling of enormous golden roots, a floor of woven roots and loam, amber sap glowing in pools, a faint pulsing amber glow ahead. 7 A WOODEN PLATFORM HIGH IN A GIANT GOLDEN TREE: plank decking with rope railings and lanterns, treehouses on other branches behind, a colossal trunk at one side, and between the boughs a long drop to treetops far below. 8 A NARROW CRACK IN ROCK WITH A CRYSTAL VEIN running through it: blue crystal down the walls, round smooth tunnels bored across the crack, crystal dust on the floor, cold blue light.
```

Slices (`assets/backgrounds/caelora/`): `cb_gilded_canopy`, `cb_felling_camp`, `cb_strangled_sanctuary`,
`cb_rootward`; `cb_glimmerpools`, `cb_rootmothers_hollow`, `cb_loftwood`, `cb_severed_vein`.

---------------------------------------------------------------------
### SHEET CB2: THE WHITE EXPANSE AND THE SHATTERED REACHES (paste this whole block)

```
Generate ONE image, 2816x768, a grid of 4 columns x 2 rows = 8 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Setting: CAELORA, the Aetherians' floating continent above the clouds: golden meadows and white marble, blue crystal, a sea of cloud below, and the broken islands of a recent cataclysm.

Backdrops, row by row, left to right:
Row 1: 1 A GOLDEN MEADOW ON A FLOATING ISLAND: pale gold grass and blue sky-flowers, white marble ruins and a crystal pylon, the island's edge falling away to a bright sea of cloud, other islands floating far off, the sun high and warm. 2 OLD AETHERIAN WATERWORKS UNDER A MEADOW: marble channels of glowing pale-blue water, brass valve wheels, crystal growing out of the walls, arches into the dark. 3 A BROKEN ISLAND AFTER A CATACLYSM: cracked grey rock and storm-flattened grass, a snapped crystal anchor-chain trailing off the edge, fragments of island drifting in the air, a dark storm sky with gold light breaking through, a half-fallen white tower. 4 A REFUGEE CAMP ON A LEDGE: patched canvas tents, crates and salvaged marble, the broken wall of an old white fort, rope bridges to small floating rocks, cloud below.
Row 2: 5 STORM-SWEPT ROCK STACKS in the sky: tall grey stacks with ragged nests, lightning in dark cloud, rain sheeting sideways, crackling blue light on wet stone. 6 A FIELD OF OLD CRYSTAL PYLONS: tall white-and-gold pylons, some cracked and sparking, some fallen, broken constructs half buried in the grass, arcs of blue light between them. 7 A SHELF OF GRAVES ON A BROKEN ISLAND: white stone markers leaning in pale grass, the bones of the fallen ring laid out by the living, mourning ribbons, cold mist rising off the edge. 8 THE UNDERSIDE OF A FLOATING ISLAND: huge hanging roots and broken rock overhead, a ledge of root and stone, open sky and cloud far below through the gaps, heavy chains running down, a glowing crystal anchor in the distance.
```

Slices (`assets/backgrounds/caelora/`): `cb_white_expanse`, `cb_cistern_grotto`, `cb_shattered_reaches`, `cb_anchorhold`;
`cb_stormreach`, `cb_pylon_fields`, `cb_boneshelf`, `cb_hanging_deep`.

When they land, `caelora` goes into `world/combat_backgrounds.py` and each zone, subzone and cave points at its own.
