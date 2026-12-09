# The Wetlands: the build log

The plan is `claude/wetlands_plan.md` (project doc), the region brief `claude/badlands_gorge_steppes_brief.md`. This log
records what's in the game, step by step, so nothing is lost between sessions.

Kyle, 8 Dec 2026: "wetlands be 30-37 is great", "start building one zone at a time, recruits we can do last", "use old
tiles / props that you can obviously... We have 1000s of art props", and on the level range: a level 30 mustn't get
stomped by a level 37, so the zone is split (North 30-33, South 33-37, through Menethil) and every subzone table keeps
to its own band.

## 1. Wetlands North (8 Dec 2026)

- `tools/handbuilt_wetlands_north.py`, 200x170, levels 30-33. Baked by `tools/bake_ashenvale.py wetlands_north` into
  `assets/tiles/wetlands/baked_north` from WETLANDS_SHEET: Hillsbrad's marsh grass, Feralas's moss and sawgrass,
  Tirisfal's marsh moss and dark ponds, Silverpine's peat, moss rock and cliffs, and Stranglethorn's duckweed swamp and
  bog for the bayou creeping up the south edge.
- The Thandol Span in the north-east (from Arathi Central's new south road), Dun Modr (the Dark Irons' squat, the
  di_* set) north-east, Thelgen Rock's crag and cave door north, the Bluegill huts on Baradin Shore north-west, the
  Mosshide fen and the gnolls' camp in the middle, Ironbeard's Tomb on its rise, Sundown Marsh (raptors) south-west,
  the Dragonmaw Watch south-east, the creep along the south edge, the road west to Menethil and south to the bayou.
- Trees are existing art: Feralas's moss-curtain trees and giant trees, the Eastern Kingdoms and Moonglade willows,
  dead oaks, snags and sinking trees. Stranglethorn's tinted mangroves were tried and dropped (wrong colour here).
- Arathi Central: a road south off the Refuge Road through the ridge to (128,168), with the rope bridge at its end.
  Only the seven chunks it touches were re-baked.
- Wired: zone_generator, portal_manager (Arathi Central both ways), zone_levels (30-33), zone_effects (WETLANDS:
  cloud shadow, swamp mist, grey light), tile_textures, combat_backgrounds (mossy_forest).

## Menethil Harbor (8 Dec 2026)

- `tools/handbuilt_menethil_harbor.py`, 150x110, the town kit, baked by `tools/bake_ashenvale_towns.py
  menethil_harbor` (MENETHIL_SHEET: the Wetlands' ground with cobbles and flagstones). The sea west, three piers and a
  harbour boardwalk, Keep Hill north, Deepwater Square in the middle, the Drowned Row's flooded streets and boardwalks
  south-west, the Horde Post and the wind riders' roost east. Gates east to Wetlands North, south to Wetlands South.
- Buildings and props are existing art: the Eastern Kingdoms village set, the brigand port's dock houses, the goblin
  dock office, Stranglethorn's dock kit, the orc roost and guard post.
- People: `tools/build_menethil.py`, 24 people and a mailbox (inn, flight path, class trainer, six trade trainers,
  MerchantTusk, a smith, a general store, the keep's stores, the families' fishmonger), and 19 townsfolk across all
  seven districts (`tools/townsfolk/menethil_harbor.py`). No faction of its own: the Wetlands pay Orgrimmar.
- Flight node `menethil_harbor`.

## Art asked for

- One creature sheet for the whole region (8 Dec 2026): Dragonmaw orcs, the red dragonflight, bayou beasts, Blackrock
  orcs, the black dragonflight, a titan stone keeper and a petrified wanderer. Stand-ins until it lands.

## Wetlands South (8 Dec 2026)

- `tools/handbuilt_wetlands_south.py`, 200x170, levels 33-37, baked from WETLANDS_SOUTH_SHEET (the same marsh, darker:
  marsh moss floor, Stranglethorn's black bog and duckweed). The bayou proper: wide wading water across the south
  half with only its middles deep, three black channels crossed at fords, cypress hummocks standing out of the water.
- The Sawgrass Flats north, the Families' Landing west (stilt house, boathouse, fish racks), Black Water in the
  middle, the Angerfang Camp north-east (stockade, cages, chains), the Drowned Pens' mouth and Grim Batol's sealed
  door east, the Nesting Isles south-east, the Cypress Deeps south-west, the Dun Algaz pass in the south-east corner
  (its portal to the Badlands fails safe until the Badlands go in).
- Menethil's south gate and Wetlands North's south road both lead in.

## The caves (8 Dec 2026)

- `tools/handbuilt_wetlands_caves.py`, baked by `tools/bake_wetlands_caves.py` from Silverpine's cave set, Tirisfal's
  slime, crypt stone and ponds, and the bayou's water. Kyle: "Dont make them bare bones", "still want quality".
- THELGEN ROCK (Wetlands North, 31-33): THE TRIDENT. One shaft down, a ledge off it with a dead Dark Iron's camp, the
  Fork, then the Slime Pits west (and the Lurker's pocket), the Wellspring north, and a squared dwarven dig east
  with a crawl back round to the Wellspring. The Mother of Ooze; Foreman Grisk and the Slime-Glutted Lurker optional.
- THE DROWNED PENS (Wetlands South, 35-37): THE CELL ROW. Built and flooded: a straight row of pens in wading water,
  square cells off both sides, the last cell's bars rusted into a crack, a passage to the Handlers' Barracks, and a
  broken ramp down to the eight-sided Breeding Floor with its chain alcoves. Kaelthrasa the Unchained, Pen-Master
  Grukhar; Chainscale optional.

## Creatures, rares, loot and gathering (8 Dec 2026)

- `tools/build_wetlands_content.py`: 54 creatures. Every subzone keeps to its own band, and the script checks it
  (Kyle: "ensure that subzones restrict levels"): the Span and the shore at 30-32, Dun Modr and the Watch at 32-33,
  the Sawgrass Flats at 33-34, Black Water and the camp at 34-36, Grim Batol's door and the Nesting Isles at 35-37.
- Seven rares (Gnawbone, Razormaw, Thane Grakkus; Old Bonnie, the Cottonmouth Queen, Warmaster Drogg Ashjaw,
  Rustcollar), 28 rare items; six cave bosses, 24 boss items. All on the item curve, spread across every armour type.
- Gathering: liferoot and kingsblood heavy, fadeleaf and purple lotus in the bayou, iron and gold, mithril starting
  in the south, the marsh woods; fishing pools in both maps.
- The people out in the zones: `tools/build_wetlands_people.py` (the span's rope-warden, a Horde scout over Dun Modr,
  a trapper, the families' matriarch and her son, a Dragonmaw defector, the pens' watcher).

## The quests (8 Dec 2026)

- 40 quests (`tools/wetlands_quests.py`, built by `tools/build_wetlands_quests.py` into `data/quests/wetlands.json`):
  28 given in Menethil (70%), one started by a dropped Dragonmaw order, nobody giving more than four, all paying
  Orgrimmar. Every rule the Winterspring builder checks is checked here too; Wetlands is on the story-done list in
  `tools/audit_quest_voice.py`.
- The Dragonmaw thread: the Watch, the Angerfang Camp, Mokra in the reeds, the flamebinders' muster rolls, the night
  seven of the eleven came home, then Grukhar in the pens. The reds: the nesting isles, Chainscale's mercy, the brood
  mother. The families: the landing, the letters from Lafayette, the cottonmouths, the channels, Etienne. The old
  Wetlands: the raptor road, the Bluegills' nets and tide-charms, the Mosshide, fen fever, Ironbeard's tomb, Dun Modr
  and the dig under Thelgen Rock.
- Out of the zone: the envoy's report up to Overlord Gath'rok at Hammerfall, and Dun Algaz pointing east at the
  Badlands. No rare has a quest built round it; no explore point near a hidden door.

## Secrets, the hidden map and the world map (8 Dec 2026)

- `tools/build_wetlands_secrets.py`: 8 hidden caches (three on each open map, two in Menethil), by the same rules as
  Winterspring's. Placed blind; counts only.
- One skull map (`tools/handbuilt_skull_zones.py`, content in `tools/build_hidden_content.py`, baked by
  `tools/bake_skull_zones.py`): THE BRAID, a new shape. A giver, four quests (two elite) and two bosses. Its door is
  placed blind and isn't written down here.
- The world map: Wetlands North under Arathi Central (the span lines up), Wetlands South below it; Menethil drawn as
  its town icon. Re-baked with `tools/bake_world_maps.py` (only the touched thumbnails kept).
