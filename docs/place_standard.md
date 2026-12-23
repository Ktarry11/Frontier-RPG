# The standard for places

Kyle, 22 Dec 2026: "Yeah new Dungeons and caves look way way better. Quality is great", and the same day: "Let's update the ways of working
for caves and Dungeons to maintain this quality. Maybe even revamp open world zones, subzones, and cities to this style."

This is how a cave or a dungeon is built from now on, new ones and old ones both. The second half is the same standard outdoors.

## Caves and dungeons

### What every one of them has
1. **One thing you'd tell a friend about.** It's a sentence, it's written down before the map's drawn, and it's about somebody having done
   something: "they've carried every fire in the mountain down to the frozen eggs, and none of it's working." It has to be there to see, stood on
   the floor, without a quest explaining it. If the sentence could be about any other cave, it isn't the one.
2. **A shape no neighbour has**, worked out from what the place is (a street, a caldera, a basilica, a tree). No spirals or half spirals, and no
   row of round blobs. Where there's room for it, there's a way round as well as a way through, so long as it doesn't walk past a boss
   that has to be fought.
3. **Room to move.** No passage under 5 wide; 8 to 11 is usual in a dungeon, and a boss gets the middle of the floor clear. What's stood about goes
   along the walls and in groups, never in the way.
4. **Ground that changes.** Each room's own ground, and one or two kinds of wall. A place that's all one floor reads as unfinished however much
   stands on it.
5. **Its own light.** Fires, lamps, lava and glowing water light the floor round them, and the rest is let go dark.
6. **Lava, holes and deep water you can't walk through**, baked into the ground. They're never props.
7. **A fight for every boss** that asks something of the party (`docs/boss_mechanics_playbook.md`). Two bosses in one place never ask the same thing.
8. **More than one floor** where the place wants it: a hall and what's under it, a trunk and its branches.
9. **Trash in packs**, placed by hand in a dungeon, 3 or 4 below level 30 and 4 or 5 above.

### How it's built
- `tools/cave_kit.py`: one plan a map. It holds the shape, ground, walls, water, light, things, bosses, chests and packs, and refuses a
  passage that's too thin or a boss who can't be reached.
- Art the game already has comes first. A contact sheet of the props gets looked at before the plan's written. Tinting, burning or
  freezing something we own (the ferry, the eggs) beats asking for a sheet.
- One faction's or raid's own props stay with it. No Earth objects outside Lost Property and the Deadwind Ferris wheel.

### What's kept when an old one's rebuilt
Its name, bosses, loot, quests, doors, recruits stood in it, everything people outside say about it, and any decision of Kyle's about its shape. Its secrets
are the same ones, moved into the new walls. Anything he's signed off isn't touched.

### Before it's pushed
1. Look at the whole map as a picture, then at screenshots of the game in at least three places. Fix what's ugly: a floor that repeats
   or stripes, colours that fight, arches crammed together, a wide empty middle with nothing round it.
2. Walk it in code: with each required boss's room shut, can you still get to the last one? You shouldn't be able to.
3. `tools/cave_kit.py secrets`, `tools/build_recruit_quests.py`, `tools/build_unmapped_clips.py`, `tools/qa_cave_spots.py`, `tools/qa_portals.py`,
   `tools/qa_dungeon_packs.py`, `tools/qa_secrets.py`.
4. `tools/audit_interiors.py --check`. Every map scores 75 or better unless it's on the waiting list in `docs/lists/interiors_waiting.json`. That list only
   gets shorter: take a map off it when it's rebuilt.
5. Simulate any boss whose fight is new or changed (`tools/sim_dungeon_bosses.py`): a smart party wins 80 to 100% on normal.
6. Write its line in `docs/cave_rebuild.md`, and take it off the open list and onto the fixed one in the same commit.

## Zones, subzones and towns

The same ideas, outdoors, for every open zone once the caves and dungeons are done. Kyle, 22 Dec 2026: "just get you to grind out all the open world
zones after ... won't have much hands on over the next 2 to 3 days." So he gets before and after pictures of the first one, and the work carries on
unless he says it's wrong. One zone to a push, so any one can be taken back by itself. The starting zones go last.
Kyle, 22 Dec 2026: "None of the zones really bugged me. But a lot of them kind of felt like they're just missing....something? ... Like they're not
capturing the RPG feel. So lets just focus on caves and Dungeons first", and "Improve what's present than tacking on 100 new things." So
it's what's already there made to mean something. It isn't more quests, more people or more props.

- **Every named subzone has its own sentence.** You should know which one you're in with the name covered up.
- **Every town has one too**, about the people who live there and what they've done to the place, and each district looks like what goes on in it.
- **Ground first.** Paths go where people would walk, the ground changes between subzones, and ravines and water are cut into the land.
- **Focal pieces with room round them.** Fewer things, in groups that mean something, never sprinkled evenly.
- **People are spread out** and doing something. Nobody's bunched.
- **What's kept:** every town, name, person, quest, road out, secret, spawn, node and rare. Outdoors those are pinned to exact spots, so a zone is
  redressed and repainted where it stands. Its land only moves where there's a reason, and then everything on it is moved and checked as well.
- **What isn't touched without asking:** anything Kyle's signed off, and the starting zones he's walked most.
- **The order** comes from an audit like the one for interiors, worst first.
