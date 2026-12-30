# The Eighteen Thrones, the large T2 raid

The big one. Thirteen bosses, five maps, twenty-five kinds of trash. Item level 89 on Normal (92 off the last boss), and three more a difficulty after that. The door's in Kongsfall, and it's shut with the rest of Thunvald.

**The way in** is built up across the whole continent (Kyle: "Big raid needs to be built up across continent"): fifteen of the countries have a king's stone quest, and The Whole of It asks for all fifteen.

| Map | What it is | Bosses |
|---|---|---|
| The Eighteen Thrones | The hall. Each of the four doors along the bottom goes to one of the others | Vemund |
| The Low Thrones | Water, marsh and barley | Sigvat; Sverker; Arnbjorn; Roald |
| The High Thrones | A wood, a storm and a pass | Eirvind; Hrodgar; Thorkel |
| The Lit Thrones | A forge, a street of lamps and a great chain | Haldan; Aurvald; Vardulf |
| The Last Throne | | Nobody's King; the Oath of Eighteen |

Once Vemund's down you can take the Low, High and Lit Thrones in any order, and the last door needs all three.

## What makes each boss different
| Boss | What the fight's about | The turn in it |
|---|---|---|
| Vemund the Marble King | Plates of marble, and it takes a lot of different people to knock them off | At 65% and 30% two kingsmen step down, and he's guarded until they're dealt with |
| Sigvat, the Drowned King | The water's coming up. Break the sluice | From 60% his crew stand on it |
| Sverker, the Weeping King | Somebody's always crying, and a heal passes it on. Bracing wrings you out | Below 33% it all comes out at once |
| Arnbjorn, the Mire King | Three lights, and one of them's kind | From 65% hands come up. Below 30% you're sinking |
| Roald, the Harvest King | Every helping makes you stronger, and easier to hurt. Too many and you burst | From 66% the sheaves get up. Below 33% he serves every turn |
| Eirvind Hartsblood | He hunts one person at a time, so stand in the way | At 70% and 35% he's off into the trees. Below 35% it's antlers |
| Hrodgar Stormcrown | The lightning hits whoever's hurt him most | From 66% there's thunder after it, and balls of lightning. Below 33% it's two people |
| Thorkel, the Winter King | Nobody can be left behind: he can't stand it if anybody's low | From 66% there's a wind. Below 33% the cold's twice as quick |
| Haldan Emberhand | Whoever's holding the chain gets the hammer, and then you pass it | From 60% there's a damper to watch. Below 25% it's every two turns |
| Aurvald, Light of Lysby | It's too bright, or it's too dark | Below 33% it's twice as quick |
| Vardulf Chainbearer | He's stronger each turn until somebody makes him lose his grip | He can't fall while he's holding on |
| Nobody's King | He uses what the others let go of, one thing at a time | A different one at 75%, 50% and 25% |
| The Oath of Eighteen | You're all on one chain, and you've got to stay level | Below 35% it's coming apart, a promise a turn |

The painting changes with every phase: 40 of them.

## Where everything is
- Fights: `combat/encounters/eighteen_thrones.py`. Creatures, kits and the raid's own entry: `tools/build_eighteen_thrones.py`. Maps: `tools/handbuilt_eighteen_thrones.py`.
- Loot: `tools/build_eighteen_thrones_loot.py`, 141 pieces and the T2 set tokens for heads, chests and legs (`docs/t2_class_sets.md`). There's a mount (the Marble Destrier), an achievement, and a material (Gold From Eighteen Crowns).
- Pictures: `tools/eighteen_thrones_art.py`.
- Numbers: `tools/fit_raids.py --raid eighteen_thrones`, and then `tools/fit_raid_tiers.py --raid eighteen_thrones` for the harder three.
