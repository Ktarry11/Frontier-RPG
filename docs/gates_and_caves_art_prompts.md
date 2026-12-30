# Gates, caves and docks: seven sheets of 24 (EG-A to EG-G)

Kyle, 30 Dec 2026: "These are weird ass places. Like in the middle of nowhere? Also these are the best gates we got??? We should improve our cave / gate / transition things. I notice a lot of redundancy", then "How about you get prompts. 24 and 24 caves", then "We can do way better. Go up to 4 sheets if 24 transitions".

Counted the same day, over all 2,064 doors in the game:

| Picture | Doors that use it |
|---|---|
| The cave mouth with daylight in it (`ent_exit_cave_daylight`) | 411 |
| Two logs with a lantern (`ent_gate_logs`), and its single post (`ent_side_logs_a`) | 101 and 52 |
| Purple brick stairs (`ent_door_stairs_down`) | 96 |
| Stone steps out (`ent_exit_stone_stairs`) | 48 |
| Two stone pillars, front and side | 34 and 32 |

So most roads between two countries go through two posts and a beam. On EG-A and EG-B the country itself makes the way through, and the last row of each is single pieces for roads that leave at the side of a map. EG-D is the ways out, and they show pale light and no sky, because it can be night outside now.

All seven are in the game (30 Dec 2026): `tools/build_door_looks.py`.

## SHEET EG-A: 24 gates for hot, dry and green country
Attach `reference_gates.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere, including inside every opening. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

These are the places where a road leaves one country for the next. Each is a landmark that a traveler would stop and look at, and each belongs to its country. Rows 1 to 3 are gateways facing the camera with a wide, clear, walkable gap in the middle at ground level, at least a third as wide as the prop, and the magenta background shows through the gap. They must NOT be two posts with a beam across the top. Every silhouette is different, so that you could tell all of them apart in solid black: some lean, some are lopsided, some are far taller on one side. Row 4 is different: each is ONE single tall landmark that stands beside a road, about twice as tall as it is wide, with no arch and no opening. Keep every bottom edge irregular, with stones, roots or drifts, so that it sits naturally on the ground.

Row 1, desert and savanna:
1. two leaning red sandstone cliffs, the left one twice as tall, with old rope ladders and swallow holes on its face
2. a lopsided natural arch of wind-carved orange rock with a second smaller hole worn through its shoulder
3. the ribcage of a dead giant beast standing out of the sand, ribs meeting overhead, the skull lying half buried at one side
4. two huge seated stone jackals, half buried in sand, one with its head broken off and lying in front of it
5. a dry riverbed gap between two tall termite mounds as big as towers, with yellow grass at the foot
6. a baobab tree split by lightning, with the road going through the split and scorch marks still on the wood

Row 2, orc, tauren, troll and goblin borders:
7. an orcish border fort: a spiked timber watchtower on the left, a low iron barricade on the right, and a war drum between the stakes
8. a giant war axe planted head-down in the rock on the left, chained to a boulder on the right with links as thick as a man
9. a tauren gateway of two tall painted hide windbreaks curving in toward the road, with long feather streamers
10. a jungle temple stair broken in half by a road, with one great carved serpent head on each side
11. a goblin toll gate made from a crane arm, a boiler and a striped barrier pole that's been left standing up
12. a gate of stacked shipping crates and barrels, with a canvas awning sagging on one side

Row 3, jungle, forest and farmland:
13. two enormous buttress roots with the road running between them, thick vines tied back, and ferns at the foot
14. a fallen redwood as thick as a house lying across the road, with a passage sawn through the trunk and the pale rings showing
15. two old oaks that have grown into each other, with a hollow between them tall enough for a cart
16. a covered wooden bridge with a mossy shingle roof, seen end-on
17. a gap in a long mossy dry-stone wall with a farm gate standing open, a milk churn on one side and a leaning scarecrow on the other
18. an overgrown stone gatehouse, one tower whole and thick with ivy, the other only a stump

Row 4, single landmarks for the side of a road, no opening:
19. a tall stack of balanced red stones with a faded cloth tied round the middle
20. an orcish spike post hung with dented shields
21. a tauren totem of three carved animals, painted red, white and blue
22. a jungle idol of green stone, wrapped in roots
23. a crooked old oak with a lantern and a horseshoe hung on it
24. a goblin street lamp made of brass pipes with a small smoking chimney
```

## SHEET EG-B: 24 gates for cold, dead and high country
Attach `reference_gates.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere, including inside every opening. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

These are the places where a road leaves one country for the next. Each is a landmark that a traveler would stop and look at, and each belongs to its country. Rows 1 to 3 are gateways facing the camera with a wide, clear, walkable gap in the middle at ground level, at least a third as wide as the prop, and the magenta background shows through the gap. They must NOT be two posts with a beam across the top. Every silhouette is different, so that you could tell all of them apart in solid black: some lean, some are lopsided, some are far taller on one side. Row 4 is different: each is ONE single tall landmark that stands beside a road, about twice as tall as it is wide, with no arch and no opening. Keep every bottom edge irregular, with stones, roots or drifts, so that it sits naturally on the ground.

Row 1, mountains and snow:
1. a pass between two steep gray crags with snow on their tops and prayer flags strung low from one to the other
2. a road cut through a deep snowdrift, walls of packed snow taller than a man, with a pine bent over one of them
3. a frozen waterfall split down the middle, blue ice columns on both sides
4. a dwarven tunnel gate of squared granite set in a rock face, with bronze doors standing open and a great hammer carved over them
5. the end of a stone bridge with two worn stone eagles on its low walls, one with a broken wing
6. a mammoth's skull and tusks frozen into a wall of old ice, with the road going between the tusks

Row 2, graves, swamp and plague:
7. a graveyard wall with a rusted iron gate hanging off one hinge and a dead tree growing through the stones
8. two leaning stone angels with worn faces, back to back with the road between them, one missing a hand
9. a boardwalk going in between two crooked willows, with lanterns on short poles and reeds at the foot
10. a wall of black thorns as tall as a house, pulled apart in the middle
11. two giant shelf mushrooms leaning together over a path, pale blue light under their caps
12. a plague barricade of overturned carts, sandbags and sharpened planks, with a gap knocked through it and a sickly green lamp

Row 3, elven, sky, giant, sea and fire borders:
13. two curved white stone wings rising from the ground on either side, not touching, with silver vines on them
14. a floating marble arch in three broken pieces that hang in the air above two gold-trimmed plinths, soft blue light between the pieces
15. a giant's front door lying flat on one side of the road, and its huge stone doorstep split in two on the other, with runes on both
16. the two halves of a wrecked longship stood on end, with nets, shields and glass floats hung on them
17. two blackened stumps of a burned forest with ash drifted round them and embers glowing in their cracks
18. a cracked wall of black volcanic glass with a jagged gap in it and a thin line of lava running down one edge

Row 4, single landmarks for the side of a road, no opening:
19. a stone cairn with a snowcap and an old ice axe stuck in the top
20. a leaning gravestone cross of iron with a green-flamed lantern on it
21. a dead willow hung with bottles on strings
22. a white elven spire with a silver crescent at the top
23. a tall rune-cut giant's stone, split down one side and held together with iron staples
24. an old ship's figurehead of a sea hawk, bolted upright to a barnacled post
```

## SHEET EG-C: 24 caves, seen from outside
Attach `reference_caves.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

Each one is a cave or a way underground, seen from OUTSIDE, with ONE clear dark opening at ground level in the middle, big enough to walk into, at least a third as wide as the prop. You should want to know what's in there. Every silhouette is different: some are tall and narrow, some are low and wide, some lean, some go down. They must NOT all be a round hill of rock with a hole in it. Keep every bottom edge irregular, with loose stones, roots or drifts, so that it sits naturally on the ground.

Row 1, dry country:
1. a tall narrow crack in a red sandstone cliff, twice as high as it is wide
2. a low wide overhang of layered tan rock like a shelf, with deep shade and old handprints under it
3. a burrow dug into a dry earth bank by something very big, with fresh dirt spilling out and claw marks round the edge
4. a stone well-mouth sunk in the ground with worn steps going down one side into the dark
5. a sand-choked doorway of carved stone with only its top half showing
6. a tunnel through the jaw of a huge fossil that's set in the cliff face

Row 2, cold and high country:
7. a snowy cave with icicles like teeth and pale blue ice inside
8. a glacier crevice, two clean walls of blue ice leaning together
9. a stepped opening in a cliff of hexagonal basalt columns, some of them missing
10. a mountain cave with a frozen stream coming out of it over the lip
11. a bear den under a leaning gray slab, with bones and pine boughs at the mouth
12. a cave high in a crag with a rough plank stair built up to it

Row 3, green and wet country:
13. a hole behind the roots of an upturned tree, with the root plate standing up like a wall
14. a mossy hillside opening ringed with small standing stones
15. a swamp cave under a dripping bank of peat, with cattails at both sides
16. a sea cave of wet black rock with barnacles and a little foam at the lip
17. a round pool in the rock with a stone slide going down into it behind a thin curtain of water
18. the hollow trunk of a dead giant tree, with a dark split at the foot and shelf fungus up the side

Row 4, strange and dug places:
19. a prospector's mine: rough timber props, a broken cart wheel and a heap of tailings on one side
20. a black lava tube with a glowing orange crack running over the top
21. a split geode in a rock face, plain gray outside, violet and teal crystals round the opening
22. a white chalk cliff with a smooth round hole worn through it and dark flints in the chalk
23. a cave with an old carved stone doorframe, half buried by a rockslide
24. a wasp-nest cave of gray paper-like layers built into an overhang, with a ragged opening
```

## SHEET EG-D: 24 ways out, seen from inside
Attach `reference_caves.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

Each one is a way OUT, seen from INSIDE a dark place. It's a piece of the inner wall with ONE clear opening at ground level in the middle, at least a third as wide as the prop. The opening is filled with soft pale light that goes from warm cream at the bottom to cool blue-white at the top, and some of it spills over the sill and onto the nearest stones. There is ONLY light in the opening: NO sky, NO clouds, NO sun, NO landscape, NO trees and NO buildings beyond it, because it has to work by day and by night. Every wall and every opening has its own shape, and the outer edge of each prop is rough and irregular, not a neat frame.

Row 1, natural caves:
1. dark gray cave rock with a rough opening and loose stones in front
2. wet blue-black rock with stalactites and a shallow pool that catches the light
3. smooth curved layers of tan sandstone with sand blown in over the sill
4. an ice wall with the light glowing through the ice all round the opening
5. mossy green stone with ferns round the opening
6. dark red volcanic rock with a dull ember glow at the foot

Row 2, more natural caves:
7. an earth tunnel held up by roots, with light coming between the hanging ones
8. a steep scramble over boulders up to a small bright opening near the top
9. a tall thin crack with light falling through it in one blade
10. a wall of violet and teal crystals round a bright gap, every crystal catching the light
11. a cave of giant pale mushrooms with the opening between two stems
12. a tunnel thick with old spiderwebs, torn open in the middle

Row 3, dug and built places:
13. a mine tunnel with bent timber props and cart rails running out into the light
14. wide worn stone steps going up to a plain round-topped doorway
15. narrow crypt stairs going up between two walls of burial niches, with stubs of candles
16. a dwarven doorway of squared granite with bronze bands and one door ajar
17. a sewer arch of green-stained brick with its iron grate pushed up
18. a broken castle wall with a hole knocked through it and rubble on both sides

Row 4, odd places:
19. a ship's hold with a ladder going up to a bright square hatch
20. the inside of a hollow tree with a split in the trunk
21. a temple doorway with a carved serpent round it and vines hanging over the top
22. a white marble doorway with gold trim and a cracked step
23. a brass and iron hatch, standing open, with pipes on both sides and a drip of steam
24. a tent-like opening of stitched hides held back with a rope, bone poles on both sides
```

## SHEET EG-E: 24 docks, boats and harbor things
Kyle, 30 Dec 2026: "Like a lot of reused dock ones....". Counted: one rowing boat stands 72 times on 42 maps, one dock lantern 55 times, one ship's bell 48 times and one boat wreck 41 times, and nearly all of the twelve landings are the same short ramp.
Attach `reference_docks.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No water, no ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

These are docks, boats and harbor things for many different coasts. Rows 1 and 2 are landings: each has a clear, wide, walkable way up the middle that starts at the bottom edge of the prop. They must NOT all be a short plank ramp with a post at each corner and a lantern on one side. Every silhouette is different, so that you could tell all of them apart in solid black: some are long, some are wide, some are crooked, some have a roof or something big standing on one side. Row 3 is boats with nobody in them. Row 4 is single things that stand on a shore or a dock.

Row 1, working and wild coasts:
1. a long crooked fishing pier on thin mismatched stilts, with nets drying on one rail
2. a jungle landing of lashed bamboo rafts, with a palm-thatch roof over half of it
3. an orcish war dock of iron-shod timber, with a spiked prow ram mounted on each side
4. a goblin dock patched from ship plates and pipes, with a big smoking crane on the left
5. a natural landing: a flat shelf of worn black rock with steps cut in it and iron rings hammered into the side
6. a broken pier with its middle planks gone and a single board laid across the gap

Row 2, cold, old and far coasts:
7. a northern stone quay under snow, with an open timber boathouse roof and a sledge on one side
8. a marsh landing of tarred planks between two leaning willow trunks, with crab pots piled up
9. an elven landing shaped like a long curled leaf of pale living wood
10. a ruined stone harbor stair, half of it slid sideways, with a fallen column lying across one edge
11. a whalebone jetty, with great ribs for posts and hide stretched for the deck
12. a pirate landing made of a ship's deck cut off and dragged ashore, with its wheel still on it

Row 3, boats:
13. a tarred black rowing boat with its oars shipped, a coil of rope and a bucket
14. a painted outrigger canoe with a woven sail rolled up along its mast
15. a flat-bottomed marsh punt with a pole and a covered lamp at the bow
16. a small fishing smack with a patched tan sail and fish barrels
17. a rowing boat turned upside down on two trestles, half its hull freshly painted
18. an old rowing boat sunk to its rails in sand, with grass growing in it

Row 4, things on a shore:
19. a harbor bell in a heavy driftwood frame
20. an iron fire basket on a tall tripod, burning, for ships to steer by
21. a stack of lobster pots with floats and a gaff leaning on it
22. a net loft: a tall drying rack with brown nets and cork floats
23. a striped channel marker pole with a cage lantern on top and rope wound round its foot
24. a wrecked ship's stern standing up out of the shore, windows broken, weed hanging off it
```

## SHEET EG-F: 24 gateposts, for roads that leave east or west
Kyle, 30 Dec 2026: "Also we can do posts, so that way you can make vertical gates rather than horizontal". Attach `reference_posts.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

These are GATEPOSTS for roads that leave to the left or the right. Each prop is ONE single free-standing post or pillar, about twice as tall as it is wide, with its foot at the bottom of its cell. It is NOT a gate and NOT an arch: no crossbeam, no opening, no rope or chain reaching out to the side. They come in 12 pairs, two next to each other in the row. The two in a pair are clearly made by the same people out of the same things, and they're not copies of each other: one stands on the near side of the road and the other on the far side. Every pair belongs to its own country and has its own silhouette. Keep every foot irregular, with stones, roots or drifts, so that it sits naturally on the ground.

Row 1:
1. red desert country: a pillar of stacked red sandstone slabs with a horned skull on top
2. its partner: the same red slabs, leaning, with a torn orange cloth tied round the middle
3. an orc border: a thick black iron-banded log with a spiked iron crown and a red war pennant hanging straight down
4. its partner: the same kind of iron-banded log with a round shield nailed on and a burning fire pot on top
5. sand country: a worn sandstone obelisk with its tip broken off and sand drifted round it
6. its partner: the same sandstone, carved into a sitting jackal on a tall square plinth

Row 2:
7. jungle: a mossy stone pillar with a carved serpent wound round it, head up
8. its partner: the same mossy stone with a carved frowning face, vines and orange flowers
9. an elven forest: a slim pale wooden post carved like a growing branch, with a blue lantern in its curl
10. its partner: the same pale carved wood ending in a silver crescent moon, purple leaves at the foot
11. farmland: a square dry-stone pillar with a flat cap and a warm iron lantern standing on it
12. its partner: the same dry-stone pillar with a flowerpot on top and a wooden bucket at its foot

Row 3:
13. graveyard country: a tall weathered stone pillar with a hooded stone mourner on top
14. its partner: the same stone pillar, cracked, with an iron spike and a green-flamed lantern
15. snow country: a tall pine log carved with knotwork, capped with snow, a string of small bells down its side
16. its partner: the same carved pine log with a ram's skull on it and icicles
17. marsh: a crooked tarred post with a heron carved on top and reeds at the foot
18. its partner: the same crooked tarred post with a hooded fish-oil lamp and old rope wound round it

Row 4:
19. fire country: a twisted pillar of black volcanic glass with glowing orange cracks
20. its partner: the same black glass holding an iron basket of coals on top
21. sky country: a white marble pillar with a gold capital and a glowing sky-blue crystal floating just above it
22. its partner: the same white marble with a gold bird, wings folded, and a short blue cloth hanging straight down
23. giants' country: a huge rough gray standing stone with blue runes and a bronze ring through it
24. its partner: the same gray stone, carved into a bearded giant's head on a thick column
```

## SHEET EG-G: 24 doors inside dungeons
Attach `reference_caves.png`.

```
Generate ONE sprite sheet image, 1536x1024, a strict 6 columns x 4 rows grid = 24 separate props, each in its own equal square cell of 256x256. Flat pure #FF00FF magenta background everywhere. Each prop is centered in its own cell and fills about 85% of it, with an empty margin on every side: nothing touches a neighbor or the image edge. Match the attached reference sprites in outline, angle and finish, and go further than they do in detail, scale and character: painterly World of Warcraft Classic style, seen from the front and slightly above as on a top-down RPG map, soft light from the upper left, a soft dark outline, chunky readable shapes, rich believable materials. No ground plane, no cast shadow, no text, no letters, no labels, no grid lines, no frames, no people and no living animals. Never use pink or magenta on a prop.

These are doors INSIDE dungeons, castles, temples and giants' halls. Each one is a piece of the inner wall with ONE clear opening at ground level in the middle, at least a third as wide as the prop. Every wall and every opening has its own shape, and the outer edge of each prop is rough and irregular, not a neat frame.

Rows 1 and 2 are ways OUT. The opening is filled with soft pale light that goes from warm cream at the bottom to cool blue-white at the top. There is ONLY light in it: NO sky, NO clouds, NO sun, NO landscape and NO buildings, because it has to work by day and by night.

Row 1, ways out:
1. a feasting hall's timber wall with a great curved-beam doorway and a shield hung on each side
2. a chapel wall with a tall pointed doorway and two candle stands
3. a kitchen's back door in a brick wall, half open, with copper pans hanging beside it
4. a library wall of old bookshelves with a narrow doorway between them
5. a wine cellar's sloping hatch with a short ramp and barrels on both sides
6. a prison wall with a barred iron door standing open and a ring of keys on a hook

Row 2, ways out:
7. a red canyon tunnel of wind-smoothed stone with a wide low mouth
8. a cave of pale limestone with thick stone columns on both sides of the opening
9. a hole smashed through dark brick by something big, bricks lying on the floor
10. a giants' doorway of huge gray blocks, with a small person-sized gap left at the foot of the giant door
11. a sandy tomb wall with painted columns and a square doorway
12. a bone wall with the opening between two enormous ribs

Rows 3 and 4 are ways DEEPER IN. Their openings are dark, with just a hint of the first step or the first few feet of floor.

Row 3, ways deeper:
13. a spiral stair going down through a round hole in a flagstone floor, with a low iron rail
14. a carved stone face as tall as the wall, its open mouth the doorway
15. a heavy bronze vault door rolled to one side in its track
16. a castle portcullis, raised, with chains and a torch on each side
17. a purple-curtained archway with gold tassels, one curtain drawn back
18. a ragged tunnel dug through a neat brick wall, with a pick and a lantern left beside it

Row 4, ways deeper:
19. a cage lift of iron and rope over a dark shaft, with its gate open
20. an ice-crusted stone doorway with frost creeping out over the wall
21. a doorway choked with thick black roots, pulled apart in the middle
22. a flooded stair going down into dark green water
23. a temple door between two stone lions, with a blue flame in a bowl on each side
24. a blackened furnace mouth big enough to walk into, dull red at the back
```
