# Thunvald: the three cutscenes (27 Dec 2026)

Kyle: "I want cutscenes for each" (the three ways in). Four paintings each, 1536x1024, one prompt for each painting. **Do each set of four in one chat, in order,** and attach the earlier pictures of the set from the second one on, so that the boat, the zeppelin and the traveler stay the same.
For `th4` and `tz4` attach `kharad_reference.png` too, so the giants match the ones in the game.

They're wired in already (`world/cutscenes.py`, WAYS_IN) and each one stays switched off until all four of its paintings are there. Save them as `assets/ui/cutscenes/thunvald/<name>.webp` (quality 88, about 0.4 MB each).

## The hook (Caelora to Skarhavn)

### th1_the_skiff

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: a very small wooden sky skiff with one patched cream sail and a warm lantern on its mast, sailing out alone from an elegant golden harbor. The harbor's on the left: white marble quays, gold railings and tall blue crystal lamps, built on the edge of a floating island. There's no water. The skiff sails on a sea of clouds, and the clouds go all the way to the horizon, lit gold and rose-orange by a low evening sun. One small hooded traveler sits in the skiff with their back to us, face not visible.

THE FEELING: calm, beautiful, a little lonely. The boat is tiny and the sky is enormous. Leave a lot of empty sky at the top.
```

### th2_the_hook

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the same tiny wooden sky skiff with one patched cream sail and a warm lantern, now far out and alone over a dark sea of clouds at dusk. Coming down out of the thick gray cloud right above it is an iron fishhook as big as a house, black and barbed and old, hanging from a chain whose links are each bigger than the boat. A fat glowing yellow lantern is tied to the hook as bait, and its light falls on the skiff. The chain goes straight up and vanishes into the cloud. The small hooded traveler in the skiff has stood up and is looking up at it, seen from behind, face not visible.

THE FEELING: silent, and very wrong. Cold blue dusk everywhere, with one warm light. Show the whole hook and a lot of the chain.
```

### th3_hauled

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: seen from below, looking up. The giant black iron hook has caught the tiny wooden sky skiff under its bow and it's hauling it straight up at great speed. The skiff hangs almost vertical with its patched cream sail torn loose and snapping, ropes flying, barrels and a lantern tumbling out of it toward us. The small hooded traveler is clinging to the mast with both arms, face not visible. The enormous chain runs up into a bright round break in the storm clouds, and dim behind the clouds there's the black underside of an entire continent, hung with roots and icicles.

THE FEELING: speed, wind and panic. Strong diagonal lines, streaks of cloud, cold light coming from above.
```

### th4_the_rail

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the end of a colossal tarred wooden pier, seen from low down beside a tiny wooden sky skiff that's dangling in the air from a house-sized iron hook, dripping. Four storm giants are leaning over the rail above it to look at what they've caught. One's holding up a lantern the size of a cottage. One's an old fisherman in a wet hood with a net over his shoulder. One's a shield-maiden who's trying not to laugh. The small hooded traveler is in the skiff with their back to us, no bigger than one of the giants' thumbs, face not visible. Behind the giants there's a cold fjord with black beaches, longships as big as castles, and turf-roofed halls with smoke and warm windows, and snow mountains under a gray evening sky.

The giants are the KHARAD, storm giants: huge, broad and heavy, with gray stone-like skin, cloud-white hair and beards, and blue crystal growing out of their shoulders and forearms. They dress like Vikings, in dark wool, furs, tarred leather and gray iron. They're stern and curious, not evil monsters.

THE FEELING: you've been fished up, and they're as surprised as you are. Awe first, and then a little humor.
```

## The zeppelin (Kalimdor to Sunnavang)

### tz1_casting_off

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: a red and black orcish war zeppelin with iron spikes, bone tusks on its prow and tattered red banners, casting off from the top of a tall spiked wooden tower in a red desert canyon land. It's late afternoon. Ropes are falling away and a few tiny crew wave from the tower. On the horizon the whole sky is one wall of blue-black thundercloud, with lightning inside it, and the zeppelin's nose is pointed straight at it.

THE FEELING: a good day to fly, and a bad idea. Hot orange land below, cold dark sky ahead.
```

### tz2_the_storm

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the same red and black orcish war zeppelin with bone tusks, high up inside a huge thunderstorm at night. Its red balloon is torn and one end of it is burning. It's tilted hard to one side, and tiny crew are hanging on to the ropes. A great fork of blue-white lightning lights up the clouds, and it shows what's behind them: the edge of an enormous land hanging in the sky, a cliff of black rock miles high with golden fields along the top, and the zeppelin is about to hit it.

THE FEELING: terror and awe. The zeppelin is small, and what's behind the cloud is far too big to be there.
```

### tz3_going_down

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the same red and black orcish war zeppelin, trailing fire and black smoke, plowing nose first into a field of giant golden barley. Every barley stalk is as tall and as thick as an oak tree, with heavy bearded ears bigger than a man. Stalks are snapping and flying, golden grain the size of barrels is bursting in all directions, and a long flattened scar runs back behind the ship. Low golden morning sun comes through the dust and the stalks.

THE FEELING: a huge, violent, beautiful crash. It should be clear that this is barley, and that it's the size of a forest.
```

### tz4_the_field

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the quiet afterward. The wrecked red and black orcish zeppelin lies on its side, smoking, in a ring of flattened golden straw. All round it stand barley stalks as tall as oak trees, with morning light coming down between them like light in a cathedral. Four tiny survivors, an orc captain, a goblin, a troll and a hooded traveler, stand in the straw with their backs to us, faces not visible, looking up. In front of them a gigantic gray hand has just parted the stalks, and behind it, half in shadow and very high up, an old farmer giant with a straw hat and a white beard is bending down to see, with a scythe as long as a bridge over his shoulder.

The giants are the KHARAD, storm giants: huge, broad and heavy, with gray stone-like skin, cloud-white hair and beards, and blue crystal growing out of their shoulders and forearms. They dress like Vikings, in dark wool, furs, tarred leather and gray iron. They're stern and curious, not evil monsters.

THE FEELING: wonder, and nobody breathing. He's gentle and he's puzzled, the way that you'd look at a bird that had hit your window.
```

## The giants' stair (Eastern Kingdoms to Barskog)

### ts1_the_first_step

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: a high green mountain valley full of tall pines, with rocky cliffs and a thin waterfall, in clear morning light. Set into the mountainside is a stone stair that was built for giants. Every step is taller than a person, worn round at the edges and covered in moss and small ferns. It climbs the whole mountain and goes on up into a layer of white cloud. One very small hooded traveler with a pack stands at the bottom with their back to us, face not visible, with one hand laid flat on the first step, which is higher than their head.

THE FEELING: old, green and quiet. It's an invitation, and it's going to hurt. Make the stair the biggest thing in the picture.
```

### ts2_above_the_cloud

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the same giants' stair of worn, mossy stone, now far above the clouds. The steps climb alone through open sky with nothing holding them up but a spine of rock. The small hooded traveler is hauling themselves up over the edge of one step on a rope, seen from behind and the side, face not visible. Far below there's a sea of white cloud with a few mountain tops sticking through it, and gaps where you can see tiny forests and a coast. On the wall beside the steps are weathered carvings of giants with shields and longships, going up the stair in a line. Bright cold sun, long shadows, a deep blue sky.

THE FEELING: thin air and huge height. You could fall for a day.
```

### ts3_the_pines

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: near the top of the giants' stair. Pine trees grow on both sides of the steps, and with every step they're bigger. At the bottom of the picture they're ordinary pines. At the top they're so enormous that a single trunk is as wide as a castle tower, and the bark has cracks that you could walk into. A pine cone as big as a wagon lies on one of the steps, and the small hooded traveler is walking past it, looking up, seen from behind, face not visible. Mist and slanting late afternoon light between the trunks, a little snow on the ground.

THE FEELING: you're getting smaller, and you've only just noticed.
```

### ts4_the_gate

```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or an in-game cinematic still: rich detail, soft painted edges, dramatic natural light, a huge sense of scale. No text, no logo, no watermark, no frame, no border, nothing from our real modern world, no pink or magenta anywhere.

THE SUBJECT: the top of the giants' stair at dusk, about three in the afternoon in deep winter. Two ancient stone statues of giants with shields stand on either side like gateposts, so old that their faces have worn away, with roots and snow on their shoulders. Between them there's the dark edge of a colossal birch and pine forest. The trunks go up out of the picture. It's already night in there, blue and black, and a long way in, between the trees, there's one small warm yellow window. The small hooded traveler stands between the statues, no higher than their stone toes, seen from behind, face not visible.

THE FEELING: silence, deep cold and one light. It should be a little frightening, and you should want to go in.
```
