> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The Crownlands: art prompts (CS25 and CB6)

Kyle, 29 Nov 2026: "Houses vs Ascendancy", "A great estate", "Ascendancy forces, Garden beasts, Woken guardians",
"A great processional", and after the first draft, "crownlands looks to similar to lenswold". So everything here is
WARM: honey gold, amber, turquoise water, gold palace stone, never the Lenswold's cool white marble and silver. Same
sheet limits as `caelora_start_art_prompts.md`: **never more than 36 creatures in a sheet; combat backgrounds eight a
sheet.**

- **CS25, 24 creatures.** Everything in the Crownlands that wears borrowed art today
  (`tools/build_crownlands_content.py`): the estates' loose beasts, the gardens gone wild, the woken founders and their
  guardians, the levy's assessor and its checkpoint construct, the Valcrest household guard, the grotto's two kinds,
  the six rares and the two cave bosses. **Not drawn again:** the Ascendancy's legionaries, lancers, binders,
  inquisitors, sentinels, wardens, storm callers and walkers (already drawn).
- **CB6, eight combat backgrounds** for the Crownlands, Ardenhall's island and the two caves. Today they borrow the
  sky and crystal sets.

**References to attach (at most three):** `assets/creatures/ae_legionary.png`, `assets/creatures/cs_canopy_lynx.png`
and `assets/creatures/cs_archive_sentinel.png`.

Slicing: creatures with `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_cs25_26 --stage`,
then rerun `tools/build_crownlands_content.py` and `tools/build_hidden_content.py` so the sprite rules pick up the new art.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS25 + CS26 | 28 creatures: the Crownlands and its caves, plus the Salar's four (column 7) | 2044x1168 | 7 x 4 (292) | magenta |
| CB6 | 8 combat backgrounds: the Crownlands | 2816x768 | 4 x 2 (704x384) | none |

---------------------------------------------------------------------
## SHEET CS25 + CS26: 28 CREATURES, THE CROWNLANDS AND THE SALAR (paste this whole block)

```
Generate ONE sprite sheet image, 2044x1168, a 7 columns x 4 rows grid = 28 separate creature sprites, each cell about 292x292. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art (the flamingo is a soft salmon-coral, never magenta or hot pink). Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature. No bears.

The first SIX columns are the Crownlands. The SEVENTH column, on the right of every row, is a different place, THE SALAR (described after the Crownlands), and its four creatures keep that place's own white-salt and deep-blue look.

Setting: THE CROWNLANDS, on CAELORA, the AETHERIANS' floating continent above the clouds: the grand heartlands round their capital, golden grassland and poppies, a great processional avenue of warm sandstone and gold pillars with turquoise canals, noble estates and their gardens, marble founders on their plinths. Warm honey gold, amber, turquoise and gold palace stone. The noble houses' beasts have run wild since the houses fled; the Ascendancy, an imperial military in white and gold with a sunburst, holds the road. The Aetherians are tall and elegant, with pale blue-grey or bronze skin, softly glowing eyes and small natural crystal growths.

Setting for column 7 only: THE SALAR, the great salt flat of Uyuni from the Bolivian altiplano, come whole into a floating world above the clouds: blinding white salt crust in six-sided plates, a stretch of rainwater lying on it like a mirror of the sky, a black rock island of giant cardon cactus, a red lagoon, steaming geysers. Thin bright air, hard sunlight, deep blue sky.

Creatures, row by row, left to right (columns 1 to 6 the Crownlands, column 7 the Salar):
Row 1, THE ESTATES' BEASTS AND THE GARDENS: 1 a GILDED HART, a tall elegant stag with gold-tipped antlers and a golden-brown coat, a torn silk ribbon on one antler. 2 an ESTATE HUNTING LYNX, a sleek tawny hunting lynx in a jewelled collar with a small bell, ears tufted, crouched to pounce. 3 a SUNWING FALCON, a big golden falcon with sun-orange wings, a broken hunting jess on its leg, stooping. 4 a RUNAWAY TOPIARY, a clipped garden hedge sculpture of a beast pulled up out of its bed, roots trailing, leaves overgrown at the edges. 5 a GILDED PEAFOWL, a huge peacock with a fan of gold and turquoise eyes spread wide and glowing, an angry beak. 6 a HONEYGUARD WASP, a fat golden wasp the size of a dog, amber wings, honey dripping off its sting. Column 7, THE SALAR: a SALT FLAMINGO, a tall Andean flamingo in soft salmon-coral and white with black wing edges and a black-tipped hooked bill, wings half open, mud and salt crust on its legs, angry.
Row 2, THE GARDENS AND THE ROAD: 7 a MENAGERIE APE, a powerful golden-furred great ape with broken iron shackles and chain on both wrists. 8 a LEVY ASSESSOR, an Aetherian imperial tax official in white and gold robes with a sunburst sash, a ledger chained to his belt and a glowing arcane stamp raised like a weapon. 9 a CHECKPOINT CONSTRUCT, a white-and-gold imperial construct shaped like a walking toll barrier, a striped barrier arm for one limb and a sunburst on its chest. 10 a WOKEN FOUNDER'S STATUE, a cracked marble statue of a robed noble founder climbing down off its plinth, gold leaf flaking, eyes glowing. 11 a MONUMENT SENTINEL, a gilded marble halberdier statue in ancient armour, moving stiffly, a long gold halberd. 12 a PLINTH WISP, a small floating light of warm gold and white, a faint face in it, votive sparks round it. Column 7, THE SALAR: a SALT CRUST WALKER, a hulking creature made of the salt flat itself, plates of white six-sided salt crust stacked into a heavy body and arms, the cracks between them glinting, a little pink lagoon crust on its back, standing up out of the flat.
Row 3, THE ISLES, THE BASTIDE AND THE GROTTOES: 13 a MARBLE HOUND, a marble guardian hound statue come to life, gold collar, cracks glowing along its body. 14 a VALCREST HOUSEHOLD GUARD, an Aetherian house guard in deep blue-and-silver Valcrest livery over imperial armour, a halberd, a worried hard face. 15 a SHELL-ROOM CRAWLER, a big crab-like creature crusted all over with ornamental seashells and pearls from a grotto's walls. 16 a FOLLY WISP, a playful spirit of fountain water and party lanterns, turquoise and gold, spray around it. 17 THE EMPEROR STAG, a colossal golden stag with a crown of antlers hung with old silk banners, a mane of gold. 18 THE HEDGE WYRM, a long serpent of woven hedge and thorns and gold scales coiling, a mouth of thorns. Column 7, THE SALAR: MALLKU, a colossal Andean condor king, black plumage with a white collar ruff and white wing patches, a fleshy grey crest and wattle, wings spread wide enough to fill the cell, enormous talons, an old scarred proud bird.
Row 4, RARES AND BOSSES: 19 TOLLMASTER AURIN DASKELL, a plump Aetherian imperial tollmaster in rich white-and-gold robes, rings on every finger, a heavy toll stamp in one hand and a purse in the other. 20 THE FIRST FOUNDER, a towering ancient marble statue of a crowned noble founder holding a sceptre, gold inlay glowing, an oath carved on its chest. 21 CASTELLAN DOVRIN QUELL, a grim Aetherian garrison commander in heavy white-and-gold imperial plate with a sunburst cloak, a broadsword, a ring of keys at his belt. 22 GATE-CAPTAIN LYSENNE ORROW, a proud Aetherian woman officer on foot with a long gold lance, white-and-gold armour, a plumed helm under one arm. 23 SOVEREIGN, a magnificent gilded lion with a golden mane and a broken jewelled collar, roaring. 24 LORD-WARDEN ILVANE KESTRANE, a tall cold Aetherian lord in ornate white, gold and black imperial armour, a long sword, a ring of glowing house seals floating round his off hand. Column 7, THE SALAR: THE SALT THAT REMEMBERS, a towering weeping figure of salt shaped like a woman with a mountain for shoulders, white and grey crystal with the sky reflected in her, salt water running down her face like tears and pooling at her feet, steam curling round her, sorrowful rather than fierce.
```

Slices (creature ids, `caelora_cs25_26`, reading order, seven a row): `cw_gilded_hart`, `cw_hunting_lynx`, `cw_sunwing_falcon`, `cw_runaway_topiary`, `cw_gilded_peafowl`, `cw_honeyguard_wasp`, `sa_flamingo`, `cw_menagerie_ape`, `cw_levy_assessor`, `cw_checkpoint_construct`, `cw_founder_statue`, `cw_monument_sentinel`, `cw_plinth_wisp`, `sa_salt_walker`, `cw_marble_hound`, `cw_valcrest_guard`, `cw_shell_crawler`, `cw_folly_wisp`, `cw_rare_emperor_stag`, `cw_rare_hedge_wyrm`, `sa_boss_mallku`, `cw_rare_tollmaster`, `cw_rare_first_founder`, `cw_rare_castellan`, `cw_rare_gate_captain`, `cw_boss_sovereign`, `cw_boss_kestrane`, `sa_boss_salt_memory`.

Merged 29 Nov 2026 (Kyle: "Why not merge CS25 and CS26"). The separate CS25 and CS26 sets stay registered, so either way of drawing them slices.

---------------------------------------------------------------------
## SHEET CB6: 8 COMBAT BACKGROUNDS, THE CROWNLANDS (paste this whole block)

```
Generate ONE image, 2816x768, a grid of 4 columns x 2 rows = 8 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Setting: THE CROWNLANDS, on CAELORA, the Aetherians' floating continent above the clouds: the grand heartlands round their capital, Aurelion, whose golden towers stand on the horizon. WARM, never cool: honey-gold grassland and poppies, warm sandstone, gold pillars and gold palace stone, turquoise canals, gold-leafed trees, a warm late-afternoon sun. No white marble halls, no silver.

Backdrops, row by row, left to right:
Row 1: 1 A GREAT PROCESSIONAL AVENUE: a broad warm sandstone road running away into the distance between rows of gold pillars and long turquoise canals, golden grassland either side, Aurelion's golden towers far off. 2 A GARDEN GONE WILD: an abandoned noble garden of overgrown topiary, a pear orchard, poppies through the paths, a grand empty manor behind with its shutters closed. 3 THE FOUNDERS' ISLES: a small island of marble founder statues on plinths, one climbing down, gold-leaf flaking, a monument arch, the drop to the clouds beyond. 4 AN IMPERIAL CHECKPOINT ON THE ROAD: barricades across the sandstone road at a plaza, white-and-gold imperial tents and sunburst banners, a crystal fountain, gold pillars.
Row 2: 5 A WALLED ESTATE TURNED GARRISON: a noble manor with high walls, imperial soldiers' tents in its yard, siege engines, blue-and-silver house banners beside white-and-gold imperial ones. 6 THE GATE APPROACH: a grand plaza before an enormous gold city gate in a towering wall, winged columns, guard statues, the gate shut. 7 GARDEN GROTTOES UNDERGROUND: a man-made grotto under a garden, walls of shells and pearls, a round fountain pool, vines, old party lanterns, a stone arch to an empty cage. 8 IMPERIAL STRONGROOMS: a round vaulted counting hall underground, strongroom doors off it, levied gold and crates, a gilded seat with house seals on stands glowing.
```

Slices (`assets/backgrounds/caelora/`): `cb_crownlands`, `cb_hanging_gardens`, `cb_founders_isles`, `cb_sun_road`;
`cb_valcrest_bastide`, `cb_gate_approach`, `cb_folly_grottoes`, `cb_levy_vaults`.

Wiring after slicing (`world/combat_backgrounds.py`): the Crownlands, Ardenhall and the two caves swap from the
borrowed sky and crystal sets to these; the Hanging Gardens, the Founders' Isles, the Sun Road, the Valcrest Bastide and
the Gate Approach go in as subzone backdrops.
