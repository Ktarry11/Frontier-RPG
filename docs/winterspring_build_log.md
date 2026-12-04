# Winterspring: the build log

The plan is `docs/winterspring_brief.md`, the art audit `docs/winterspring_art_audit.md`. This log records what's in
the game, step by step, so nothing is lost between sessions.

Kyle, 4 Dec 2026: "Do a nice complete zone and remember, this isnt a pure 60 zone so no end-game frontier nodes",
"same as always, we need rep vendor, link up everlook rep to the dungeons etc. Proper quests and any art that is
needed", and on secrets: somewhere a player looks at the map and thinks "there could be a secret there", not
face-first into every wall, and not obvious either.

## 1. Winterspring West (done, 4 Dec 2026)

- `tools/handbuilt_winterspring_west.py`, 200x180, levels 55-57. Baked by `tools/bake_ashenvale.py winterspring_west`
  into `assets/tiles/winterspring/baked_west` from WINTERSPRING_SHEET (cold_lands snow, glacier and frozen water;
  aspen spruce floor, creeks and rock; Caelora frost moss; frost stone and Azshara snow rock for cliffs).
- WoW's shape: the Timbermaw Tunnel's mouth and Timbermaw Post in the south-west, Moonglade Pass in the north-west,
  Starfall Village (a small night elf camp, no town) north-west, Lake Kel'Theril frozen in the middle with the
  highborne ruins on its north shore, Winterfall Hollow (the first Winterfall camp gone bad) to the north-east, the
  Frostfire Hot Springs and the grotto under them in the south, the Everlook Road east to the goblin gate.
- The ring: the east side's road runs north to Winterspring North (176,2) and south to Winterspring South (176,177).
- Props are all existing art: the Long Winter's snow set, aspen conifers, beaver lodge and dam, Timbermaw buildings,
  Felwood's highborne ruins and corrupted totems, Feathermoon's moonwell and sentinel kit, Stonetalon's steam vents.
- Doors opened: the Timbermaw Tunnel's Winterspring passage (146,8), its rockfall pushed aside; Moonglade's north-east
  pass (190,40). Both re-baked.
- Wired: zone_generator, portal_manager (tunnel and Moonglade both ways), zone_levels (55-57), zone_effects
  (WINTERSPRING: light snow, winter sun, the aurora now and then), tile_textures, combat_backgrounds (frozen_ruins).
- Reachability: every walkable tile, all six portals, all arrivals and all five NPC spots reach from Timbermaw Post.
- Still to come on this map: creatures and encounters, gathering (55-60 tiers only), secrets, its people, the cave.
- World map placement waits until all four maps exist (Felwood sits at the top of the Kalimdor map; Winterspring
  needs room north-east of it).

## Everlook (4 Dec 2026)

- Map: `tools/handbuilt_everlook.py`, 160x120, gates west (to Winterspring West) and east (to Winterspring East, not built yet). Nine districts: Boomtown Square, the Exchange, Trade Row, Skyward, the Hearth, the Works, Sourdough Row and the two gates. Dressed with Kyle's EV1 and EV2 sheets (24 distinct homes, bank, auction house, counting house, inn, gates, zeppelin tower, barracks, water tower) plus the goblin kit. Nothing skipped, everything reachable.
- People and faction: `tools/build_everlook.py`. 39 people and the inn's mailbox, inn and flight services, the flight node, class trainer and seven profession trainers, MerchantTusk as banker, and the auctioneer on the linked goblin book (`world/market/market.py`).
- Everlook rep (new faction, leader Mayor Grizzle Frostcog): friendly supply (Frostcog Furnace Tonic), honored neck and a leatherworking pattern, revered six blues and a blacksmithing pattern, exalted three epics and two recipes (tailoring, engineering). Quest rep 225 per quest. Dungeon rep goes in with Mazthoril and Darkwhisper Gorge.

## Winterspring East (4 Dec 2026)

- `tools/handbuilt_winterspring_east.py`, 200x180, 56-58. In from Everlook's east gate on the west edge (2,92); the north and south ways up the west side (26,2) and (26,177); the Ice Thistle Caves door at (170,140). Owl Wing Thicket (north), Winterfall Village (north-east, the Timbermaw kit turned), the Muskeg (middle, kettle ponds), the Ice Thistle Hills (south-east) and Frostwhisper Gorge with the Watchers' camp (south).
- Four people placed for build_winterspring_people.py: Burr Ashpelt (Timbermaw scout), Maelis Featherveil (the owls' druid), June Tetlichi (Fort McPherson, the muskeg), Watcher Ryn Coldvigil.
- Verified: 24k walkable tiles, every portal, NPC and chest reachable, nothing skipped. Backgrounds wired per subzone.

## Winterspring North (4 Dec 2026)

- `tools/handbuilt_winterspring_north.py`, 200x180, 58-60. Two ways in on the south edge: from West's north way (30,177) and East's north way (170,177), joined by a crossing road (the ring's top). The Winterfall Deeps open at (44,148) by the West way and (156,148) by the East way: one cave, two doors. The Trapline (Wade's camp), Frostsaber Rock (north-west), the High Glacier (north-east), the Braided Flats (middle) and the Slumps (east).
- A braided river was tried as three channels; the engine paints the bars between close channels as mud, so it's one wide river.
- Three people placed: Mattie Kaye (a Carmacks trapper), Orrin Mossmane (Timbermaw), Eske Halvard (glaciologist, Fairbanks).
- Verified: 24.8k walkable, every portal, NPC and chest reachable, nothing skipped.

## Winterspring South (4 Dec 2026)

- `tools/handbuilt_winterspring_south.py`, 200x180, 58-60. Two ways in on the north edge: from West's south way (30,2) and East's south way (170,2), joined by the moraine road (the ring's bottom). The Glacier Foot (icefall, moraine, meltwater lake, the guide's camp: Ximena's spot), the Mazthoril Slopes with the dungeon door (42,92), the Hyjal Border (sealed: wardstones, great trees, a runed waygate that goes nowhere yet), the Darkwhisper Approach with the dungeon door cut into the gorge's end (124,158), and the Frostsaber Run. No caves (Kyle).
- The outdoor subzones aren't named "Mazthoril" or "Darkwhisper Gorge", so they never share a name with the dungeon maps.
- Four people placed: Tomas Quispe (a porter from Caraz), Apprentice Vael Frostquill (Magister Coldspark's watcher), Watcher Ise Nightfrost, Aeris Greenwarden (the Hyjal druid).
- The ring is closed: West, North, East and South all connect without passing through Everlook.

## The three caves (4 Dec 2026)

- `tools/handbuilt_winterspring_caves.py`, baked by `tools/bake_winterspring_caves.py`, content by `tools/build_winterspring_caves_content.py`.
- The Frostfire Grotto (West, 55-57): THE FAN. Five steaming basins on an arc below the vent, spokes up to it. Ragepaw the Steam-Mad; the Scalding Spring (optional).
- The Ice Thistle Caves (East, 56-58): THE PAW. Heel, pad, four toes, a claw pocket off each. Matriarch Icemaw; Old Shatterhide (optional).
- The Winterfall Deeps (North, 58-60): THE ARCH, two doors. Den tunnels up each side with burrows, the Rot Hollow where they meet, the Throat, the Ice Cavern. Five bosses (Kyle: "make it have a few boss spawns"): Den-Warden Ursok and the Thaw-Mother (optional, either side), Grumbar the Rot-Speaker, Rimecaller Vosh, High Chieftain Snowmaw.
- 22 creatures on the game's own sprites, 36 boss items. Backgrounds per room.

## Open world (4 Dec 2026)

- `tools/build_winterspring_openworld.py`: 60 creatures (12 rares, 48 rare items) over the four maps, every subzone tabled, Starfall Village and Timbermaw Post safe. The game's own sprites throughout.
- Rares: Old Spruceback, Archmage Vaelthas, The Frostfire Matriarch (West); Old Moonfeather, Ursol'tak the Rotted, Ragecrag the Frostmaul (East); Pale Queen Ishaara, Scarback, The Thawed Matriarch (North); Azurescale, Vathrax the Gatebreaker, Old Meltmaw (South).
- Gathering: 50s tier only (not pure 60), icecap first.

## People and recruits (4 Dec 2026)

- `tools/build_winterspring_people.py`: the 16 people out in the four zones (Timbermaw at the post and the Deeps' door, Starfall's sentinel and druid, Sabine at the springs, the owls' druid, June Tetlichi of Fort McPherson on the muskeg, the Watchers at Frostwhisper and Darkwhisper, Mattie Kaye at the Trapline, Eske Halvard at the glacier, Tomas Quispe at the Glacier Foot, Vael Frostquill at Mazthoril, Aeris Greenwarden at the Hyjal border).
- Wade Lindgren at the Trapline (58,108) and Ximena Huaman at the Glacier Foot (102,90), pinned in `tools/build_sheet5_recruits.py`. The builder is stale for the other recruits (their prose has moved on), so only these two records and kits were merged into the data; the rest was left alone.

## Secrets (4 Dec 2026)

- `tools/build_winterspring_secrets.py`: 14 hidden caches (three on each open map, two in Everlook). Taken only where the way in sits by something that draws the eye (a path that ends, a shore, a lone landmark), deepest first. Placed blind; counts only.

## Hidden maps (4 Dec 2026)

- Kyle: "maybe have 2 skull zones and 1 frontier zone in all of WS". Two skull maps and one frontier behind one of them (`tools/handbuilt_skull_zones.py`, `tools/build_hidden_content.py`, baked by `tools/bake_skull_zones.py`): THE COMB, THE HOURGLASS and THE BRANCHED GORGE. Each has a giver, three or four quests (elite for the bosses) and two or three bosses. Doors placed blind; where they are is never written down here.
- The shapes, beside every hidden map already in the game: `docs/hidden_shapes_dec04.png` (names only).
- Gathering: West's pool lost icecap to the level retable (55-57 can't reach it); `tools/build_winterspring_openworld.py` now says blindweed there so the two agree.

## World map (4 Dec 2026)

- Kalimdor's canvas grew by 360 at the top and every zone moved down with it (Kyle: "i didnt paint it yet, this is fine"). Winterspring's ring sits north-east of Felwood: West touching North Felwood's top, Everlook's gap in the middle (it's a town, drawn as its icon), East to the right, North above, South below. Re-baked with `tools/bake_world_maps.py`.

## The dungeons (4 Dec 2026)

- `tools/handbuilt_winterspring_dungeons.py` (four floors), baked by `tools/bake_winterspring_dungeons.py`, content by `tools/build_winterspring_dungeons_content.py`. Mazthoril: the Ice Halls (Frostwarden Ylthas, the Shardmother, Arcanist Neltheria) and the Deep Lair (Hoardkeeper Rimescale, Azurmaw). Darkwhisper Gorge: the Gorge (Gatewarden Zhaarok, the Whisperer, Grothak the Pit-Fed) and the Rift (the Bound Watcher, Lord Ixarath). Bosses wear Kyle's WD1.
- Heroics: in `world/zone_classification.DUNGEONS`, so both have heroic modes; tricks and heroic calibration rerun (new bosses added, the rest moved by a thousandth as the medians shifted); boss damage measured for every boss missing one. Heroic-only drops for both finales; their heroic drops are on the quartermasters' Heroic shelf.
- Two named epics each for Azurmaw and Ixarath (`tools/epic_table.py`; a libram was swapped for a cloak, since a relic epic with no proc is a stat stick); the epic builder's drift on ten older epics was put back, only the four new ones went in.
- Encounter scripts (`combat/encounters/winterspring.py`): Hoarfrost for Mazthoril, the Whispers for Darkwhisper, and a script for all ten bosses.
- Atlas lore for both dungeons and all ten bosses. Everlook rep: 75 a boss in either dungeon, their trash 10 to Revered, the open-world Winterfall 10 to Honored.

## The quests (4 Dec 2026)

- 120 quests (`tools/winterspring_quests*.py`, built by `tools/build_winterspring_quests.py` into `data/quests/winterspring.json`); the plan is `docs/winterspring_quest_plan.md`. 84 given in Everlook (70%), four drop-started, nobody giving more than four.
- Three threads kept apart: the Winterfall rot (Ruuk's cord to Hruk, the hollow, Ghala's spirits, Burr's uncle, Dr. Mercier's sample, Orrin's two doors, the bark letter, then Grumbar, Vosh and Snowmaw in the Deeps), Mazthoril (Eske's glacier, Vael's watch, the eggshell, Ilana's four bosses) and Darkwhisper (Ryn's wraiths, Ise at the mouth, the ward-stone, Shaela's four bosses). Every cave and dungeon boss has a quest, given in Everlook.
- Every subzone gets visited; Wicket's four surveys walk all four maps. The transplants (Silas, Rosalie, Bud, Karin, Dr. Mercier, Sabine, June, Mattie, Eske, Tomas) carry the Earth side, and the postmaster's letters go out to four of them. One quest leaves the region: the Highborne locket to Rabine Saturna in Moonglade.
- Reputation: Everlook 97, Timbermaw Hold 14, the Cenarion Circle 9. Rewards hand-authored for every spec (fewest any spec gets: 42).
- Held to the writing standard (Winterspring is on the story-done list in `tools/audit_quest_voice.py`: 0 findings), first person throughout, 59 of 589 description sentences open with "I". No explore point within 16 tiles of either hidden door.

## Callboard (4 Dec 2026)

- Fifteen dailies a map, sixty in all (`tools/callboard_zones_f.py`), three sets of five on each map: the map's three rares as the group notices, two kill notices over four kinds each, one loot-from-body notice and one "go and look" run. Posted by Everlook's people and the ones out in the zones, in the voices they already have; nothing points at hidden content.
- Everlook gets its own board (goblin style, beside the inn). Mazthoril and Darkwhisper Gorge were already on the Heroics tab through the atlas catalogue.
- The twelve new loot items share the existing callboard icons.

## Wrap-up check (4 Dec 2026)

- All four maps and Everlook: every arrival, NPC and chest reachable from the way in; both hidden doors walkable and reachable. `tools/verify_portals.py`: every Winterspring, Everlook, cave and dungeon portal OK (the failures it lists are older, elsewhere).
- Quests: 0 voice findings; rewards on the item curve. QA gate green on every push.
