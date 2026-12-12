# The town's ground tiles (FT1)

For the player town (claude/unmapped_town_design.md). Kyle, 11 Dec 2026: "Give me prompt for new ground tiles."

Four biomes borrow textures that repeat in a visible grid once they cover a whole town: tundra, swamp, Glowcap Hollow and Canopy Bough. Autumn gets two more so its floor isn't one leaf pattern. These are textures only. The trees, rocks and debris come from each biome's own props.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| FT1 | 16 seamless ground textures | 1024x1024 | 4 x 4 (256 x 256) | **NO magenta**: tiles run flush to their edges |

**References to attach (at most three):**
- `assets/tiles/azshara/ground/az_leaf_floor.png`
- `assets/tiles/cold_lands/ground/cl_snow_wind.png`
- `assets/tiles/underdark/materials/ud_dim_ground.png`

Slicing: save the sheet as `tools/tile_sheets/frontier_town_ground.png`, then run `python3 tools/slice_tile_sheet.py frontier_town --preview /tmp/ft.png`. The tiles go to `assets/tiles/frontier_town/ground/`.

```
Generate ONE texture sheet image, 1024x1024, laid out as a strict 4 columns x 4 rows grid = 16 separate seamless ground textures, each cell exactly 256x256. Each cell is COMPLETELY FILLED by its texture, edge to edge, touching its neighbours with no gap. No border, no background colour, no magenta, no frames, no gutters, no grid lines, no text, no labels, no numbers. Every texture must TILE SEAMLESSLY with itself on all four sides: no single large feature that would obviously repeat, no emblem, ring, swirl or pattern repeated in the tile, no rows or stripes, no lighting gradient across the cell, flat even illumination, no vignette, no baked shadows, no objects or props standing on the ground. Detail is small and evenly scattered so the texture reads the same everywhere when repeated across a large field. Straight top-down view, no perspective. Nothing modern or from the real world.

Match the attached reference tiles EXACTLY in style, scale of detail and level of saturation: they are from the same set. Painterly semi-realistic WoW Classic ground texture style, rich but readable at small size, not too busy.

Row 1, TUNDRA, left to right:
1 fresh powder snow, soft and even, faint blue shadows in tiny hollows;
2 wind-packed snow with fine, irregular wind scallops (no straight lines);
3 thin snow over frozen dark soil, small irregular patches of earth showing through;
4 short frost-whitened grass poking through a light dusting of snow.

Row 2, SWAMP, left to right:
5 wet black mud with a faint oily sheen and small shallow puddles;
6 springy peat bog ground with dark moss and tiny sedge tufts;
7 flattened marsh grass and reeds over damp mud, olive and brown;
8 shallow mud scummed with patchy green algae, still walkable.

Row 3, GLOWCAP HOLLOW (a cavern under a glowing fungus sky), left to right:
9 dark blue-grey cavern loam with tiny scattered specks of soft blue glow;
10 a mat of pale mycelium threads over dark soil, faint violet sheen;
11 dark grit scattered with tiny broken violet and cyan crystal chips;
12 dark stone floor with small soft patches of glowing teal lichen.

Row 4, CANOPY BOUGH and AUTUMN, left to right:
13 the top of an enormous living tree branch: smooth warm brown bark with fine, irregular grain running in one gentle direction, no rings, no knots;
14 the same bark half covered in soft green moss and tiny ferns;
15 a carpet of fallen autumn leaves, red, gold and rust, evenly mixed, with dark soil between;
16 dry golden grass with scattered red and orange fallen leaves.
```
