# The Shattered Reaches: the Aetherian start route, map 2 (levels 6-11)

Kyle, 28 Nov 2026: "Let's keep building the new zones fully towards the capital city, then wire in the recruits." Second
of the five Caelora start maps (`docs/white_expanse_brief.md`): the White Expanse (1-6), **the Shattered Reaches
(6-11)**, the Gilded Canopy (10-16), the Lenswold (15-20) and the Crownlands (18-24).

## What Kyle chose (28 Nov 2026)

| Question | His answer |
|---|---|
| The thread | **The Breaking.** Whole islands are still tearing loose. Something under Caelora is pulling the land down, and Lumen Reach's failing wellstone was the first sign |
| The cause | **Something below the cloud.** Things climbing up from under Caelora are gnawing the crystal anchors that hold the islands up. It hints at a bigger threat, revealed later on the route |
| The hub | **A refugee camp** round a damaged white fort: survivors from the fallen islands, rescue crews and salvagers. Its own town map, and the route's first flight path |
| Who runs it | **The rescue crews:** a practical warden, half Aetherian and half Earthborn volunteers. Aetherian reputation carries on |
| Caves | **One cave and a 5-player dungeon.** The dungeon closes the zone's story, under a fallen island |
| The dungeon | **Under a fallen island:** the underside of an island that tore loose and hangs by its chains, with root caverns, an old crystal anchor at its heart, and whatever is pulling it down |
| Enemies | **All four:** storm and sky beasts, salvagers and looters, things from below, broken constructs |
| Map shape | **An island chain:** a broken line of jagged islands linked by cracked marble bridges and great chains, each a good size to play on, chasms between |
| Links | **Small teleporters** (Kyle: "For island chain we have small teleporters"): the skip-stones and wind currents of `world/links.py` cross the gaps too wide to bridge |

Carried over: Kyle's sky rules (playable land mass first, parallax sky, no waterfall sprites on the edges), no
overlapping props, caves that aren't round blobs, secrets you can read off the map, and the **Lowfold**, the skull zone
moved here from the White Expanse ("Keep lowfold for next zone").

## Names (mine, Kyle can change any of them)

| What | Name |
|---|---|
| The camp (its own map) | **Anchorhold**, the refugee camp round **Fort Tamsin**, the damaged white fort the garrison left |
| The warden | **Warden Odile Vance**, an Aetherian rescue captain |
| The things from below | **the Gnawers** to the camp, from what they do to the anchors. The scholars have no name for them |
| The cave | **The Severed Vein**, the crystal vein under the Pylon Fields where an anchor's root has been gnawed through |
| The dungeon | **The Hanging Deep** (levels 10-12, five bosses; Kyle: "10-12 works bro... 5 bosses"), the underside of the fallen island **Veyl**, hanging below the Tether |
| The skull zone | **The Lowfold** (11-12), a farm island that sank lower in the cloud and stayed there, its door hidden at the end of the Chainwalk |
| The way out | **The Longspan**, south to the Gilded Canopy (a later portal) |

## The map (about 200 x 180)

The White Expanse's Southspan lands on the north edge. The chain runs south and west to the Tether, and out south.

    The Spanfall ........ north: where the Southspan lands, half of it fallen; a rescue post on the landing (6-7)
    The Holdfast ........ Anchorhold's island: the camp's gate (the town is its own map), the fort's broken outworks (6-7)
    The Fallen Quarter .. east: the collapsed settlement of Lowmere, half gone over the edge; salvagers strip it (7-8)
    The Stormreach ...... far east, over a storm current: storm-scorched stone, lightning rods, storm beasts (8-9)
    The Pylon Fields .... the middle: cracked crystal pylons and old constructs gone wrong; the Severed Vein under them (8-10)
    The Boneshelf ....... west, over a failing skip-stone: the watchtower where Matthias lives, the bones of the collapse (9-10)
    The Chainwalk ....... south-west: great chains anchoring the islands, walked like bridges; the Lowfold's hidden door (9-11)
    The Tether .......... south: the anchor-head over the drop where Veyl hangs, and the way down into the Hanging Deep (10-11)
    The Longspan ........ the bridge south to the Gilded Canopy

**Links:** a storm current to the Stormreach, a failing skip-stone to the Boneshelf, and an old skip-stone from the
Tether back to the Holdfast, so the walk home after the dungeon isn't a chore.

## Story (about 20 quests and the dungeon's)

The camp's warden is losing islands faster than the crews can evacuate them. You arrive across the Spanfall, help the
rescue crews, and find out it isn't age or weather: the anchors are being gnawed. In the Severed Vein you see a Gnawer at
work, and the anchor-crystal it's eating. Veyl tears loose and hangs by its chains; everyone on it is lost. The finale is
the Hanging Deep, down the chains into Veyl's underside, to stop what's pulling it down before the next island goes.
What the Gnawers are, and what sent them, stays open for the Gilded Canopy and beyond.

## Recruits

- **Hugo Lindqvist** (Guardian tank, 8) lives in a lean-to against Anchorhold's wall and stands in doorways like he's
  guarding them.
- **Matthias Kruger** (Necromancer, 10) lives in the abandoned watchtower on the Boneshelf, the bones of the collapse
  laid out on every flat surface.
