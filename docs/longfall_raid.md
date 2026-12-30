# Longfall, the third T2 raid

Item level 86 on Normal, then 89, 92 and 95. It's a short one: four bosses, two maps, ten kinds of trash. It's shut with the rest of Thunvald (`world/zone_gates.ZONE_NEEDS_RAID`, checked by `tools/qa_thunvald_gate.py`), even though its door's at the bottom of the Lantern Trench.

Kyle, 28 Dec 2026, wanted a raid under the Lantern Trench, and then: "Just make proper bosses and not just concepts or weird shit."

| Map | What it is | Bosses |
|---|---|---|
| Longfall | The sea bed under the edge of the sky. Everything that's ever gone over is down here | Gholm; Moragh |
| The Ship on Her Side | A giant's longship, wrecked, and you go in through the hole | Velissa; Uthgar |

## What makes each boss different
| Boss | What the fight's about | The turn in it |
|---|---|---|
| Gholm Shellbreaker | Only a hard hit cracks the shell, and it takes five cracks to open it | At 55% he's between shells, and you've got to break the old one. Below 22% he's got none |
| Moragh the Lurker | Whoever's done the most damage is in the light, and she bites whoever's in the light. You can put it out | Below 66% people walk off toward it. Below 33% there are three lights |
| Velissa Blacktide | She takes voices, and she sings with them | At 66% and 33% she sings you to sleep one at a time, and a heal wakes you |
| Uthgar, King of the Deep | The current swaps the front row and the back row | At 62% he throws the trident. Break it, and he's weaker for the rest of the fight. Below 30% there are hands |

Each of the ten kinds of trash does a small version of what a boss on its map does. The painting changes with every phase.

## Where everything is
- Fights: `combat/encounters/longfall.py`. Creatures, kits and the raid's own entry: `tools/build_longfall.py`. Maps: `tools/handbuilt_longfall.py`.
- Loot: `tools/build_longfall_loot.py`, 102 pieces, and a material (Drowned Iron) that goes into the best crafted gear (`docs/thunvald_crafting.md`).
- Pictures: `tools/longfall_art.py`.
- Numbers: `tools/fit_raids.py --raid longfall`, and then `tools/fit_raid_tiers.py --raid longfall` for the harder three.
