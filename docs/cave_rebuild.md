# Rebuilding the old dungeons and caves

Kyle, 22 Dec 2026: "the most use of your time on your own could be revamping old Dungeons and caves. Like all of them
throughout the game." "make them more unique or beautiful etc. Make them memorable when possible. Eventually go through each
one." "keep in mind movement when possible. That's why I don't like tight spirals." "Dungeons can be multiple levels / floors too."

## How it's done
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

## Next
The rest of Caelora's caves (the Crownlands, Rootdark, the White Expanse, the Shardcut, the Coffer Ring), then
Winterspring's. After the caves, the dungeons by the same list: Khaz Varun, the
Emberdeep, Mazthoril's Deep Lair, the Eldest's Crown, the Royal Hive, Vorgrun Hall.
