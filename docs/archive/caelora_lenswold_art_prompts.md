> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The Lenswold and the Meridian Athenaeum: art prompts (CS19 and CB3)

Kyle, 28 Nov 2026, on the Lenswold: "A sealed academy reopens", all four enemy kinds, and the dungeon, "a lvl 18-23
sprawling dungeon", nine bosses on two layers. Same sheet limits as `caelora_start_art_prompts.md`: **never more than 36
creatures in a sheet; combat backgrounds eight a sheet.** Both sheets here are full.

What it covers, and why:

- **CS19, 36 creatures.** Everything in the Lenswold and the Athenaeum that wears borrowed art today
  (`tools/build_lenswold_content.py`, `tools/build_meridian_athenaeum_content.py`): the zone's four rares, the two cave
  bosses, the dungeon's nine bosses and its new trash, and thirteen Lenswold kinds that share a picture with another
  zone's creature. Every one is already written against the id below, so it takes its art the moment it's sliced.
- **CB3, eight combat backgrounds.** The Lenswold, two of its subzones, Lowstair, both caves and both of the
  Athenaeum's floors. Today they all borrow the White Expanse's and the Cistern's backdrops.

**What we don't draw again:** the Gnawer family look is fixed by CS13 (pale grey-violet chitin, no eyes, a round
crystal-grinding mouth glowing faint blue); every Gnawer below follows it. The page golem, the bookswarm, the ink thrall,
the starchart spectre, the lens warden and the archive sentinel already exist (CS10 and CS11).

**References to attach (at most three):** `assets/creatures/cs_archive_sentinel.png`,
`assets/creatures/cs_boss_last_librarian.png` and `assets/creatures/cs_gnawer_climber.png`.

Slicing: creatures with `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_cs19 --stage`,
backgrounds into `assets/backgrounds/caelora/` under the names listed, in the order listed.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS19 | 36 creatures: the Lenswold, its caves, the Meridian Athenaeum | 2048x2048 | 6 x 6 (341) | magenta |
| CB3 | 8 combat backgrounds: the Lenswold and the Athenaeum | 2816x768 | 4 x 2 (704x384) | none |

---------------------------------------------------------------------
## SHEET CS19: 36 CREATURES, THE LENSWOLD AND THE MERIDIAN ATHENAEUM (paste this whole block)

```
Generate ONE sprite sheet image, 2048x2048, a 6 columns x 6 rows grid = 36 separate creature sprites, each cell about 341x341. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

Setting: THE LENSWOLD, on CAELORA, the AETHERIANS' floating continent above the clouds: a great island stepping down in white-marble terraces, the old heart of Aetherian learning. White marble, deep blue, silver, pale gold and cyan. At the top stands the MERIDIAN ATHENAEUM, a vast academy shut for four hundred years that has started working again on its own: its constructs back at their tasks, its specimens loose, its dead scholars still keeping their hours. The Aetherians are tall and elegant, with pale blue-grey or bronze skin, softly glowing eyes and natural crystal growths.

THE GNAWERS (numbers 3 and 34) share one family look: pale grey-violet chitin like old bone, no eyes at all, a round mouth ringed with rows of crystal-grinding teeth glowing faint blue, segmented bodies, hooked legs for clinging, blue crystal dust caked in the joints. Alien, wrong and patient.

Creatures, row by row, left to right:
Row 1, THE LENSWOLD'S RARES AND CAVE BOSSES: 1 HEAD GARDENER UNIT SEVEN, a tall old brass-and-marble garden construct with long shear-blade arms and a watering-can head, ivy grown through its joints. 2 THE THING IN CASE TWELVE, a hunched, many-jointed specimen of grey flesh and crystal with a broken glass case-lid still stuck to its back, a faded number 12 painted on the glass. 3 THE UNDERSIDE MOTHER, a huge Gnawer brood-mother with a swollen egg-sac, hanging-claws spread. 4 REQUISITIONER DACE, a stern Aetherian Ascendancy quartermaster in white-and-gold armour with a sunburst tabard, a ledger chained to his belt and a heavy rod of office. 5 SPECIMEN NINE, a bloated hulk grown from many specimens fused together, mould and crystal blooming across its body. 6 THE MERIDIAN ENGINE, a towering instrument-construct of brass rings, marble and a great crystal needle pointing straight down, rings turning round it.
Row 2, THE LENSWOLD'S SLOPE: 7 a TOPIARY SENTINEL, a slim garden construct with a body of neat clipped hedge over a brass frame, shears for hands. 8 an OVERGROWN TOPIARY, a walking hedge four hundred years unclipped, wild and shaggy, a brass frame showing through the leaves. 9 a FERAL FAMILIAR, a scholar's small winged familiar gone wild, cat-sized, sparks crackling off its fur. 10 a GLASS-SKINNED SPECIMEN, a lean crawling creature with clear glass-like skin, its veins and bones visible through it. 11 a LOOSE LAB HOUND, a lean brass-and-marble construct dog with a collar tag and a cracked crystal eye. 12 a PLUMB-LINE WISP, a small pale light hanging from a fine glowing thread straight down, like a weight on a string.
Row 3, THE CAVES AND THE ACADEMY: 13 a SPECIMEN HOUND, a pale hairless hound bred in a lab, ribs showing, a numbered brass tag in its ear. 14 a MEASURING CONSTRUCT, a squat marble construct carrying callipers, a plumb bob and a spirit level as weapons. 15 a RIFT-WALL CRAWLER, a flat many-legged crawler with a crystal-flecked back, clinging to a rock wall. 16 a DOWNWARD WISP, a cold blue light dripping downward in a long tail, like a falling tear. 17 a STATION KEEPER'S ECHO, the faint glowing ghost of an Aetherian scholar in a work apron holding a slate. 18 FALLEN STARLIGHT, a jagged chip of a fallen star, white-gold and burning, sparks trailing off it.
Row 4, THE MERIDIAN ATHENAEUM: 19 an ATHENAEUM DOORWARDEN, a broad white marble construct with a gavel-shaped fist and a door-bar across its back. 20 a LECTURE HALL PHANTOM, the ghost of an Aetherian student in an academic gown, chalk dust drifting from its hands. 21 a SPARK-ARM PROTOTYPE, an unfinished workshop construct, one arm a crackling spark-coil, exposed wiring and bolts. 22 an ARTIFICE APPRENTICE, a young-looking Aetherian artificer in a scorched leather apron and goggles, a soldering rod glowing in one hand. 23 a FELLOW'S REVENANT, an undead Aetherian scholar in a tattered fellow's gown and gold chain of office, skin dry and grey. 24 a DEEP-LENS SHARD, a hovering shard of a giant lens, cold blue light refracting through it.
Row 5, THE SEALED WING AND THE FIRST BOSSES: 25 a SEALED SPECIMEN, a misshapen beast of muscle and crystal with a rusted iron collar and a broken chain. 26 a FOUNDER'S WARDEN, a tall silver-and-deep-blue construct with a seal-stamp shield and a lantern in its chest. 27 a SEALED FELLOW, the ghost of a scholar wrapped in faded sealing ribbons, eyes glowing, mouth open in a lecture. 28 THE PROCTOR, an exam construct of marble and brass with an hourglass in its chest, a long rod in one hand and a huge red pen in the other. 29 ASTRONOMER VENN'S ECHO, the ghost of an elderly Aetherian woman astronomer in a starry robe, a star chart unrolling round her and stars falling from her hands. 30 THE KEEPER OF THE INDEX, a towering golem built of thousands of catalogue cards and brass drawer-fronts, books orbiting it.
Row 6, THE ATHENAEUM'S BOSSES: 31 THE MASTERWORK, a grand construct of polished brass, marble and blue crystal, many arms holding tools, the finest thing a workshop ever built. 32 DEAN AURELIAN VEY, an undead Aetherian dean in a heavy black-and-gold gown and mortarboard-like crown, a great key on a chain, one hand raised to dismiss. 33 THE FOUNDING SPECIMEN, an ancient colossal beast of grafted parts, old stitches of brass across its body, chained but broken free. 34 THE BREACH-QUEEN, a huge Gnawer queen rearing up, a crown of grinding mouths, crystal dust pouring off her. 35 THE DOWNWARD LENS, a great floating lens-instrument in a brass ring the size of a door, a burning white beam pointing down, something dark looking up through the glass. 36 ARCHMAGISTER SOLENNE, a commanding ghost of an Aetherian woman archmagister in white-and-silver founder's robes, a great glowing seal held up in both hands, crystals crowning her brow.
```

Slices (creature ids, `caelora_cs19`): `cs_rare_unit_seven`, `cs_rare_case_twelve`, `cs_rare_underside_mother`,
`cs_rare_requisitioner_dace`, `cs_boss_specimen_nine`, `cs_boss_meridian_engine`; `cs_topiary_sentinel`,
`cs_overgrown_topiary`, `cs_feral_familiar`, `cs_glass_skinned_specimen`, `cs_loose_lab_hound`, `cs_plumb_line_wisp`;
`cs_specimen_hound`, `cs_measuring_construct`, `cs_rift_wall_crawler`, `cs_downward_wisp`, `cs_station_keeper_echo`,
`cs_fallen_starlight`; `cs_athenaeum_doorwarden`, `cs_lecture_phantom`, `cs_spark_arm_prototype`,
`cs_artifice_apprentice`, `cs_fellows_revenant`, `cs_deep_lens_shard`; `cs_sealed_specimen`, `cs_founders_warden`,
`cs_sealed_fellow`, `cs_boss_the_proctor`, `cs_boss_astronomer_venn`, `cs_boss_keeper_of_the_index`;
`cs_boss_the_masterwork`, `cs_boss_dean_vey`, `cs_boss_founding_specimen`, `cs_boss_breach_queen`,
`cs_boss_downward_lens`, `cs_boss_archmagister_solenne`.

After slicing, rerun `tools/build_lenswold_content.py` and `tools/build_meridian_athenaeum_content.py` so the sprite
rules pick up the new art.

---------------------------------------------------------------------
### SHEET CB3: THE LENSWOLD, ITS CAVES AND THE MERIDIAN ATHENAEUM (paste this whole block)

```
Generate ONE image, 2816x768, a grid of 4 columns x 2 rows = 8 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Setting: THE LENSWOLD, on CAELORA, the Aetherians' floating continent above the clouds: an island stepping down in white-marble terraces, the old heart of Aetherian learning. White marble, deep blue, silver, pale gold and cyan, and at the top a vast shut academy whose lamps have come back on.

Backdrops, row by row, left to right:
Row 1: 1 WHITE MARBLE TERRACES CLIMBING A SLOPE: broad paved steps and balustrades, tall slender columns, a grand academy with blue-lit windows at the very top of the slope, clouds far below past the terrace edge, a clear bright sky. 2 GEOMETRIC ACADEMY GARDENS: clipped hedges in precise shapes, reflecting pools, a giant brass orrery turning overhead on its arms, a huge telescope on a plinth, gold light. 3 FLOATING RESEARCH PLATFORMS: a marble platform with brass instruments and needles all pointing down, glowing light bridges running to other platforms, open sky and cloud below, the slope's edge behind. 4 A COLLEGE QUAD ON A TERRACE: lecture halls of white stone with blue slate roofs, a flight of steps up to the next terrace, lamps and banners, a stone fountain, warm evening light.
Row 2: 5 OLD SPECIMEN LABORATORIES UNDERGROUND: square stone rooms lined with tall glass cases, many cracked and broken outward, specimen jars on shelves, a few cases still lit a sickly green. 6 A DEEP RIFT UNDER AN ACADEMY: a jagged natural crack in white stone, brass instrument stations bolted to the walls, cables running down into the dark, a cold blue glow from below. 7 INSIDE A GRAND SHUT ACADEMY: a huge library hall with pillars and towering bookshelves, books floating off the shelves, lamps lit by themselves, dust in shafts of blue light. 8 A SEALED VAULT DEEP BENEATH AN ACADEMY: an eight-sided chamber of dark stone and silver seals carved into the floor, a great sealed door, faint chains of light across the walls, an eerie stillness.
```

Slices (`assets/backgrounds/caelora/`): `cb_lenswold`, `cb_orrery_gardens`, `cb_drift_platforms`, `cb_lowstair`;
`cb_specimen_vaults`, `cb_undercroft`, `cb_athenaeum_academy`, `cb_athenaeum_sealed_wing`.

Wiring after slicing (`world/combat_backgrounds.py`): the Lenswold, Lowstair, the two caves and both Athenaeum floors
swap from their borrowed backdrops to these; the Orrery Gardens and the Drift Platforms go in as subzone backdrops.
