# The Searing Gorge (44-52): what's in the game

Built 8 Dec 2026, after the Badlands, from claude/badlands_gorge_steppes_brief.md. Kyle: "start building one zone at a
time", "use old tiles / props", "ensure that subzones restrict levels", "Dont make them bare bones", "still want
quality", and on towns: "i want seperate maps bro". The twist is THE SEAM: Iceland's rift came through, and where the two
crusts ground together they never stopped. The Cauldron's floor is a little wider every morning. Ragnaros's loyalist
Dark Irons call it the Firelord pushing through; the Thorium Brotherhood and an Icelandic geothermal crew are trying to
vent it before it goes.

## Maps
| Map | Size | Levels | Module |
|---|---|---|---|
| The Gorge Rim | 200x170 | 44-48 | tools/handbuilt_gorge_rim.py |
| Thorium Point (town, neutral) | 140x110 | 44-52 | tools/handbuilt_thorium_point.py |
| The Cauldron | 200x170 | 48-52 | tools/handbuilt_the_cauldron.py |
| The Slave Tunnels (cave, "the chain") | 120x96 | 46-48 | tools/handbuilt_searing_gorge_caves.py |
| The Seam Below (cave, "the ring") | 130x110 | 50-52 | tools/handbuilt_searing_gorge_caves.py |

Ground is Stonetalon's basalt, ash and moss, Hillsbrad's moss rock and Tempest Isle's darkstone (GORGE_SHEET and
CAULDRON_SHEET in tools/bake_ashenvale.py; the Cauldron's lakes are obsidian crust over Ragefire's lava). Props are
Stonetalon's cinder cones, fumaroles and boulders, the Dark Iron set, the Plaguelands' glacier seracs, Mulgore's drill
rig, and Kyle's SG4 (the Blackrock Gate, the Icelanders' turf houses and their wellhead).

The way in is the Gorge pass from Badlands South's west edge onto the Rim. Thorium Point sits between the halves: its
north gate to the Rim, its south gate down the Thorium Descent into the Cauldron. The Cauldron's east end is the way
to the Burning Steppes and fails safe until they're built. Blackrock Mountain's gate stands sealed at the Cauldron's
south end (Kyle: "we set it up but no dungeon yet").

## Subzones and their bands
Rim: the Black Sands 44-46, the Gorge Pass 44-45, the Moss Fields 44-45, the Thorium Road 44-46, the Steam Fields
45-46, the Glacier Tongue 46-47, the Slag Pits 46-48, Firewatch Ridge 47-48. Cauldron: the Molten Floor 48-50, the
Thorium Descent 48-49, the Black Crust 48-50, the Seam 49-51, the Slag Works 49-51, the Firelord's Camp 50-51, the
Cinder Rise 50-52, the Blackrock Gate 51-52. Every table is checked against its band
(tools/build_searing_gorge_content.py).

## Content
- 48 open-world and cave creatures, 6 rares (Scald, Old Hrimhorn, Highlord Mastrogonde, Smoldar, Slagmaw, Brother
  Ashveil), 6 cave bosses (the Chainmistress, the Slag-Fed Golem, Overseer Maltorius; the Emberwyrm, Lathoric the
  Black, Obsidion); rare and cave loot (data/loot/searing_gorge_*).
- The Thorium Brotherhood (new faction, neutral): Thane Hagra Coalbeard, quests to Revered, kill rep for slavers and
  loyalists to Honored and Khaz Varun's trash to Revered, a crafting-leaning shelf, its tabard at Friendly for 10g,
  Khaz Varun as its dungeon, and the Thorium War Ram at Exalted.
- Thorium Point: 23 people (inn, flight path, bank, trainers, vendors), 17 townsfolk, a mailbox.
- 5 people out in the zone (tools/build_searing_gorge_people.py).
- 40 quests, 31 from Thorium Point, all paying the Thorium Brotherhood (tools/searing_gorge_quests.py), with a
  drop-started one. Threads: the Seam (Sigrun's Icelanders), the Brotherhood against the loyalists, and the slave pits.
- Gathering: firebloom, sungrass, purple lotus, khadgar's, goldthorn; mithril and truesilver, thorium starting in the
  Cauldron; bloodwood; trout and eel in the glacier's meltwater.
- Secrets: 7 caches (3, 3 and 1 in Thorium Point, a narrow shelf full of people), and one skull zone, The Hidden
  Folk's Field (47-49), a braided maze through a lava field, with four quests, two bosses and a heroic-only epic.
  Placed blind.
- World map: the Rim south of Badlands South, the Cauldron below it through Thorium Point.

## Art (Kyle's, 8 Dec 2026; claude/ek_zones_art_prompts.md)
EK1's backgrounds for the Rim, the Cauldron, Thorium Point and the Blackrock Gate (the Glacier Tongue and Steam Fields
use Winterspring's glacier and hot springs; the Slave Tunnels the Dark Iron pipe-works; the Seam Below the fire
dungeon); SG1's cave bosses and slag crawler; SG2's six Dark Irons; SG4's gate, turf houses and wellhead; FC7's
faction card. Obsidion drops the Seamborn Charger, 1 in 100.

## Left for later
- The Burning Steppes (51-60) and the Nine Banners (their card and horse are already drawn).
- Recruits for the four zones.
- Blackrock Mountain's dungeon.
- Backlog (Kyle, 8 Dec 2026): more mounts that drop very rarely from heroic or dungeon bosses, "but not yet".
