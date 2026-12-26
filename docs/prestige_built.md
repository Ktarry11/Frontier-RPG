# Prestige, as it's built (26 Dec 2026)

## What Kyle asked for (25 Dec 2026)
- "You keep everything but levels. The story quests in mulgore don't reset."
- Gated: Atlas writes after the first heroic, and teaches it in his cave in Winterspring. How deep you can go depends on what's been cleared: heroic, mythic, T1, T1.5, T2 and on. "A bit slower, but that's the idea."
- "Very PoE like..so absolutely monstrous in size. For you and recruits. Everyone will start different zones." 2,000 stars or more.
- 5 points a prestige, and a few more from big clears. Recruits prestige one at a time, at 60. A bit faster every time.

## What's in the game
| Part | Where |
|---|---|
| The sky: 5,639 stars, 31 classes round a ring, 100 specs with their own stars, 6 corridors, 6 comets, 24 keystones, the heart | Written in `tools/stars/`, built by `tools/build_constellation.py --write` into `data/prestige/constellation.json` |
| Buying, giving back, starting over, points and gates | `world/constellation.py` |
| "Spend for Me" | `world/star_advice.py` |
| The stars that change how a fight goes (a fourth ability free, a blow that doesn't kill you) | `combat/laws.py` |
| Going back to level 1, the chest, quests, where you wake up | `world/prestige.py` |
| The screen (X, the character sheet, or Atlas) | `ui/screens/constellation_screen.py` |
| The pictures in the sky: a figure behind every class, medallions, the night (Kyle, 26 Dec) | `ui/sky_art.py`, `assets/ui/sky`, cut by `tools/slice_t1_finish.py` |
| Atlas's cave, the Long Thaw; his letter and his two quests | `tools/handbuilt_winterspring_caves.py`, `tools/build_prestige_content.py`, `data/quests/prestige.json` |
| The check, and the sum of how strong it is | `tools/qa_prestige.py`, `tools/sim_prestige.py` |

## The rules
- **Points**: 5 a prestige. 1 for the first heroic, and more at 20 different ones; the same for mythics; 3 for each raid, and 5 for the Fallen Bluffs. Everybody gets the ones from clears once they've begun (you when Atlas has taught you, a companion when they've prestiged once).
- **Gates**: 1 heroic (2,097 stars), 2 mythic (1,600), 3 any Tier 1 raid (1,217), 4 the Fallen Bluffs (364), 5 Tier 2 (294), 6 Tier 3 (67). The last two can't be opened yet. When Tier 2 comes, add it to `depth()`.
- **Kept**: gold, bags, bank, mounts, trades, reputation, skills that were paid for, stars, companions and how they feel about you. What was worn goes in Atlas's chest and comes back by itself as it can be worn.
- **Quests**: everything can be done again but Mulgore's story, companions' own quests, trade quests, callboard contracts and Atlas's own. Doors a quest once opened stay open (`Quest.ever_done`).
- **Companions** far above you go home until you're near their level again. One who has prestiged climbs at their own level, can't be caught up by asking them back, and one fight gives them at most 40% of a level.
- **Quicker**: 10% more experience a prestige, up to 100%.
- **Changing your mind**: the first "Start Over" after each prestige is free. After that it's 1 gold a point. The two halves of a choice can be swapped for nothing.

## How strong it is (`tools/sim_prestige.py`, level 60, damage specs, points spent by "Spend for Me")
25 points about 1.1 times the damage, 66 about 1.3, 120 about 1.6. 120 points is somewhere past fifteen climbs from 1 to 60. Specs that run out of mana in long fights gain the most.

## Writing more stars
A star is one line in `tools/stars/`. Its words are made from what it does, so they can't disagree. Run the builder and `qa_prestige`. Never change the id of a star that's already in the game: saves hold them.
