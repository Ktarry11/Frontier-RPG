# Prestige, as it's built (26 Dec 2026)

## What Kyle asked for (25 Dec 2026)
- "You keep everything but levels. The story quests in mulgore don't reset."
- Gated: Atlas writes after the first heroic, and teaches it in his cave in Winterspring. How deep you can go depends on what's been cleared: heroic, mythic, T1, T1.5, T2 and on. "A bit slower, but that's the idea."
- "Very PoE like..so absolutely monstrous in size. For you and recruits. Everyone will start different zones." 2,000 stars or more.
- 10 points a prestige (5 until 27 Dec), and a few more from big clears. Recruits prestige one at a time, at 60. A bit faster every time.
- 26 Dec: "an entire path and be massively complex and make entirely new builds"; three abilities borrowed from other classes; about 5 prestiges to get into another class; raw stats as well as percentages; every big star is a choice, all of the options are good and all of them suit the same job ("Druid tank vs druid tank"); a second option for a high price; "Expand it out to 10000 stars and variety!"; "This will eventually expand to T5+"; nothing has to be symmetrical; the start goes up, down and sideways.

## What's in the game
| Part | Where |
|---|---|
| The sky: 17,912 stars, in a galaxy of six arms (27 Dec), with eight ways from one arm to the next. 32 classes, 103 specs, the lanes between classes, 64 shelves of abilities to borrow, 32 landings, 219 disciplines in the outer sky, 6 corridors, 6 comets, 24 keystones, the heart | Written in `tools/stars/`, built by `tools/build_constellation.py --write` into `data/prestige/constellation.json` |
| Buying, giving back, starting over, points, gates, borrowed abilities, second options, planning | `world/constellation.py` |
| "Spend for Me" | `world/star_advice.py` |
| The stars that change how a fight goes: 24 written by hand, and the families `if_` (35 conditions), `per_` (14 counts) and 15 more | `combat/laws.py` |
| The options of every big star | `tools/stars/choices.py` (specs), `tools/stars/outer.py` (outer sky, a third and fourth for the great stars), `tools/stars/shelves.py` (what each class lends) |
| Going back to level 1, the chest, quests, where you wake up | `world/prestige.py` |
| The screen (X, the character sheet, or Atlas) | `ui/screens/constellation_screen.py` |
| The pictures in the sky: a figure behind every class, medallions, the night (Kyle, 26 Dec) | `ui/sky_art.py`, `assets/ui/sky`, cut by `tools/slice_t1_finish.py` |
| Atlas's cave, the Long Thaw; his letter and his two quests | `tools/handbuilt_winterspring_caves.py`, `tools/build_prestige_content.py`, `data/quests/prestige.json` |
| The check, and the sum of how strong it is | `tools/qa_prestige.py`, `tools/sim_prestige.py` |

## The rules
- **Points**: 5 a prestige. 1 for the first heroic, and more at 20 different ones; the same for mythics; 3 for each raid, and 5 for the Fallen Bluffs. Everybody gets the ones from clears once they've begun (you when Atlas has taught you, a companion when they've prestiged once).
- **Gates**: 1 heroic (2,777 stars), 2 mythic (2,891), 3 any Tier 1 raid (2,929), 4 the Fallen Bluffs (1,465), 5 Tier 2 (801), 6 Tier 3 (676), 7 Tier 4 (612), 8 Tier 5 (617). The last four can't be opened yet. When Tier 2 comes, add it to `depth()`.
- **Every big star is a choice** of four (great and crossing: four or five), and none of them has a downside. Only the 24 keystones cost something. A spec has five big stars (attacks, fighting style, specialty, survival, stats), and a spec with two jobs (Feral, Enhancement, Frost, Grovekeeper) has five for each.
- **Borrowing**: a green star beside each class's start lends one of five abilities. Three at most, and the second costs 6 more points and the third 14 more. It's paid for with what the borrower fights with, works off whichever power they have most of, and can be used at any level. For the class that owns it, the star makes the ability better instead. In the spellbook they're under "Borrowed".
- **Landings**: every class's first star has one, and any landing connects to any other. The first ability from the far side of the sky costs 20 points.
- **A star about one ability works for everybody**: somebody without the ability gets something like it (`else` in the data).
- **A second option** of the same choice costs three times the star, once a Tier 1 raid's been cleared.
- **Planning**: stars can be planned without spending, at any depth, and the plan's saved.
- **Kept**: gold, bags, bank, mounts, trades, reputation, skills that were paid for, stars, companions and how they feel about you. What was worn goes in Atlas's chest and comes back by itself as it can be worn.
- **Quests**: everything can be done again but Mulgore's story, companions' own quests, trade quests, callboard contracts and Atlas's own. Doors a quest once opened stay open (`Quest.ever_done`).
- **Gear** goes in Atlas's Chest, a tab of the bank for you and every companion, with names on it. It goes back on as each person reaches its level, or it can be taken out by hand.
- **Companions** with you begin again when you do. The ones at home keep up with your level, and nobody's ever more than three prestiges behind you (their new stars are lit for them, and the first change is free). One who prestiges by themselves climbs at their own level and can't be caught up by asking them back. One fight gives anybody who's prestiged at most 40% of a level.
- **Challenges** (`world/challenges.py`): seventeen, picked at level 1 in the Difficulty window, dropped at any time, never picked up again on the same climb. What's still on at 60 pays 1 to 5 points each to everybody there, with a title and an achievement. While one's on, nobody's own difficulty or experience settings count.
- **Builds**: six whole skies can be put by and changed between for nothing.
- **The Claim**: the recall stone has no wait once you've prestiged.
- **Quicker**: 25% more experience a prestige, up to 150%, with a switch on the Difficulty window's Experience tab (27 Dec).
- **The world buff** (`world/world_buff.py`): each week something pays more experience: quests 50%, open world 50%, crafting 200%, dungeons 25%, the Unmapped 50%. It starts at your first prestige, and the chip's beside Encounters.
- **Everything My Stars Give Me** (`world/star_totals.py`): what somebody's stars add up to, for everybody in the party.
- **Changing your mind**: the first "Start Over" after each prestige is free. After that it's 1 gold a point. The two halves of a choice can be swapped for nothing.

## How strong it is (`tools/sim_prestige.py`, level 60, damage specs, points spent by "Spend for Me")
25 points about 1.2 times the damage, 66 about 1.5, 120 about 2.0, before anything's borrowed. 120 points is somewhere past fifteen climbs from 1 to 60. `TUNE` in the builder turns everything that's made from the lists up or down. Specs that run out of mana in long fights gain the most.

## Writing more stars
A star is one line in `tools/stars/`. Its words are made from what it does, so they can't disagree. Run the builder and `qa_prestige`. Never change the id of a star that's already in the game, or the order of its options: saves hold both.
