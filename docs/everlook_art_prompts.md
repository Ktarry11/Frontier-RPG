# Everlook art prompts (sheets EV1 and EV2)

For `docs/winterspring_brief.md` and `tools/handbuilt_everlook.py`. Kyle, 4 Dec 2026: "if you need specific stuff for
everlook, let me know. The homes should be different bro", "i can get you like 24 homes", "Then you can reuse a few of
them as needed. Also a bank and an auction house" (the goblin auction houses are linked, the way the Horde's are).

Everlook is a Steamwheedle goblin boomtown in deep snow, intact and making money: corrugated iron and riveted plate,
timber frames, copper chimneys, crooked additions bolted on, warm lamplight in the windows, snow heaped on every roof
and icicles on the eaves. Every prompt below is complete on its own: paste one block and nothing else.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| EV1 | 24 homes, all different | 2400x1600 | 6 x 4 (400 x 400) | magenta |
| EV2 | 9 big buildings: bank, auction house, the Mayor's counting house and six more | 2048x2048 | 3 x 3 (about 682 x 682) | magenta |

**Style references to attach (at most 3):** `assets/buildings/gob_house_medium.png`,
`assets/buildings/gob_stacked_houses.png`, `assets/tiles/plaguelands_secrets/props/ps_ranger_lodge.png`. For EV2 swap
the last one for `assets/buildings/gob_bank.png`.

---

## SHEET EV1: 24 Everlook homes (MAGENTA KEY)

```
Generate ONE sprite sheet image, 2400x1600, a 6 columns x 4 rows grid = 24 separate building sprites, each cell 400x400. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single building, centred in its own cell with a wide margin, not touching or overlapping its neighbours or the image edge. No ground, no snow patch, no yard, no fence line or path under it, no cast shadow, no glow halo bleeding onto the background, no people, no creatures, no text, no signs with writing, no labels, no numbers, no grid lines, no frames, no borders. Never use magenta or pink anywhere on the buildings. Painterly semi-realistic World of Warcraft Classic style, richly detailed, 3/4 top-down view as used for a top-down RPG map, consistent soft lighting from the top-left, plain daylight colours, soft dark outline, chunky readable shapes, matching the attached references. Nothing from our modern world: no power lines, no cars, no satellite dishes, no modern glass.

Setting: EVERLOOK, a goblin boomtown deep in a snowy northern forest, run by the Steamwheedle goblins and booming. Goblin houses are small, crooked and cleverly built: riveted iron plate and corrugated metal over timber frames, copper and brass trim, round porthole windows glowing with warm lamplight, stubby copper chimneys puffing smoke, bits bolted on wherever there was room. Every roof is heaped with thick snow and every eave hangs with icicles. All 24 homes must look clearly DIFFERENT from each other in shape, size, roofline and colour of trim.

Row 1 - SMALL HOMES: 1 a tiny one-room goblin cottage of riveted iron with a round green door and one porthole window, snow piled on its curved roof; 2 a narrow two-storey timber house with a copper-clad upper floor that overhangs the lower, a crooked chimney; 3 a squat dome-roofed hut of hammered iron plates, a little brass stovepipe, snow sliding off the dome; 4 a lean shack built against a giant cog wheel used as its back wall, a canvas awning heavy with snow; 5 a log cabin with a goblin's riveted metal roof and a big round window, firewood stacked under the eaves; 6 a small house built out of an old upturned riveted boiler tank, a door cut in the side, a chimney poking out the top.

Row 2 - FAMILY HOMES: 7 a two-storey goblin townhouse with a bay window, green shutters and a brass weathervane, snow on every ledge; 8 a wide single-storey house with a long porch, lanterns hanging along it, icicles on the porch roof; 9 a tall thin house three storeys high, each floor a little crooked over the last, a rope-and-pulley hoist on the side; 10 a house with a big round attic window like a ship's porthole and a copper rooftop water tank; 11 a cosy house of stacked timber and iron with a glass greenhouse lean-to on its side, plants glowing warm inside; 12 a house with a workshop built onto the front, its big doors half open on a workbench and tools, smoke from two chimneys.

Row 3 - STACKED AND ODD HOMES: 13 three little goblin flats stacked on top of each other with ladders and a zigzag stair outside; 14 a round tower house of riveted plates with a conical roof, a balcony running round the top floor; 15 a house raised on iron stilts above the snow, a ladder up to its door, a crank-winch beside it; 16 a long row of four tiny joined houses, each door and chimney a different colour; 17 a house half-built and still being added to, scaffolding on one side, a crane arm over it, snow on the planks; 18 a crooked house that leans to one side, propped up by two heavy timber beams, still lived in, a lamp in the window.

Row 4 - WELL-OFF HOMES: 19 a rich trader's house with a gilded brass dome, fancy ironwork and a little private vault door beside the front door; 20 a fine two-storey house with a wraparound balcony, a big chimney of brick and copper, brass lamps at the gate posts; 21 a fur trader's home with pelts hung to dry under the eaves and a sled leaning by the door; 22 a goblin engineer's house with a small spinning windmill and a tangle of brass pipes up the side wall; 23 a snug boarding house for workers, long and low, many small round windows, boots lined up by the door; 24 a mansion for a goblin baron, three storeys, a clock in the gable, gold trim, snow piled on its many little turrets.
```

### Slice order (`assets/buildings/`)

| row | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 1 | ev_home_iron_cottage | ev_home_overhang | ev_home_dome_hut | ev_home_cog_shack | ev_home_log_cabin | ev_home_boiler |
| 2 | ev_home_townhouse | ev_home_porch | ev_home_tall_crooked | ev_home_porthole | ev_home_greenhouse | ev_home_workshop |
| 3 | ev_home_stacked_flats | ev_home_round_tower | ev_home_stilts | ev_home_row_of_four | ev_home_half_built | ev_home_leaning |
| 4 | ev_home_trader_dome | ev_home_balcony | ev_home_fur_trader | ev_home_engineer | ev_home_boarding | ev_home_baron_mansion |

---

## SHEET EV2: 9 big buildings (MAGENTA KEY)

```
Generate ONE sprite sheet image, 2048x2048, a 3 columns x 3 rows grid = 9 separate large building sprites, each cell about 682x682. Flat pure #FF00FF magenta background everywhere. Each building is ONE single structure, centred in its own cell with a wide margin, not touching or overlapping its neighbours or the image edge. No ground beyond the building's own base, no snow patch, no cast shadow, no glow halo bleeding onto the background, no people, no creatures, no text, no signs with writing, no labels, no numbers, no grid lines, no frames, no borders. Never use magenta or pink anywhere on the buildings. Painterly semi-realistic World of Warcraft Classic style, richly detailed, 3/4 top-down view as used for a top-down RPG map, consistent soft lighting from the top-left, plain daylight colours, soft dark outline, chunky readable shapes, matching the attached references. Nothing from our modern world.

Setting: EVERLOOK, a booming Steamwheedle goblin town deep in a snowy northern forest. Goblin architecture: riveted iron plate, corrugated metal, timber frames, copper and brass and gold trim, round porthole windows glowing with warm light, chimneys puffing smoke. Thick snow heaped on every roof, icicles along every eave. These are the town's grand buildings, bigger and richer than its homes.

1. THE EVERLOOK BANK: a squat, heavy goblin bank of riveted iron and gold trim, a huge round vault door set into its front, barred porthole windows, a golden coin emblem (no letters) over the door, snow on its flat roof.
2. THE EVERLOOK AUCTION HOUSE: a tall goblin auction hall with a wide arched entrance, a balcony for the auctioneer over the door, a big brass gong beside it, crates and parcels stacked by the side door, a copper dome roof under snow.
3. THE MAYOR'S COUNTING HOUSE: Everlook's town hall, three storeys of iron and timber with a clock tower in the middle, gold trim everywhere, a grand double door up a short stair, the goblin cartel's gear-and-coin emblem (no letters) on the tower.
4. THE EVERLOOK INN: a big welcoming goblin inn of two storeys, a long porch with lanterns, steam and smoke from three chimneys, a hanging sign shaped like a frothing mug (no letters), snow on the roofs.
5. THE WEST GATE: a wide goblin town gate of riveted iron towers on each side with a gantry across the top, searchlights on the towers, the great doors standing open, snow on every ledge.
6. THE EAST GATE: a second goblin town gate, different from the first: a toll arch of timber and iron with a lowered toll bar raised up, a little toll booth built into one side, lanterns hung across the top.
7. THE ZEPPELIN TOWER: a tall goblin zeppelin mooring tower of iron girders and wooden platforms, a winding stair, a mooring mast at the top, snow on the platforms (the zeppelin itself is not shown).
8. THE EVERLOOK GUARD BARRACKS: a long fortified goblin barracks of iron plate, cannons on the roof, a watchtower at one end, racks of rifles by the door, snow heaped on the battlements.
9. THE GREAT WATER TOWER: a giant goblin water tank on iron legs in the middle of town, steam pipes heating it so it never freezes, icicles hanging off the pipes, a ladder up the side.
```

### Slice order (`assets/buildings/`)

| row | 1 | 2 | 3 |
|---|---|---|---|
| 1 | ev_bank | ev_auction_house | ev_counting_house |
| 2 | ev_inn | ev_west_gate | ev_east_gate |
| 3 | ev_zeppelin_tower | ev_barracks | ev_water_tower |

Until these arrive, Everlook stands on the goblin set it already has (`gob_*`, `sw_*`, `bb_*`), so nothing waits on them.
