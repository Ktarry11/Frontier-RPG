# Mythic 1

Kyle, 24 Dec 2026: "Mythic 1 are ilvl 73. For Dungeons a mix of affixes, new abilities, obviously some numbers etc....but new dungeon wings....so...a door opens, a rockslide clears, a hole opens up", and
"we need a mythic currency similar to the heroic ones that let's people buy mythic gear".

## What it is
A mythic run is a heroic run with more on top, so everything that asks `world/heroic.active()` is right without knowing about it. `world/mythic.py` holds the rest.

| | Heroic | Mythic 1 |
|---|---|---|
| Where | every dungeon | sixty-four: Ragefire Chasm, Wailing Caverns, Blackfathom Deeps, Shadowfang Keep, the Scarlet Cathedral, Uldaman, the Meridian Athenaeum, the Gravity Foundry; then Razorfen Kraul, Durnholde Keep, the Thunderwell, Thunder Axe Fortress, Scholomance, the Eighth Ring, the King's Second Funeral, the Pumphouse; then Stromgarde Keep, the Widow's Lair, the Plume's Throat, the Black Ordu, Stratholme (the Scarlet side), Ambermill Tower, Vorgrun Hall's Frozen Deep, Maraudon's Earth Song Falls; then the Lapidary, the Dead Letter Office, the Eldest Sequoia, the Foundations, the Scarlet Library, the Oubliette, Dire Maul's Capital Gardens, Khaz Varun; then the Drover's Boot, the Scarlet Armory, the Slipways, Maraudon's Wicked Grotto, the Cabinet of Stars, the Mother Vein, the Exclusion Zone, Hearthglen; then the House That Stayed, the Office of Tomorrow's Weather, the Clutch, Jaedenar, the Marrow Shaft, Stratholme (the Service Entrance), Grom's Rest, the First Cup; then the Sleeping Cat, the Dandelion, the Big One, Gurbashi Arena, the Bloodsail Raider, Mazthoril, Darkwhisper Gorge, the Scarlet Graveyard; then Jintha'Alor, the Stair Under the Stair, the Dipping House, the Last Lamp, the Hall of Sorting, the Royal Hive, the Founders' Deep, Tin Tamat |
| Opens | level 60 | once the account's beaten that dungeon's last boss on heroic (the one with its heroic-only item) |
| How often | once a market day | once a market day, counted apart from the heroic |
| Bosses drop | item level 66 to 69, blue | item level 73, all epic, and the card says **Mythic** in bold green |
| Trash and side chests | 63 | 70 |
| Money | 5 Frontier Marks a boss | 5 Frontier Crowns a boss, and the Marks |
| Bosses | their heroic fight | the same with one new ability each, and two more in the wing |
| Affixes | none | three, the same on every mythic until the next market day |

A mythic kill counts as a heroic one for quests, achievements and Storied chapters.

## The wings
Each opens off the old map by a door that's there on every run and shut on all but this one. Each is drawn as the shape of what it is (`tools/handbuilt_mythic_wings.py`).

| Dungeon | What opens | The wing | Its two bosses |
|---|---|---|---|
| Ragefire Chasm | a rockslide's been pushed out from the other side | The Drained Lake, a lake of fire that's been let out like a bath | Old Scald, Who Kept It Warm; What Was Asleep on the Bottom |
| Wailing Caverns | the roots let go | The Waking Side, an open eye where everybody's having the day that they dreamt | The Thousandth Sheep; The Dream With Nobody In It |
| Shadowfang Keep | the cellar door | The Howling Cellar, a bottle on its side with a table laid for thirteen | The Cellarman, Who Only Sniffs; The Thirteenth Guest |
| Blackfathom Deeps | the water goes out of a stair | The Dry Side, five aisles that meet at a well | The Last of the Tide; The One Holding Its Breath |
| The Meridian Athenaeum | a bookcase swings | Late Returns, an open book | Miss Ondine Fell, the Late Desk; The Longest Overdue |
| The Scarlet Cathedral | the little door behind the altar | The Confessional, a keyhole | The Father Who Heard It All; Everything You Ever Said in There |
| Uldaman | a Titan door with no handle | The Empty Cell, a ring of guards round nobody | The Warden of an Empty Room; The Escapee, Back for Its Blanket |
| The Gravity Foundry | a hatch in the ceiling | The Upside Floor, everything that's ever been dropped | The Hauler That Let Go; Inspector Vauss, Still Falling |
| Razorfen Kraul | the thorns pull back | The Listening Ear | Old Wax, Who Blocks the Way; What the Boar God Heard |
| Durnholde Keep | a way under the fighting pit | The Betting Floor, terraces round a ring that's still in use | The Bookmaker, Taking All Bets; The Undefeated |
| The Thunderwell | up, to where the weather's kept while it's small | The Storm Nursery | Matron Volta, Who Raises Them; The Runt of the Storm |
| Thunder Axe Fortress | the ground under the name | The Axe, haft and head | The Stone That Does the Edge; The Axe That Was Here First |
| Scholomance | the door that says no pupils | The Staff Room, an apple | The Supply Teacher; The Inspector of Schools |
| The Eighth Ring | the drawing of the next one | The Ninth Ring, not built yet | The Draughtsman's First Mistake; The Ring Nobody Built |
| The King's Second Funeral | an open grave with no name on | The Third Funeral, an hourglass, and it's yours | The Undertaker, Measuring You; Your Own Good Self |
| The Pumphouse | the hatch on the tank that nobody opens | Tank Nine | The Last Man Sent to Look; Nine, Up to the Brim |
| Stromgarde Keep | a barred gate, and somebody saying "Halt" | The Raised Hand | The Garrison of One; The Hand That Held |
| The Widow's Lair | a silk curtain | The Wedding, a ring with a stone in it | The Best Man, Who's Next; The First Husband |
| The Plume's Throat | the rock pops | The Hiccup, five bubbles and each one's bigger | Old Reliable, Who's Late; The Next Eruption |
| The Black Ordu | a burnt gate, kicked down from the inside | The Burned Herd, a horseshoe | The Grey Mare, Still Smoking; The One They Were All Following |
| Stratholme | the shop door | The Toy Shop, a jack-in-the-box | The Doll Nobody Collected; The Toymaker's Masterpiece |
| Ambermill Tower | the hat falls off the shelf | The Hat | The Archmage's Familiar; What Was Reaching Back |
| Vorgrun Hall: The Frozen Deep | a small door, for giants | The First Snowflake | The Snowman, Nine Thousand Years Old; The First Winter |
| Maraudon: Earth Song Falls | a slab with a hand-print on it | The Broken Heart, in two halves | The Flower That Grew Anyway; Grief, Wearing Her Face |
| The Lapidary | the wall splits along the grain | The Flawed Stone, the side of a cut gem with a crack in it | The Apprentice's First Cut; The Flaw, Which Spread |
| The Dead Letter Office | the slot in the wall is big enough now | Return to Sender, a sealed envelope | The Man Who Licks the Stamps; The Letter You Didn't Send |
| The Eldest Sequoia | a knot falls out | The Acorn | The Squirrel, Who's Forgotten Where; The Tree It Would've Been |
| The Foundations | a watertight door | The Other Light, a lighthouse that points down | The Keeper of the Other Light; What It Was a Signal For |
| Scarlet Monastery: Library | a grille with its lock off | The Banned Shelf, a padlock undone | The Censor; The Book That Reads You |
| The Oubliette | a door you'd forgotten | The Tip of the Tongue, a question mark | The One Whose Name You've Lost; The Word for It |
| Dire Maul: The Capital Gardens | a gap in the hedge | The Topiary, a swan | The Gardener, Who Kept Clipping; What the Garden Wanted to Be |
| Khaz Varun | the back wall of the mountain | The Cradle | The Lullaby, Third Verse; What They Were Singing To |
| The Drover's Boot | a plug of wool | The Other Sock | The Needle, Who Gave Up; The Smell, All Grown Up |
| Scarlet Monastery: Armory | the door to the top shelf | The Empty Helm, a great helm from the front | The Squire, Still Polishing; The Armor That Fits Everybody |
| The Slipways | a plate in the deck | The Anchor That Went Up | The Deckhand on the End of It; The Ship They Never Launched |
| Maraudon: The Wicked Grotto | the end of a barrel | The Last Vintage, a bunch of grapes | The Treader, Purple to the Knees; What the Wine Remembers |
| The Cabinet of Stars | the moon's drawer | The Night Off, a crescent with a star in its arms | The Understudy Moon; The Side That Nobody Sees |
| The Mother Vein | a wall that says 'Don't Knock' | The Other Miner, a pick | The Canary, Still Singing; The One Digging the Other Way |
| The Exclusion Zone | a door that isn't on the plans | The Fourth Reactor, the sign on its own door | The Night Shift, Clocking On; Half a Life |
| Hearthglen | a chapel gate on the latch | The Vigil, a candle | The Verger, Who Snuffs Them; The Light They Left On |
| The House That Stayed | the kettle's been moved off the hob | The Good Kettle | The Hob, On All Winter; The Whistle, Building Up to It |
| The Office of Tomorrow's Weather | somebody's opened one indoors | The Umbrella Stand | The Doorman, Dripping; The Storm They Filed Away |
| The Clutch | the sixth egg | Sunny Side, a frying pan | The Short-Order Cook; What Would Have Been the Fifth |
| Jaedenar | a circle in red | The One They Got Wrong, a summoning star with six points | The Apprentice Who Drew It; The One Who Came Instead |
| The Marrow Shaft | a bone that's been picked clean | The Wishbone | The Gnawer Who Won't Let Go; The Wish, Nearly Yours |
| Stratholme: Service Entrance | a key under the mat | The Latchkey | The Lodger, Home Late; The Landlady of Stratholme |
| Grom's Rest | the hole that the axe made | Where It Landed, an axe in the ground | The One Who Can't Lift It; The Blow That's Still Falling |
| The First Cup | the lip of the cup | The Last Drop, and its ripple | The Toastmaster, Glass Raised; The Last Drop, Hanging On |
| The Sleeping Cat | the tuft that she's been lying on | The Ball of Wool | The Kitten She Was; The Knot, Pulled Tight |
| The Dandelion | a gap in the clover | The Fourth Leaf, a clover | The Ladybird, Counting Them; Your Luck, Running Out |
| The Big One | a line that goes straight down | The Hook | The Angler, Who'll Tell You; The One He Nearly Had |
| Gurbashi Arena | the gate that the winner goes out by | The Winner's Cup | The Pit-Master, Who Buried Them; Every Fight He Ever Won |
| The Bloodsail Raider | the wheelhouse | The Wheel | The Boy Who Went Down With Her; Her First Captain, Still at the Helm |
| Mazthoril | the bottom of the heap | The Crown | The Thief Who Came Back for More; The King Under the Hoard |
| Darkwhisper Gorge | the door with the seals on it | The Keyhole | The Sealwright, Who Left a Gap; What's Been Looking Back |
| Scarlet Monastery: Graveyard | the last grave | The Spade | The Sexton, Working Nights; The One They Buried Too Soon |

## Affixes
One from each of three lists, picked by the market day's number (`affixes_of`), so everybody's are the same. They're the Unmapped's own (`world/unmapped/affixes.py`) and run on its rule. The
dungeon door, the Atlas and the top of the map all say which ones are on.

## New abilities
`combat/encounters/mythic_twists.py`: one a boss, 284 of them, each asking for something that the boss's own fight doesn't. It runs beside the old script.

## The shelf
The Frontier Quartermasters have a third line, Mythic, that takes Frontier Crowns: every drop of every mythic boss, as it drops. A chest's 50 Crowns, a ring's 30, a trinket's 60, a two-hander's 100. A full
run pays 40 to 70. What's bought is bound, and Crowns can't be sold.

## Numbers
`data/balance/monster_difficulty.json` "mythic" is on top of heroic. `tools/sim_mythic.py` fits each boss to a careful party in item level 69 with buffs and consumables, under a different day's affixes each fight: about
seven in ten for an ordinary boss, a bit over half for a wing's last.

## Adding a dungeon
The first boss stands in the only way through (`tools/qa_mythic.py` checks that you can't walk round it). A boss whose ordinary blows aren't physical goes through every tank's armour, so give the last one of a wing
physical blows and keep the magic for its mechanics.
1. A wing in `tools/handbuilt_mythic_wings.py` (the door in `OUTSIDE` needs three tiles of wall above it), and its people in `tools/mythic_wings_data.py`.
2. A row in `world/mythic.WINGS` and the map's name in `world/zone_classification.DUNGEONS`.
3. Scripts for the two bosses, and a twist for every old one.
4. `tools/build_mythic.py`, then `tools/spread_boss_loot.py --write` and `tools/vary_clones.py --write`, bake, `tools/sim_mythic.py --wings` and `--old`, `tools/build_atlas_abilities.py`, three Storied rows, `tools/bake_zone_maps.py`, `tools/qa_mythic.py`.
