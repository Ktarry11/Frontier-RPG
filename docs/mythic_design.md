# Mythic 1

Kyle, 24 Dec 2026: "Mythic 1 are ilvl 73. For Dungeons a mix of affixes, new abilities, obviously some numbers etc....but new dungeon wings....so...a door opens, a rockslide clears, a hole opens up", and
"we need a mythic currency similar to the heroic ones that let's people buy mythic gear".

## What it is
A mythic run is a heroic run with more on top, so everything that asks `world/heroic.active()` is right without knowing about it. `world/mythic.py` holds the rest.

| | Heroic | Mythic 1 |
|---|---|---|
| Where | every dungeon | all one hundred and twenty-seven that have a heroic, bar the hidden places, which never get a wing |
| Opens | level 60 | once the account's beaten that dungeon's last boss on heroic (the one with its heroic-only item) |
| How often | once a market day | once a market day, counted apart from the heroic |
| Bosses drop | item level 66 to 69, blue | item level 73 (76 to 94 on a key), all epic, and the card says **Mythic** in bold green |
| Trash and side chests | 63 | 70 |
| Money | 5 Frontier Marks a boss | 5 Frontier Crowns a boss, and the Marks |
| Bosses | their heroic fight | the same with one new ability each, and two more in the wing |
| Affixes | none | three, the same on every mythic until the next market day |

A mythic kill counts as a heroic one for quests, achievements and Storied chapters.

## The wings
Each opens off the old map by a door that's there on every run and shut on all but this one. Each is a place with a reason to be there, and it's got a landmark that you'd spot from across the room (`docs/place_standard.md`). The maps are `tools/handbuilt_mythic_wings.py` and its numbered neighbors. The table's written from the code, so run it again when a wing's added.

| Dungeon | The wing | Its two bosses |
|---|---|---|
| Ragefire Chasm | The Drained Lake | Old Scald, Who Kept It Warm; What Was Asleep on the Bottom |
| Wailing Caverns | The Dreamers' Meadow | The Stag Naralex Dreamed; The Dream With Nobody In It |
| Shadowfang Keep | The Howling Cellar | The Cellarman, Who Only Sniffs; The Thirteenth Guest |
| Blackfathom Deeps | The Dry Side | The Last of the Tide; The One Holding Its Breath |
| The Meridian Athenaeum | Late Returns | Miss Ondine Fell, the Late Desk; The Longest Overdue |
| Scarlet Monastery: Cathedral | The Confessional | The Father Who Heard It All; Everything You Ever Said in There |
| Uldaman | The Empty Cell | The Warden of an Empty Room; The Escapee, Back for Its Blanket |
| The Gravity Foundry | The Upside Floor | The Hauler That Let Go; Inspector Vauss, Still Falling |
| Razorfen Kraul | The God's Hollow | The Stone They Prayed To; What the Boar God Heard |
| Durnholde Keep | The Fighting Pit | The Keeper of the Pit; The Undefeated |
| The Thunderwell | The Breaking Cages | Stormwright Volta; The Storm That Wouldn't Break |
| Thunder Axe Fortress | The Axe Barrow | Keeper of the Edge; The Axe That Was Here First |
| Scholomance | The Examination Hall | The Invigilator; The Last Examiner |
| The Eighth Ring | The Ninth Ring | The Draughtsman's First Mistake; The Ring Nobody Built |
| The King's Second Funeral | The Waiting Crypt | The Undertaker Below; The One in Your Place |
| The Pumphouse | The Ninth Tank | The Last Man Sent to Look; Nine, Up to the Brim |
| Stromgarde Keep | The Held Gate | The Garrison of One; The Stone King of Arathor |
| Widow's Lair | The Husbands' Gallery | The Twelfth Suitor; The First Husband |
| The Plume's Throat | The Rising Chamber | The Geyser Under the Ridge; The Next Eruption |
| The Black Ordu | The Burned Herd | The Grey Mare, Still Smoking; The One They Were All Following |
| Stratholme | The Toymaker's Workshop | The Doll Nobody Collected; The Toymaker's Masterpiece |
| Ambermill Tower | The Sealed Study | The Archmage's Familiar; What Was Reaching Back |
| Vorgrun Hall: The Frozen Deep | Where Winter Started | The Watcher in the Snow; The First Winter |
| Maraudon: Earth Song Falls | Zaetar's Grave | The Flower That Grew Anyway; Grief, Wearing Her Face |
| The Lapidary | The Eleventh Hall | The Apprentice's Work; The Flaw in the Great Stone |
| The Dead Letter Office | The Unsent Room | The Night Sorter; The Letter You Didn't Send |
| The Eldest Sequoia | The Heartwood Hollow | The Hollow's Owl; The Tree It Would've Been |
| The Foundations | The Other Light | The Keeper of the Other Light; What It Was a Signal For |
| Scarlet Monastery: Library | The Sealed Stacks | The Censor; The Book That Reads You |
| The Oubliette | The Unnamed Cells | The One Whose Name They Took; What Kept the Names |
| Dire Maul: The Capital Gardens | The Overgrown Terrace | The Gardener, Who Kept Clipping; What the Garden Wanted to Be |
| Khaz Varun, the Black Hollow | The Singers' Hollow | The Last of the Singing; What They Were Singing To |
| The Drover's Rest | The Blind Canyon | The Last Dog He Had; What Was Calling Like a Calf |
| Scarlet Monastery: Armory | The Relic Vault | The Squire of the Vault; The Armor That Wears Them |
| The Admiralty Yards: The Slipways | The Condemned Slip | The Shipwright Who Struck Her Off; The Ship They Never Launched |
| Maraudon: The Wicked Grotto | The Satyr Cellars | The Keeper of the Cellar; What the Wine Remembers |
| The Cabinet of Stars | The Dark Room | The Star That Went Wrong; The Side That Nobody Sees |
| The Mother Vein | The Far Workings | The Canary, Still Singing; The One Digging the Other Way |
| The Exclusion Zone | The Fourth Reactor | The Night Shift, Clocking On; Half a Life |
| Hearthglen | The Vigil | The Verger, Who Snuffs Them; The Light They Left On |
| The House That Stayed | The Root Cellar | The Fire She Left Lit; What's Come Up Under the House |
| The Weather House | The Storm Vault | The Keeper of the Vault; The Storm They Locked Up |
| The Clutch | Where They Fell | The Egg-Eater; What Would Have Been the Fifth |
| Jaedenar | The One They Got Wrong | The Apprentice Who Drew It; The One Who Came Instead |
| The Marrow Shaft | The Old Bones | The Eldest of the Gnawers; The Light in the Marrow |
| Stratholme: Service Entrance | The Carters' Rest | The Lodger on the Stair; The Landlady of Stratholme |
| Grom's Rest | The Deep Cut | The Pilgrim Who Stayed; The Blow That's Still Falling |
| The First Spring | The Dry Font | The Last Priest of the Pouring; The Thirst Under the Hill |
| The Great Cat's Den | Behind the Wall | The Wildcat in the Wall; The Rat King, Tied by the Tails |
| The Unanswered | The First Lamp | The Lamplighter Who Went Down; The First Thing Anybody Wanted |
| The Big One | The Drowned Fleet | The Wrecker With the Lamp; What the Fleet Was Running From |
| Gurbashi Arena | The Champions' Vault | The Pit-Master, Who Buried Them; Every Fight He Ever Won |
| The Bloodsail Raider | The Flooded Hold | The Boy Who Went Down With Her; Her First Captain, Still at the Helm |
| Mazthoril | The Buried Court | The Thief Who Came Back for More; The King Under the Hoard |
| Darkwhisper Gorge | The Far Side | The Sealwright, Who Left a Gap; What's Been Looking Back |
| Scarlet Monastery: Graveyard | The Fever Pit | The Sexton, Working Nights; The One They Buried Too Soon |
| Jintha'Alor | Above the Last Step | Tazul, Who Kept On Climbing; The Wind at the Top of It |
| The Stair Under the Stair | The White Roost | The Bird That Came Back for It; The Long Way Down |
| The Dipping House | The Chapel of Stubs | Sister Wane, Who Reads the Names; The Dark Between the Candles |
| The Last Lamp | The Lower Store | Orrin's Apprentice, Still Looking; The Watch-Book of the Last Night |
| The Hall of Sorting | The Struck Gallery | Everything That Was Crossed Out; The Word That Was Never Put Down |
| The Royal Hive | The Nursery | The Governess; The Princess, Ever So Pleased to Meet You |
| The Founders' Deep | The Eighth Tomb | The Notary, Witnessing; The Eighth Founder |
| Tin Tamat | The Caravanserai | The Caravan Master, Waiting for Morning; The Dune That Came Down |
| Sunken Grotto of the Deep | The Low-Tide Stair | Sesska, Who Reads the Tide; What the Shrine Was Facing |
| The Hanging Deep | The Granary of Veyl | Alderman Pell, Who Barred the Door; The Four Hundred |
| The Lamplit House | The Empty Chair | Mistress Aluneth, Dinner for Nine; The Guest in the Ninth Chair |
| The Broodspiral | The Bottom of the Dig | The Digger That Got There; What Knocked From the Other Side |
| Shadowpine Altar | The Asking Room | The Clerk of the Thirteenth Seat; What the Circle Asked For |
| Plague Depths | The Volunteers' Ward | Matron Vail, on Her Rounds; The Volunteer in Bed Forty |
| Vorgrun Hall: The Upper Hall | The Kings' Row | Ingrith, Who Held the Row; King Halvard, Who Stopped the Song |
| The Deep Bloom | The Room It Got Right | The Under-Librarian It Grew; Somebody It Remembered |
| The Sundered Bastion: The Keep | The Signal Loft | Signalman Peder Lunt; Every Answer They Never Got |
| The Sundered Bastion: The Footings | The Ninth Pier | Foreman Idris Cole, Nine Short; The Weight of the Wall |
| The Lashings | The Tenth Hull | The Diver They Didn't Pull Up; Tomas Rake, Cut Loose |
| The Admiralty Yards: The Flagship | The Keel Bay | Master Shipwright Tobias Anvil; The Limb They Laid Her On |
| Maraudon: Foulspore Cavern | The Bitter Spring | Khur, Who Carried the Water; What Fell In the Spring |
| The Galleon's Weather Deck | The Prisoners' Deck | Doctor Emmeline Voight, Below; Captain Matthias Oram, Nineteen Years |
| The Emberdeep | The Far Landing | The Ferryman of the Lake; Who the Boat Was For |
| The Rotroot Deeps | The Clean Den | Den-Mother Ursha, Sweeping Up; The Root That Was Kind to Her |
| Dire Maul: The Gordok Commons | The Hall of Beaten Kings | Grub, Who Counts the Kings; Gordok, the First One |
| Dire Maul: The Warpwood Quarter | The Locked Garden | Under-Gardener Pellas, Ten Thousand Springs; The Rose She Named After Herself |
| The Barrow Dens | Underneath | Aelthir, Who Lay Down First; Who They Were Talking To |
| The Empty Glade | The House With a Light On | Bramble, a Very Good Dog; The Girl Who Waved |
| The Drowned Palace | The Handmaidens' Gallery | Chamber-Guard Veloran, Faithful; Azenda, First Lady of the Bath |
| Dire Maul: The Evening Before | The Morning After | Old Corvaren, Putting Out the Lamps; The Morning That Came |
| The Ascendant Spire | The General's Rooms | Colonel-Adjutant Iven Marr; The Armor She Left Standing |
| The Black Chimneys | Survey Camp Nine | Leota, Who Kept the Stove Lit; The Voice on the Line |
| The Coral Throne | The Oldest Street | Overseer Szalith, Who Found the Street; The Sentinel Nobody Chained |
| The Drowned Fleet | The Grand Saloon | Mister Aldous Hale, Purser; Everyone From Below |
| The Drowned Lantern | The House of the Nine | Usher Meloue, Who Took Them Their Supper; The Ninth Lamp, Still Gold |
| The Drowned Moon | The Gift House | Novice Aelyra, Who Learned Its Name; The Moon in the Water, as It Was |
| The Festival House | The Orangery | Mistress Oriane, With All the Keys; Lord Ilmaren, Who Gave the Party |
| The Hive's Throat | The Shut Gallery | Waxer Tzik, Who Seals the Cracks; The Scream |
| The Hollow Below: The Ancient Burial Grounds | The White Pasture | Old Hashka, Who Followed the Herd; The First Mother of the Herd |
| The Hour That Stuck | The Slipway | Coxswain Joss Tull; The Ninth Wave |
| The Makers' Yard | The Clay Pit | The Digger, Who Wasn't Called In; The Rest of the Clay |
| The Ninth Generation | The Museum | Curator Yazreth, Do Not Touch; The Last Soldier, Under Glass |
| The Old Drag | The River Gate | Warden Grekka, Both Hands on the Wheel; The River, Leaning on the Door |
| The Spire's Root | The Founders' Table | Paymaster Orsine Kelt; Old Bramwold, Who Laid the Table |
| The Eighty-Eighth (+1) | The Other Way Round | The Man Who Turned Round; The Road, Coming the Other Way |
| The Vat House (+1) | The Fulling Room | The Fuller, Who Gets Everything Clean; Plain Linen |
| Full Fathom Five (+1) | The Sea-Change | The Whirl, Let Go; Something Rich and Strange |
| The Warmworks (+1) | The Hold | The Flake That Didn't Land; The Quiet Before the Knock |
| The Long Evening | The Cold Shelves | The Week Nobody Went Out; The Two Hundred and Six |
| The Well of Embers (+1) | The Other Noon | Your Own Two Feet; The Sun, From Behind |
| The Long Bone (+1) | The Dream | The Hand That's Still Holding On; What He's Dreaming About |
| Evensong (+1) | The Stair | The Very Bottom Step; The Last Step but One |
| The Crown (+1) | The Next One Along | The Gardener's Shadow; The Seed, Which Has Its Own Ideas |
| The Cut | The Slow Room | The Runner, Nearly There; What the Salt Has Kept |
| The Tide-Spire | The Harbor Book | Scribe Vezhari, Who Can Read Some of It; The Harbormaster |
| The Upturned Keel (+6) | The Crow's Nest | The Lookout, Who's Still Shouting; What He Was Shouting About |
| The Hollow Reeve (+6) | The Right-Hand Pocket | The Lint, Three Hundred Years of It; The Letter He Was Meant to Carry |
| The Tithe Barn (+6) | The Tenth Part | The Tithe-Man, One in Ten; Everybody's Tenth |
| The Ninth Mill (+6) | The Old Pair | The Dresser, Who Can't Get It Flat; The Old Pair, Still Grinding |
| The Night Hall (+6) | The Outside of the Door | The One Who Knocks; The Door That's Never Been Opened |
| The Long Barrow (+6) | The First Grave | The Dog Who Dug It; The First One They Ever Put In |
| The Long Feast (+6) | Under the Table | The Hound Who's Had All of Them; What's Been Holding On to Their Ankles |
| The Rain-Wives' Hall (+6) | The Bowls | The Bowl That Was Never Emptied; The Rain She Asked For |
| The Losers' Hall (+6) | The Winners' Room | The Man Who Does the Cups; Everybody Who Was Ever Right |
| Behind the Face (+6) | The Back of His Mind | The Name That He Nearly Had; What He Came In Here For |
| The Jar House (+6) | Inside the Big One | The Cork; The Bolt That Was Too Good to Use |
| The Sunk Muster (+6) | The Kit Store | The Quartermaster, Who's Got Your Size; The Army That Never Turned Up |
| The Linkworks (+6) | The Pattern Floor | The Pattern-Maker, Who Only Did Small Ones; The Link That Cracked |
| The Unlit (+6) | What It's Dreaming About | The Sheep It's Been Counting; The Summer It Dreams About |
| The Last Hut (+6) | The Wardens' Room | The Warden Who Kept One; The Drawing That Finished Itself |
| Under the Dropped Stitch (+6) | The Wool Basket | The Cat Who Got At It; The Ball of Wool, All of It |

## Affixes
One from each of three lists, picked by the market day's number (`affixes_of`), so everybody's are the same. They're the Unmapped's own (`world/unmapped/affixes.py`) and run on its rule. The
dungeon door, the Atlas and the top of the map all say which ones are on.

## New abilities
`combat/encounters/mythic_twists.py`: one a boss, 827 of them, each asking for something that the boss's own fight doesn't. It runs beside the old script.

## The shelf
The Frontier Quartermasters have a third line, Mythic, that takes Frontier Crowns: every drop of every mythic boss, as it drops. A chest's 50 Crowns, a ring's 30, a trinket's 60, a two-hander's 100. A full
run pays 40 to 70. What's bought is bound, and Crowns can't be sold.

## Numbers
`data/balance/monster_difficulty.json` "mythic" is on top of heroic. `tools/sim_mythic.py` fits each boss to a careful party in item level 69 with buffs and consumables, under a different day's affixes each fight: about
seven in ten for an ordinary boss, a bit over half for a wing's last.

## Mythic +1, and the dungeons behind a prestige
Kyle, 26 Dec 2026: "for heroics and mythics in P1 and P5 zones these will be tuned to a higher level than the farshore. No reason to have these as regular heroics", and then: "Lets make mythic +1 as ilvl 76 and the P1 to P5
have M+1 as base". So a dungeon that waits for a prestige (`world/zone_gates.ZONE_MIN_PRESTIGE`) has no plain mythic. Its mythic is a +1, and its door says so.

| | Heroic | Mythic |
|---|---|---|
| Everywhere else | 66 to 69 | 73 |
| Prestige 1 | 72 | +1, 76 |
| Prestige 5 | 74 | +1, 76 |

The levels are `PRESTIGE_PAYS` in `world/heroic.py` and `PLUS_ITEM_LEVEL` in `world/mythic.py`. The strength is in `data/balance/monster_difficulty.json`: "prestige" for the heroics, "mythic_plus" by key level.

**One ladder for the whole game (28 Dec 2026).** A key number always means the same item level: +1 is 76, +2 is 78, +3 is 80, +4 is 82, +5 is 84, +6 is 86, +7 is 88, +8 is 90, +9 is 92 and +10 is 94. Plain dungeons start at the plain mythic, the prestige ones at +1 and Thunvald's at +6.
- **Older dungeons go past +4 once the Fallen Bluff's been beaten on Unbound.** Kyle: "open older Dungeons and allow them to stay up to date with T2 Dungeons after Unbound cairne is killed".
- **The player picks.** Kyle: "Let plays pick their m+. Don't keep forcing them higher and higher". The door offers every key from the lowest up to one past the best beaten there, or up to the best beaten anywhere, and it starts on the one you ran last.

What keeps it in step (`docs/mythic_keys.md`):
1. Every boss is fitted to the same win rate WITHOUT the "mythic_plus" row (`mythic_bosses.json`, `mythic_wings.json`). That's the shared starting line. Never fit a key level into a boss's own number.
2. A key level's strength is one row for every dungeon, so a +1 is a +1 everywhere.
3. The keys up to +4 pay 76 to 82. The T1 raids go up to 78 on normal, and to 87 on Unbound (`docs/raid_tiers_brief.md`).
4. The point of the keys, in Kyle's words: "I like the M+n to keep Dungeons updated with raids and crafting." So with every new tier, what the keys pay goes up beside the raids and the crafting, and no dungeon gets left behind.
5. Raising a piece instead of farming it is built (`world/mythic_raise.py`). Kyle: "spend mythic coins to upgrade mythic gear to your highest earned keystone". A step costs about four tenths of what the piece costs on the shelf, 12 to 26 Crowns.

## Adding a dungeon
The first boss stands in the only way through (`tools/qa_mythic.py` checks that you can't walk round it). A boss whose ordinary blows aren't physical goes through every tank's armour, so give the last one of a wing
physical blows and keep the magic for its mechanics.
1. A wing in `tools/handbuilt_mythic_wings.py` (the door in `OUTSIDE` needs three tiles of wall above it), and its people in `tools/mythic_wings_data.py`.
2. A row in `world/mythic.WINGS`. That puts it on the list of dungeons by itself. A wing in a locked country goes in `world/zone_gates.ZONE_NEEDS_RAID` too.
3. Scripts for the two bosses, and a twist for every old one.
4. `tools/build_mythic.py`, then `tools/spread_boss_loot.py --write` and `tools/vary_clones.py --write`, bake, `tools/sim_mythic.py --wings` and `--old`, `tools/build_atlas_abilities.py`, three Storied rows, `tools/bake_zone_maps.py`, `tools/qa_mythic.py`.
