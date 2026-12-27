# Redrawing the open zones

Kyle, 22 Dec 2026: "Feel free to redesign zones to your need as every dungeon you've redone is incredible. Each zone should be memorable!
That'll be the bar to clear. Right now a lot of zones are almost similar shape. You have full creative liberty to adjust, durotar is
durotar....but frontier durotar isn't wow durotar".

## How it's done
The bar is in `docs/place_standard.md`, "Zones, subzones and towns".
- **What was wrong.** The survey on 22 Dec laid all 137 open maps side by side. The sky, the sea, the World Tree and most towns already
  have outlines of their own. About 45 of the ground zones were a square with ovals and trees sprinkled on it.
- **The pins don't move.** Every road out, quest spot, fight, person, recruit and door stays on its own tile and the land's drawn round
  them, so the quests' directions stay true. `tools/zone_pins.py "Zone"` lists them, `--check` proves each can still be reached.
- **The shapes** are `tools/zone_shapes.py`: land, chasms, water, hedges, banks and ground of any outline, for the same painter as before.
- **Secrets** are the same ones, cut into the new land by `tools/zone_pins.py --rehome <module>`. Counts only, never where.
- **Taking one back:** each zone is its own commit (its builder and its painted ground).
- **Any zone can use the shapes now, whoever bakes it.** Zones on the shared engine take a `ZoneSpec` and `dress_module`; the ones on the
  Tirisfal kit (Tirisfal, Silverpine, Hillsbrad, Arathi, Dawnhaven) call `kit_zone` after `tile_kind`. The Barrens and Durotar are paint only
  (`tools/barrens_hides.py`, `tools/durotar_tally.py`), so nothing about where you can walk changed there.
- **`dress_module` goes after the zone's own ground** (`extra_scores`, `EXTRA_MATERIALS`), or the zone's own ground is painted over it.
- **Shapes are worked out when something asks for them**, so what's only painted costs the game nothing.
- **A pattern has to vary**: different sizes, thick in one place and gone in another. All one size and one distance apart is wallpaper. And it gets a third of the map
  at most (`docs/place_standard.md`).
- **Tall trees hide what's on the ground.** `thin(...)` keeps them off a shape; give it the trees' height.

## Done
| Zone | What you'd tell a friend |
|---|---|
| **Eastern Plaguelands West** | The land has veins. The plague runs through it in glowing cracks from one sunken heart, and Stratholme's wall is burning along the whole top |
| **Eastern Plaguelands East** | A gash goes right through from the mountains to the sea, with a giant lying in it, ribs up over the edges |
| **Western Plaguelands North** | Three lines of trenches to walk through before you get to Hearthglen's hill, and nobody's in the middle one |
| **Western Plaguelands South** | A patchwork of hedged fields with a perfect dead circle burned round every cauldron |
| **Badlands North** | One slab of desert came down whole and smashed. In the middle the pieces still fit and the cracks are canyons; further out they've slid apart into buttes |
| **Badlands South** | A dragon came down here on fire and ploughed a furrow the length of the map. The sand in it's gone to black glass and he's still lying at the end |
| **The Gorge Rim** | The land's coming apart in strips. The splits by the glacier are full of blue meltwater and the ones by the Cauldron are full of fire |
| **The Cauldron** | It's an actual cauldron: a round pit going down in rings to a lake of lava, with a road across it |
| **The East Steppes** | There's a horse a hundred and thirty paces long cut in the grass. You think you're on a road until you look at the map |
| **The West Steppes** | A line of fire runs corner to corner. Gold one side, black the other, and nine great barrows where it's burned past |
| **The Scorch** | A mile of black glass that something hit in the middle, and it broke like a window |
| **Desolace North** | A fleet of stone ships, dozens of them, all sailing the same way across the desert and none of them moving |
| **Desolace Middle** | The kodo's long walk: one road of bones out onto the salt, and they get closer together |
| **Desolace South** | The stones walk. Every one's dragged a track behind it, and all the tracks go to Mannoroc Coven |
| **Winterspring West** | There's a whole drowned city under the ice of the lake, streets and squares, and you walk across the top of it |
| **Winterspring East** | More holes than ground. Black ponds packed together like lace, and the caribou know the way through |
| **Winterspring North** | A striped glacier coming down out of the corner with a braided river running off the end of it |
| **Winterspring South** | Spring's leaking out of Hyjal. There's a wall of light in the corner, and it's green and in flower for sixty yards round it |
| **Western Mulgore** | The dead kodo never stopped walking. They've worn a ring as deep as a man, and inside it's the last gold grass in Mulgore |
| **The Fallen Bluff Approach** | A whole bluff's come down and broken like a column, a hundred paces of it, and the village that was on top is lying in front |
| **Ashenvale West** | The moon fell in it. The lake's a crescent eighty tiles across, still shining, and the Moonwell's where the rest of the moon would be |
| **Ashenvale East** | The Warsong got a surveyor. The forest's been cut into squares like a games board, and the demons burned theirs without going over the lines |
| **West Azshara** | The Queen's garden: an eight-pointed star of water and red hedges with dead straight avenues going out to every place on the map |
| **Central Azshara** | The coast's been torn like a page, and nine leylines come up through the ground and meet at the Font |
| **East Azshara** | The city plan. Zin-Azshari's streets go out under the clear water one way and right through the red forest the other |
| **The High Wilderness** | Something walked across it in seven steps, and every footprint's a lake |
| **The Forgotten Coast** | A square of British Columbia, dead square, standing six feet proud of the ground, with a logging road that starts and stops at the edges |
| **The Twin Colossals** | The two pillars' shadows don't move. It's been night in them since the Integration, and things grow there that only grow at night |
| **South Felwood** | The clearing's a hand. The druids put theirs on the ground and it healed in the shape of one, fingers and thumb and all |
| **North Felwood** | The valley's cracked like a windscreen from Jaedenar's door, with fel fire in the bottom of every crack |
| **Stonetalon East** | Everything's grey except behind the rocks. Every crag's got a green tail of living forest where the blast couldn't see |
| **Stonetalon West** | It's all one tree. The ridges are its roots, and the zone's what's between them |
| **Northern Stranglethorn** | There's a snake asleep under the jungle, a hundred and eighty yards of it, and it's lying in a coil with its chin on its own back |
| **Central Stranglethorn** | A ring of round blue wells you could lose a house in, where something hit the ground a very long time ago |
| **Southern Stranglethorn** | Zul'Kundaraz isn't on a hill, it is the hill: a step pyramid with its corner in the sea, and the steps go on down under the bay |
| **Deadwind West** | A web a hundred and twenty yards across, lying over the whole Widows' Wood. It isn't sticky, which is worse |
| **Deadwind East** | The ground went out from under the wheel in waves and then stopped. The waves are still standing there, higher than your head |
| **Wetlands North** | A silver tree lying on its side: one creek that forks, and forks again, nineteen times before the sea |
| **Wetlands South** | A black river that can't make its mind up, and seven horseshoes it's left behind |
| **Silverpine North** | Four claw marks, right across the forest, deep enough to lose a cart in and full of black water |
| **Silverpine South** | The Greymane Wall used to be here. And here. And here. It goes south a mile at a time and nobody's ever seen it move |
| **Western Hillsbrad** | The hills are farmed in steps, barley and water, barley and water, and on a still morning the valley's full of sky |
| **Eastern Hillsbrad** | All the ice on Alterac melted in an afternoon and cut a canyon through the middle of the country to the sea |
| **Arathi West** | Four thousand years of peat cutting. The whole moor's been combed like the bones in a fish |
| **Arathi Central** | Four countries in four stripes, burned, flooded, broken and blown away, one round every ring. You can stand with a foot in each |
| **The Hivelands** | The hive's drawn a person in the sand, a hundred and thirty paces tall. It's given them six arms |
| **The Salt Road** | A white sea of salt with the rocks standing up out of it like islands, because that's what they were |
| **The Drowned Dunes** | Seventeen rows of dunes, all still walking. There are sixteen in the song |
| **The Lakkari Basin** | The tar pits met. It's one black lake now, and you cross it on the ribs of what didn't make it |
| **The Terror Run** | The whole plain's nests, fifty of them, mud bowls as big as a house and every one a body length from the next |
| **Central Barrens** | Something with a leopard's hide is lying down under the grass, and in two places it shows through |
| **Northern Barrens** | Dark bands of bush that wander along side by side and never touch, like a tiger's lying under the grass and its flank shows |
| **Southern Barrens** | Brown plates of dried mud with pale dust between them, a giraffe's hide, with the Rift like a scar in it |
| **Western Tirisfal** | You come out of Deathknell and it's open graves in rows, all the way to Brill, and nobody in any of them |
| **Eastern Tirisfal** | Mushroom rings sixty paces across, glowing, all pushing into each other, and dead ground everywhere they've already been |
| **Amberleaf Glade** | The island's a maple leaf, veins and all. Some of the people who wash up on it burst out laughing and won't say why |
| **Duskfall Woods** | There's a line down through the woods. It's a red afternoon on one side and it's always night on the other |
| **Durotar** | Someone's been cutting a tally in the clay since the day of the Integration, four and one across, and it's got as far as the sea |
| **Orgrimmar** | It's built in the dent. Thrall hit the cliff once with the Doomhammer to make room, the market's in the print of its head, and every crack that ran out from it is a valley with people in it |
| **Crossroads** | There's a cart wheel lying in the grass sixty paces across, and the town's built between the spokes. Nobody's seen the cart |
| **Ratchet** | It's called Ratchet because it's built on one: a bronze cog forty paces wide, every tooth leaning the same way |
| **Eclipsed Taurajo** | The eclipse is lying on the ground as well, a disc of dark a torch won't light, with a ring of fire round it that doesn't burn |
| **Razor Hill** | Something cut the hill in half with one straight stroke, and the south half's slid down a foot |
| **Kargath** | Two crossed axes a hundred paces long, laid out in white stone for the dragons to read |
| **Flame Crest** | It's the bit the fire didn't take, and it's the shape of a flame, green in the middle and black to the edge |
| **Thorium Point** | The dwarves cut the whole place in the shape of an anvil, horn and heel and waist |
| **Sun Rock Retreat** | There's a sun painted on the mountain, in yellow earth they carried up on their backs from Mulgore |
| **The Bulwark** | The camp's a shield in two colours, dead grass for the Forsaken and living for the Argent Dawn, and neither will cross the line |
| **The Pale Watch** | It's an eye, and it isn't always looking the same way |
| **Light's Hope Chapel** | There's only grass where the light from the chapel's windows falls |
| **Ariden's Watch** | It's a watch. There's a clock face in the ground fifty paces across, and it says ten to four |
| **Emerald Sanctuary** | The clearing's cut like a stone, eight straight sides and a facet to each |
| **Talrendis Landing** | The elves rake the leaves into a phoenix every morning, and every night the wind takes it to pieces |
| **Everlook** | Something lay down in the snow and made an angel, a hundred paces from hand to hand |
| **Menethil Harbor** | The town's inside a ship lying on her back. The keel's the main street and her ribs go off it in pairs |
| **Tidelight** | The whole town's in the bottom half of a scallop, and the ribs are its streets |
| **Lastglow** | It's built on an anglerfish. That's its eye by the west side, and it's the last light there is |
| **The White Reef** | One coral, as big as the map, and it's bleached at every tip |
| **The Bakunawa's Cradle** | It's what's left of a moon, and you can count the teeth along the inside |
| **Ryugu's Ruin** | The palace was on a turtle's back. The palace is gone and the turtle hasn't noticed |
| **The Taniwha's Deep** | It's a fish hook, bound with cord at the shank, and you'd not want to meet what it was for |
| **The Challenger Deep** | The deepest place in the sea is the shape of a keyhole |
| **Spearhold** | The bough's been cut to a point, barbs and all, and it's aimed at the ground |
| **Dawnrest** | There's a great tree's shadow lying across the village, and there isn't a tree |
| **Narache** | Somebody's sewn the ground shut, with stitches of bone as long as a cart |
| **The Quillboar Ground** | Two tusks sixty paces long are coming up out of the ground, and the boar would be underneath |
| **Brill** | The town's inside a coffin. The fence is its sides and they've left the lid off |
| **Southshore** | The fishermen laid a cod in crushed shell right through the middle of town, eighty paces nose to tail |
| **Fourth Peg** | They drove the peg in and the desert broke, seven ways out to the walls, so they built on the pieces and laid planks across |
| **Onyxhollow** | The town's in the floor of a great stone dwarf's face, and his eyes are lit |
| **Scarlet Monastery Grounds** | The Cathedral's window lies across the grass in colours, and there's somebody in it who isn't in the window |

## Next
Nothing. Every open zone, Orgrimmar, and every town, subzone and sea map that was plain has been round (23 Dec 2026). A new place is drawn to
`docs/place_standard.md` from the start.

## A zone has a name, not a description
Kyle, 27 Dec 2026, about seven zones that had been built under their working titles: "Currently they're descriptions and not names". Give it a proper one before the build, one word if it'll go, and check that nothing else in the game has it.
