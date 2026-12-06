# Mulgore, Act 7: the Road North (built 6 Dec 2026)

Kyle's answers (6 Dec 2026):
- The act ends at **a siege camp at the foot of the bluffs**, and Torvah gives you the horn there.
- **One death, at the foot:** War-Captain Grenna Splitjaw.
- **The choice is which way up to the foot.** The old road brings the army's siege quartermaster; Torvah's path brings
  a Horn scout's stall. Both pay an item level 68 pick of four.
- **What's sold must fit the game** (Kyle, 6 Dec 2026: "Ensure whatever is sold is a fit for the game. We don't have
  Stealth mechanics"). Both stalls sell only things that already exist and work:
  - **The siege quartermaster:** the level 60 elixirs (Might, Grace, Fury, Sorcery), Arcanite Blast Charges,
    Sovereign healing and mana potions, field kits and the High Table Feast.
  - **The Horn scout:** Starleaf Arrows and Bolts, Arcanite Shot, greater beast lures, Ember-Glazed Ribs and
    Starfall Wine (hunting and trail goods). Nothing for stealth, because the game has no stealth.
- **A spot for Asher** (Kyle, 6 Dec 2026: "save a spot for Asher at the foot of the bluffs"). A place at the siege
  camp is kept clear and reserved for Asher Coleman: a named NPC position (`ft_asher`) with nobody in it yet, and kept
  free of props. Nothing is written for him in Act 7. His profile's guardrails apply to whatever goes there later
  (`Asher_Coleman_Character_Profile.docx`, `ashers_rise_raid_compendium.md`).
- **Thunderhorn Water Well:** we got there too late.
- **The rises** loom over the top of the map, but they are the raid's (Kyle: "The rises are part of the raid though.
  Keep it in mind"). The map shows them and never lets you climb them.

The act is level 60, for item level 66+ players, with about 12 quests from Bloodhoof and then the siege camp. It uses
one new map, **the Fallen Bluff Approach** (the world map's working name; about 180x200), north of Stonebull Lake's
bridge.

## The map: the Fallen Bluff Approach

- **The North Bridge (south edge):** in from Bloodhoof's north bridge (80,2).
- **The Thunder Road:** the old road north, lined with what's left of the three earlier attempts' dead.
- **Thunderhorn Water Well (north-east):** the last well. Everyone there has risen.
- **Torvah's path (west):** a narrow way along the cliffs that only he knows, past his own fourth-attempt camp. It's
  dressing only; nothing is said beyond the Honored cap.
- **The Foot (north):** the ground under the bluffs, where the siege camp goes up in stages once it's taken.
  - The lifts stand broken at the foot. Their pad is the raid's door, sealed until the raid exists.
- **The rises (the top of the map, never walkable):** the four rises remade in flesh, carved into the land as huge
  mesas rising out of a drop. They are terrain, not props, and Kyle's gorge rule applies. You see them, and you never
  set foot on them, because they're the raid's.

Reuse first:
- **Ground and scatter:** Mulgore's.
- **The siege camp:** the war camp's own kit (MW1).
- **The dead on the road:** the Unrested, the Penitents, and the Act 2 to Act 6 demons.

## Quest outline (about 12)

1. **The North Bridge** (Torvah): cross Stonebull's north bridge and walk the Thunder Road.
2. **The Last Fire** (Keiko): Thunderhorn's fire went out last night. We arrive too late, and the well-folk have risen.
   Put them down.
3. **Names at the Well** (Narm): he sings Thunderhorn's dead to rest (a dialogue). The pocket nobody reached.
4. **The Road's Dead** (Sylvorin): clear the earlier attempts' risen braves off the Thunder Road.
5. **Eyes on the Foot** (Keiko): scout the foot and the broken lifts.
6. **THE CHOICE.** Both sides say what they bring, and both pay a pick of four.
   - **The Old Road** (Grenna): the army goes up loud and fast. This brings the siege quartermaster (war consumables)
     to the camp.
   - **Torvah's Path** (Torvah): he shows you the way he came down, past his own camp, and says nothing. This brings a
     Horn scout's stall (hunting and trail goods).
7. **Taking the Foot** (Grenna): the act's big fight at the foot. Grenna dies holding it, and the death is fixed
   whichever way you came up.
8. **Thrall's Watch** (Thrall): a dialogue by Grenna's body. Grenna's keepsake.
9. **Raising the Camp** (Merrit and Caelith): supplies and the first posts. Siege camp stage 1.
10. **The Camp Holds** (Sylvorin or Halyna): the first night's counterattack. Siege camp stage 2.
11. **The Horn** (Torvah): a dialogue on the camp's edge, under the bluffs. He gives you the horn he carried on the
    fourth attempt. The horn opens the raid, once the raid exists.

## New demons (Kyle, 6 Dec 2026: "We can get some new demons")

The bluffs are close enough now that what comes down the road is the rises' own. Each new demon is one of the raid's
four rises showing itself early, as foreshadowing; the raid's own boss sprites (`fb_*`) stay the raid's.
- **Hunter-Rise Stalker:** from the Hunter Rise, a flayed hunting thing that runs the road in packs.
- **Spirit-Rise Wailer:** from the Spirit Rise, a hollow mourner trailing torn spirit-cloth, a caster.
- **Rootflesh Creeper:** from the Elder Rise, roots and flesh knotted together, slow and grabbing.
- **Bluff-Fallen Brave:** what tumbles down from the central rise, a brave from an earlier attempt grown into the
  bluff's flesh.
- **The Hornbreaker (the foot's boss):** the thing that broke every earlier attempt's horn at the foot of the lifts. It
  wears their broken horns, and it kills Grenna. It's the act's big fight, and later a bounty elite, as every big
  Mulgore fight has been.

The Thunderhorn dead reuse the Unrested Braves. The Thunder Road's other dead are the Penitents and Narache's demons.

## The Horn's quartermaster (Kyle, 6 Dec 2026: "the horn quartermaster will be in bloodhoof once fully restored")

The quartermaster isn't at the siege camp. They stand in Bloodhoof once the town is fully restored (stage 4,
`mq6_a_full_town`). The Horn's rewards (item level 75 at the top, and 4 or 5 recipes per profession behind the rep) are
their own piece of work. They're built with the raid, or before it if Kyle wants.

## New art

Prompts are in `docs/mulgore_act7_art_prompts.md`:
- **AD1:** the four new demons.
- **AD2:** the Hornbreaker.
- **AP1:** the broken lifts and Torvah's old camp.
- **AK1:** Grenna's keepsake and the horn.

Everything else is reused.

## As built (6 Dec 2026)

- **Map:** `tools/handbuilt_mulgore_north.py` (the Fallen Bluff Approach, 180x200, baked to `baked_north`).
  - The rises are a cliff wall with four mesas carved into the land (`elevation()`), never walkable.
  - Torvah's path runs behind a ridge of rock along the west side, with its mouth at the south end and his old camp on
    it (AP1).
  - The broken lifts stand at the cliff's base; the pad (`ft_lift_pad_sealed`) is the raid's door, still dressing.
  - The siege camp's spots start as rubble and swap to tents at stage 1 (`mq7_raising_the_camp`), then to towers, an
    engine frame and a pyre at stage 2 (`mq7_the_camp_holds`).
  - `ASHER_SPOT` (114,56) is kept clear for Asher.
  - Bloodhoof's north bridge (80,2) opens on `mq6_a_full_town`.
- **Creatures:** `tools/build_north_mulgore_creatures.py`: the rises' four (AD1) and the Hornbreaker (AD2). The
  Hornbreaker's risen self is a bounty elite, and all of them drop Eclipse Scrap.
- **Quests:** `tools/mulgore_act7_quests.py`, 12 of them.
  - Act 7 opens once Act 6 is done and Kyle the Frenzied is down. Grenna dies in this act, and that was her last
    optional job, so nobody loses it.
  - Grenna leaves Bloodhoof on `mq7_taking_the_foot`. Thrall gives Grenna's Badge, and Torvah gives The Unbroken Horn
    (both keepsakes).
  - The choice pays an item level 68 pick on either side, and the Hornbreaker pays item level 70.
  - The siege quartermaster (old road) and the Horn scout (Torvah's path) sell only existing goods. The camp gets an
    inn after it holds its first night.
- **Fits** (`sim_quest_fight`):
  - Taking the Foot: 94% for an item level 66 party, 19% fresh.
  - The old road and the camp's night: 94-100%.
  - The rises' four are fitted by `tune_mulgore --act7`. The Creeper is held at 24 so no single grab spikes.
- **Not built yet:** the Horn's quartermaster (Bloodhoof, once restored), which waits for the Horn's rewards.
