# Rebuilding the old dungeons and caves

Kyle, 22 Dec 2026: "the most use of your time on your own could be revamping old Dungeons and caves. Like all of them
throughout the game." "make them more unique or beautiful etc. Make them memorable when possible. Eventually go through each
one." "keep in mind movement when possible. That's why I don't like tight spirals." "Dungeons can be multiple levels / floors too."

## How it's done
The standard every one of them is held to, and the checks before it's pushed: `docs/place_standard.md`.
- **The order** comes from `tools/audit_interiors.py`, worst first. It counts how much stands on the floor, how much is bare, how
  narrow it is, how many ways round there are, and which bosses have a fight of their own. The look on the screen decides.
- **The building** is `tools/cave_kit.py`: one plan a cave, holding its shape, ground, walls, water, light, props and bosses. No
  passage is under 5 wide. Torches, lamps and pools light the ground round them.
- **What's kept:** names, bosses, loot, quests, and everything the people outside say about the place. Its secrets are the same ones,
  moved into the new walls (`cave_kit.py secrets`).
- **What each one gets:** a shape no neighbour has, a way round as well as a way through, a fight that asks something from every
  boss (`combat/encounters/old_caves.py`), and one thing you'd tell a friend about.

## What the audit found (22 Dec 2026, 222 maps)
The weak ones aren't the oldest. The first caves (Durotar, Deathknell, Tirisfal) and the early dungeons are well dressed. The bare
ones are the caves made fast alongside the big zones: the Plaguelands, the Burning Steppes, the sea, Caelora, Deadwind, Dawnhaven,
the Searing Gorge, Winterspring and Desolace.

## Done
| Cave | What you'd tell a friend |
|---|---|
| The Writhing Deep | The spider's laid out a wedding, pews and all, and the guests are wrapped up in their seats |
| The Weeping Cave | It rains in there, and people have been leaving lanterns round the pool for her |
| The Marris Crypt | A whole church with an organ and a choir, and the sexton's dug one grave more than he needs |
| The Bone Mines | You're walking about inside a giant they're building, and its eyes are lit |
| The Dreadmaul Den | The warlord keeps a toy village, and it's made out of all the real tents he's stolen |
| The Kurgan | There's a whole herd buried standing up round the rider, facing in |
| The Ember Clutch | One egg's gone cold, and she's built fires round it and wrapped it in stolen blankets |
| The Humming Hole | The murlocs have tucked it in, with nets for blankets and floats for nightlights |
| The Bladder Grotto | There's a room full of open shells, and they're all turned to the thing in the middle, like ears |
| The Pale Meander | One pale light, then two, then three, and you find yourself counting |
| The Whale Fall | There's a whole whaling crew in its belly with the boat tied up and the lamps on, still clocking on |
| The Stormsplit | There were two wyverns in the nest, and the second strike turned the other one to glass |
| The Hollow Bole | Grandfather Pith's got the little ones sat round him on stumps, and he's telling them a story |
| The Ballast Hold | He's kept the bell off every ship he's stripped, and you walk past all of them |
| The Slag Run | The two missing drain-keepers are sat by their fire with their lunch, and they're made of slag |
| The Sallyports | All the hidden doors have gone, and her nest's made out of them |
| The Bastion Undercroft | The dead garrison's armour is stood up along the chapel, and somebody's been polishing it |
| The Hollow Nest | There's a row of small perches by the drop, and it's a queue |
| The Severed Vein | The Gnawers sort what they chew, and every nest is one colour |
| Strikeglass Hollow | There's a grove of glass trees at the end of every crack, and they ring when you brush past |
| The Flooded Adit | The wheel that drowns the gallery is next to her desk, with her tea on it |
| The Sleeping Tomb | It's a ward of giants' beds, and at the end of the top row there's a small one with a lamp by it |
| The Rime Cellars | There's an egg behind every barrel, put there as carefully as the barrels were |
| The Snapped Chain | He's laid the broken links out down the ice in the order that he broke them |
| The Seedvault | It's eaten a thousand years of farming and learned how, and it's put up a scarecrow |
| Slip Hollow | An orchard fell in whole, and the swing's still there and the washing's still out |
| The Anchor Pit | There's a board in the canteen with the islands on it, and they've been running a book |
| The Widows' Nest | There's a coach in there with the horses still in front of it, all wrapped up for later |
| The Drowned Seep | There's a street lamp at the bottom of the drain, and it's lit, and something's keeping it clean |
| Brinecoil Grotto | Somebody told the naga what the town's mailbox was for, and she's been posting things in it |
| The Quiet Vault | There's fresh red leaves on every grave, and there isn't a tree in the place |
| Saltspine Hollow | They've kept every shell the crab's grown out of, in a row, and the last one's bigger than you |
| The Lightwell Deep | Every book in the archive's open at the same page, and he's still writing it |
| Haldarr Den | The magister's got his pocket set out like a study, and his chain reaches everything but the door |
| Hetaera's Grotto | They've laid the hydra's table, and there's an open clam for every one of her heads |
| Hoofrock Hollow | There's a racetrack round the war fire, with a finishing post, and it's worn a foot deep |
| The Salt Sink | The floor by the lake's a mirror, and it shows you a sky that isn't there, with a graveyard stood in it |
| The Hollow of Masks | The last rack's empty, and there's a mirror next to it, and it's hung at your height |
| The Slave Tunnels | They've been digging behind the hide in the pen, and it comes up in the overseer's office |
| The Seam Below | You fight it on an island in a lake of fire, and you walk in on the road they bring its dinner down |
| The Folly Grottoes | The lion's been leaving presents by his gate for the family, for when they come home |
| The Levy Vaults | The council table's got eleven chairs, and he sits in all of them in turn |
| The Spore Gallery | The warden hung a lantern at every turn on his way in, and you follow them, and they stop |
| The Chain Socket | There's four hundred years of the keepers' log, and every line says "Holding." |
| The Wardens' Deep | Every warden's sword is stuck in the floor where they stood, in a half ring round the hole, with a gap in the middle |
| The Wellstone Cistern | The Lens has hung a cloth over every single gauge so nobody has to see |
| The Shardlight Grotto | She's got every lamp that's gone missing off the island stood round her, lit |
| The Old Workings | They've got a meeting room, with a ring of odd chairs and a show of hands chalked up, and they've voted him in every time |
| The Seam Heart | It's all lit up till you get to a line across the floor, and past it the colour's been eaten |
| The Glimmerpools | You've got a shadow at the bottom, and the pools go out as you climb, and the last light left is his |
| Rootmother's Hollow | She's planted the cutters' tools in rows, and they've come up |
| The Underhang | You look down through the floor and there's sky, and somebody's put a chair by it |
| The Bonded Vaults | They've confiscated a whole cottage, and a windmill, and there's a number on both of them |
| The Specimen Vaults | Eight of the cases were opened from the inside, and the ninth was opened from the outside |
| The Undercroft | There's a blackboard at every station with a number on it, and it's one less every time |
| The Frostfire Grotto | It's a bath-house, each bath's hotter than the last, and somebody's still sat in the fifth one |
| The Ice Thistle Caves | There's a merchant's cart in the middle that she had dragged in so the young ones could practise |
| The Winterfall Deeps | There's a line of cups from both dens to the old shaman's pot, and he's filled every one for whoever's next |
| The Golem Vault | There's an army of golems laid out in rows, and there's one missing from the front rank |
| The Storm-Well | The storm's in the floor, going round, and he's stood in the middle of it on four bridges |
| The Hearthdeep | There's a table with a bench for giants, chairs for people and perches for whatever had wings, and they all ate at it |
| The Wellspring | There's a marker at the head of every seedbed, like you'd do for beans |
| The Hollow Engine | The Governor's laid out the whole crew's tools for the morning shift |
| The Knothollow | There's a whole branch inside the tree with the leaves still on, that fell and got grown over |
| Shriekhollow | You can see the forest floor down the shaft, and the wind chimes round it are made of spoons and keys |
| The Ashvent | The side cave's full of people made out of ash, and they're all looking at the way in |
| Dustbelch Grotto | There's a line of skulls down the middle of the two heads' den, and one half's spotless |
| The Bone Hollow | You walk down a dragon's backbone under its ribs, and you fight the thing at the end inside its head |
| The Zukk'ash Hive | They've put all the dirt in heaps, in rows, and every heap's exactly the same size |
| The Keel | The captain's got a bed turned down for whoever's coming to relieve him, and he's kept the lamp lit |
| Windshear Mine | There's a board by the door for days since the last explosion, and a whole crate of noughts under it |
| Thelgen Rock | The foreman's put a fence of spikes across the dig, and they're pointing at his own side |
| The Drowned Pens | There's a number on every pen, and somebody's crossed them out and written names |
| Boulder'gor | He's kept a weapon off everybody he's beaten, and they're racked all the way round the pit |
| Boulderfist Hall | They've sat a stone giant down at the head of the table |
| The Drowned Barrow | The lamps are lit all the way down the stair, and they're still lit under the water |
| Wrackline Hold | They gave her a cave instead of a ship, so she's built the front half of one onto the end of it |
| The Tidewrack | Every bell off every ship it's pulled down is hung up round the edge, and they ring when it moves |
| **DUNGEONS** Khaz Varun | The city went dark in one night with everybody in it, and all their luggage is still piled up against the inside of the door |
| The Emberdeep | Somebody used to run a ferry on the lava, and the bell and the sailings are still up, and the boat's burnt down to the waterline |
| Mazthoril | Every fire stand upstairs is empty, because they've carried every fire in the mountain down to the frozen eggs, and none of it's working |
| Darkwhisper Gorge | There's a chair in front of every crack in the wall, and downstairs there are five doors one behind the other, all broken from the far side |
| The Royal Hive | The Hive-Mother's kept every shell she's ever grown out of, lined up along the back wall from the littlest to the last |
| The Eldest Sequoia | The goblins have sold the tree already, room by room, and the roc's nest at the top has a pay cart in it and somebody's boat |
| Vorgrun Hall: The Upper Hall | There's a giant kneeling at every pillar the whole length of the hall, and one of them's got up |
| Vorgrun Hall: The Frozen Deep | Four chains as thick as you are run across the floor and straight through the rock to him |
| The Drowned Palace | Dinner's laid the whole length of the hall, and the sea's come up through the middle of it |
| The Queen's Vault | There's ten thousand years of presents heaped round an empty throne, and a chair in front of every mirror |
| Uldaman | The troggs have copied the dwarves' camp, tents in a row and a map table, and they've no idea what any of it's for |
| Uldaman: The Hall of Records | The shelves are full from one end of the hall to the other, and they've got the next one ready |
| Hearthglen | There's a Scarlet banner outside every house in town but one, and that one's been burned down |
| Hearthglen: Mardenholde Keep | The general's sleeping on a camp bed behind her own throne, because he's got her rooms |
| The Spire's Root | There's a vault with all the old thrones in it, five of them, each one bigger than the last |
| The Spire's Root: The Brace Halls | You look down the shaft in the middle of the floor and there's sky |
| The Spire's Root: The Anchor Heart | You walk out over nothing on a bridge, and the thing at the far end's what's holding the city up |
| Jaedenar | They've got Grimbark chained up in the grove, and every little tree round him's got a little chain on as well |
| The Drowned Fleet | Eight ships lying across each other with planks between them, and somebody's scratched a tally on every deck. There's a new one started by the way in |
| The Tide-Spire | The naga built a barricade round the middle of their own outpost, and all the spikes are pointing in |
| The Coral Throne | The prince has got a throne in the room before hers, and it's the same as hers, only littler |
| The Black Chimneys | The expedition's air pump's still going, and the line off it runs over the edge and into the fire |
| The Drowned Lantern | The lamplighter's still on his round: every lamp behind him's lit, and every one in front of him's dark |
| The Hollow Below: The Ancient Burial Grounds | The whole floor's the inside of one kodo the size of a town. You walk up its spine, the side rooms are down its ribs, and one of its eyes is still lit |
| The Hollow Below: The Hidden Depths | The kodo's hoofprints go down to the lake and into it, and there aren't any coming out |
| The Hollow Below: The Forgotten Sanctuary | There's a chain with links as big as a horse running through every hall in the city, and they all go to the same pit |
| The Eighth Ring | Somebody's washing is still out, strung between two halves of the ring with nothing but sky under it |
| The Ascendant Spire: The Halls of Ascent | Every cage in the Inquisitorium's turned to face the one chair |
| The Ascendant Spire: The Command Spire | There are two seats in the Sanctum, and the Exarch isn't sitting in the big one |
| The Exclusion Zone: The Wheel's Shadow | It's the wheel, whole, lying flat in black water, and you walk round it. A quarter of the rim's broken off and gone under |
| The Exclusion Zone: The Reactor Hall | Three volunteers' packs are set down in a row at the edge of the Bubbler Pools, and nobody came back for them |
| The Exclusion Zone: The Foot | It's a foot, toes and all, out in the middle of the melt |
| Scarlet Monastery: Graveyard | There's an empty grave in the front row with the headstone already up |
| Scarlet Monastery: Library | There's a pyre stacked and ready in the middle of the library, with the scrolls crated up round it |
| Scarlet Monastery: Armory | Every training dummy in the yard's wearing the Crusade's own tabard |
| Scarlet Monastery: Cathedral | There are two tombs either side of the altar, both empty and both already carved |
| Stratholme | Everything on Market Row's burned but the Postmaster's, and his post's stacked and ready to go |
| Stratholme: Service Entrance | There's a queue of meat wagons nose to tail down the whole of the Gauntlet |
| Stratholme: Slaughter Square | The Baron keeps a stall for his horse, with fresh hay in it |
| The Den | There's a sword in a stone on an island in the middle of the lake, and you can't get to it |
| Night Web's Hollow | The whole cave's one web, and the threads are what you're walking on |
| Scourge Cave | The cult aren't digging the bones up. There's scaffolding and winches all the way down the ribs, because they're wiring them back together |
| Serena's Hollow | There's a whole wagon up on the top ledge, and nobody's worked out how the harpies carried it |
| Azurelode Mine | The pump's still running, and it's been pumping the water in |
| Drywhisker Deeps | There's a ring of candles round one bigger candle, and the kobolds bow to it |
| The Survivors' Cave | There are five of them, and a lot more chairs than that round the fire |
| The Venture Co. Mine | The iron door at the end's barred from this side, and somebody's put a chair in front of it |
| **RAIDS** Gallery Zero | The whole last shift is stood on the stair in a line, grown into the crystal, queueing for a door. And the door's stood by itself in the middle of the floor, and you can walk all the way round it |
| The Sunless Call: The Rim | There are five boats still going round in the whirlpool, one behind the other, and each one's lower down than the last |
| The Sunless Call: The Descent | You walk down through two wrecks stuck in the wall, and the bottom of it's an open hand, and you fight the thing in the palm |
| The Sunless Call: The Floor | It's a crown from above, with five points, and there's a statue of their god in the points and they've smashed the ones they got wrong |
| The Sunless Call: The Hush | Every lamp down the causeway's out, and there's one still lit, right at the back, behind him |
| The Underforge of the First House | The seal was a shield. Somebody laid it over the hole, and you can walk out on what's left of it with nothing underneath |
| The Underforge: The Thanes' Watch | It's a hammer from above, and the tables are laid for the whole watch, and there's nobody left to sit down but the one on the gate |
| The Underforge: The Foundry | It's an anvil, and there's a row of frames down the line for the same lancer, and he's stood at the end of it, finished |
| The Underforge: The Storm Heart | There's a chair pulled up to the Engine and a book open next to it. Somebody used to come and sit with it |
| Maraudon, the mouth and all three wings | Were round caves on thin tunnels, three times over. The Wicked Grotto is now the satyrs' court with a wedding laid out in the pens where every guest is a thorn bush; Foulspore is a lake of poison you cross on mushroom caps; Earth Song Falls is one great cavern round a lake under three falls, with the only flowers in Maraudon where Theradras keeps Zaetar. Packs stand clear of the bosses. Two grounds made from the game's own art (`tools/draw_foulspore_ground.py`) |
| The Thunderwell | One live wire is set into the floor from the cages at the door, through every hall, to the storm in the well. Coils in vats, the rail, the Kharad's stone round the pit |
| The Oubliette, both floors | The gaol is built round the drop, with cages hung over it and every cell looking at it. Below, you come out under the same hole, on a hill of everything that was thrown in |
| The Marrow Shaft | The island's heart is one huge lit crystal with bites out of it. A mill, egg halls, the ward-post half swallowed |
| The Meridian Athenaeum, both floors | The observatory's floor is the night sky, the library's a grid of shelves you walk between; below, the great lens set in the floor, looking down |
| The Admiralty Yards, both wings | The slips are open to the sky with a hull hung in each, and the loft has the hulls chalked on the floor full size and then a tree. The Flagship is a whole ship over open cloud |
| The Founders' Deep | One great cross, a founder's statue standing guard over each tomb down the nave, and the tombs at the dig's end open |
| The Gravity Foundry, both floors | The pour runs orange down one hall, into the assembly pit, and out the other side blue. Below, a gantry over cloud, pits with things floating in them, and the warship in her slip |
| The Lapidary | The halls are the shapes of the stones cut in them (an emerald cut, a pear, a baguette and a brilliant), with the facets lit across the floor |
| The Rotroot Deeps | The floor goes as you go down: a stone hall, a cavern with holes in it, roots over a lake, and Xavras on the only island |
| The Sundered Bastion, both wings | The keep's torn in half with sky in the gap, and the carpet carries on eight paces to one side. Below, half the piers stand over open air |
| The Black Ordu, both floors | One trampled track runs through the camp and down a hole, every hoofprint going the same way. The kiln has a lava river through it, armour piled on one side and eggshell on the other |
| Scholomance, both floors | A third bigger. A viewing room of empty chairs faces the bone pit, and the great hall's a classroom with something still at every desk. Kyle's own Scholomance stone. Its doors moved, and the Lecturer's in the south lecture room her lore says she's in |
| Thunder Axe Fortress | The map is the axe: the gate and yard are the haft, the hall's the eye, the kennels and the moonwell are the blades |
| The Broodspiral | The hive's a honeycomb you walk the walls of, with the honey run down through the floor and still lit |
| Wailing Caverns | One river the whole way, and the further in you go the more flowers there are, until you're standing in Naralex's dream |
| Ragefire Chasm | You walk beside the chasm it's named for, burning all the way down, and cross it to reach the shadow under the city |
| Blackfathom Deeps | A temple's processional way, pillar by pillar, over black water with nothing under it |
| Razorfen Kraul | The whole place is inside one bramble, and the paths are where the thorns let you through |
| Grom's Rest | You go in along the inside of a fallen tree with fel fire burning underneath it |
| Plague Depths | Four vats, four colours, one to a wing. In the last room all four have been poured into the one floor |
| Shadowfang Keep | A real castle with mist round it, and you walk the tops of the walls in the moonlight |
| Stromgarde Keep | The city's gone back to meadow, with one muddy track worn through the walls by everyone still fighting over it |
| Durnholde Keep | The moat's still full, so the only ways in are the two places the wall's come down |
| Dun Garok | A trench of coals runs down the hall and the thanes are sat in their chairs either side |
| Ambermill Tower | Every floor's split down the middle, Dalaran's flagstones on one side and the Forsaken's rot on the other |
| Shadowpine Altar | The moon's cut into the floor three times, a crescent, a half and a full one, and you're going deeper as it fills |
| Widow's Lair | The floor's a web. The dark between the threads is where the floor isn't |
| The Hanging Deep | Roots over open cloud, and nothing else to stand on |
| Burning Blade Coven | A star with a pool of fel in the middle. They've been practising: there's a row of chalk circles in the hall, and the last one's got a chair in it. That's what they've managed to summon so far |
| Dustwind Cave | It's the shape of the thing that dug it, claws and all, and Gorge lives between the claws. There's a skin in the hall the size of a cart, split down the back |
| Thunder Ridge | One bolt of lightning from the door to the top, fused into the rock. The Broodmother's built her nest round an iron rod, and the eggs hatch when it's struck |
| Tiragarde Keep | A storm put a ship through the wall of the great hall, and they've left her there and moved the captain's desk in beside her |
| Skull Rock | It's called that for what it looks like from above. You go in at the teeth, and its eyes are lit |
| Drygulch Ravine | A feather. There's a stolen bell on every corner, and the harpies know where you are by which one rings |
| Scarlet Crypt | A cross. There are eleven stone hands in the reliquary, and all the labels say they're the same saint's |
| Sunken Temple Grotto | Six arms round a drowned hall. There's a ring of statues round the middle, and every one of them has its back to it |
| Zalazane's Hollow | He dug it in the shape of a doll, with the pins still in. You come in along the string |
| Howling Barrows | It howls because it's a horn. The whole barrow's one, mouthpiece to bell, and the wind's blowing it |
| Moonwell Hollow | A flower with five petals round the silver, and each petal's further gone than the last. One of them's still fine |
| Boulder Lode Mine | They dug it in the shape of a pickaxe. Delvik's fenced off his own claim in the middle of it and planted a garden |
| Rotvine Hollow | It's a heart, roots for veins and all, and it's what pumps the bad water down the hill |
| Veilfall Cave | A splash, with every drop of it a room, and the spray off the pool goes up and doesn't come down |
| The Drowned Shrine | The wall-tops you're walking on make a face. Down in the eyes there are rooms, and somebody's table's still laid |
| The Drownbell | The cave's a bell on its side, and the diving bell's where the clapper would be |
| The Dry Deep | There's a ship down there, upright, at the bottom of a desert. Under each hole there's a heap of whatever's fallen in |
| The Undercrust | The crust's that thin the light comes through where people have trodden, so there's a line of bootprints going over your head and you can follow it from one way in to the other |
| The Hollow Geode | Six sides inside six sides. One face in the core's grown flat as a mirror, and your reflection's a bit late |
| The Weeping Ice | It's an eye, and it's crying. There's somebody frozen in the middle of it with a lantern, and the lantern's lit |
| The Drowning Floor | Twelve pillars in a ring, one for every month, and a rowing boat tied up in the middle of a dry floor on a very long rope |
| The Frostward Descent | A snowflake at the top of it and a cut stone at the bottom. The Cartographer's scratched the map of it on the floor, and his goes on further than the cave does |

## After every batch
`tools/build_recruit_quests.py` and `tools/build_unmapped_clips.py`, because recruits' scenes and the Unmapped's stretches are placed on
these maps. `tools/qa_cave_spots.py` says whether any were left behind (it's in the push check).

## Next
Nothing. Every dungeon and cave in the game has been looked at and every weak one's been rebuilt (23 Dec 2026). The last twenty-two are in
`tools/handbuilt_first_caves.py` and `tools/handbuilt_deep_caves.py`, and the scripts they replaced are gone. New ones are built to
`docs/place_standard.md`.
