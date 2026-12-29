# Himmelhval, the first T2 raid

Item level 86 on Normal, then 89, 92 and 95. Eight bosses, four maps, eighteen kinds of trash. It's shut with the rest of Thunvald (`world/zone_gates.ZONE_NEEDS_RAID`, checked by `tools/qa_thunvald_gate.py`).

Kyle, 29 Dec 2026: "Just make proper bosses and not just concepts or weird shit." "Don't forget these are raids. So phases, abilities, differences between them. Also they're T2 raids. So we also need complex trash when applicable. Make the raids memorable right." And about her: "Never, only her song."

**The one thing you'd tell a friend:** somebody's moored a whaling ship to her, half a mile up, and you fight your way along the deck of it, and then you go down.

| Map | What it is | Bosses |
|---|---|---|
| Himmelhval (the Night Watch) | The deck of the Long Evening. A dozen lines go down from it to the white hill below | Hrafnir Ironhook |
| The Cutting Floor | A pit in steps, as big as a town square, with boards laid over the red | Harvestmaster Ulfgrim |
| The Red Halls | Round halls with a pulse. One's all iron, and one's flooded. The last three in either order | Sligra; Jarnkett; Blodvarr |
| The Heart | A door that she grew, and the lock that the giants put behind it, and then the heart | Perlind; Vargrind; the Heart of Himmelhval |

**The way in:** a rope ladder beside the seal in Hjarteslag's Red Cut, once you've done Ansgar's quest, The Long Evening. Nobody's Hands on It, from Honu, is the raid's own quest.

## What makes each boss different
| Boss | What the fight's about | The turn in it |
|---|---|---|
| Hrafnir Ironhook | He pulls people out of the back row, and leaves a barb in them | At 66% he's up in the rigging, and you cut his three lines. After that the hooks fly, and at 33% it's two harpoons at a time and the ship's guns |
| Harvestmaster Ulfgrim | Three kinds of barrel, each on a fuse. Break one first, and he gets what's in it | At 65% the deck tips, and at 30% he's got both knives out and he's speeding up |
| Sligra | She holds on to people and drinks, and she eats her own young if they get to her | At 60% and 30% she's in the wall, and it's you and the brood |
| Jarnkett | Five links of armor that you can count, and he forges them back on | At 55% he's three serpents, and they've got to go down together |
| Blodvarr | The tide comes up every round that you don't hurt him enough | At 66% he's two currents, hot and cold. At 33% it comes in twice as fast |
| Perlind | She changes shield. One sends spells back, and the other sends weapons back | At 70% she waits, and you've got to heal each other. She never dies: she lets you by |
| Vargrind | It runs hotter every turn. It hits harder, and it's softer | At 66% and 33% it bolts itself shut, and you knock out the rivets |
| The Heart | It beats every third turn, and the fight's built round that | The bands break, and it wakes. Later the beat stops, and nobody can be healed until it starts again |

On Unbound the Heart doesn't stop when it should (`combat/encounters/raid_tiers.LAST`), and each boss learns something new on Untamed (`LEARNED`).

**The trash teaches.** Each kind does a small one of what the boss at the end of its map does: harpooners reel you in, runners carry a lit barrel, links mend each other, sentinels throw spells back, crawlers heat up until they burst, and the Drum-Sworn hits the floor on every third count.

## Where everything is
- Fights: `combat/encounters/himmelhval.py`. Creatures, kits and the raid's own entry: `tools/build_himmelhval.py`. Maps: `tools/handbuilt_himmelhval.py` (bake: `tools/cave_kit.py bake tools.handbuilt_himmelhval`).
- Loot: `tools/build_himmelhval_loot.py`, 158 pieces. The Heart's are 89. It has a mount, a key and a material (Splinter of the Iron Bands, for crafting 325 to 350).
- Pictures: `tools/himmelhval_art.py`. Hrafnir and Ulfgrim are stand-ins until Kyle's art of them comes: save it as `th_boss_hrafnir` and `th_boss_ulfgrim`, and run the art tool and `tools/build_himmelhval.py` again.
- Numbers: `tools/fit_raids.py --raid himmelhval`, against a party in Unbound's 84s and Thunvald's heroics with 66 points in the stars, and then `tools/fit_raid_tiers.py --raid himmelhval` for the harder three.

## Still to come
T2 class sets and their tokens, and Kyle's pictures of Hrafnir and Ulfgrim.
