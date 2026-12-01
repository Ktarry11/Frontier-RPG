# Mulgore, Act 1: the Eclipse (a plan for Kyle to sign off)

What's already agreed (docs/mulgore_brief.md): Act 1 runs crossing the line, Eclipsed Taurajo, the war council (Torvah
absent), jobs for the five allies who'll die, the scripted defence at the town wall, then the turn to the offensive.
Five allies are met here. Act 1's quests pay each leader's OWN faction (the Unbroken Horn starts in Act 2). Leaders say
"your planet"; the Earthborn say Earth. No escort quests. No hint of the wish.

**New in this plan, for you to approve or change:** each leader's PLAN as Act 1 shows it, and the quests below.

## The leaders' plans, as Act 1 sees them

| Leader | What they're doing here | Act 1 shows |
|---|---|---|
| Longtread | Holding the camp for a chieftain he won't call lost. | Sends you to Hakan to retake the braves' totem. |
| Thrall | Runs the council. Won't commit the army blind. | Wants the warrens scouted and the raids on the line broken. |
| Sylvanas | Wants to know why the dead here rise, and whether it can be used. | Samples from Red Rocks' risen. She doesn't say what for. |
| Aldren Sorvaine | Offers Aetherian siege craft, the price of the Horde alliance. | Sends you to Ottavin, building the first engine. |
| Velanthe Sunreach | Building the portal to Bloodhoof, the camp's only way past the chasm. | Needs crystals from the Torn Edge to anchor it. |
| Halyna Bondar | Treats the chasm as a rupture to be measured and contained. | Sends you to Sasha's readings on the lip. Warns about Velanthe's crystals. |
| Rory Callahan | Kills the mindless dead and nothing else. | Sends you to Danny at Red Rocks. |
| Ingrid Sandvik | Nobody in the camp sleeps under the eclipse, and she's a sleep scientist. | The dreams have a pattern. She wants Palemane's charms. |
| Eligor Dawnbringer | Holds the wall and the pyres. | Sends you to Brother Bertrand to consecrate them. |
| Aelyra Moonbough | Knows corruption from Felwood. This isn't fel. | Samples of the crimson growth from the Gorefields. |

The quiet thread: Velanthe needs the chasm's crystals, Halyna says touching them is the mistake, and Sasha's readings
say Halyna's right. Nobody settles it in Act 1.

## The quests (about 22, across Camp Taurajo, Eclipsed Taurajo and the Quillboar Ground)

**Crossing the line**
1. *The Line* (Longtread, Camp Taurajo): go west to the war camp. Level 60.
2. *Under the Eclipse* (the gate sergeant, Eclipsed Taurajo): your first look at the camp; report to Longtread.
3. *The War Council* (Longtread's copy): hear each leader out (a dialogue quest). Opens every leader's quests.

**The leaders' jobs** (each pays its leader's faction)
4. *The Braves' Totem* (Hakan, for Longtread): drive the quillboar off the defiled war totem at the Line and cleanse
   it (the totem art swaps to the cleansed one).
5. *Sit with Hakan* (dialogue): the brave-captain, his braves, and his friend from the sky.
6. *Know the Enemy* (Thrall): scout the four Gorefields warrens.
7. *Break the Raiders* (Thrall): thin the brutes and thornspitters hitting the line.
8. *What Rises at Red Rocks* (Sylvanas): samples from the unrested and the seers.
9. *Bones for an Engine* (Ottavin, for Aldren): horn and bone from the splithorn kodo for the engine's arm.
10. *Sit with Ottavin* (dialogue): how an Aetherian ended up building war machines for orcs, and Hakan.
11. *Anchors for the Portal* (Velanthe): crystals off the riftlit scavengers at the Torn Edge.
12. *Readings at the Lip* (Sasha, for Halyna): guard his instruments at the chasm's lip (a scripted fight, two waves).
13. *Kharkiv Time* (dialogue): Sasha, his crew, and the watch he won't reset.
14. *Mindless* (Danny, for Rory): put down the unrested at Red Rocks.
15. *A Letter Home* (dialogue): Danny's letter to his mom. He asks you to hold it. You keep it.
16. *Nobody Sleeps* (Ingrid): the sleepless charms off Palemane's husks and howlers.
17. *Consecrate the Pyres* (Bertrand, for Eligor): ash from the risen pyre, and the dead put down around it.
18. *Sit with Bertrand* (dialogue): faith in a place like this.
19. *The Crimson Growth* (Aelyra): samples off the fleshweaver mystics and the growth itself.

**The defence**
20. *Something Is Massing* (Hakan): his scouts saw a warband gathering under Gorefather Trask. Kill Trask (the rare,
    found far more often while you hunt him).
21. *Hold the Wall* (Longtread): the scripted defence at the west wall. Three waves back to back, once only: quillboar,
    then the risen, then the warband's chief. It's fought in town and nowhere else in town ever starts a fight.
22. *The Turn* (Thrall, the council): after the wall holds, everyone agrees on the offensive, which leads into Act 2.

## How it plays
- **Rewards:** experience, gold and faction standing on every quest; real item level 66+ rewards on the capstones
  (Hold the Wall, the allies' dialogue quests) come with the loot pass.
- **Prestige:** Mulgore's quests are never reset by prestige (the brief's exception), and the defence and the totem
  stay done.
- **The scripted fight** (built now): a fixed spot, fixed waves, back to back, won once. Lose or flee and it waits for
  you. It's what Hold the Wall, Readings at the Lip and, later, Hesk use.

## Built (1 Dec 2026)
All 22 are in the game: `tools/mulgore_quests.py` (text), `world/quest_dialogue_mulgore.py` (the seven sit-downs and
the council), `tools/build_mulgore_quests.py` (checks and writes `data/quests/mulgore_act1.json`). Changes from the plan
above, made while building:
- *The Line* is given by Drum-Keeper Rohan at Camp Taurajo, because Longtread there already gives four quests.
- *Readings at the Lip* is given by Halyna and handed in to Sasha at his post, where the fight happens.
- *Hold the Wall*'s third wave is a Bramble Horror and two Fleshweaver Mystics, since Trask dies in the quest before it
  and Hesk is kept for his own fight.
- Both fights were sized with `tools/sim_endgame`: three Riftlit Scavengers at once wiped an item level 66 party, so
  the lip is two waves of two; the wall costs an item level 66 party about two deaths over its three waves.
- Hold the Wall pays Thunder Bluff the quest cap (250). Gear rewards wait for the loot pass.
