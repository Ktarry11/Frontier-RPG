# Dustwallow Marsh (36-45): The Drowned Road, Where Theramore Was, The Wyrmbog

Built 24 Dec 2026, the way `docs/underbed_brief.md` lays out. It's a real zone from the old world this time, so Frontier's own version of it: the marsh is the marsh, and three things have happened to it.

**The one thing you'd tell a friend:** Theramore isn't a ruin. It's a hole in the shape of Theramore. The city went, walls and all, and the ground stops where the walls stood. What was under it stayed, and there are people in there.

**The other two.** The Stonemaul ogres of Brackenwall found a book of manners in a wreck, and they've got as far as page ninety. And something landed on the south of the marsh once, for about a minute, and left three claw marks that are still burning. Nobody in the zone knows whose foot it was, and the door at the back's shut.

| | |
|---|---|
| Maps | Four. The Drowned Road, 36-39 (232x184): the old causeway, coming up out of the swamp in pieces. Where Theramore Was, 39-42 (232x212): an island round a star-shaped hole. The Wyrmbog, 41-44 (232x180): three gashes of fire with bridges of crust. Brackenwall Village (140x124) |
| Shared sheet | `tools/dustwallow_kit.py`; maps `tools/handbuilt_home_dustwallow_road.py`, `_rim.py`, `_wyrmbog.py`, `handbuilt_home_brackenwall.py` |
| Ways in | The east side of the Southern Barrens |
| Towns | Brackenwall Village (ogres, Kyle's DW1 sheet, `assets/npcs/ogre/ogre_b1` to `b24`, drawn 1.35 times a person's size by `BIG_FOLK` in `ui/tilemap_renderer.py`). Evenwatch, a raft of boats where the people who were out that morning live |
| Dungeon | The Foundations, 41-45, three floors one under the other: the cellars (Cooper Hask, Madam Speaker), the Lock-Up (Good Dog, Prisoner Eleven), the Deep Moorings (What Came Up the Chain, the Harbormaster; on heroic, the Bell Under the Harbor). There's a quick way up behind the Harbormaster's desk |
| Caves | The Hag's Larder, 37-40 (Grandmother Sedge). The Emberden, 42-44 (The Broody One) |
| Rares | 7 |
| Quests | 50, and 26 of them have something to kill or gather in them |
| Storied items | 38 |
| Hidden caches | 8 |

## What the builder learned from it

- `MORE_TOWNS` in a zone's data module: a second town, with its own map or on an open one.
- `BELOW` in a dungeon's module: a floor under a floor, with the hole that leads to it. `PARENTS` in the data module says which open map each floor belongs to.
- A row in `world/homebrew_zones.py` between two of our own maps has no picture (`""`), because the map draws its own door.
- The first floor of a dungeon carries the dungeon's name on its own, because the Atlas and the notice board name a run after the floor that its door opens on.
- A `Patterned` boss turns its kit's damage down with `KIT = (normal, heroic)`. A `NORMAL` dict does nothing there.
