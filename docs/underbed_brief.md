# The Underbed (9-14)

Built 24 Dec 2026, the first of the homebrew levelling zones Kyle asked for ("build a bunch more leveling zones from 1 to 60... Actually more home brew like underdark").

**The one thing you'd tell a friend:** you're walking on the bottom of a river, and the river's still going by over your head.

When the Integration came, the Southfury fell through its own bed. The bed landed underneath with the ferry on it, and the water stayed up. People live in the upturned ferry and fish by throwing the line up. The river's getting thinner because the Venture Company's in the old oxbow with nine pumps, bottling it.

| | |
|---|---|
| Map | The Underbed, 200x156, shaped like the river it was (`tools/handbuilt_underbed.py`) |
| Ways in | A hole in the west of Durotar, and one by the Southfury in the Central Barrens |
| Town | Keel-Up: inn, shop, smith, mailbox, fishing and cooking trainer (Old Tazjin, who fishes up) |
| Dungeon | The Pumphouse, 11-14: Nettie Clamp, Number Four, the Blockage, Fizwick Drams, Chief Engineer Grix Fullbore; on heroic, What's in the Tank |
| Cave | The Long Drop, 10-12: Grandfather Whisker, and everything anybody ever dropped in the river |
| Rares | 4 |
| Quests | 36, from Razor Hill and the Crossroads down. Riddles, four scripted fights, four things done in the right order, a choice, and a chain that goes to the Crossroads, Orgrimmar, the Quiet Kingdom and home again. Half of them have something to kill or gather in them, and half don't. |
| Storied items | 18 |
| Hidden caches | 4 |

Trash wears pictures that live a continent away (Kyle, 24 Dec 2026: "Some enemies we can reuse or recolor sprites... Just keep them apart").

## Building another one
`tools/levelling_zone.py` is the whole builder, and its docstring says what a data module holds. In order:
1. The open map (`tools/handbuilt_<slug>.py`, by `docs/place_standard.md`) and the dungeon and caves (`tools/handbuilt_<slug>_deeps.py`, on `tools/cave_kit.py`). An open map's slug has to start with `home_` for `tools/bake_ashenvale.py` to find it.
2. A row in `world/homebrew_zones.py`. The portals, the holes in the old maps, the backgrounds, the light and the dungeon list all read it from there.
3. `tools/<slug>_data.py`, and the fights in `combat/encounters/<slug>.py` (import it in `combat/encounters/__init__.py`).
4. `python3 tools/levelling_zone.py <slug>`, then a place on `data/world/world_maps.json`, `tools/bake_world_maps.py` and `tools/bake_zone_maps.py`.
5. Storied rows in `tools/storied_rows/09_homebrew.txt`, `tools/build_storied.py --only "<map>"`, `tools/sim_dungeon_bosses.py`, `tools/build_heroic_rewards.py` then `tools/build_late_gem_patterns.py`, `tools/build_atlas_abilities.py`, `tools/build_collection.py --write`.
