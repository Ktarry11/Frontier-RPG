# The Burning Steppes (51-60): what's in the game

Built 8 Dec 2026, after the Searing Gorge, from claude/badlands_gorge_steppes_brief.md. Same standing rules: one zone
at a time, old tiles and props reused, every subzone holding its own band, caves with real shape, towns as their own
maps. The twist is THE GRASS: the Integration laid a piece of the Mongolian and Kazakh steppe over the old burned
plain, with its herders, their horses and their kurgans. The black dragonflight's spawn walk fire across it from the
Scorch, and the burn line moves a little closer to the herders' camp every day. The Horde holds the ridge between the
halves at Flame Crest.

## Maps
| Map | Size | Levels | Module |
|---|---|---|---|
| The East Steppes | 200x170 | 51-54 | tools/handbuilt_east_steppes.py |
| Flame Crest (town, Horde) | 140x110 | 51-60 | tools/handbuilt_flame_crest.py |
| The West Steppes | 200x170 | 54-57 | tools/handbuilt_west_steppes.py |
| The Scorch | 200x170 | 58-60 | tools/handbuilt_the_scorch.py |
| The Dreadmaul Den (cave, "the spiral") | | 53-54 | tools/handbuilt_burning_steppes_caves.py |
| The Kurgan (cave, "the cross") | | 56-57 | tools/handbuilt_burning_steppes_caves.py |
| The Ember Clutch (cave, "the honeycomb") | | 59-60 | tools/handbuilt_burning_steppes_caves.py |

Ground is Aspen's grass and charred earth on the two halves (STEPPES_SHEET in tools/bake_ashenvale.py, with a
`burned_field` that paints the west half's burn line) and black glass over Ragefire's lava on the Scorch
(SCORCH_SHEET). The way in is the Cauldron's east road onto the East Steppes. The East Steppes' south gate climbs to
Flame Crest, and Flame Crest's south gate goes down to the West Steppes, whose east edge opens onto the Scorch.
Blackrock Mountain's second gate stands sealed at the Scorch's north end, beside the stronghold.

## Subzones and their bands
East: the Grass Sea 51-53, the Cauldron Road 51-52, the First Camp 51-52, the Kopjes 52-53, the Smoke Line 52-53,
Dreadmaul Rock 52-54, the Altar of Storms 53-54, the Ridge Road 53-54. West: the Golden Edge 54-55, the Ridge Road
54-55, the Banners' Camp 54-55, the Burn Line 55-56, the Kurgan Field 55-57, the Black Grass 56-57, the Blackrock
Warcamp 56-57. Scorch: the Glass Plain 58-59, the Scorched Road 58-59, the Bone Field 58-59, the Hunting Ground 59-60,
Blackrock Stronghold 59-60, the Ember Clutch 59-60. Every table is checked against its band
(tools/build_burning_steppes_content.py).

## Content
- 66 open-world and cave creatures, 9 rares (Old Greymane, Volchan, Gorgon'och, Khan of Wolves, Smokeveil, Unegen the
  Grave-Shaman, Cinderhide, the Glass Colossus, Overlord Gorrok) and 9 cave bosses (Old Spit, Stormcaller Mok'gash,
  Warlord Krull Dreadmaul; the Balbal Warden, the Horse Queen, Tarqitai the Gilded Rider; Scaldmaw the Clutchkeeper,
  the Ashwing Twins, Vaelathra, Brood of the Scorch). Loot in data/loot/burning_steppes_*.
- The Nine Banners (new faction): Aigerim, the eagle huntress, and her herders. Quests to Revered, kill rep for the
  burners to Honored and the dragonflight to Revered, Mazthoril as their dungeon, the tabard at Friendly for 10g, three
  Exalted weapons (Aigerim's Horn Bow, the Sabre of the Ninth Banner, the Sky-Drum Mace), Banners' Airag, and the Nine
  Banners Steppe Horse at Exalted (tools/build_nine_banners.py).
- Flame Crest: 23 people (inn, flight path, trainers, vendors), 17 townsfolk, and the Nine Banners' envoy Baatar and
  Tumur the horse trader in the Herders' Yard.
- 10 people out on the three maps: the herders, and Horde scouts on the roads.
- 50 quests, 38 from Flame Crest (tools/burning_steppes_quests.py, built by tools/build_burning_steppes_quests.py).
  Flame Crest's pay Orgrimmar and the herders' pay the Nine Banners. One quest starts from a drop (the dragonflight's
  hunting orders, off Dragonspawn Hunters). Threads: the burning grass and the burners, the Dreadmaul and their storm
  altar, the risen riders of the kurgans, and the Blackrock stronghold and the brood on the Scorch. Each cave's
  bosses are given in town.
- Gathering: sungrass, purple lotus, golden sansam, firebloom, dreamfoil; mithril, truesilver and thorium (thorium
  richest on the Scorch); marshwillow and emberwood stumps on the burned ground; salmon, snapper and eel.
- Secrets: 10 caches (3, 3, 3 and 1 in Flame Crest), and one skull zone, The Flaming Cliffs (56-58), with a new
  topology, the worm-run: the only ground is a net of trenches that branch and branch again into dead-end chambers,
  with a single loop. Bolormaa the camel driver, four quests, the Almas and the Olgoi-Khorkhoi, and a heroic-only epic.
  Placed blind.
- World map: the East Steppes beside the Cauldron, the Scorch under it by Blackrock, the West Steppes beside the
  Scorch.

## Art (Kyle's, 9 Dec 2026)
SB1's eight combat backgrounds: the East Steppes (and the Golden Edge), the burn line (the West Steppes, the Smoke
Line, the Burn Line and the Black Grass), the Scorch, Flame Crest, the herders' camp (the First Camp and the Banners'
Camp), the Altar of Storms, Blackrock Stronghold and the Ember Clutch's egg cave. SB2's Nine Banners camp kit (two
gers, the nine standards, an ovoo, a corral, Aigerim's eagle perch, a cart and a felt rack) in both camps and Flame
Crest's Herders' Yard, cut from magenta with the smoke and horsehair despilled. The Dreadmaul Den and the Kurgan keep
the plain dug-cave background. The nine cave bosses have their own art since Kyle's SB3 (9 Dec 2026,
`claude/steppes_cave_boss_prompts.md`, `sb3_*`), and SB4 (`sb4_*`) gave the Flaming Cliffs' Almas and death worm, the
Eight Lakes' three bosses and Unegen the Grave-Shaman theirs. The Horse Queen's and Tarqitai's smoke was recoloured
where the magenta key had tinted it. The Nine Banners' card and the steppe horse were already Kyle's.

## Fixed along the way
- The Gorge's skull levels were named `_HF`, the same as the Hollow Fangs', and a full rebuild of the hidden content
  would have dropped the Hollow Fangs' quests to 47-49. Renamed `_HFF`. The shipped data was never wrong.

## The Black Ordu (55-58), the Steppes' home-brew dungeon (9 Dec 2026)
Kyle: "One frontier zone and one home brew for it as well. Maybe one to help nine banner rep", then "11 boss 2 floor
dungeon", 55-58. Original Frontier story, no WoW dungeon underneath: the Nine Banners were ten, and the Tenth Banner
took the black dragonflight's bargain.

| Floor | Size | Levels | Bosses |
|---|---|---|---|
| The Black Ordu | 190x140 | 55-57 | Ongar the Herd-Burner, Mother Saran the Felt-Presser, Arslan the Black Bow, Burnfeather, Tulga the Black Drum, Khan Temir of the Tenth Banner (finale) |
| The Kiln Below | 170x140 | 57-58 | Pyrestoker Vaegrim, Ashmaw the Broodguard, The Remade, Altani the Dragon's Voice, Ghazrath the Patient (finale) |

- Maps `tools/handbuilt_black_ordu.py`, bake `tools/bake_black_ordu.py`, content `tools/build_black_ordu_content.py`,
  scripts `combat/encounters/black_ordu.py` (the dungeon rule is the Bargain's Brand, a magic-dispellable burn).
- The door is a black ger flanked by black horsehair standards in the West Steppes' black grass, made from Kyle's SB2
  art (`ent_black_ordu`, and `tb_*` props inside).
- 21 creatures, 44 boss items (item level + 3, every armour type and template), Atlas lore and ability text, a heroic
  board quest, its heroic drops on the Frontier Mark shelf.
- The Nine Banners' dungeon rep moved here from Mazthoril (75 a boss).
- Six quests from Flame Crest's Herders' Yard, all paying the Nine Banners: Ganbold the herd-master (new), Herbalist
  Altan, Tanner Dulma and Cook Saule. Every boss is named in one.
- Tuned in tools/sim_dungeon_runs.py against Mazthoril: a rested party clears the ordu 3 of 3 and the kiln 3 of 4; a
  party that never stops to eat or drink loses runs on both floors, which is where Mazthoril sits too.
- The bosses and the Tenth Banner Rider are Kyle's BO1 and BO2 (`claude/black_ordu_boss_prompts.md`, 9 Dec 2026); the
  rest of the trash borrows the bandit set, the burning deathcharger and the black flight's art.

## A frontier zone (9 Dec 2026)
One frontier, behind one of the four new skull zones, placed blind: **The Eight Lakes** (58-59), Mongolia's Naiman
Nuur. A new topology, the necklace: a lava ring round the biggest lake with three gaps in it, and seven lakes strung
round the outside. Grandfather Tseveen keeps the ovoos and gives four quests; three bosses (the Lus of the Eighth Lake,
the Savdag of the Cone, the Taimen King), each with an epic, and a heroic-only neck.

## Fixed along the way (9 Dec 2026)
- The four skull zones built for these zones (the Wetlands', Badlands', Gorge's and Steppes') had their maps and content
  but their doors were never cut into `data/world/secrets.json`, so none could be entered. Cut with
  `tools/build_new_zone_secrets.py`; every new hidden zone needs that run.

## Left for later
- Recruits for the Wetlands, Badlands, Searing Gorge and Burning Steppes.
- Blackrock Mountain's dungeon.
- Backlog (Kyle, 8 Dec 2026): more mounts that drop very rarely from heroic or dungeon bosses, "but not yet".
