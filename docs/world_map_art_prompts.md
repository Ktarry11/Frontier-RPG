# World map paintings: Kalimdor, the Eastern Kingdoms, Caelora (v2)

Kyle, 2 Dec 2026: "I'll get art so we don't use blocks." Then, on the first Kalimdor painting: "We need to better
explain where mountains are, walls, how echo isles looks etc....so more detail", and "Also include ALL of mulgore
please".

One painting per continent, **1024x1536, portrait**. Each lays over its continent exactly, so with each prompt
**attach both guide images** from `assets/ui/world_map/guides/` (made by `tools/world_map_guides.py`):

- `<continent>_guide.png` is every zone's REAL map in its place: blue is water, dark green is forest, brown is open
  ground, sand is sand, grey is stone and city, and the darkest brown bands are cliffs and mountains. The painter
  follows these shapes: the lakes, rivers, coasts and islands are where the guide has them.
- `<continent>_guide_named.png` is the same with each zone's name, so the text below can say what goes where.
- Mulgore's unbuilt zones are the red blocks marked "(planned)".

**One thing the guide gets wrong on purpose:** every zone in the game has a cliff band round its own edge (that's how a
map is closed), so the guide shows a dark brown frame round nearly every block. Those frames are NOT mountains on the
world map. Paint mountains only where the text below says so; elsewhere neighbouring zones flow into each other.

The game draws the fog, the names, the town marks and the "you are here" marker on top, so the paintings carry **no
text, no labels, no icons, no borders and no frame**. Drop the finished files in as `assets/ui/world_map/kalimdor.png`,
`eastern_kingdoms.png` and `caelora.png`.

---

## 1. Kalimdor (attach `kalimdor_guide.png` and `kalimdor_guide_named.png`)

```
A hand-painted fantasy world map of one continent seen from straight above, in the style of a classic painted MMO
world map: rich painterly terrain, soft relief shading so mountains, cliffs and canyons read clearly, rivers and roads
faintly visible, deep blue ocean with a lighter shelf along the coasts. Portrait, 1024x1536. No text, no labels, no
icons, no compass, no frame, no border.

FOLLOW THE ATTACHED GUIDES EXACTLY. The first guide shows every region's real map in its true place and size: keep
every lake, river, coastline, island and sea inlet where the guide has it, and keep each region inside its own area.
The regions join into one continent; the coast follows the guide's outer edge with natural ragged shores. The dark
brown frame round each guide block is NOT a mountain range: only paint mountains where this text says. Blue around
the land is open sea. Each region below is named as in the second guide.

THE NORTH
- North Felwood: a corrupted forest of black, twisted trees in a valley with mountain walls on its east (the slopes of
  Hyjal) and west. A poisoned green river falls off the east wall into a glowing fel pool and runs south-west. A
  scorched impact crater west of the centre. Dead grey ironwood forest in the north-west; a narrow tunnel mouth in the
  mountains at the very top.
- South Felwood: the same valley, half healed. Healthy old-growth forest in the south-west, a clean blue lake east of
  the road, a river down the west side; the forest darkens and sickens toward the north edge.
- Ashenvale West: deep night elf forest of tall blue-green trees. A long wild coast on the west with a sandy cove in
  the north-west and a cliff headland. Silver rivers link three lakes down the middle; a moonwell clearing in the
  centre; rocky highlands in the north-east.
- Ashenvale East: the same forest, healthy in the west third, fraying to dead grey ground in the north (a rocky basin
  with a stone throne), the east (ruined columns and purple crystals) and the scorched south-east (fel-green
  braziers). A river runs north to south through the west third into a round pool. A Horde lumber camp of
  palisades in the north-west.
- West Azshara: an autumn forest of red and gold trees, mountains along the north with a pass, a lake in the
  south-west, the road south to Orgrimmar.
- Central Azshara: autumn forest and white marble ruins; a lake in the south-west; a big bay in the north-east with
  stone spires standing in the water; a rocky headland east of the bay; a beach with shipwrecks on the south-east coast.
- East Azshara: the coast where a drowned elven city is rising out of the sea: white and blue marble domes and
  terraces half under water offshore, linked to the shore by a causeway; a tall elven tower on the northern cape; a
  jagged reef off the south-east.

THE MIDDLE
- Stonetalon West: a volcano at the top with a crater lake inside a ring of rim, steam and lava; a band of giant
  sequoia trees across the middle with one colossal tree at the centre; foggy redwood valleys in the south and
  south-west; a cleared logging cut in the east.
- Stonetalon East: the blast zone of that volcano: in the north and middle, a forest flattened in rows, every trunk
  lying pointing away from the north-west, grey ash ground; rock spires in the north-east; untouched forest in the
  south-west; a fortified rock (a town) east of centre; a closed, dark border in the south-east looking toward Mulgore.
- Northern Barrens: dry savanna with a long meandering road north to south. Two east-west cliff walls across the north
  with one gated gap (a palisade). Rounded dry hills in the west. Braided fens of pools and mud islets in the middle;
  a ring of rock spires in the north-east; a black oil basin under the east cliffs; a headland and two bays on the
  east coast.
- Orgrimmar: a walled orc city of red stone and spiked timber roofs set in a red canyon, a cliff rim all round, one
  great gate in the south, a north gate to Azshara, an avenue running north through walled districts to a central
  plaza.
- Durotar: red clay and red rock desert, a road from Orgrimmar's gate south to the sea; a rocky ridge in the north;
  red cliffs along the coast; a small walled town (Razor Hill) mid-way; a headland with a ruined fort at the south.
- Valley of Trials: a small red-rock valley ringed by cliffs, a few huts and a cave, south-west of Durotar.
- Zeppelin Tower: a small timber mooring tower shaped like a cross, standing on the coast north-east of Durotar.
- Echo Isles: an archipelago of SEVEN separate jungle islands in deep blue sea, off Durotar's coast: palm jungle, troll
  huts, white sand. Three thin rope bridges cross between the main island and three others; pale turquoise shallows
  wade between the rest; a lagoon of sand cays. Timber piers north and south. Keep every island where the guide shows
  it.
- Duskfall Woods and Amberleaf Glade: an island off the east coast between Azshara and Durotar. The north half is a
  deep RED forest under a low dusk sun, with a dark tarn, and a headland with an elven spire at the top. The south half
  is a gentle golden-amber glade round a lake, with a beach on the south shore and a naga cove in the south-east.
- Central Barrens: golden savanna, scattered acacias and termite mounds. A road from the north to the south through a
  walled crossroads town in the exact centre. A mountain massif in the north-west corner. A big blue lake in the
  south-west with a cave in the bluff below it. Dry riverbeds. The sea along the east, with a pier town (Ratchet) in the
  south-east.

MULGORE, THE WEST (all of it is under a permanent black eclipse: dark, red-lit, warped)
- The Fallen Bluff Approach (planned, north-west): the great plain north of Bloodhoof leading up to THUNDER BLUFF, four
  enormous flat-topped mesas at the top of the region, broken and overgrown with crimson growth, their rope lifts gone.
  Dark grass, ruined tauren totems, a red glow under the black sun.
- Bloodhoof (planned): a small ruined tauren village in the middle of Mulgore, its longhouses burned, ringed by a new
  rough palisade.
- Narache and the Gorge (planned, south-west): a scorched valley of demon pits and fel-burnt ground under red-black
  sky, with mountains along the south; a deep gorge along its northern side separates it from Bloodhoof.
- The Quillboar Ground: dark red earth and thorny bramble thickets; the great CHASM runs east-west along its north edge,
  a black rift with a faint violet glow far down, and continues west as the gorge above Narache. Red rock outcrops and
  a burial ground in the north-east, a huge lone rock in the middle north, a carved mountain massif with a ravine in
  the south-west. Crimson growth spreads over the ground (no blood, no bodies). A walled war camp (Eclipsed Taurajo) on
  its east edge, where it meets the Barrens.
- Mulgore's edges: mountains along the west and south of all of Mulgore; open toward the Barrens in the east.

THE SOUTH
- Southern Barrens: kodo-bone badlands. A winding dry canyon cuts west to east across the middle; a walled fort on a
  plateau, a stepped quarry round a flooded pit, a bone plain with giant ribcage arches, a sinkhole in the south-east.
- The Twin Colossals: Feralas's north coast: sea down the west side; two enormous granite arches standing over the
  middle; rocky hills in the east; a great tree in the north-east.
- The Forgotten Coast: misty rainforest of giant redwoods and ferns in fog; the whole west side and south-west corner
  are sea with two islands off the shore (one north-west over a sandbar, one south-west); a domed elven ruin in the
  north; high meadows and rock in the north-east.
- The High Wilderness: Feralas's east arm: giant forest, gnoll hills in the north-east, silithid mounds in the
  south-east, a river marsh in the south, a huge stone gate (Dire Maul) in the middle.
- The Aspen Wilderness: a real mountain range running EAST TO WEST across the region: golden aspen forest on the
  north slopes rising to snowy-gold peaks along the south, with one pass through; long ridges running north off the
  divide.
- Southern Thousand Needles: a dry canyon floor full of tall stone needle spires and mesas, the range's foothills.
- The Shimmering Flats: a vast white salt pan, dead flat, broken by tall silithid hive mounds; a rim of rock round it.
- Northern Tanaris: a wide desert strip read west to east: goblin city ruins, a broken troll step-pyramid in the west,
  one road, a live port on the east coast.
- The Abyssal Sands: open desert pocked with eleven deep collapse sinkholes, no roads.
- Glittervein: a great round sunken valley (a cenote) with glittering crystal walls and a blue pool at its heart.
- The small framed panel overlapping the bottom of the Abyssal Sands is UNDERGROUND (the Black Strand), the cavern
  directly beneath those sands: paint it as a cutaway, as if the desert floor were broken open to show what lies below
  it: black sand, glowing mushrooms, a dwarven town in the dark.
```

## 2. The Eastern Kingdoms (attach `eastern_kingdoms_guide.png` and `eastern_kingdoms_guide_named.png`)

```
A hand-painted fantasy world map of one continent seen from straight above, in the style of a classic painted MMO
world map: rich painterly terrain, soft relief shading so mountains, cliffs and gorges read clearly, faint roads and
rivers, deep ocean with a lighter shelf along the coasts. Portrait, 1024x1536. No text, no labels, no icons, no
compass, no frame, no border.

FOLLOW THE ATTACHED GUIDES EXACTLY. The first guide shows every region's real map in its true place and size: keep
every lake, river, coast and island where the guide has it, and each region inside its own area. The dark brown frame
round each guide block is NOT a mountain range: only paint mountains where this text says. Blue is open sea.

THE EMPTY MIDDLE: the large area with no regions in it, between the northern regions and Deadwind, and the south-east,
is land, but paint it plainly: low featureless hills and fields fading into grey mist. No towns, no roads, no
landmarks.

THE NORTH
- Deathknell, Western Tirisfal, Eastern Tirisfal: gloomy grey-green glades, dead grass, dark pines; a sunken hollow
  with a graveyard in the far west; a small village (Brill) on the road; the ruins of a great city in Eastern Tirisfal
  over the way down to the Undercity. A walled red-roofed monastery on its own small hill in the north.
- Western Plaguelands North and South, Eastern Plaguelands West and East: blighted country across the top: sickly
  yellow-brown grass, dead trees, ruined farms and villages, plague-green rivers; a walled town and a watchtower on
  the west side; a ruined city (Stratholme) at the north of Eastern Plaguelands West; a chapel on a hill in the far
  east.
- Silverpine North and South: dark pine forest down to a coast in the west; a walled village in the south-west; a keep
  on a crag at the south.
- Fenris Isle: an island of dark woods in a misty lake east of Silverpine, with a little village on it.
- Western and Eastern Hillsbrad: green rolling foothills and farms; a coastal town on a bay in the south-west; a mill
  town in the north-east hills; an old fortress in the east.
- Arathi West, Central, East: open grassy highlands: a great stone wall with a gate across the west (Thoradin's Wall),
  a moor behind it, a ruined fortress in the south-west; a basin with standing stone rings and a hilltop Horde town in
  the middle; highlands running out to a drowned coast in the east with a harbour town.
- The Ashen Reach and Tempest Shallows: one volcanic island off the east coast: black ash fields, lava cracks and a
  smoking peak in the north half, a harbour town on its east shore; a stormy shallow sea full of wrecks round the
  south half.

THE SOUTH
- Deadwind West: a dead forest of grey bare trees; a ravine in the north-west; spider-webbed woods and a crag in the
  north-east; a sickly stream running south-west into a black tarn; an old graveyard under a cliff in the south-east;
  a quarantine fence at a tunnel mouth in the south-west.
- Deadwind East: a deep black gorge running north to south down the west side; a rockslide frozen halfway down a cliff
  in the north; a narrow valley east to a tall dark tower on a crag in the south-east; east of the middle a torn
  crater with a faint sickly green glow and a rusted old fairground ferris wheel standing alone beside it.
- Northern, Central, Southern Stranglethorn: dense tropical jungle. A river from the north range to the sea; a
  troll stair-temple on a crag in the north-east; a mangrove lagoon; a river that goes over a waterfall into a pool in
  the north-west of the middle; a gladiator arena on bare ground east of centre; ogre mesas in the north-east; a
  terraced troll city half drowned by the sea in the south-east; beaches and wrecks along the south coast; a pirate
  port town in a cove at the south-west tip.
- The Crossing and The Bloodsail Anchorage: far out in open ocean, due west of the pirate port at Stranglethorn's
  south-west tip, nowhere near any coast: one merchant ship under sail on deep blue water (The Crossing), and just
  west of it a lone sand bar with a few rocks where a big pirate galleon and smaller ships lie at anchor (The
  Bloodsail Anchorage).
- Rootwater Isle, The Lower Boughs, The Middle Boughs, The Upper Boughs, The Cloudbreak: the WORLD TREE off the west
  coast of Stranglethorn, painted as a column read bottom to top: a reef island where vast roots meet the sea at the
  bottom; above it broad leafy boughs with troll villages on platforms; then a heart tier of mossy and rotting boughs;
  then thin windy upper branches; at the very top a single narrow climb into bright cloud.
- The small framed panel near the middle is UNDERGROUND (the Crystalline Underdark): paint it as a separate dark inset,
  as if seen through a hole in the ground: glowing blue crystal and giant mushrooms, a small fortress inside.
```

## 3. Caelora (attach `caelora_guide.png` and `caelora_guide_named.png`)

```
A hand-painted fantasy map of a realm in the sky seen from above: floating islands on a sea of soft white and gold
clouds, a golden sun low in the distance lighting the cloud tops, waterfalls pouring off island edges into the clouds,
bridges and chains between islands. Painted MMO world map style, luminous. Portrait, 1024x1536. No text, no labels,
no icons, no compass, no frame, no border.

FOLLOW THE ATTACHED GUIDES EXACTLY. Each region is land in exactly its guide area: follow its real shapes (in the
first guide, blue is open sky, everything else is island). Regions next to each other are separate islands joined by
long bridges, never one solid landmass. The dark brown frame round each guide block is NOT a cliff wall: paint island
edges as natural cliffs dropping into cloud.

THE START ROUTE, TOP TO BOTTOM
- The White Expanse: a calm snowy-white main island with a little town, farms down a stream, cracked old monuments in
  the middle; three small islands round it joined by bridges (a shrine isle north-west, a crystal works east, a ragged
  edge south-east); one great bridge south.
- The Shattered Reaches: broken islands of cracked crystal pylons, a fort on one island, a storm-scorched isle far
  east, great chains walked like bridges in the south-west, an anchor-head over a drop in the south.
- The North Shardcut and The South Shardcut: a long quarry gorge cut down through the islands, an L shape: cut stone
  walls, spoil heaps, lift heads and a mining town where the two arms meet.
- The Gilded Canopy: sacred golden forest islands, one giant golden tree on the hub island with a village up in it,
  a logging camp of stumps in the south-east, roots breaking the surface in the south-west.
- The Lenswold: green terraced meadows with great glass lenses and an old domed academy, a stair down to the south-east.
- The Coffer Ring: a ring-shaped island off the Lenswold: a lighthouse post at the north point, storm-torn rocks east,
  a chewed rim west, cranes and docks in the south.
- The Crownlands: rich farmland and a grand avenue south to the city, a noble estate island to the east.

THE CENTRE AND BELOW
- Aurelion: a vast, ancient floating city of white stone and bronze: a palace island at the heart, domes and spiral
  towers, gardens of silver and gold trees, airship docks in the north-east, a broken outer ring in the north-west, a
  sky-bridge landing in the south.
- The Fading Firmament and The Ascendant Bastions (east): darker, failing islands: dark cold forges, an emptied town,
  a single lit shrine; a military fortress island with arenas, warship slipways and four artillery platforms hanging
  on chains.
- The Celestial Expanse and The Anchorfields (below the city): a big meadow island with silver trees and a river that
  pours off the edge; fallen stone war-golems on one island; ruin islets circling a broken citadel; walkable grey
  cloud where sky whales feed; a field of colossal anchor towers holding the land down with chains, one island tipped
  and tilting.
- Lenswatch: a small survey camp island.
- The Sunward Crown: the very top of the giant World Tree breaking up through the clouds: a horseshoe of huge
  golden-leafed branches round a hollow, a waterfall of dew off its south edge, a ring of sunken stone in the cloud.
- The Cloudbreak: a narrow climb where the tree's trunk comes up through the clouds at the bottom of the map.
```
