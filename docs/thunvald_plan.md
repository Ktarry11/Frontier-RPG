# Thunvald: the first expansion (Kyle, 27 Dec 2026)

"I think the next job is to build the entire Kharad sky continent, but we dont let people in it yet." "Full of diverse lands, enviornments, not just sky island on sky island on sky island. Some of the maps will be so big you forget youre on a sky island since the Kharad are giants." "I think the biggest impact of the lands would be forgetting youre in the sky until you DONT forget it and you're like "oh fuck! Right"".

## Where it's being built
**On `main`, behind the lock (below)**, and kept up to date there (Kyle, 29 Dec: "Also move Thunvald onto main branch. Keep it up to date yet locked behind Unbound cairne kill"). The branch `thunvald` is only where a zone waits while it's half done. To look round it: the Testing menu's teleport (F10).

## The size of it
15 to 20 zones, a capital, about 30 dungeons, and the T2 raids: two medium, one small, a few one-offs and a large one (Kyle, 28 Dec). Every zone is level 60.

**The raids, agreed with Kyle on 29 Dec:** 42 bosses. Himmelhval 8 (medium), the Unwound Hours 8 (medium), the underwater one 4 (small, at the bottom of the Eastern Sea), the dead kings' court 13 (large: the twelve kings and the Oath), and 9 one-offs (Kyle: "Go for 9 bosses if you can"). The designs are in the Project's private notes.
Trash gets real mechanics, by Kyle's word the same day ("We know raid trash also gets mechanics"): 15 to 20 kinds in a medium raid, about 8 in the small one and about 25 in the large one, a set to each wing. The court and nearly all of Himmelhval are drawn (`tools/slice_t2_boss_art.py`); the rest came on 29 Dec, so every T2 boss has a picture.

## It's an expansion
Kyle, 28 Dec 2026: "The T2 should be a "DLC" style". So it arrives as one thing, all at once, and it's finished when it does: nothing of it shows until then (the lock, below).
It's one game, not a separate download (Kyle, the same day: "One game. But it'll be released all at once"). The lock is doing that job for now: nobody is near Cairne on Unbound, and the furthest along of his friends is level 42.

**The order** (Kyle, 28 Dec): "But first we will build everything. Keep it locked. Have it 100% good. Then when we are ready we create a new opening parralex, banner, unlock and good to go".
1. Build all of it, behind the lock.
2. Get it right: every check clean, every boss fitted, every zone played through.
3. A new opening for the title screen (a new parallax), and a banner under "Frontier": "something referencing the storm, giants, clouds...something. like about 3 to 4 words max." The name isn't picked, and nothing's to be done on either until 1 and 2 are finished.
4. Take the lock down.

## The people
The Kharad are storm giants, and they've got a Viking feel. "They are a warrior race. proud, honorable....they dont see you as anything lesser when you prove yourself to them. But part of proving can be dangerous or fatal." Some help you and some fight you.
**The beast** is a cloud leviathan. They chained it in the sky a very long time ago. They harvest it, and they start its heart again whenever it stops. **All of them know, and they're proud of it.** They'll take you to see it. Nobody thinks to apologize, and it takes you a while to find the one who's stopped sleeping.

## Three rules for every zone
1. **It's a country first.** It has weather, work, food and a horizon. You shouldn't see an edge for the first ten minutes.
2. **One moment when you remember.** Each zone has one, and it's never the same one twice.
3. **Giants made it.** A bridge is a day's walk. A dropped spoon is a boat. People your size have had to make do.

## Three ways in
Kyle, 27 Dec 2026: "So let's have about 3 different "entrances" into the continent. So players have choice. This will allow more zones without a massive ilvl creep... Think northrend style".

Each road's two zones long, all three give the same item level, and nobody has to do more than one. They meet at the capital. Each of them shows you a different side of what the giants have done, so a second time through isn't a rerun.

| Road | How you arrive | Zones | What it shows you of the beast |
|---|---|---|---|
| **The sea road**, from Caelora | You take a little sky skiff out from the docks at Aurelion. Raiders who want to know about the surface have got a hook down, and they haul you up | Skarhavn, then Vidmark | The tide goes out when its heart stops. They tell you over dinner, and they're proud |
| **The farm road**, from Kalimdor | The zeppelin from Orgrimmar's tower crashes in a field of barley as tall as trees | Sunnavang, then Kvernfoss | What's in the red jars goes on the fields, and it's why the barley's as tall as trees |
| **The old road**, from the Eastern Kingdoms | You climb a giants' stair up out of the Hinterlands, and the pines get bigger as you go | Barskog, then Haugland | The oldest graves are from before there was a chain, and they're buried with their backs to the north |

Kyle, the same day: "One on EK, one on Kalimdor, one on Caelora", "zeppelin crash", "the caleora one is "hooked from the sea as a sky skif"", "I like the giant climb". Where each one starts is Claude's pick, and he's been told: Aurelion's docks, the zeppelin by the tower road in Durotar, and the mountains in the northeast of the Hinterlands.

## The lock
Kyle: "you can wire in the portals and lock it behind clearing Fallen Bluffs on Unbound. Just so people don't go there." So it doesn't have to stay on its own branch. Every map of it is in `world/zone_gates.ZONE_NEEDS_RAID`, and it's account wide. Until it opens it's not in the dungeon finder, on the world map's tabs, among the Atlas's pages, the achievements or the Storied count, and nobody sells or mails you anything from it. `tools/qa_thunvald_gate.py` checks all of that. **A new zone's maps go in that table, and its way in gets words of its own.** The Testing menu's teleport still goes there, so that we can look round.
When it opens for real, the raid it asks for should come down: whoever's beaten Unbound is already in item level 84, and the first zones give 74.

## Item levels
Kyle: "first zone will give around ilvl 74. And yes these can be greens and blues. We want T2 raiding gear to likely start around 86 if possible." There are four steps, and each one's wide: a new zone goes in beside the others, not on top of them.

| Step | Zones | Quest gear | Rares and caves | Dungeons, normal | Dungeons, heroic |
|---|---|---|---|---|---|
| 1 | the three roads, two zones each | 74-75 greens and blues | 76 | 76 | 79 |
| 2 | five round the capital | 77-78 | 79 | 78 | 81 |
| 3 | four, farther out | 80-81 | 82 | 80 | 83 |
| 4 | the last three | 83-84 | 85 | 82 | 85 |
| T2 raids | | | | 86 normal, 89, 92, 95 | the large one 3 higher |

## The zones
The names are made up, and they're checked against everything in the game. No two next to each other are the same kind of country (Kyle, 27 Dec: "Don't forget variety in zones").

| # | Zone | Step | The country | When you remember |
|---|---|---|---|---|
| 1 | **Skarhavn** | 1, sea | A fjord with black beaches, fishing halls and longships. **Built.** | You walk to the end of the pier, and the sea stops. |
| 2 | **Vidmark** | 1, sea | Golden steppe, flat to the horizon, under statues so tall that you only see their boots. The town lives in one's shadow, and moves with it | You drop a bucket down a well, and you hear wind. |
| 3 | **Sunnavang** | 1, farm | Giants' farmland. The barley's a forest, and the hedges are cliffs. | The plow's gone right through at the end of one furrow. |
| 4 | **Kvernfoss** | 1, farm | Waterfalls and mills as big as hills | You follow the river to its end, and it falls off. |
| 5 | **Barskog** | 1, old | Old boreal forest, birch and pine, dark by three in the afternoon | A tree's come down, and where the roots were there's daylight. |
| 6 | **Haugland** | 1, old | Barrow country, green mounds with kings in them | The oldest graves are dug down so far that the coffins hang. |
| | **Stenhald** | all | The capital, the Stone Hall, where the three roads meet | A window in the throne room floor |
| 7 | **Regndal** | 2 | Rainforest and river gorges, always raining, always loud. The town's hung over the gorge on ropes. **Built.** | It's raining upward out of the deepest gorge. |
| 8 | **Holmgang** | 2 | A lake of small islands, each one for a duel. Where you prove yourself. **Built.** | The lake's bottom is a window. |
| 9 | **Stenmel** | 2 | A white desert, and all of the sand used to be statues. **Built.** | A sand fall, like a waterfall, with no floor under it |
| 10 | **Tordenvik** | 2 | A storm coast where they farm the lightning. **Built.** | The lightning's coming up. |
| 11 | **Myrvann** | 2 | Fen, bog iron and lights on the water. **Built.** | You put your foot in the wrong pool. |
| 12 | **Glodmark** | 3 | Volcanoes and forges. **Built.** | They pour the slag off the edge, and it's how people on the ground get shooting stars. |
| 13 | **Nordglim** | 3 | Tundra under the northern lights. **Built.** | The lights are under you. |
| 14 | **Isbrodd** | 3 | The mountain spine. **Built.** | You get to the top, and there's another continent, a long way off. |
| 15 | **Dypnatt** | 3 | The underside: forests that hang, and people who do. **Built.** | You never forget it here, and that's the point. |
| 16 | **Sotviken** | 4 | The harbor where the harvest is landed | Kept for whoever gets there (it's in the Project's private notes). |
| 17 | **Hjarteslag** | 4 | The chain, the beast, and the drum | The ground's moving, and it isn't the ground. |
| 18 | **Kongsfall** | 4 | The broken crown of the old kings, above everything | There's nothing over you at all. |

## The raids (T2, item level 86 and up)
Kyle, 28 Dec 2026: "Leviathan won't be the big raid though. It's a medium size one." "I want 2 medium, 1 small, a few one-offs and then a large one." "So the entire T2 will be the island. So keep making varied zones." So T2 is Thunvald, and the Unwound Hours besides. Nor does everything have to be Norse: "Not every raid is Norse. Some variation even in towns and dungeon", and "Still fantasy. Don't lose the wow / FF style."
The large one's built up across the whole continent: every country has a stone in it with its own king's name and his piece of the oath, and you've met them all before you climb to Kongsfall. Sotviken's is King Aurvald, at the end of the Old Slip.
Himmelhval's raid can be run again and again, like any other. How it ends is only story. Her heart's one of its bosses.

| Raid | Size | Where |
|---|---|---|
| **Himmelhval**, the beast | Medium, 8 bosses. **Built, 29 Dec** (`docs/himmelhval_raid.md`) | Off Hjarteslag, by the seal in the Red Cut |
| **The Three Nights** | Medium, 8 bosses. **Built, 29 Dec** (`docs/three_nights_raid.md`), and the Unwound Hours get bigger round it (Kyle, 28 Dec: "that extra unwound is good", "Let's expand it out") | The Unwound Hours |
| **Longfall** | Small, 4 bosses. **Built, 29 Dec** (`docs/longfall_raid.md`) | The bottom of the Eastern Sea, below the Trench Mouth |
| **The Nine of Thunvald** | One boss each. **Built, 29 Dec** (`docs/t2_hunts.md`) | Out in the open, in nine of the countries |
| **The Eighteen Thrones** | Large, 13 bosses. **Built, 29 Dec** (`docs/eighteen_thrones_raid.md`) | Kongsfall |

## Where it's at
Kept up to date in the same commit as the work. "Built" means that its checks pass on the branch.

| Piece | State | Brief |
|---|---|---|
| The art: 24 people, 24 animals, 12 bosses, the beast, 16 buildings, 30 things, 36 grounds | All painted and cut (27 Dec) | `docs/thunvald_art_prompts.md` |
| The giants' height: 2.1 to 3 times yours, on the map and in a fight | Built (27 Dec; Kyle: "These guys should be bigger than us. 2-3x") | `ui/tilemap_renderer.py` KHARAD_TALL, `ui/sprite_loader.py` GIANT_TILES |
| Skarhavn, with the Upturned Keel, the Salting Cellar and the Bell Pool | Built (27 Dec); 35 quests and its king's stone (28 Dec), and joined up to Aurelion and Vidmark | `docs/skarhavn_brief.md` |
| Vidmark, with the Hollow Reeve, Under Her Apron and the Short One's Quarry | Built (27 Dec) | `docs/vidmark_brief.md` |
| Sunnavang, with the Tithe Barn, the Mole Run and the Turnip Cellar | Built (27 Dec) | `docs/sunnavang_brief.md` |
| Barskog, with the Night Hall, Inside the Grandmother and the Winter Den | Built (27 Dec) | `docs/barskog_brief.md` |
| Kvernfoss, with the Ninth Mill, Behind the Last Fall and the Old Race | Built (27 Dec) | `docs/kvernfoss_brief.md` |
| Haugland, with the Long Barrow, the Hanging Graves and the Crowned Sett | Built (27 Dec) | `docs/haugland_brief.md` |
| Stenhald, the capital, with the Long Feast, the Chimney Stair and Under the Boards. All three roads come in to it | Built (27 Dec) | `docs/stenhald_brief.md` |
| Regndal, with the Rain-Wives' Hall, Where It Turns Round and Inside Old Drip. It's out of Stenhald's North Door | Built (27 Dec) | `docs/regndal_brief.md` |
| Holmgang, with the Losers' Hall, What Was Sworn and the Shield Cellar. It's west of Regndal | Built (27 Dec) | `docs/holmgang_brief.md` |
| Stenmel, with Behind the Face, Under the Dune and the Reject Pile. It's east of Regndal | Built (27 Dec) | `docs/stenmel_brief.md` |
| Tordenvik, with the Jar House, Where It Went In and Where the Thunder Goes. It's west of Holmgang | Built (27 Dec) | `docs/tordenvik_brief.md` |
| Myrvann, with the Sunk Muster, Where It Grows Back and the Hollow Bank. It's south of Holmgang | Built (27 Dec) | `docs/myrvann_brief.md` |
| Battle backgrounds for step 2 (12 of Kyle's paintings). Tordenvik's and Myrvann's borrow until sheets TC4 and TC5 are painted | Part built (27 Dec) | `docs/thunvald_step2_background_prompts.md`, `tools/thunvald_paintings.py` |
| Glodmark, with the Linkworks, Inside the Chimney and the Cider Vault. It's east of Stenmel | Built (28 Dec) | `docs/glodmark_brief.md` |
| Nordglim, with the Unlit, Under the Drum and Old Hibbe's Sleep. It's north of Tordenvik | Built (28 Dec) | `docs/nordglim_brief.md` |
| Isbrodd, with the Last Hut, the Ice Chimney and the Nest Under the Ledge. It's north of Regndal | Built (28 Dec) | `docs/isbrodd_brief.md` |
| Dypnatt, with Under the Dropped Stitch, the King's Side of the Loft and Inside the Hollow Root. It's under Myrvann | Built (28 Dec) | `docs/dypnatt_brief.md` |
| Battle backgrounds for step 3 | They borrow. The prompts are ready (28 Dec) | `docs/thunvald_step3_background_prompts.md` |
| Battle backgrounds for step 1 (32 of Kyle's paintings, and 25 that borrow one in another light) | Built (27 Dec) | `docs/thunvald_background_prompts.md`, `tools/thunvald_paintings.py` |
| New shapes for the dungeons and caves from Regndal on, and a second floor for all eighteen dungeons | Built (28 Dec; the seven older ones on 29 Dec: Under the Shelf, Inside His Head, the Rafters, the Ride, the Wheel's Back, the House of Kings, the King's End) | `tools/deep_layouts.py` |
| Sotviken, with the Long Store, Down the Runs and the Lamp Cellar | Built (28 Dec): 35 quests, its callboard, and its mythic wing, the Tin Room | `docs/sotviken_brief.md` |
| Hjarteslag, with the Drumhold, Behind the Gills and the First Hook | Built (28 Dec): 35 quests, its callboard, and its mythic wing, the Pipe Loft | `docs/hjarteslag_brief.md` |
| Kongsfall, with the Long Audience, Under the Gold and the Cave With No Rock in It | Built (28 Dec): 35 quests, its callboard, and its mythic wing, Number Three | `docs/kongsfall_brief.md` |
| How hard the dungeons are | Built (28 Dec). They're fitted to the gear that you'd be wearing there, normal and heroic, and a boss's mechanics grow with it, so somebody who ignores them loses about four in ten on normal and half on heroic. | `tools/fit_expansion.py`, "expansion" in `data/balance/monster_difficulty.json` |
| How hard the open country is | Built (29 Dec). On your own, in the gear that you'd be wearing there, one creature's easy, two are a fight, three beat you about one time in five, and a rare beats you about one time in ten. The 30 scripted quest fights are built for a group: five have to work for it, three win nine in ten, two win one in three | `tools/fit_expansion_open.py`, "zones" in `data/balance/monster_difficulty.json`; `tune` in `data/quests/quest_fights.json` |
| About 35 quests in all eighteen countries and the capital, a king's stone in every country, and rewards worth the trip | Built (29 Dec): 634 quests | `tools/expansion_rewards.py`, and below |
| The three doors from the outside | All in, and locked (27 Dec) | the lock, above |
| A cutscene for each door (Kyle: "I want cutscenes for each") | Built (27 Dec), with Kyle's twelve paintings, and a keepsake for each that plays it again | `docs/thunvald_cutscene_prompts.md` |
| Callboards: one in every town, 255 notices, eighteen heroic dailies | Built (28 Dec) | `tools/callboard_zones_n.py` to `_r.py` |
| Mythic wings for the eighteen dungeons | **Done, 28 Dec.** Eighteen maps, 36 bosses, a new trick for each of the 108 ordinary bosses, 162 drops and trinkets, 36 Storied pieces. They start at +6 (item level 86) on the one key ladder (`docs/mythic_design.md`), and they're locked with the rest | `tools/handbuilt_mythic_wings_24.py` to `_28.py` |
| Himmelhval, the first T2 raid | Built (29 Dec): 8 bosses, 4 maps, 18 kinds of trash, 158 pieces of loot. All of its bosses are drawn | `docs/himmelhval_raid.md` |
| The Three Nights, Longfall, the Eighteen Thrones, and the nine out in the open | Built (29 Dec): 34 more bosses, 10 maps, and 495 pieces of loot. Every fight's painting changes with its phases | the table above |
| The T2 class sets, and four more ranks for the class weapons | Built (29 Dec): 32 sets, 85 versions, 510 pieces | `docs/t2_class_sets.md` |
| The island's own factions | **Done, 30 Dec.** Eleven, each with its shelf, mount, tabard and title, and locked with the rest | `docs/thunvald_factions.md` |
| Crafting from 325 to 350 | Built (30 Dec): thirteen new materials, a new rank and 339 recipes | `docs/thunvald_crafting.md` |
| The painted map of Thunvald | **Done, 30 Dec.** One island, painted by Kyle over the layout | `tools/world_map_base.py`, `data/world/world_map_painted.json` |
| Battle backgrounds for step 4 (12 of Kyle's paintings) | **Done, 30 Dec.** The 17 raid scenes made from them are repainted too | `tools/thunvald_paintings.py` (TE1 to TE3), `tools/raid_scenes.py` |

## What a zone has before it's called done
A brief, a map (240 wide or more), a town, about 35 quests with one chain that leaves the zone, three rares, at least one dungeon with four to six bosses and a heroic-only one, a cave, gathering, Storied pieces and backgrounds. For step 4, its mythic wings and callboards go in with it.
**Every dungeon and cave has a shape of its own** (Kyle, 28 Dec: "Have dungeon and map variety bro..you're getting boring again", "Dungeons can be multiple levels and larger as they're end game. Same with larger caves", "if you can't tell what dungeon you're in, or remember a cave then it's a chore"). A dungeon has two floors or more, and the second one's a different place. The shapes are in `tools/deep_layouts.py`, and `python3 tools/deep_layouts.py plans OUT.png` draws all of them side by side: look at that before you add another. The test is one screenshot: if you couldn't say which one it is, it gets redrawn.
**About 35 quests a zone, and most of them in chains** (Kyle, 28 Dec: "Each zone should push to about 35 quests. A good number of chains so you don't walk to town and see 35 golden !", and on 29 Dec: "So 35 is a rough number. So around there. Some more or less is fine too"). **Done for all nineteen, 29 Dec:** Skarhavn 35, Vidmark 35, Sunnavang 35, Kvernfoss 35, Barskog 34, Haugland 34, Stenhald 34, Regndal 33, Holmgang 33, Stenmel 33, Tordenvik 30, Myrvann 33, Glodmark 33, Nordglim 31, Isbrodd 31, Dypnatt 30, Sotviken 35, Hjarteslag 35, Kongsfall 35. 634 in all, and three to six of them are there to take when you walk into a town. The later ones go in `QUESTS +=` at the end of `tools/<zone>_quests.py`, and `_GATES` says what each of the older ones waits for.
**What they pay** (Kyle, 29 Dec: "Make rewards worth it since there's no exp at this level too"): `tools/expansion_rewards.py`. An ordinary quest pays 5 gold in step 1, 6 in step 2, 7 in step 3 and 8 in step 4, half as much again with a boss in it. Whatever ends a chain gives a blue. Two quests a zone, the end of its story and its king's stone, give a choice of epics at the level of the zone's heroic dungeon, and the king's stone gives trinkets that each do something. On top of that, everywhere in the game, a quest's experience is paid in gold once you're 60: 6 copper a point (`Quest.gold_for_experience`, `tools/qa_exp_to_gold.py`).
**The king's stones are all in** (29 Dec): every country but the capital has one, with its king's name and what he swore, and the last quest about him says what you'd want to tell him when you get to Kongsfall. Stenhald has the eighteen pegs where their swords hung.
**When new zones are in, run `bash tools/finish_zones.sh`, and don't push until it says ALL CLEAN.**

## Crafting, 325 to 350
Built on 29 Dec (`docs/thunvald_crafting.md`). Kyle kept it small: "Not every country. Too much. Treat it like a few new materials max."

## Not decided (ask Kyle)
- The banner's words, and the day it opens.

Decided on 28 Dec: the beast's name, what can happen to it, and the large raid. What happens is in the Project's private notes.
