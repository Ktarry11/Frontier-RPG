# The Three Nights, the second T2 raid

Item level 86 on Normal, then 89, 92 and 95. Eight bosses, three maps, fifteen kinds of trash. It's shut with the rest of Thunvald (`world/zone_gates.ZONE_NEEDS_RAID`, checked by `tools/qa_thunvald_gate.py`), even though its door's in the Unwound Hours. The story's in the private notes.

Kyle, 29 Dec 2026: "Just make proper bosses and not just concepts or weird shit." "Don't forget these are raids. So phases, abilities, differences between them." "We should have backgrounds change in different phases."

| Map | What it is | Bosses |
|---|---|---|
| The Three Nights | A forge yard, a causeway with a drop on both sides, and a feast hall. Every lamp's lit | Haldan; the Kings' Champions; High King Eystein |
| No Lamps Lit | A street of ordinary houses, a round court with a dead lamp in it, and a moor | Nidgrim; Aurvald; Morkvind |
| The Last of the Ground | Eight bits of ground with sky between them, and planks. There are two ways round | Vigmar; Himmelhval, the Broken Chain |

**The way in:** a crack at the back of the Late Camp in the Long Lodge, once you've done Honu's quest, Three Dreams (Hjarteslag). Somebody Ought to Tell Her is the raid's own.

## What makes each boss different
| Boss | What the fight's about | The turn in it |
|---|---|---|
| Haldan, the Forge King | He sets people white-hot, and bracing puts it out. The chain gets a link longer each turn, and interrupting him takes three off | At 66% and 33% you've got to break both of the bellows. Below 33% the floor runs, a row at a time |
| The Kings' Champions | One in front at a time, and each has a rule: spears for the two weakest, a shield that hurts to hit, a storm to interrupt | Two in front at 66%, and all three at 33% |
| High King Eystein | You choose who carries the chain, and it's heavier for somebody who's had it before | At 50% everybody's on their knees, and four of you have to get up and hit him. Below 25% he goes for the weakest |
| Nidgrim, the House-Eater | He swallows somebody, and they've got to break a house from the inside | At 65% and 35% he's out of reach until the whelps are dead |
| Aurvald, the Lantern King | Four lamps are going out, and you can heal a lamp | At 50% they all go out, and something's sitting on them. Below 25% he burns |
| Morkvind, the Night Lord | Everybody gets more frightened each turn, unless they're healed or shielded | At 66% and 33% there are four of him, and one has a shadow |
| Vigmar, the Last Giant | The first attack each turn comes back at whoever made it | He gets up twice: without his shield, and then without his axe |
| Himmelhval, the Broken Chain | Three notes, and each wants a different answer: two people braced, somebody healed, three people hitting | At 33% there's no rest between songs. She isn't killed |

On Unbound she doesn't stop when she should (`combat/encounters/raid_tiers.LAST`), and each boss learns something new on Untamed (`LEARNED`).

## The painting changes
`RaidBoss.SCENES` is {phase: painting}, and `scene("name")` changes it any other time. The battle screen fades from one to the next (`ui/screens/combat_screen.py`, `_backdrop`), and a friend in co-op sees it too. `tools/raid_scenes.py` makes them out of paintings we've got: it can put the lamps out, run light through the cracks in a floor, bring in lightning, or cover the moon. Himmelhval's raid has them as well. **Every raid after this one should.**

## Where everything is
- Fights: `combat/encounters/three_nights.py`. Creatures, kits and the raid's own entry: `tools/build_three_nights.py`. Maps: `tools/handbuilt_three_nights.py` (bake: `tools/cave_kit.py bake tools.handbuilt_three_nights`).
- Loot: `tools/build_three_nights_loot.py`, 171 pieces. The last boss's are 89. No piece has the same stats in the same slot as one of Himmelhval's. It has a mount, a key and a material (Link That Was Never Forged).
- Pictures: `tools/three_nights_art.py`. All eight bosses are Kyle's own (`tools/slice_t2_boss_art.py`).
- Numbers: `tools/fit_raids.py --raid three_nights`, and then `tools/fit_raid_tiers.py --raid three_nights` for the harder three.

The T2 class sets' shoulders come off Himmelhval, the Broken Chain (`docs/t2_class_sets.md`).
