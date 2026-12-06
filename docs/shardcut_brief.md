# The Shardcut: the Aetherian route's parallel zone, levels 9-17

Kyle, 28 Nov 2026: "a zone that is lvl 9 to 17" alongside the Gilded Canopy, branching off the Shattered Reaches and
coming out at the Lenswold, so a player takes the Canopy or this one and both roads meet at 15-20.

## What Kyle chose (29 Nov 2026)

| Question | His answer |
|---|---|
| The thread | **Crystal quarries.** The island where the crystal for the anchors is cut: quarry crews, failing mines, and the Gnawers going straight for the source |
| The hub | **A mining camp.** Lifts, cranes and bunkhouses round a pit |
| Enemies | **The Gnawers, bandits, elementals** (no wildlife this time) |
| Map shape | **A deep gorge.** One island split by a great gorge, life on both rims and ledges down the walls, bridges across |

Carried over: Kyle's sky rules, props that don't overlap, caves that aren't blobs and shapes that vary across a zone,
secrets you can read off the map, groves of one kind, a hub unlike the others (a mining camp on a ledge partway down
the gorge wall). The Gnawers stay a question, but here the player sees them at the source: eating the crystal before
it's ever cut.

## Names (mine, Kyle can change any of them)

| What | Name |
|---|---|
| The zone | **The Shardcut**, an island split end to end by the gorge the quarries cut; two maps, the North and the South Shardcut, the crystal seam running down its walls |
| The hub | **Low Hoist**, the quarry camp on a broad ledge at the corner of the L, where the gorge turns |
| The quarries | **The Brightvein**, the great crystal seam in the gorge's walls that the anchors are cut from |
| The bandits | **The Splitstone crews**, quarry gangs who walked off the job and now strip the seam to sell |
| The way in | from the Shattered Reaches (a new portal on the Reaches' south side, about level 9) |
| The way out | **Hoistfall**, the bottom of the L, a bridge to the Lenswold's west side (a new Lenswold portal) |

## The map: two halves split by the town (Kyle, 29 Nov 2026)

Kyle: "Would it make sense to cut this zone in half through a town hub? Similar to how Camp T splits central and
southern Barrens? For a level range of this size will likely need closer to 55 to 60 quests? As long as we have lower
level in the north and higher level in the south." Before that: "kind of like an L shape", "you enter from the top and
it leads to Lenswold from the bottom with the town in the middle".

So the L becomes three maps: the long arm, the town at the corner, the short arm.

    THE NORTH SHARDCUT (9-13), the long arm, tall: in from the Reaches at the top, the gorge running down to Low Hoist
      The North Rim ........ the bridgehead from the Reaches, the lift heads, a small cutters' post (9-10)
      The Cutting Ledges ... the worked ledges down both walls, the quarry faces, the crews (10-11)
      The Spoil Heaps ...... the long arm's west rim, waste rock and the elementals the cutting woke (11-12)
      The Haul Road ........ the bottom of the long arm, the Splitstone crews preying on the carts (12-13)
      cave: the Old Workings (12-13)
    LOW HOIST (the town at the corner), its own map: the quarry camp on its broad ledge where the gorge turns; a way north
      into the North Shardcut and a way south into the South Shardcut
    THE SOUTH SHARDCUT (13-17), the short arm, wide and then down: out of Low Hoist east, and down to the Lenswold
      The South Rim ........ the abandoned workings, the bandits' lookouts (13-14)
      The Splitstone Camp .. the bandit crews' own camp in the old cutting sheds (14-15)
      The Brightvein ....... the seam's richest walls, where the Gnawers broke in (15-16)
      Hoistfall ............ the gorge's mouth and the bridge on to the Lenswold (16-17)
      cave: the Seam Heart (16-17), the finale

**The gorge** is a chasm down the middle of each half, open to the sky below, with ledges stepping down both walls to
its edge and bridges across it.

**Quests: 55 to 60**, most from Low Hoist, a few from the North Rim's cutters' post so the first levels don't all start
with a walk to the town.

**Links:** switchback stairs down the walls, bridges across the chasm, and in the North Shardcut one collapsed bridge
that means going round.

**Finding the town** (Kyle, 29 Nov 2026: "We would certainly need quests that send players to both the canopy and to the
town in shardcut. This will prevent players from entering the area and not knowing where town is"):
- the Shattered Reaches' last hub quests offer both roads: one breadcrumb to Loftwood in the Canopy, one to Low Hoist;
- the North Rim's cutters' post sends every arrival down to Low Hoist in its first quest chain;
- the map marks Low Hoist with the town mark on the North and South Shardcut maps (done 29 Nov: every portal into a
  town map and every settlement on an open map gets it).

## Caves (two, varied)

- **The Old Workings (12-13):** an abandoned mine off the Haul Road, man-made galleries and a flooded lower level.
- **The Seam Heart (16-17), the finale:** the deepest part of the Brightvein, natural crystal caverns where the
  Gnawers are eating the seam from below.

## Story (55 to 60 quests, most from Low Hoist)

Every anchor holding Caelora's islands up was cut from the Brightvein, and the quarry has been cutting for nine hundred
years. Since the sky broke, every island wants new crystal at once, the crews are worked double, the cutting has woken
the stone itself, and half the crews have walked off to strip the seam and sell it. Now the crystal's going dull from
inside, and the quarrymaster can't say why. The finale is the Seam Heart, where the Gnawers are eating the Brightvein
before it's ever cut. It answers nothing about what they are, and it sends the question on to the Lenswold's scholars.

## Skull and frontier zones

Kyle, 28 Nov: the whole 1-24 route needs them. Placed blind as each map is built.

## To build, in order

1. The North Shardcut (`tools/handbuilt_caelora_shardcut_north.py`), with the cutters' post at the top.
2. Low Hoist, the town at the corner (`tools/handbuilt_caelora_low_hoist.py`).
3. The South Shardcut (`tools/handbuilt_caelora_shardcut_south.py`).
4. The links: a portal off the Shattered Reaches, a second way into the Lenswold on its west side.
5. The caves: the Old Workings and the Seam Heart.
6. Content, people, quests (55 to 60), caches.
7. The art prompt sheets.

## Status (29 Nov 2026)

Built and pushed: both halves and Low Hoist in Kyle's CS22/CS23 art, both caves, the links (the Cutters' Span off the
Reaches' Chainwalk, the Hoist Bridge onto the Lenswold's Landing Terrace), 44 creatures with 6 rares and the two cave
bosses, 26 people, 56 quests (42 from Low Hoist and the Cutters' Post), and the caches. The Reaches carry the two
breadcrumbs: Corra's satchel to Loftwood, Odile's quota order to Low Hoist.

Changed on the way (Kyle, 29 Nov 2026): every gorge edge reads as a drop (a lip and a shadow on the side edges, the
crystal depths dimmed to the Canopy's levels); the stepped ledge cliffs are gone, because they read as ghost strips, and
the bridges and the gorge carry the map. The collapsed bridge is a quest stop, not a detour.

Waiting on art: CS24 (36 creatures, `docs/archive/caelora_shardcut_art_prompts.md`). Combat backgrounds borrow the crystal
set until a CB sheet is written.
