# Town art, round 1: UM2 redo and the town's starter buildings (TB1)

**Status (11 Dec 2026):** UM1 delivered and sliced (`um_*` in assets/creatures). UM2 needs a redo with Kyle's fix list. TB1 is new.

Kyle, 11 Dec 2026: "Don't use low quality building art either." Only 178 of the game's 1,148 building pictures are 256 px or more, and the big ones are Horde command tents with Horde banners. Your character is factionless, so the town's own buildings get their own high-res art.

## UM2 redo

Same references as UM1:
- `fb_cairne_unmade.png`
- `abyss_trench_horror.png`
- `fb_rootflesh_elder.png`

The fixes are written into the prompt itself. Kyle's highest priority is the Maw, the Mirror Twins, the Tolling Bell and the Heron.

```
Generate ONE sprite sheet image, 2560x1024, a 5 columns x 2 rows grid = 10 separate creature sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single creature, centred in its own cell with a wide margin, not touching its neighbours or the image edge. These are BOSSES from an endless, shifting, half-real dungeon, seen from a slight 3/4 top-down angle in a ready, threatening, imposing stance, never calm portraits, all drawn at the SAME cell height whatever their real size. Each one must have a strong, unmistakable silhouette and one signature feature you'd remember. No ground shadow, no ground plane, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style, matching the attached references. Each must read as a clearly DIFFERENT kind of creature from every other on the sheet. None of them is a known character from any game. No books, paper, scrolls, insects or green eyes anywhere. COUNT CAREFULLY: where a number of necks, legs or objects is given, draw exactly that number.

Setting: THE UNMAPPED, an endless place beyond the edge of the known world, made of pieces of other lands torn loose and stitched back together wrong.

Row 1, left to right:
1 THE FAULT: a hulking earth elemental of brown rock and glowing orange magma veins, cut in two by ONE perfectly straight, clean diagonal line running from its upper left shoulder to its lower right hip, as if sliced by a giant blade. The whole upper half is visibly SHIFTED SIDEWAYS along the cut, a hand's width out of line with the lower half, so its shoulders sit offset from its hips. The two cut faces are flat, smooth and polished, glowing white-hot, and a few small rocks float in the narrow gap between them.
2 THE SAND-HELD KNIGHT: a tall knight in battered steel plate armour and a tattered blue tabard holding a greatsword. His right side is real steel. His whole left side, left arm, left leg and the left half of his helmet and breastplate, is made of solid golden sand that keeps the EXACT SHAPE of plate armour: you can see the sand pauldron, the sand gauntlet, the sand greave and the sand helmet edge clearly, like armour sculpted from sand, with thin streams of sand trickling down from its edges. It must read as armour made of sand, never as an explosion or a cloud.
3 MAW OF THE DEEP TRENCH: a huge pale deep-sea lure-fish head and body, with a vast underbite full of needle teeth and a glowing lure dangling on a stalk above its head, milky blind eyes and wet ghostly skin. It drags itself along on SIX long, thin, pale HUMAN-LIKE ARMS: each arm has an upper arm, an elbow, a forearm and a HAND with five long grasping fingers spread on the ground. Absolutely NO crab legs, NO claws, NO pincers and NO spider legs. The arms are what makes it horrible.
4 THE MIRROR TWINS: a tall, ornate, standing silver mirror frame, clearly a MIRROR with a carved silver border and a cracked glass pane, standing upright between two tall slender robed figures. The left figure is pale with a gold robe and stands IN FRONT of the glass on the left; the right figure is its dark reflection, black-robed with white glowing eyes, standing on the other side. Their hands are PRESSED FLAT PALM TO PALM against the glass from opposite sides, fingers spread and touching through the cracked pane. Silver light leaks from the cracks.
5 THE TOLLING BELL: a huge cracked old iron bell, green with age, standing on EXACTLY FOUR long, thin, black, STILT-LIKE legs, like a walking table: four legs only, each long and straight with one knee joint, set at its four corners. Under the bell's open mouth hangs a LARGE, prominent old human skull on a heavy chain as its clapper, clearly visible and swinging. A frayed thick rope hangs from the top like a tail.

Row 2, left to right:
6 THE SALT SAINT: a crumbling white statue of a robed, hooded martyr made of rough salt crystal, both hands clearly CLASPED TOGETHER IN PRAYER in front of the chest, large chunks of salt visibly breaking off the robe and falling, streams of wet brine tears running down the face and robe and pooling at the feet, a halo of floating sharp salt crystals around the head.
7 THE BOTTLED STORM: its BODY is one big, clear, cracked GLASS BOTTLE, obviously a bottle with a round belly, shoulders and a neck, with a living thunderstorm trapped inside: dark swirling clouds, rain and crackling white-blue lightning. The bottle's narrow neck is its neck, and a big crooked CORK jammed in the top is its HEAD. It walks on jagged legs of broken glass shards and has arms of broken glass, and lightning arcs out through the cracks.
8 OLD MOTHER THISTLE: a towering hunched hag made of thistle, bramble and dry purple-flowered weeds, a long face of knotted wood with small bright amber eyes and long thorny fingers. On her humped back grows a little garden: five or six pale, peaceful, SLEEPING HUMAN FACES with closed eyes, each on its own green stem with leaves, growing up out of the soil exactly LIKE FLOWERS, among thistle blooms.
9 THE HERON OF SEVEN NECKS: a towering grey heron on long legs with EXACTLY SEVEN long snaking necks rising from ONE body, all seven heads clearly separate and visible, fanned out in a wide arc. Each of the seven beaks holds ONE different stolen thing, all seven clearly visible: 1 a sword, 2 a lit lantern, 3 a small gold crown, 4 a bone, 5 a big iron key, 6 a long string of pearls, 7 a child's wooden toy horse. Ragged dark grey feathers, sharp yellow eyes.
10 THE SUN THAT CAME THROUGH: a very tall, thin humanoid figure whose whole body is pure BLACK EMPTY SPACE, a body-shaped hole in the world full of tiny white stars and faint distant galaxies, clearly a starfield shaped like a body. Its head is a LARGE, DOMINANT dying deep-red sun, bigger than a normal head, with cracks of dimming orange light across it, and the sun's flaring corona flows down from its head like long burning robes trailing embers. One hand raised and glowing.
```

## TB1: the town's starter buildings

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| TB1 | 12 town buildings and fixtures | 2048x1536 | 4 x 3 (512) | magenta |

Your character is factionless, so nothing in this sheet carries Horde or Alliance colours, banners or symbols, and nothing is from Earth (the standing rule). It's frontier settler work: rough-hewn timber, canvas, stone, rope and iron.

**References to attach:**
- `assets/buildings/command_war_tent.png` (the quality bar: this level of detail);
- `assets/buildings/gg_command_tent.png`.

```
Generate ONE sprite sheet image, 2048x1536, a 4 columns x 3 rows grid = 12 separate building sprites, each cell about 512x512. Flat pure #FF00FF magenta background everywhere. Each sprite is ONE single building or fixture, centred in its own cell with a wide margin, not touching its neighbours or the image edge. Seen from a 3/4 top-down angle, the same angle as the attached references, drawn with the SAME high level of detail as the references. No ground shadow beyond the building's own base, no ground plane, no people, no text, no labels, no grid lines, and no magenta or pink anywhere in the art. Painterly semi-realistic, World of Warcraft Classic art style. IMPORTANT: no Horde or Alliance banners, colours, symbols or skulls anywhere; these belong to independent frontier settlers. Nothing modern.

Theme: a brand-new settlement at the edge of the known world, built by settlers from scratch: rough-hewn timber, patched canvas, fieldstone, rope, iron fittings, warm lantern light.

Row 1, left to right:
1 FIRST TENT: a modest settler's canvas tent, patched and weathered cream canvas over timber poles, guy ropes pegged into the ground, a bedroll and a small iron cookpot outside the open flap, a hanging lantern. Humble but cared for.
2 CABIN: a small one-room log cabin with a split-shingle roof, a stone chimney with a wisp of smoke, one shuttered window, a plank door and a woodpile against the side.
3 HOUSE: a sturdy two-storey timber-and-fieldstone house, stone ground floor, timber upper floor, a shingle roof with two chimneys, a small porch with a bench, flower boxes, glowing windows.
4 MANOR: a large frontier manor of dressed stone and heavy dark timber, a tall main hall with a steep roof, a side wing, a short round tower, a walled front step with lanterns, ivy on one corner. Grand but clearly built at the edge of the wild.

Row 2, left to right:
5 WAYSTONE: a tall standing stone of grey granite, roughly shaped, with a brass compass rose set into its face that glows a soft warm gold, and old travel-worn carvings of arrows around it; a small stone step at its foot. Taller than a person.
6 THE UNMAPPED GATE: a freestanding arch of huge mismatched stones, as if built from pieces of three different ruins, with nothing behind it but a shimmering doorway full of a DIFFERENT SKY: pale clouds and a strange violet light, edged with glowing seams. Unsettling and beautiful.
7 WORKSHOP: an open-sided timber workshop shed with a slanted plank roof, a big workbench with tools hanging above it, a sawhorse with a half-cut plank, a grindstone and a rack of lumber.
8 MAILBOX: a sturdy frontier mailbox: a wooden box with a small slanted roof on a thick post, iron hinges, a brass slot and a little red signal flag up, with a parcel on a hook.

Row 3, left to right:
9 TOWN BOARD: a big wooden notice board under a small shingled roof on two posts, covered in pinned notes, a hand-drawn map and a lantern hanging from one side.
10 SCAFFOLDING, SMALL: a building site the size of a cabin: a raised timber frame with no walls yet, a wooden ladder, stacked planks, a pile of fieldstone, a rope pulley and a tarp over a pile of supplies.
11 SCAFFOLDING, LARGE: a big building site the size of a house: a two-storey timber frame wrapped in scaffold poles and walkways, ladders, a hoist crane made of timber and rope lifting a stone block, stacks of lumber and stone around it.
12 CLEARED LAND MARKER: a ring of freshly cut stumps and a pile of split logs and dragged-out rocks, with a wooden survey stake tied with a strip of red cloth driven into the middle: the mark of land just cleared.
```

Slice order: `tb_first_tent`, `tb_cabin`, `tb_house`, `tb_manor`, `tb_waystone`, `tb_unmapped_gate`, `tb_workshop`, `tb_mailbox`, `tb_town_board`, `tb_scaffold_small`, `tb_scaffold_large`, `tb_cleared_marker` → `assets/buildings/`.
