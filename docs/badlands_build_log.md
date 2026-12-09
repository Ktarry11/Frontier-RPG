# The Badlands (35-47): what's in the game

Built 8 Dec 2026, after the Wetlands, from claude/badlands_gorge_steppes_brief.md. Kyle: "start building one zone at a
time", "use old tiles / props", "ensure that subzones restrict levels", "Dont make them bare bones", "still want
quality". The twist is THE DOUBLED LAND: the American Southwest's desert came down on top of the Badlands, and
Uldaman's stone keepers walked out to catalogue what came through.

## Maps
| Map | Size | Levels | Module |
|---|---|---|---|
| Badlands North | 200x170 | 35-41 | tools/handbuilt_badlands_north.py |
| Kargath (town, Horde) | 140x110 | 35-47 | tools/handbuilt_kargath.py |
| Badlands South | 200x170 | 41-47 | tools/handbuilt_badlands_south.py |
| Dustbelch Grotto (cave) | 100x110 | 39-41 | tools/handbuilt_badlands_caves.py |
| The Bone Hollow (cave) | 130x96 | 45-47 | tools/handbuilt_badlands_caves.py |
| Uldaman: the Excavation (dungeon) | 160x120 | 40-43 | tools/handbuilt_uldaman.py |
| Uldaman: the Hall of Records | 150x120 | 43-45 | tools/handbuilt_uldaman.py |

Ground is the Southern Needles' red desert (BADLANDS_SHEET in tools/bake_ashenvale.py) with Stonetalon's sandstone
cliffs; props are the Needles' camp and rock kit, Feralas's and Deadwind's ogre camps, the Dark Iron set, the
Orgrimmar buildings for Kargath. No new art was made.

The way in is the Dun Algaz pass from Wetlands South. Kargath sits between the halves (north gate to the north half,
east gate to the south). The Gorge pass at Badlands South's west edge waits for the Searing Gorge and fails safe.

## Subzones and their bands
North: the Algaz Road 35-36, the Kargath Road 35-37, the Trogg Runs 36-37, the Uldaman Dig 37-39, the Slot Canyons
37-39, the Buttes 38-40, the Dustbelch Mounds 39-41, the First Statues 39-41. South: the Kargath Road 41-42, the Hoodoo
Fields 42-43, the Scorpid Wash 42-44, Angor Fortress 44-46, the Catalogue Ground 44-46, the Scar 45-47, the Gorge Pass
46-47. Every table is checked against its band (tools/build_badlands_content.py).

## Content
- 65 open-world and cave creatures, 7 rares (Broken Tooth, Rumbler, Zaricotl, Gravelmaw, War Golem, Anathemus,
  Hematos), 6 cave bosses; rare and cave loot (data/loot/badlands_*).
- Uldaman: 16 creatures, 6 bosses (Revelosh, Galgann Firehammer, Ironaya; the Obsidian Sentinel, the Archivist,
  Archaedas), their scripts (combat/encounters/uldaman.py, the Catalogued rule), loot, Atlas lore, Orgrimmar dungeon
  rep, a timewalking and a heroic callboard daily. Its bosses wear Kyle's UL1 (9 Dec 2026, claude/uldaman_boss_prompts.md, `uld_*`); the
  Obsidian Sentinel was cut by hand to keep its floating shards, which the slicer drops as separate pieces.
- Kargath: 23 people (inn, flight path, bank, trainers, vendors), 18 townsfolk, a mailbox.
- 6 people out in the zone (tools/build_badlands_people.py).
- 47 quests, 37 from Kargath, all paying Orgrimmar (tools/badlands_quests.py), with a drop-started one.
- Gathering: firebloom, wild steelbloom, goldthorn, khadgar's, sungrass and purple lotus; iron, gold, mithril,
  truesilver; bloodroot and bloodwood; fishing in the springs.
- Secrets: 8 caches (3, 3 and 2 in Kargath), and one skull zone, The Grand Stair (41-43), with four quests, two bosses
  and a heroic-only epic. Placed blind.
- World map: both halves placed east of the Wetlands.
