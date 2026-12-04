# Timewalking: the design (4 Dec 2026)

The callboard's fifth tab (`world/callboard.py`, task #164) has been waiting for this. Kyle, 4 Dec 2026: "eventually
all them, but 2-3 cycle per day. all sub 52".

## Why it has to scale you down

Every dungeon already has a heroic (`world/heroic.py`): level-60 elites, item level 66. That's "the old dungeon
brought up to you". Timewalking is the other way round, so it isn't a second heroic: **you and your party go down to
the dungeon's level** and play it the way it was, at the level it was built for, with your whole kit.

## The pool: every run topping out at 52 or under (27 runs)

From the atlas catalogue (`world/atlas.build_catalogue`), by level:

| Band | Runs |
|---|---|
| 7-16 | Sunken Grotto of the Deep, the Hanging Deep, Ragefire Chasm |
| 16-25 | Wailing Caverns, Widow's Lair, the Broodspiral, the Meridian Athenaeum, Shadowpine Altar, Shadowfang Keep, Ambermill Tower |
| 24-35 | Blackfathom Deeps, Razorfen Kraul, Durnholde Keep, Grom's Rest, SM Graveyard, Plague Depths, the Eldest Sequoia, Stromgarde Keep, SM Library |
| 35-52 | SM Armory, Gurbashi Arena, the Deep Bloom, SM Cathedral, the Bloodsail Raider, the Lashings, the Mother Vein, the Galleon |

"Eventually all of them": the pool is all 27 from the start (Kyle: the Mother Vein, topping out at 52, is in), and a dungeon added later at 52 or under joins it by
itself.

## The day

- **Two or three a day.** The board's Timewalking tab shows two or three dungeons from the pool each market day, the
  same seed every board uses, never the same one two days running.
- **One at a time.** Like the Heroics tab: you take one, and you're locked to it for the day (`ONE_A_DAY` already
  says so).
- **At the door,** a level 60 with today's notice gets a third choice beside Normal and Heroic: **Timewalking**. It
  locks for the day like a heroic does.

## What scaling down means

- **Your level** becomes the dungeon's top level for the run: hit, mitigation, crit and everything else that reads
  your level reads that one.
- **Your gear** is scaled to that level: each item's stats, armour and weapon damage times (the item curve's budget at
  the dungeon's level / its budget at the item's own level), using `entities/item_budget`. Your 66s feel like the
  dungeon's blues, not like nothing.
- **Your talents and abilities are capped too** (Kyle: "scale us down and cap our talents and skill levels, scale
  our gear down as well"). You have the talent points a character of the dungeon's level would have, taken back from
  the deepest tiers first, and every ability is at the rank that level allows; one learned above it is out of reach
  until you walk back out. Nothing is lost: it all comes back at the door.
- **Recruits** scale down with you, by the same rule.
- **The dungeon** stays at its own level, with a bump so a full kit still has to pay attention (about +25% health and
  +15% damage to start, tuned by `tools/sim_viability.py` the way heroics were).
- **Walking out** of the dungeons puts everybody back the way they were. Nothing about the scaling is ever saved.

## Rewards

Kyle: "Waymarks, a timewalking gives marks for completing AND killing bosses. Can give loot at the appropriate
normal level".
- **Waymarks for every boss** killed on a timewalking run, and **more for completing it** (its last boss down), paid
  by the board's daily. Gold too, no reputation (Kyle's callboard rule).
- **Loot drops at the dungeon's normal level,** the same drops a normal run gives: good for alts and collections,
  never a rival to endgame gear.

## Build order

1. The scaling (`world/timewalking.py`): the effective level, the gear scale, recruits, and back out at the door.
   Sim it against a few runs across the bands before anything else.
2. The door choice and the day's lock, beside the heroic one.
3. The board: the day's two or three, the notices (written like the heroic ones), the marks.
4. The Waymarks per boss and for the clear.
