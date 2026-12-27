# World map paintings: Kalimdor, the Eastern Kingdoms, Caelora, the Unwound Hours (v3, 27 Dec 2026)

Kyle, 27 Dec 2026: "Now that the maps are all in....I think we should get the real continental maps. As art". The old guides were blocks, so this time the painter goes over the top of a layout that's joined up already.

- The layouts: `assets/ui/world_map/guides/<continent>_base.png` and `<continent>_named.png`, made by `tools/world_map_base.py` out of every zone's own map. Run it again when a zone's added, then paint again only if it's worth it.
- With each prompt, attach the two pictures, the plain one first.
- What comes back goes in as `assets/ui/world_map/<continent>.webp`, stretched to the shape of the game's own map if it isn't quite right. `ui/world_map_view.py` finds it, and draws the fog, the names, the markers, and the zones that are underground in frames of their own.

## Kalimdor (attach `kalimdor_base.png`, then `kalimdor_named.png`)

```
Repaint the FIRST attached image as a finished hand-painted fantasy world map, seen from straight above, in the style of a classic painted MMO world map. It's a rough layout that I made by joining game maps together, and I want it turned into one beautiful, seamless painting.

KEEP THE LAYOUT EXACTLY. Same picture shape (1654 x 2048, portrait), same coastline, and every region in the same place at the same size, because the game puts markers on top of it. Don't move, resize, add or leave out any region. The SECOND attached image is the same layout with each region's name written on it. It's only there so that you can follow the notes below. Don't paint any of that lettering.

WHAT TO CHANGE
- The regions look like square tiles laid side by side. Blend them so that nobody could tell. Each kind of country should run naturally into the next with ragged, organic borders: foothills, thinning woods, sand blowing over grass.
- The outer coast has straight sides and square corners. Give it a natural coast with bays, capes, cliffs, beaches and a few small rocks offshore, and stay within a few pixels of where it is now.
- The plain blurry brown and gray patches between regions haven't been drawn yet. Paint them as wild country that joins their neighbors: hills, mountain ranges, forest, mist. No towns, no roads.
- The big shapes inside the regions (lakes, craters, rings, skeletons, giant marks on the ground) are real places. Keep each one recognizable and paint it as real terrain.
- Tiny trees and buildings should become painted textures of forest, and small painted hints of villages.

STYLE: rich painterly terrain, soft light from the upper left, relief shading so that mountains, cliffs and canyons read clearly, faint roads and rivers, deep color, a little aged-map warmth. The sea is deep blue, with a lighter turquoise shelf along the coasts. It has to look good when it's shrunk to a third of its size.

NO text, letters, labels, numbers, icons, markers, compass, legend, frame, border or parchment edge anywhere.

NOTES ON THE REGIONS
- THE NORTH: Darkshore is a dim gray and violet coast forest in mist. Moonglade is a green bowl of forest round a big moonlit lake. Winterspring is deep snow, pines and ice, with the icy town of Everlook in its middle. Felwood is a sick black forest with glowing green water, and it gets healthier toward the south. Tall snowy mountains fill the blank ground round Winterspring and Felwood.
- Ashenvale is a deep blue-green ancient forest with a crescent lake in the west and dead purple ground in the east. Azshara is all red and gold autumn trees and white marble ruins, with a huge star of water in the west, and terraces dropping into the sea in the east.
- Wendway, west of Ashenvale, is a green country with a dark round mountain in the middle and red woods to the north. Malachar, off the east coast, is a whole stormy sea turned to stone: green malachite waves with white quartz tops, a stone whirlpool, and a rose and amber coral hill. It joins the shore by a narrow reef.
- THE MIDDLE: Stonetalon is misty sequoia mountains with a volcano. The Old Herd is dark red canyon country. The Barrens is a long golden savanna with green oases and dry ridges. The tall bay between the Barrens and Orgrimmar is open sea. Orgrimmar is a walled orc city in a red canyon, seen as a star of avenues. Durotar and the Valley of Trials are red desert and red cliffs. Echo Isles is a cluster of small jungle islands. Duskfall Woods and Amberleaf Glade are one autumn island far to the east.
- MULGORE (the Fallen Bluff Approach, Western Mulgore, the Bloodhoof Approach, Narache, the Quillboar Ground) is a nightmare land under a permanent eclipse: black and blood-red earth, dark mesas, thorns, a deep purple shadow over it. The Long Shadow beside it is bright orange evening desert with one enormous green shadow lying on it.
- Desolace is dry gray waste with a salt pan and a great dry sinkhole. Madderfell is a gray, colorless country with one red hill, one yellow hill and white chalk downs, and a thin stream of pure color running from each hill to the middle.
- THE SOUTH: Feralas (the Twin Colossals, the Forgotten Coast, the High Wilderness) is giant rainforest with a wild western coast and a square ruined elven city. Dustwallow (the Drowned Road, Brackenwall Village, the Wyrmbog) is dark swamp, with glowing claw marks burned into the Wyrmbog. Where Theramore Was is a black star-shaped crater with the sea round it.
- The Aspen Wilderness is snowy peaks over golden aspen woods. Southern Thousand Needles is red canyon with pale mesas. The Shimmering Flats is a white salt pan. Tanaris (Northern Tanaris, the Abyssal Sands, Glittervein) is golden desert with round black sinkholes and a turquoise crystal valley.
- Un'Goro (the Terror Run, the Lakkari Basin, Fire Plume Ridge) is a sunken prehistoric jungle with a volcano in the middle and high cliffs all round it. Silithus (the Hivelands, the Salt Road, the Drowned Dunes) is yellow desert with giant insect hive marks, a white salt lake and long parallel dunes.
- Ossara, in the south-east, is pale desert with ONE enormous skeleton lying on its side, half sunk in the sand: skull with an open mouth, ribs with red woods growing between them, spine, arm and leg. It should be readable at a glance.
```

## The Eastern Kingdoms (attach `eastern_kingdoms_base.png`, then `eastern_kingdoms_named.png`)

```
Repaint the FIRST attached image as a finished hand-painted fantasy world map, seen from straight above, in the style of a classic painted MMO world map. It's a rough layout that I made by joining game maps together, and I want it turned into one beautiful, seamless painting.

KEEP THE LAYOUT EXACTLY. Same picture shape (1564 x 2048, portrait), same coastline, and every region in the same place at the same size, because the game puts markers on top of it. Don't move, resize, add or leave out any region. The SECOND attached image is the same layout with each region's name written on it. It's only there so that you can follow the notes below. Don't paint any of that lettering.

WHAT TO CHANGE
- The regions look like square tiles laid side by side. Blend them so that nobody could tell. Each kind of country should run naturally into the next with ragged, organic borders: foothills, thinning woods, sand blowing over grass.
- The outer coast has straight sides and square corners. Give it a natural coast with bays, capes, cliffs, beaches and a few small rocks offshore, and stay within a few pixels of where it is now.
- The plain blurry brown and gray patches between regions haven't been drawn yet. Paint them as wild country that joins their neighbors: hills, mountain ranges, forest, mist. No towns, no roads.
- The big shapes inside the regions (lakes, craters, rings, skeletons, giant marks on the ground) are real places. Keep each one recognizable and paint it as real terrain.
- Tiny trees and buildings should become painted textures of forest, and small painted hints of villages.

STYLE: rich painterly terrain, soft light from the upper left, relief shading so that mountains, cliffs and canyons read clearly, faint roads and rivers, deep color, a little aged-map warmth. The sea is deep blue, with a lighter turquoise shelf along the coasts. It has to look good when it's shrunk to a third of its size.

NO text, letters, labels, numbers, icons, markers, compass, legend, frame, border or parchment edge anywhere.

NOTES ON THE REGIONS
- THE FAR NORTH: the Winter Ground is quiet snow country in a ring of dark mountains. The Wandering Wood under it is a round golden autumn forest. The Plaguelands (four regions) are sick yellow-brown fields and dead woods with glowing green rivers. Vespermere, out in the sea to the east, is a drowned city: black still water with the roofs of forty towers standing out of it in slate blue, brick red and copper green, joined by plank bridges, with yellow lamplight shining up from underneath. The biggest roof is shaped like a cross.
- Tirisfal and Deathknell are gloomy green-gray hills and pines, with a ruined city over the way to the Undercity and a small red-roofed monastery. Silverpine is dark blue-green pine forest cut by long slanting ravines. Fenris Isle is a dark wooded island in the middle of a lake. The Quiet Kingdom is a dark walled kingdom of round white towers.
- ERYTHRA, the red square in the middle, is the most striking place on the map: a mountain valley under deep RED snow, soft crimson and rose, lying in wide rings like ripples in a pond. Three dark round hollows of pine forest show through it. There's white snow and ice along its north edge, one gigantic black iron ring lying in the south-west, and a pale stepped pit in the south-east. Put tall snowy mountains on all four sides of it.
- The Headwaters is green forest with springs and streams running down into one river. The Undelivered and the Long Address are green chalk downs with white cliff edges and white figures cut in the turf. The Hinterlands is high wild forest, with a long beach on its east coast.
- The Backwater is lush river meadows. Hillsbrad is green farmland. Arathi is open highland: a long blue river gorge in the west, glowing cracked ground in the middle, and a broken rocky coast in the east. The Ashen Reach and Tempest Shallows are one volcanic island: jungle, a black crater in the middle, pale beaches.
- The Wetlands is dark marsh with a river spreading into many fingers, and Menethil Harbor is a port on its west coast. The Badlands is red rock desert with one long dark canyon. The Gorge Rim, the Cauldron and the Scorch are burned black mountains full of lava: a round lava lake with rings of rock, then cracked ground with fire in it. The Steppes are wide golden grassland with a river, a dragon-shaped white mark, and black burned ground in the south.
- THE BIG BLANK LAND in the middle south, between Deadwind and the lava country, is unexplored. Paint high mountains on its north side, dark forest and hills fading into gray mist to the south, and nothing man-made.
- Deadwind is dead gray-purple forest and black gorges, with an enormous spider web in the west and a green glow in the east. Stranglethorn (three regions) is dense tropical jungle with pools, waterfalls, a stone arena and a terraced troll city in the south-east.
- THE WORLD TREE, the tall column off the west coast (Rootwater Isle, the Lower, Middle and Upper Boughs, the Cloudbreak), is one colossal tree seen as it climbs: roots in a turquoise reef at the bottom, then mossy boughs, then bare branches among white cloud, then a thin bright path up into the sky.
- The Standing Sea is one gigantic frozen-in-place turquoise wave curling round a bay, with a white crest. Under the Wave is a pale sandy seabed ringed with coral. The Bloodsail Anchorage and the Crossing are a tiny sandbar and one ship, far out on open water in the south-west.
```

## Caelora (attach `caelora_base.png`, then `caelora_named.png`)

```
Repaint the FIRST attached image as a finished hand-painted fantasy world map, seen from straight above, in the style of a classic painted MMO world map. It's a rough layout that I made by joining game maps together, and I want it turned into one beautiful, seamless painting.

KEEP THE LAYOUT EXACTLY. Same picture shape (1506 x 2048, portrait), and every region in the same place at the same size, because the game puts markers on top of it. Don't move, resize, add or leave out any region. The SECOND attached image is the same layout with each region's name written on it. It's only there so that you can follow the notes below. Don't paint any of that lettering.

WHAT TO CHANGE
- Some islands have straight cut edges. Give every one of them natural broken cliffs with the underside of the rock fading into cloud. They're separate islands, so never join them into one land, except where there's a bridge or a chain between them already.
- The big shapes inside the regions (lakes, rings, spirals, giant marks on the ground) are real places. Keep each one recognizable and paint it as real terrain.
- Tiny trees and buildings should become painted textures of forest, and small painted hints of villages.

STYLE: rich painterly terrain, soft light from the upper left, relief shading so that mountains, cliffs and canyons read clearly, faint roads and rivers, deep color, a little aged-map warmth. There's no sea. Everything floats on an endless bed of soft white and pale gold cloud, lit by a low golden sun, with darker blue depths showing in the gaps between the clouds. Thin waterfalls pour off some of the island edges. It has to look good when it's shrunk to a third of its size.

NO text, letters, labels, numbers, icons, markers, compass, legend, frame, border or parchment edge anywhere.

NOTES ON THE REGIONS
- The start of the road, at the top: the White Expanse is green and white meadow islands joined by white bridges. The Shattered Reaches is a chain of small broken islands with marble bridges. The Gilded Canopy is five round islands of golden forest. The North Shardcut is a long blue crystal quarry with a split down the middle, and the South Shardcut is the same in violet. The Lenswold is terraced green fields with silver trees. The Coffer Ring is a ring-shaped island of old stone. The Open Cage is a big domed island of golden meadow.
- AURELION, right of the middle, is the grandest thing on the map: a vast ancient floating city of white stone and bronze, built in concentric rings with canals and domes, and a palace at its heart. Its outer ring is broken in the north-west. The Crownlands above it is a golden avenue of canals and estates.
- The Fading Firmament is a dark, dying ring of gray islands round a spiral. The Ascendant Bastions is a military fortress shaped like a great bird, with a long row of docks under it. The Anchorfields is wide green meadow cut into blocks by canyons. The Celestial Expanse is green islands strung along a sky river, with one island of solid white cloud.
- The west: the Salt Mirror is a white salt island round a deep blue lake with an old shipwreck in it. The Red Lagoon is a red-brown island with a crimson lake in a white ring. The Stonefallen is islands frozen solid, in blue ice and gray giants' ruins. The Veyrward March is war-torn border islands with watchtowers. The Stormbelt is a dark spiral of rock like a hurricane, with one calm green island in its eye. The Slack Tide is a green island with a tail of small ones. The Thunderhead is an anvil-shaped island of blue-white storm cloud.
- THE ROOTDARK is the dark blue rectangle in the middle. It's the shadowy underside of an island. Lose the rectangle completely: paint black hanging cliffs and roots in the upper half, and brown root islands in the lower half, floating on the same cloud as the rest.
- The Tilting Fields is tipping farmland islands. The Drydock Reach is shipyards with rows of wooden airships. The Sunward Crown, at the bottom, is a big golden forest island whose east side turns into walkable white cloud. Lenswatch is a small golden camp island. The Cloudbreak is a thin bright path climbing out of the clouds at the very bottom.
```

## The Unwound Hours (attach `caverns_base.png`, then `caverns_named.png`)

```
Repaint the FIRST attached image as a finished hand-painted fantasy world map, seen from straight above, in the style of a classic painted MMO world map. It's a rough layout that I made by joining game maps together, and I want it turned into one beautiful, seamless painting.

KEEP THE LAYOUT EXACTLY. Same picture shape (2048 x 1562, landscape), and every region in the same place at the same size, because the game puts markers on top of it. Don't move, resize, add or leave out any region. The SECOND attached image is the same layout with each region's name written on it. It's only there so that you can follow the notes below. Don't paint any of that lettering.

WHAT TO CHANGE
- Some islands have straight cut edges. Give every one of them natural broken cliffs with the underside of the rock fading into the dark. They're separate islands, so never join them into one land, except where there's a bridge or a chain between them already.
- The big shapes inside the regions (lakes, rings, spirals, giant marks on the ground) are real places. Keep each one recognizable and paint it as real terrain.
- Tiny trees and buildings should become painted textures of forest, and small painted hints of villages.

STYLE: rich painterly terrain, soft light from the upper left, relief shading so that mountains, cliffs and canyons read clearly, faint roads and rivers, deep color, a little aged-map warmth. There's no sea. These are eleven moments of time floating in an endless dark indigo and violet void, with slow golden drifts of sand and faint threads of golden light in it. It has to look good when it's shrunk to a third of its size.

NO text, letters, labels, numbers, icons, markers, compass, legend, frame, border or parchment edge anywhere.

NOTES ON THE REGIONS
- The Unfinished Hills: green hills on the left that turn into bare gray stone, then into nothing but pale golden pencil lines on the right, as if the world hadn't been painted in yet. Keep that change very clear.
- The Unnamed Shore: bright green prehistoric coast, with lakes shaped like enormous footprints.
- The Quiet Azeroth: yellow savanna on the left and red desert on the right, with a river between them, empty and peaceful.
- The Long Lodge: one gigantic wooden hall seen from above, with golden roads running out of it.
- The Lantern Provinces: night-blue elven gardens with a huge crescent moon lake and canals. The Moon Road: silver-blue meadow with the phases of the moon laid in white stone across it.
- The Stopped Sea: a golden path walks between two frozen walls of dark teal ocean.
- The Grown-Over City: ruined city islands under jungle, round a square turquoise pool.
- The Long Burning: scorched broken rock round a crescent of burning green fire.
- Under the Drag: a long lamplit cavern street seen as if the roof were off.
- The Red Court: black stone with crimson petals of ground turning round a red heart, like a rose.
```

## The Far Shores, the sea (attach `far_shores_base.png`, then `far_shores_named.png`)

Kyle, 27 Dec 2026: "What about the farshore". The other half of the Far Shores is the Unwound Hours.

```
Repaint the FIRST attached image as a finished hand-painted fantasy world map, seen from straight above, in the style of a classic painted MMO world map. This one is the bottom of the SEA. It's a rough layout that I made by laying game maps side by side, and I want it turned into one beautiful, seamless underwater painting.

KEEP THE LAYOUT EXACTLY. Same picture shape (2048 x 1991, nearly square), and every region in the same place at the same size, because the game puts markers on top of it. Don't move, resize, add or leave out any region. The SECOND attached image is the same layout with each region's name written on it. It's only there so that you can follow the notes below. Don't paint any of that lettering.

THE IDEA: it's one enormous undersea mountainside that starts in sunshine at the top left and goes down, step by step, into total darkness at the bottom right. You should be able to feel the depth. The top left is bright turquoise with sunbeams coming down through it. The middle is rich blue. The bottom right is nearly black, and the only light there comes from things that glow.

WHAT TO CHANGE
- The regions look like separate rectangles. Lose every rectangle and every straight edge. Join them with natural sea floor: sand slopes, coral shelves, kelp thinning out, cliffs, ledges and landslides, always going downhill toward the bottom right.
- The gray-blue patches inside the regions are open water over a drop. Paint them as deep blue water with the next ledge showing faintly below.
- The big empty corners are open ocean. In the top right, paint clear blue water with long shafts of sunlight, faint shoals of fish and a pair of very distant whales. In the bottom left, paint a dark abyssal plain with low seamounts and ridges fading out of sight. Nothing man-made in either.
- The big shapes inside the regions (the ring island, the fingers of reef, the fan, the ledges) are real places. Keep each one recognizable.

STYLE: rich painterly underwater terrain, relief shading so that ledges, cliffs and trenches read clearly, soft drifting light, deep color. It has to look good when it's shrunk to a third of its size.

NO text, letters, labels, numbers, icons, markers, compass, legend, frame, border or parchment edge anywhere.

NOTES ON THE REGIONS, from the top down
- PEARLWATCH is the only dry land on the map: a small sandy ring-shaped island with a harbor and wooden piers in the middle of it, palms, and white surf all round.
- THE SHALLOWS: the Pearl Lagoon is pale sand in bright water, with green seagrass and coral heads. The Outer Reef is five long fingers of living coral reaching out to the right, with deep water between them.
- THE KELP FOREST: the Sunlit Canopy is round golden-green mats of kelp seen from above. Bellmoor is a small town of clearings in the kelp. The Kelp Halls is a dense green forest with walls of tall golden kelp winding through it like a maze. The Holdfasts is the dark forest floor, with giant golden root-knots.
- THE DEEP CORAL: the Reef Wall is a cliff of living blue coral, falling away in four long ledges, one under another. The Coral Gardens is a wide pale blue terrace with pink and violet coral growing in planted rows. Tidelight is a shining underwater city laid out like an open scallop shell, with bright white ribs. The Brine Marches is a dark blue plain cut across by two trenches, with brine pools and a gold-pillared avenue.
- THE ABYSS: the Glow Plains is a black plain covered in glowing blue and cyan life, with smoking vents. Lastglow is a tiny outpost with one bright cyan lamp, and huge pale ribs standing round it. The Lantern Trench, at the very bottom, is a black canyon with narrow ledges zigzagging down into it, lit by a few small lonely lights.
```
