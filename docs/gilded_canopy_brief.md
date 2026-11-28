# The Gilded Canopy: the Aetherian start route, map 3 (levels 10-16)

Kyle, 28 Nov 2026: "Let's keep building the new zones fully towards the capital city, then wire in the recruits." Third
of the five Caelora start maps: the White Expanse (1-6), the Shattered Reaches (6-11), **the Gilded Canopy (10-16)**, the
Lenswold (15-20) and the Crownlands (18-24).

## What Kyle chose (28 Nov 2026)

| Question | His answer |
|---|---|
| The thread | **Rampant growth.** "The trees are actually growing faster since the world tree touched the continent." The sacred golden forests are surging, swallowing walkways, shrines and houses |
| The hub | **A hanging village** built up in a colossal golden tree: walkways, a treehouse inn, hanging houses on chains, a temple at the trunk's base. Its own town map |
| Who runs it | **The tree-keepers**, an old order who tend the sacred trees |
| Their stance | **Split.** Half see the surge as a blessing after centuries of the sky dying, half see it as a sickness that will strangle everything. Quests come from both |
| Enemies | **All four:** overgrown beasts, walking growth (treants, vines, root-spawn), the Gnawers following the roots up, and Ascendancy harvesters cutting the surging wood and crystal for the capital by force |
| The Gnawers | **A hint only.** The surge and the Gnawers are two answers to the same question, what's happening under Caelora |
| Caves | **Two caves:** a root hollow under the fastest-growing tree (the story's cave) and a glowing pool grotto. The next dungeon waits for the Lenswold or the Crownlands |
| Map shape | **Big islands joined by branch bridges:** three or four large forested islands, the colossal trees' own branches as the bridges, plenty of forest floor to play on |

Carried over: Kyle's sky rules (playable land first, parallax sky, no waterfall sprites), props that don't overlap, caves
that aren't blobs, secrets you can read off the map, and a town layout unlike the last two (Lumen Reach is round round a
green, Anchorhold is square and straight; Loftwood is vertical, a village hung in a tree).

## Names (mine, Kyle can change any of them)

| What | Name |
|---|---|
| The hanging village | **Loftwood**, hung in the boughs of **the Sunmother**, the oldest golden tree on Caelora's north |
| The order | **The Keepers of the Bough** |
| The two sides | **The Bloomwardens**, who call the surge a blessing and want it left to grow, led by **Elder-Keeper Sylvane Rook**; and **the Pruners**, who say it'll strangle the forest and want it cut back, led by **Shearwarden Halden Moor** |
| The Ascendancy | **the Felling Camp**, an Ascendancy harvest crew under **Overseer Cassius Thorne**, cutting the surging gold-wood and the crystal in its roots for Aurelion's engines |
| The story cave | **The Rootmother's Hollow**, under the fastest-growing tree, where Kyle's Rootmother boss waits |
| The pool grotto | **The Glimmerpools**, a grotto of glowing blue pools under the canopy |
| The way out | **The Long Branch**, south to the Lenswold (a later portal) |

## The map (about 210 x 180)

The Shattered Reaches' Longspan lands on the north edge.

    The Branchfall ...... north: where the Longspan lands, a bough thrown across the gap from the first island (10-11)
    The Sunmother ....... the hub island: Loftwood's tree (the village is its own map), the temple at its roots (10-11)
    The Gold Wilds ...... east: overgrown beasts in a forest that's doubled in a year (11-13)
    The Strangled Sanctuary  west: a marble sanctuary the growth is swallowing, walking growth and the Glimmerpools (12-14)
    The Felling Camp .... south-east: the Ascendancy's harvest crew, stumps and stacked gold-wood (13-15)
    The Rootward ........ south-west: where the roots break the surface and the Gnawers come up after them; the
                          Rootmother's Hollow under the fastest tree (14-16)
    The Long Branch ..... south: the bough out to the Lenswold

**Links:** fewer than the Reaches (the branches are the bridges), one skip-stone where a branch has grown too far to
cross safely.

## Story (about 20 quests)

The surge began the season the World Tree touched Caelora, and the old trees haven't stopped growing since. Loftwood's
keepers split: the Bloomwardens say the sky is finally healing, the Pruners say the forest will strangle itself and
everything in it. The beasts have grown huge, the growth has started walking, the Ascendancy has come to cut the surging
gold-wood for the capital's engines whatever the keepers say, and at the forest's south edge the roots are breaking the
surface with the Gnawers climbing up behind them. Both sides of the keepers are partly right. The finale is the
Rootmother's Hollow, under the fastest tree, where the surge and whatever's below meet. It answers nothing about the
Gnawers. It makes the question bigger for the Lenswold's scholars.

## Recruits (placed after the route's zones)

- **Ines** (Sheet 6, healer, about 11), moved here from the White Expanse.
- **Andres Villalobos** (Felsworn tank, 13).
- **Nadim Saab** (Pyromancer healer, 15).

## Built (28 Nov 2026), pushed with QA green

- **The open map** (`tools/handbuilt_caelora_gilded_canopy.py`, 210x180): big islands joined by the colossal trees' own
  boughs, groves of one kind each (Kyle: "You can have large clumps of trees"), one skip-stone, four caches at the ends
  of the lobes. The drop is **layers of golden forest, not cloud** (Kyle: "So it looks like layers of trees"):
  `tools/make_canopy_backdrop.py` builds three tileable layers from the CS16 top-down crowns, and the sky renderer
  draws `sky["layers"]` back to front at their own parallax with mist between. Island faces and undersides are bark.
- **Loftwood** (`tools/handbuilt_caelora_loftwood.py`, 120x110): a ring walk round the Sunmother's trunk with eight
  platforms out on plank walks, hub and spokes, nothing like Lumen Reach (round) or Anchorhold (square). Inn, trainers,
  vendors, bank, mail, the flight point, 23 people and 23 townsfolk.
- **The caves** (`tools/handbuilt_caelora_canopy_caves.py`): the Glimmerpools (12-14, terraced glowing pools,
  Lanternjaw) and Rootmother's Hollow (14-16, an upside-down root system, the Rootmother).
- **Content** (`tools/build_gilded_canopy_content.py`): 38 open-world creatures with 4 rares (Old Barkjaw, Sapfang, the
  Strangler Queen, Overseer Valen), 6 in each cave; loot, gathering, fishing. Every creature draws from CS13 and CS14.
- **Quests** (`tools/gilded_canopy_quests.py`): 24, 17 from Loftwood, Aetherian rep; the finale is the Rootmother,
  given by Halden once he and Sylvane finally agree on something.
- **Art:** CS13 to CS18 and CB1, CB2 all landed; every Caelora place fights in its own background.
- **Still to come:** Ines, Andres and Nadim (after the route's zones); the Lenswold's door at (110,178).
