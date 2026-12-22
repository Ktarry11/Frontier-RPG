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

## Next
The rest of Caelora's caves (the Stormbelt, the Shattered Reaches, Stonefallen, the Tilting Fields, the Crownlands, Rootdark), then
Deadwind's, Dawnhaven's, the Searing Gorge's, Winterspring's and Desolace's. After the caves, the dungeons by the same list: Khaz Varun,
the Emberdeep, Mazthoril's Deep Lair, the Eldest's Crown, the Royal Hive, Vorgrun Hall.
