# The Unmapped originals: 20 bosses and rares, two sprite sheets (UM1, UM2)

**Status (11 Dec 2026): designed, sheets waiting on Kyle.** For claude/unmapped_town_design.md, section 5.

Kyle: "Have them very unique bro." Twenty creatures that exist nowhere else in the game. They're the Unmapped's own bosses, rares and elites, met as end-of-depth encounters.

The mix Kyle asked for:
- **Lore**: the seams, the trench, the Integration stitching two worlds together badly.
- **Sender**: these read as pure strangeness now. After prestige they can pick up the catalogue marks Kyle approved. Nothing in the art hints at an archive: no books, paper, ink, shelves, labels, insects or green eyes.
- **Strange**: no explanation, ever.

No two share a body plan: beasts, giants, constructs, elementals, a bird, a plant, a statue, a walking bell and a thing that's only a tear in the air.

## Sheet UM1

| # | Name | What it is | Tie |
|---|---|---|---|
| 1 | **The Stitched Stag** | A colossal stag sewn together down its spine from two different animals out of two different worlds. | Lore |
| 2 | **Mother Undertow** | A drowned giantess made of standing black water, with shapes drifting inside her. | Lore (trench) |
| 3 | **The Many-Doored Man** | A gaunt giant whose chest is a cluster of small doors, each opening on a different place. | Strange |
| 4 | **Kettleback** | A vast old tortoise carrying a ruined village on its shell, chimneys still smoking. | Lore (torn-loose land) |
| 5 | **The Open Seam** | A tall shape that's only a tear in the air, its edges stapled shut, another sky showing through. | Lore (seams) |
| 6 | **Nest of Wolves** | Three wolves grown into one, each head bursting out of the last one's mouth. | Strange |
| 7 | **The Weeping Orrery** | Floating stone and brass rings carrying molten glass worlds that drip light like tears. | Sender |
| 8 | **The Lantern Shepherd** | A hunched shepherd whose head is a lantern, herding a flock of tiny lost lights with a crook. | Sender |
| 9 | **The Hanging Colossus** | A broken titan statue hanging upside down from a ceiling of roots, half its body replaced by them. | Strange |
| 10 | **The Twice-Born Drake** | A drake with a second, mirrored drake growing out of its back, one of fire and one of frost, sharing a pair of wings. | Lore (seams) |

## Sheet UM2

| # | Name | What it is | Tie |
|---|---|---|---|
| 11 | **The Fault** | An earth elemental sheared clean in two along a perfectly straight line, the halves offset as if the world slipped. | Lore (Integration) |
| 12 | **The Sand-Held Knight** | A knight in plate armour whose missing half is falling sand that still holds his shape. | Sender |
| 13 | **Maw of the Deep Trench** | A huge pale lure-fish dragging itself along on many long, thin, jointed arms. | Lore (trench) |
| 14 | **The Mirror Twins** | Two figures joined palm to palm through a broken mirror frame, one the other's dark reflection. | Sender |
| 15 | **The Tolling Bell** | A huge cracked iron bell walking on long, thin, stilt-like legs, its clapper a swinging skull. | Strange |
| 16 | **The Salt Saint** | A crumbling statue of a robed martyr made of salt, weeping brine, with a halo of floating salt crystals. | Strange |
| 17 | **The Bottled Storm** | A giant cracked glass bottle with a living thunderstorm inside, walking on legs of broken glass. | Sender |
| 18 | **Old Mother Thistle** | A towering hag of thistle and bramble with a garden of sleeping faces growing on her back. | Strange |
| 19 | **The Heron of Seven Necks** | A towering grey heron with seven long necks, each beak clutching a different stolen thing. | Strange |
| 20 | **The Sun That Came Through** | A tall figure of black void whose head is a dying red sun, its corona trailing like robes. | Lore (Integration) |

The Sun That Came Through ties to the canon line that Earth's sun isn't in this sky (Valentina's ending). Something came through with the Integration, and it's dying.

---

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| UM1 | Unmapped originals 1 to 10 | 2560x1024 | 5 x 2 (512) | magenta |
| UM2 | Unmapped originals 11 to 20 | 2560x1024 | 5 x 2 (512) | magenta |

**References to attach (at most three):**
- `assets/creatures/fb_cairne_unmade.png` (the grim boss style);
- `assets/creatures/abyss_trench_horror.png` (the deep strangeness);
- `assets/creatures/fb_rootflesh_elder.png` (body horror kept readable).

Slicing: `PYTHONPATH=. python3 tools/asset_pipeline/slice_creature_sheet.py SHEET.png unmapped_um1 --stage` (or `unmapped_um2`). Look at the contact sheet, then run it without `--stage`.

### UM1 prompt

```
Generate ONE sprite sheet image, 2560x1024, a 5 columns x 2 rows grid = 10 separate creature sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are BOSSES from an endless, shifting, half-real dungeon, seen from a slight 3/4 top-down angle in a ready, threatening, imposing stance, never calm portraits, all drawn at the SAME cell height whatever their real size. Each one must have a strong, unmistakable silhouette and one signature feature you'd remember. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT kind of creature from every other on the sheet. None of them is a known character from any game. No books, paper, scrolls, insects or green eyes anywhere.

Setting: THE UNMAPPED, an endless place beyond the edge of the known world, made of pieces of other lands torn loose and stitched back together wrong. The deeper it goes, the stranger it gets: seams of light where two places meet, ground from one world joined to sky from another.

Row 1, left to right:
1 THE STITCHED STAG: a colossal stag sewn together down the middle of its body from two different animals. The left half is a mystic violet-furred stag with glowing silver antlers and a pale moonlit eye; the right half is a plain, scarred, mud-brown wild stag with a broken antler and a dark eye. Thick glowing golden thread and crude stitches run along the seam from nose to tail, and the two halves don't quite line up.
2 MOTHER UNDERTOW: a drowned giantess whose whole body is a standing column of black deep-sea water shaped like a woman, hair of drifting dark kelp, pale drowned shapes and bubbles suspended inside her body, a cold faint blue glow where her eyes should be, water constantly pouring off her outstretched hands.
3 THE MANY-DOORED MAN: a very tall, gaunt, grey-skinned man in a long tattered coat, his chest and belly made of a cluster of small mismatched wooden and iron doors. Some doors hang open and show different places inside: a starry night sky, roaring fire, blue ocean, falling snow. Long thin fingers, a calm blank face.
4 KETTLEBACK: a vast ancient tortoise with a cracked mossy shell, carrying a small ruined village on its back: three broken timber houses with smoking chimneys, a leaning fence and a crooked lamp post. Lamplight glows in its old heavy-lidded eyes; its thick feet are crusted with roots and stones.
5 THE OPEN SEAM: a tall, thin, roughly human-shaped tear in the air itself. Its outline is a jagged rip edged with big brass staples and torn edges trying to hold it shut, and through the rip you see a different bright daytime sky with clouds. Long rip-shaped arms end in pointed staple-claws; it has no face, only the other sky.
6 NEST OF WOLVES: three grey wolves grown into one creature, each head bursting out of the open jaws of the one before it, so a big wolf's mouth holds a smaller wolf's head whose mouth holds a third snarling head. One big wolf body with bristling fur, six glowing yellow eyes, all three mouths snarling.
7 THE WEEPING ORRERY: a floating construct of interlocking rings of carved grey stone and tarnished brass, slowly turning, carrying five small glowing worlds of molten glass in amber, blue and red. Each little world drips streams of light downward like tears. A heavy bronze core sits at the centre; no face, no limbs.
8 THE LANTERN SHEPHERD: a hunched, tall, thin shepherd figure in a long ragged grey cloak and a wide-brimmed hat, his head a glowing old iron lantern with a warm flame inside, leaning on a tall crook. A small flock of tiny floating lost lights, each faintly shaped like a little person, trails around his feet.
9 THE HANGING COLOSSUS: a broken ancient stone titan statue hanging UPSIDE DOWN, head toward the ground, from a mass of thick tangled roots above it. Half of its stone body is missing and replaced with roots and hanging vines, one great stone arm reaching down, cracks glowing faint gold, moss and dripping soil.
10 THE TWICE-BORN DRAKE: a drake (wings, four legs, long neck) with a second, smaller mirrored drake growing out of its back, upside down and facing the other way, sharing one pair of wings. The lower drake is red with fire along its scales; the upper drake is pale icy blue with frost. Where they join, fire and frost mix into steam.
```

### UM2 prompt

```
Generate ONE sprite sheet image, 2560x1024, a 5 columns x 2 rows grid = 10 separate creature sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are BOSSES from an endless, shifting, half-real dungeon, seen from a slight 3/4 top-down angle in a ready, threatening, imposing stance, never calm portraits, all drawn at the SAME cell height whatever their real size. Each one must have a strong, unmistakable silhouette and one signature feature you'd remember. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT kind of creature from every other on the sheet. None of them is a known character from any game. No books, paper, scrolls, insects or green eyes anywhere.

Setting: THE UNMAPPED, an endless place beyond the edge of the known world, made of pieces of other lands torn loose and stitched back together wrong. The deeper it goes, the stranger it gets: seams of light where two places meet, ground from one world joined to sky from another.

Row 1, left to right:
1 THE FAULT: a hulking earth elemental of brown rock and glowing orange magma veins, cut cleanly in two along one perfectly straight diagonal line, the upper half shifted sideways so it no longer lines up with the lower half. The cut faces are smooth as polished stone and glow white-hot; small rocks float in the gap.
2 THE SAND-HELD KNIGHT: a tall knight in battered steel plate armour and a tattered blue tabard with a greatsword, but his whole left side is missing and made of falling golden sand that still holds the exact shape of armour and arm, sand pouring constantly from the edges and never running out. An empty dark visor.
3 MAW OF THE DEEP TRENCH: a huge pale deep-sea lure-fish with a vast underbite full of needle teeth and a glowing lure dangling on a stalk above its head, dragging itself along on many long, thin, pale jointed arms with grasping fingers. Milky blind eyes, wet ghostly skin.
4 THE MIRROR TWINS: two tall slender robed figures pressed palm to palm through a big broken ornate silver mirror frame standing between them. The left figure is pale and gold-robed; the right is its dark reflection, black-robed with white glowing eyes, moving a moment out of step. Cracks in the mirror glass leak silver light.
5 THE TOLLING BELL: a huge cracked old iron bell, green with age, walking on four long, thin, black, stilt-like jointed legs. Its clapper, swinging inside the open mouth, is a large old skull on a chain; a frayed thick rope hangs from the top like a tail, and faint ripples of sound ring around it.

Row 2, left to right:
6 THE SALT SAINT: a crumbling white statue of a robed, hooded martyr made of rough salt crystal, hands clasped, cracks and chunks falling away, tears of brine running from its eyes and pooling at its feet, a halo of floating sharp salt crystals glinting around its head.
7 THE BOTTLED STORM: a giant cracked glass bottle with a crooked cork for a head, a living thunderstorm trapped inside it: dark swirling clouds, rain and crackling white-blue lightning. It walks on jagged legs of broken glass shards, and lightning arcs out through the cracks.
8 OLD MOTHER THISTLE: a towering hunched hag made of thistle, bramble and dry purple-flowered weeds, a long face of knotted wood with small bright amber eyes, long thorny fingers, and on her humped back a little garden of pale sleeping human-like faces growing out of the soil like flowers.
9 THE HERON OF SEVEN NECKS: a towering grey heron on long legs with seven long snaking necks rising from one body, each beak clutching a different stolen thing: a sword, a lantern, a small crown, a bone, a key, a rope of pearls and a child's wooden toy. Ragged dark grey feathers, sharp yellow eyes.
10 THE SUN THAT CAME THROUGH: a very tall, thin figure whose body is pure black void dusted with faint stars, its head a dying deep-red sun with cracks of dimming orange light, the sun's corona flowing down from its head like long burning robes and trailing embers, one hand raised and glowing.
```

Slice order:
- UM1: `um_stitched_stag`, `um_mother_undertow`, `um_many_doored_man`, `um_kettleback`, `um_open_seam`, `um_nest_of_wolves`, `um_weeping_orrery`, `um_lantern_shepherd`, `um_hanging_colossus`, `um_twice_born_drake`
- UM2: `um_the_fault`, `um_sand_held_knight`, `um_maw_of_the_deep_trench`, `um_mirror_twins`, `um_tolling_bell`, `um_salt_saint`, `um_bottled_storm`, `um_old_mother_thistle`, `um_heron_of_seven_necks`, `um_sun_that_came_through`
