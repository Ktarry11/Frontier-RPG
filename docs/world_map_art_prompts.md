# World map paintings: Kalimdor, the Eastern Kingdoms, Caelora

Kyle, 2 Dec 2026: "I'll get art so we don't use blocks." One painting per continent, 1024x1536 (portrait, 2:3).
Each painting lays over its continent exactly, so **attach that continent's guide image** with its prompt:
`assets/ui/world_map/guides/<continent>_guide.png` (made by `tools/preview_world_maps.py --guide`). In the guide every
coloured rectangle is one zone, drawn at its real size and place, and the dark blue is sea (or sky for Caelora).
Gold dots are towns. The game draws the fog, names, town marks and the "you are here" marker on top, so the paintings
carry **no text, no labels, no icons, no borders and no frame**.

Drop the finished files in as `assets/ui/world_map/kalimdor.png`, `eastern_kingdoms.png` and `caelora.png`. The map
screen picks them up on its own; until then it shows each explored zone's own map.

Every zone keeps its place: if the painting's coast or a region drifts from the guide, the fog and the names land in the
wrong spot. "Match the guide's layout exactly" is the most important line in each prompt.

---

## 1. Kalimdor (attach `kalimdor_guide.png`)

```
A hand-painted fantasy world map of one continent, seen from straight above, in the style of a classic painted MMO
world map: rich painterly terrain, soft relief shading on mountains and cliffs, rivers and roads faintly visible,
deep ocean around the coasts with gentle waves and a darker deep-water band. Portrait, 1024x1536.

Match the attached layout guide EXACTLY. Every rectangle in the guide is one region: paint that region's terrain in
exactly that rectangle's place and size, so the regions join into one continent whose coastline follows the outer edge
of the rectangles, with natural irregular shores (no straight edges, no visible rectangles, no borders between regions;
neighbouring regions blend at their edges). Dark blue in the guide is open sea. Gold dots are small towns: paint a tiny
settlement there (a few roofs or tents), nothing larger.

Regions, top to bottom:
- North Felwood and South Felwood: a sick, dark forest, black-green trees, poisoned green pools, a faint green haze.
- Ashenvale West and Ashenvale East: a deep, lush old-growth forest of tall blue-green trees, a river and a lake.
- West, Central and East Azshara: an autumn coast of red and gold trees, ruined white marble terraces, and in the far
  east a drowned palace rising out of the sea.
- Stonetalon West and Stonetalon East: grey mountains, high ridges and a giant tree in the west, scarred logging cuts.
- Northern Barrens, Central Barrens, Southern Barrens: dry yellow savanna, scattered acacia trees, cracked earth, a
  few watering holes and a dirt road running south.
- Orgrimmar: a walled orc city of red stone and spiked wooden roofs, in a canyon.
- Durotar and the Valley of Trials: red rock desert, rocky ridges, a dry coast.
- Echo Isles: small jungle islands off the coast with palm trees and white sand.
- Duskfall Woods and Amberleaf Glade: an island off the east coast with a calm green forest at dusk and a warm
  amber-leafed glade, gentle and welcoming.
- The Quillboar Ground: a cursed plain under a black sky, dark red earth, thorny brambles, a jagged chasm cutting
  through it with a faint violet glow deep inside, crimson growth spreading over the ground (no blood, no bodies).
  Leave the land west and north-west of it as plain, dim, featureless grassland in shadow.
- The Bloodsail Anchorage and The Crossing: open sea with a pirate anchorage of a few moored ships and a sea lane.
- The Twin Colossals, The Forgotten Coast, The High Wilderness: misty Pacific Northwest rainforest, giant ferns and
  huge dark green conifers, a rocky coast, two colossal stone statues on the northern shore.
- The Aspen Wilderness: golden-leafed aspen forest on snowy-gold alpine slopes under a warm sun.
- Southern Thousand Needles: tall stone needle spires rising out of a dry canyon floor.
- The Shimmering Flats: a vast white salt flat, glittering, with a few tracks across it.
- Northern Tanaris, The Abyssal Sands, Glittervein: golden desert dunes, rocky mesas, big sand sinkholes, and in the
  south-east a glittering crystal valley.
The small panel at the bottom right of the guide is an underground region: paint it as a dark cave-like inset
(black sand, glowing mushrooms) set slightly apart, as if seen through a hole in the ground.
No text, no labels, no icons, no compass, no frame, no border.
```

## 2. The Eastern Kingdoms (attach `eastern_kingdoms_guide.png`)

```
A hand-painted fantasy world map of one continent, seen from straight above, in the style of a classic painted MMO
world map: rich painterly terrain, soft relief shading, faint roads and rivers, deep ocean round the coasts. Portrait,
1024x1536.

Match the attached layout guide EXACTLY. Every rectangle is one region: paint its terrain in exactly that rectangle's
place and size, so the regions join into land whose coastline follows the outer edge of the rectangles, with natural
irregular shores (no straight edges, no visible rectangles, no borders between regions). Dark blue is open sea. Gold
dots are small towns: a tiny settlement each, nothing larger.

The big empty middle and south-east of the guide (between the northern regions and the far south) is land, but paint
it plainly: low featureless hills and fields fading into mist, no towns, no roads, no landmarks.

Regions:
- Deathknell, Western Tirisfal, Eastern Tirisfal: a gloomy grey-green land of dead grass, dark pines, a ruined
  village and a great ruined city above the undercity entrance; a walled red-roofed monastery in the north.
- Western and Eastern Plaguelands (north and south): blighted lands, sickly yellow-brown grass, dead trees, ruined
  farms and a few plague-tainted rivers; a chapel on a hill in the far east.
- Silverpine North, Silverpine South, Fenris Isle: dark pine forest, a misty lake with an island, a keep on a crag.
- Western and Eastern Hillsbrad: green rolling foothills, farms, a coastal village in the south-west.
- Arathi West, Central, East: open grassy highlands, standing stones, a ruined fortress in the west, a rocky coast.
- The Ashen Reach and Tempest Shallows: a volcanic island off the east coast, black ash fields, lava cracks, and a
  stormy shallow sea around a shipwreck-strewn shore.
- Deadwind West and Deadwind East: a dead forest of grey bare trees, a dark gorge, a tower on a hill, a faint sickly
  green glow at a torn crater in the east, and a rusted old fairground wheel standing alone near the crater.
- Northern, Central, Southern Stranglethorn: dense tropical jungle, ruins, rivers, and a pirate port town in a cove at
  the southern tip.
- Rootwater Isle, The Lower Boughs, The Middle Boughs, The Upper Boughs, The Cloudbreak: an enormous world tree rising
  from an island off the west coast, seen from above as a column: roots in the sea at the bottom, then broad leafy
  boughs stacked upward, each tier lighter and higher, ending in bright clouds at the top.
The small panel near the middle is an underground region: paint it as a dark inset of glowing blue crystal and
mushrooms, set slightly apart, as if seen through a hole in the ground.
No text, no labels, no icons, no compass, no frame, no border.
```

## 3. Caelora (attach `caelora_guide.png`)

```
A hand-painted fantasy map of a sky realm seen from above: floating islands drifting on a sea of soft white and gold
clouds, a golden sun low in the distance lighting the cloud tops, waterfalls pouring off the island edges into the
clouds. Painted MMO world map style, rich and luminous. Portrait, 1024x1536.

Match the attached layout guide EXACTLY. Every rectangle is one region: paint it as land (an island or a group of
joined islands) in exactly that rectangle's place and size, with natural irregular cliff edges (no straight edges, no
visible rectangles, no borders between regions). The blue in the guide is open sky: paint it as cloud sea and sky.
Gold dots are small settlements: a few towers or roofs each, nothing larger.

Regions:
- The White Expanse: a snowy white island with pale crystal outcrops, calm and bright.
- The Shattered Reaches, The North Shardcut, The South Shardcut: broken islands split by chasms, crystal shards
  jutting out, quarry cuts and rope bridges.
- The Gilded Canopy: a golden forest island, tall trees with gold-tinted leaves.
- The Lenswold: green meadows with great glass lenses and old observatories.
- The Coffer Ring: a ring of islands around a central vault, terraced, with treasury towers.
- The Crownlands: rich farmland and roads leading south to the great city.
- Aurelion: a vast ancient floating city of white stone and bronze, domes, spires and crystal engines.
- The Fading Firmament and The Ascendant Bastions: darker, failing islands to the east, cracked, with stark military
  fortresses, forges and anchoring chains.
- The Celestial Expanse and The Anchorfields: wide islands below the city with great anchor chains and stone moorings.
- Lenswatch: a small observatory island.
- The Sunward Crown: the very top of a giant world tree breaking up through the clouds, broad canopy and branches.
- The Cloudbreak: a narrow climb where the tree's trunk comes up through the clouds at the bottom of the map.
No text, no labels, no icons, no compass, no frame, no border.
```
