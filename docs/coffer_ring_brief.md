# The Coffer Ring: the Aetherian route's island, levels 18-22

Kyle, 28 Nov 2026: "a side zone from Lenswold into a separate island that can be 18-22", then "Separate zone can be an
alternative to crownlands to get to the capital too". It hangs off the Lenswold's Drift Platforms on a long light
bridge from Drift B, and its far end runs on to the capital, so a player can take it or the Crownlands.

## What Kyle chose (28 Nov 2026)

| Question | His answer |
|---|---|
| The thread | **Ascendancy depot.** Where the carts from the Warden Line go: the Ascendancy's island store of everything it's taken, and its supply road on to the capital |
| The hub | **A lighthouse post.** A small keepers' post with a great beacon and a handful of people |
| Enemies | **All four:** Ascendancy forces (guards, quartermasters, their constructs), loose artifacts (taken instruments and specimens that woke up in storage), sky beasts (storm creatures native to the outer islands), and the Gnawers, closer again and still unexplained |
| Map shape | **A ring, an atoll:** a ring of island round a central lagoon of cloud, with a spit leading off to the capital road |

Carried over: Kyle's sky rules (playable land first, parallax sky, no waterfall sprites), props that don't overlap, caves
that aren't blobs and shapes that vary across a zone, secrets you can read off the map, groves of one kind, a hub unlike
the last four (Lumen Reach round, Anchorhold square, Loftwood vertical, Lowstair stepped; Farbeacon is a small walled
post on the open map, not a map of its own). The Gnawers stay a question.

## Names (mine, Kyle can change any of them)

| What | Name |
|---|---|
| The island | **The Coffer Ring**, an atoll of white rock round a lagoon of cloud, where the Ascendancy keeps what it takes |
| The lagoon | **The Cloudwell**, the hole in the middle, open sky and cloud all the way down |
| The hub | **Farbeacon**, the lighthouse post on the ring's north point, older than the depot |
| Who keeps it | **Lampkeeper Ivett Quayle**, whose beacon has guided skiffs round the Ring for thirty years, and who's watched what the Ascendancy's skiffs carry |
| The Ascendancy | **The Tithe Yards** under **Depot-Marshal Hadria Vence**, who books in everything taken from the Lenswold and ships it on to the capital |
| The story cave | **The Bonded Vaults**, the Ascendancy's sealed stores under the Yards, where the taken things have woken up |
| The second cave | **The Underhang**, a crack under the ring's west rim where the Gnawers are coming up |
| The way on | **The Sunward Causeway**, the spit off the ring's south-east that the supply skiffs follow to the capital (a later portal) |

## The map (about 190 x 190, a ring)

The light bridge from Drift B lands on the ring's north-west. The ring runs round the Cloudwell clockwise, and the
levels climb as you go round it either way, meeting at the Tithe Yards in the south.

    The Lightbridge Landing .. north-west: where the bridge from the Lenswold lands (18)
    Farbeacon ................ the north point: the lighthouse post, the hub (18)
    The Wrack Shore .......... the east: storm-torn rock, nests and wrack, the sky beasts (18-19)
    The Gnawed Rim ........... the west: the rim chewed through, the Gnawers coming up; the Underhang's mouth (19-20)
    The Tithe Yards .......... the south: the Ascendancy depot, cranes, skiff docks and crate stacks (19-21)
    The Bonded Stores ........ the south-west: the store-houses, the loose artifacts; the Bonded Vaults' door (20-22)
    The Sunward Causeway ..... south-east off the Yards: the supply road on to the capital

**Shape:** not a perfect ring. Wider in the south where the Yards sit, narrow and broken in the east where the Wrack
Shore's been storm-cut, with one break in the ring (the Wrack Gap) crossed by a long bridge, a few islets out in the
Cloudwell, and lobes off the outer rim for the caches.

## Story (about 22 quests, most from Farbeacon)

The carts from the Warden Line go down to the Lenswold's skiffs, and the skiffs go to the Coffer Ring. For a year the
Ascendancy has been filling its stores there with everything it's taken from the Athenaeum and the academies, and
shipping the best of it on to the capital. Ivett Quayle's beacon has guided every one of those skiffs in, and she's kept
her own count of what came off them. Now the stores are waking up: the instruments taken from the Athenaeum are still
taking their measurement, the specimens in the bonded cases are getting out, and the Gnawers are climbing the ring's
rim toward the stores as if they can smell what's in them. The finale is the Bonded Vaults, where the most important
thing the Ascendancy took is kept, and it shows the player that the capital already knew what the Athenaeum was
measuring, and wanted it brought home. It answers nothing about the Gnawers, and sends the player on up the Causeway.

## Caves

- **The Bonded Vaults (21-22), the finale:** man-made, blocky storerooms and a sorting hall, under the Tithe Yards.
- **The Underhang (19-20):** a natural crack under the west rim, rift and chambers, the Gnawers' way up.
- No dungeon: the Lenswold's Meridian Athenaeum covers 18-23.

## Skull and frontier zones

Kyle, 28 Nov: the whole 1-24 route needs them. Placed blind as each map is built; where they are stays off every doc
Kyle reads.

## To build, in order

1. The open map and its sky (`tools/handbuilt_caelora_coffer_ring.py`), with Farbeacon on it.
2. The Lenswold's way out to it: a portal on Drift B and the light bridge.
3. The caves: the Bonded Vaults and the Underhang.
4. Content: creatures (with rares), loot, gathering, fishing, secrets and caches.
5. People and quests (`tools/coffer_ring_quests.py`), about 22, most from Farbeacon.
6. The art prompt sheets.
