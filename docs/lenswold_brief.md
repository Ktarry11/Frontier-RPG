# The Lenswold: the Aetherian start route, map 4 (levels 15-20)

Kyle, 28 Nov 2026: finish the 1-24 zones, picking up after the Gilded Canopy. Fourth of the five Caelora start maps: the
White Expanse (1-6), the Shattered Reaches (6-11), the Gilded Canopy (10-16), **the Lenswold (15-20)** and the
Crownlands (18-24). From the route plan in `worldtree_brief.md`: the old heart of Aetherian learning, still lived in,
its older institutions shut or abandoned. White marble, deep blue, silver, pale gold, cyan; intellectual and magical.

## What Kyle chose (28 Nov 2026)

| Question | His answer |
|---|---|
| The thread | **A sealed academy reopens.** An institute shut for centuries starts working on its own. The scholars want in, and the Ascendancy wants it locked |
| The hub | **An academy on terraces.** A working college stepped down a hillside: lecture halls, a refectory for the inn, an observatory on top. Its own town map |
| Enemies | **All four:** runaway constructs (old research machines still doing their jobs, badly), Ascendancy wardens guarding the shut institutes and taking what's in them, escaped experiments loose from the labs, and the Gnawers, closer and more visible than in the Canopy |
| Map shape | **One long terraced slope.** A great island stepping in white-marble terraces, with floating platforms off its edges |

Carried over: Kyle's sky rules (playable land first, parallax sky, no waterfall sprites), props that don't overlap, caves
that aren't blobs, secrets you can read off the map, groves of one kind, and a town layout unlike the last three (Lumen
Reach is round, Anchorhold is square, Loftwood is vertical in a tree; Lowstair is a stepped college, flights of stairs
between terraces). The Gnawers stay a question: the Lenswold shows more of them and answers nothing.

## Names (mine, Kyle can change any of them)

| What | Name |
|---|---|
| The hub | **Lowstair**, the Lower College at the foot of the slope, still teaching |
| Who runs it | **Provost Ilane Verrow**, who wants the old academy opened and studied |
| The sealed academy | **The Meridian Athenaeum**, crowning the top of the slope, shut four hundred years ago after something its scholars never wrote down |
| The Ascendancy | **The Warden Line**, a cordon round the Athenaeum under **Warden-Captain Castor Thole**, who has orders to keep it shut and to carry out anything worth having |
| The scholar who guides you | **Reader Isaura Ambry**, a junior archivist at Lowstair who's been reading the Athenaeum's last letters |
| The story cave | **The Undercroft**, beneath the Athenaeum, where the thing that woke the machines is |
| The second cave | **The Specimen Vaults**, the old research labs, where the experiments got out |
| The dungeon | **The Meridian Athenaeum** itself, levels 18-23, nine bosses on two layers (see below) |
| The way out | **The Crown Stair**, off the top terrace south to the Crownlands (a later portal) |

## The dungeon: the Meridian Athenaeum (18-23, nine bosses)

Kyle, 28 Nov 2026: "This place can have a lvl 18-23 sprawling dungeon. Maybe 9 bosses, so large." Then: "Two layers
for it. 5 and 4", and "We can still have 2 caves and a dungeon."

- **The Athenaeum is the dungeon.** The sealed academy at the top of the slope, its door behind the Warden Line.
- **Two layers, two maps.** The upper academy holds **five bosses** (the halls, the observatory, the libraries, the
  artifice works); a way down at the far end leads to the **lower layer** with **four bosses**, the part of the
  Athenaeum its scholars sealed off first. After the last boss the exit brings you back out at the front door, like
  Glittervein's dungeon.
- **Sprawling, not a hallway:** carved sections, side rooms and optional routes inside each layer, packs of 3-4 trash
  per pull (the band's size below 30), every boss with something dangerous (Kyle's boss rules).
- **Built (28 Nov 2026):** `tools/handbuilt_meridian_athenaeum.py`, `tools/bake_meridian_athenaeum.py`,
  `tools/build_meridian_athenaeum_content.py`. Room shapes vary (stepped theatre, round dome, pillared library, works
  hall, square court; a lab grid, a natural breach, a long instrument hall, a chamfered vault).

      THE ACADEMY (18-21)                         THE SEALED WING (21-23)
      The Proctor, the Lecture Theatre            The Founding Specimen, the Sealed Laboratories
      Astronomer Venn's Echo, the Dome            The Breach-Queen, the Gnawer Breach
      The Keeper of the Index, the Library        The Downward Lens, the Instrument of the Deep
      The Masterwork, the Artifice Works          Archmagister Solenne, the Founders' Vault (last)
      Dean Aurelian Vey, the Dean's Court         then the fast exit to the Athenaeum's door

  Each boss pays Aetherian rep; Solenne carries the heroic-only Founding Seal. Still to do: the boss and trash art
  sheet (all stand-ins now) and the dungeon quests in Lowstair.
- **The two caves stay as well:** the Specimen Vaults (the escaped experiments) and the Undercroft (the zone's story
  finale at 19-20). The dungeon is its own thing on top, for the 18-23 group run.

## The map (about 200 x 220, tall)

The Canopy's Long Branch lands on the north edge, on the lowest terrace. The slope climbs south, terrace by terrace,
toward the Athenaeum at the top.

    The Landing Terrace .. north: where the Long Branch lands, the lowest and widest step (15-16)
    Lowstair ............. the hub: the Lower College, its own map, stairs up from the Landing Terrace (15-16)
    The Orrery Gardens ... the second terrace: geometric gardens and giant hanging instruments, the runaway
                           constructs still tending them (16-17)
    The Specimen Steps ... west: lab terraces and the Specimen Vaults, the escaped experiments (16-18)
    The Drift Platforms .. east: research platforms floating off the slope's edge, tied on by magical bridges, where the
                           Gnawers have started climbing the undersides (17-19)
    The Warden Line ...... the upper terraces: the Ascendancy cordon, checkpoints and carted crates (18-19)
    The Meridian Athenaeum top: the shut academy coming back to life (its door is the dungeon, 18-23), and the
                           Undercroft cave beneath the terrace (19-20)
    The Crown Stair ...... south off the top: the way to the Crownlands

**Links:** stairs between the terraces (a long slope plays as a climb, not a maze), magical bridges out to the Drift
Platforms, one broken flight that needs a way round.

## Story (about 24 quests)

Four hundred years ago the Meridian Athenaeum was the greatest academy in Caelora, and then one winter it shut its doors
and nobody inside came out. The Lower College grew up at the foot of the slope in its shadow. Since the World Tree
touched the continent, the Athenaeum has started working again on its own: its lamps lit, its orreries turning, its
constructs waking up and going back to tasks four centuries out of date, its specimens getting loose. Provost Verrow
wants it opened and studied. Warden-Captain Thole has orders to keep it shut and to carry its contents to Aurelion. Reader
Isaura Ambry has found the academy's last letters, and they mention something under Caelora the scholars were measuring
when they closed the doors. The finale is the Undercroft. It shows the player that the Athenaeum shut itself to stop
whatever it was measuring, and that the World Tree's touch has started it again. It still answers nothing about the
Gnawers, and it sends the question on to the capital.

## The route becomes seven maps (Kyle, 28 Nov 2026)

Kyle asked whether 1-24 was too linear: one way in and one way out of every map. His fix: "we need 3", a parallel
zone, plus "a side zone from Lenswold into a separate island that can be 18-22 but won't lead anywhere else. So this
gives options... so that's 7 maps before lvl 24 and the capital."

    the White Expanse (1-6) -> the Shattered Reaches (6-11) -> the Gilded Canopy (10-16) ---\
                                                         \-> a new zone (9-17) ----------> the Lenswold (15-20)
                                                                                              |-> the island (18-22) ----\
                                                                                              \-> the Crownlands (18-24) --> the capital (24)

- **The 9-17 zone** branches off the Shattered Reaches and comes out at the Lenswold, so players take the Canopy or
  the new zone and both roads meet at 15-20. The Lenswold needs a second way in for it (a later portal on its west
  side, placed when that zone is built). Its brief comes after the Lenswold.
- **The 18-22 island** hangs off the Drift Platforms: every platform instrument points at it, and a long light bridge
  runs from Drift B out to it. First planned as a dead end; Kyle, later the same night: "Separate zone can be an
  alternative to Crownlands to get to the capital too". So it's a second road to the capital, and the Crownlands
  stays the main one. Its brief comes after the Lenswold.
- **Skull and frontier zones** (Kyle, 28 Nov): the whole 1-24 route still needs them, and there are more now with the
  fork and the island. None in 1-6. Placed as each map is built; where they are stays off every doc Kyle reads.
- **Order** (Kyle): finish the Lenswold first, then the island, then the 9-17 zone, then the Crownlands.

## Recruits (placed after the route's zones)

None planned for the Lenswold yet. Ines, Andres and Nadim still wait for the Canopy.

## To build, in order

1. The open map and its sky (`tools/handbuilt_caelora_lenswold.py`).
2. Lowstair, its own map (`tools/handbuilt_caelora_lowstair.py`).
3. The caves: the Specimen Vaults and the Undercroft.
4. The dungeon: the Meridian Athenaeum's two layers, nine bosses, loot pools and dungeon quests given in Lowstair.
5. Content: creatures (with rares), loot, gathering, fishing, secrets and caches.
6. Quests (`tools/lenswold_quests.py`), about 24, most from Lowstair.
7. The art prompt sheets for anything the Lenswold needs that doesn't exist yet.
