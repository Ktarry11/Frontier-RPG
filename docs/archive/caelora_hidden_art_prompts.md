> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# The 1-24 sky's hidden maps: art prompts (CS26 and CB7)

Kyle, 29 Nov 2026: "Build the skull and frontier zones first. When they're done then you can hand over all the NEEDED
art prompts. So don't bog it down with the stuff we don't need." So this is only what the hidden maps can't do without.
Everything else in them wears art that already fits (the Canopy's geckos, mantises and leeches in the Amber Run, the
Shardcut's shardlings in the Splitlight, the shell crawlers and crabs in the Coil, the garden things in the Hedgewild).
Where the maps are is never written down here or anywhere else.

- **CS26, 4 creatures.** The frontier's own: the salt flat's flamingo and its walking salt plates, and its two bosses.
  Until they land they wear a gull, a basalt elemental, a vulture and a crystal elemental.
- **CB7, 3 combat backgrounds.** The three hidden maps whose borrowed fight art doesn't look like them at all: the salt
  flat, the shell and the maze. (The Amber Run borrows Rootmother's Hollow and the Splitlight the Brightvein, and both
  pass.)

**References to attach (at most three):** `assets/creatures/cs_stormcrest_gull.png`,
`assets/creatures/st_basalt_elemental.png` and `assets/creatures/cs_canopy_lynx.png`.

Slicing: creatures with `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png caelora_cs26 --stage`,
then swap the Salar's four stand-in sprites in `tools/build_hidden_content.py` for the ids below and rerun it
(`data/creatures/hidden_sprites.json` is rewritten every run; no `--rebuild`). The backgrounds go in
`world/combat_backgrounds.py` in place of the borrowed ones.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| CS26 | 4 creatures: the Salar | 1024x1024 | 2 x 2 (512) | magenta |
| CB7 | 3 combat backgrounds: the Salar, the Coil, the Hedgewild | 2112x384 | 3 x 1 (704x384) | none |

---------------------------------------------------------------------
## SHEET CS26: 4 CREATURES, THE SALAR (MERGED into the Crownlands sheet, CS25 + CS26, in `docs/archive/caelora_crownlands_art_prompts.md`; only paste this one if drawing it alone)

```
Generate ONE sprite sheet image, 1024x1024, a 2 columns x 2 rows grid = 4 separate creature sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are enemies seen from a slight 3/4 top-down angle in a ready, alert or aggressive stance, never calm portraits, all drawn at the SAME cell height whatever their real size. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta anywhere in the art (the flamingo is a soft salmon-coral, never magenta or hot pink). Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT creature.

Setting: THE SALAR, the great salt flat of Uyuni from the Bolivian altiplano, come whole into a floating world above the clouds: blinding white salt crust in six-sided plates to the horizon, a stretch of rainwater lying on it like a mirror of the sky, a black rock island of giant cardon cactus, a red lagoon, steaming geysers. Thin bright air, hard sunlight, deep blue sky.

Creatures, row by row, left to right:
Row 1: 1 a SALT FLAMINGO, a tall Andean flamingo in soft salmon-coral and white with black wing edges and a black-tipped hooked bill, wings half open, mud and salt crust on its legs, angry. 2 a SALT CRUST WALKER, a hulking creature made of the salt flat itself, plates of white six-sided salt crust stacked into a heavy body and arms, the cracks between them glinting, a little pink lagoon crust on its back, standing up out of the flat.
Row 2: 3 MALLKU, a colossal Andean condor king, black plumage with a white collar ruff and white wing patches, a fleshy grey crest and wattle, wings spread wide enough to fill the cell, enormous talons, an old scarred proud bird. 4 THE SALT THAT REMEMBERS, a towering weeping figure of salt shaped like a woman with a mountain for shoulders, white and grey crystal with the sky reflected in her, salt water running down her face like tears and pooling at her feet, steam curling round her, sorrowful rather than fierce.
```

Slices (creature ids, `caelora_cs26`): `sa_flamingo`, `sa_salt_walker`, `sa_boss_mallku`, `sa_boss_salt_memory`.

---------------------------------------------------------------------
## SHEET CB7: 3 COMBAT BACKGROUNDS, THE HIDDEN MAPS (paste this whole block)

```
Generate ONE image, 2112x384, a grid of 3 columns x 1 row = 3 separate wide painted battle backdrops, each about 704x384 (16:9-ish), with a thin black gutter between them. Each is a backdrop for a turn-based fantasy RPG fight, World of Warcraft Classic art style: painterly, semi-realistic, rich colour, visible brushwork, no photorealism. Each is a ground-level view of a place where a fight happens: the lower third of each picture is open, fairly flat ground where the fighters will stand, kept clear of big objects; the interest is in the middle distance and at the left and right edges. No people, no creatures, no characters, no text, no captions, no labels, no logo, no UI, no frames, no borders, no vignette. Each picture fills its own cell edge to edge.

Backdrops, left to right:
1 THE SALAR: the salt flat of Uyuni floating above the clouds, blinding white salt in six-sided plates running to the horizon, a sheet of rainwater on it reflecting the deep blue sky and clouds so perfectly the horizon disappears, a black rock island covered in tall cardon cactus on one side, a far edge where the salt simply ends and the clouds are far below, hard thin-air sunlight.
2 THE COIL: inside the coiled whorl of a fossil ammonite shell the size of an island, curving walls of pale fossil stone and travertine with fine wavy suture lines, a septum wall ahead with one gap through it, mother-of-pearl gleaming where the stone's worn through, the sky and drifting clouds visible over the curve of the shell, dusk light.
3 THE HEDGEWILD: a noble garden maze three centuries overgrown on an island in the sky, towering dark green hedges twice a man's height on both sides, a gravel walk gone to meadow and wildflowers, a shaggy topiary and a mossy marble bench, an old fountain and a folly's dome showing over the hedges, warm golden light, clouds beyond the island's edge.
```

Slices (`assets/backgrounds/caelora/`): `cb_salar`, `cb_coil`, `cb_hedgewild`.

---------------------------------------------------------------------
## Still owed from earlier (not repeated here)

- **CS25 and CB6**, the Crownlands: `docs/archive/caelora_crownlands_art_prompts.md`.
- **CS19 and CB3**, the Lenswold: `docs/archive/caelora_lenswold_art_prompts.md`.
