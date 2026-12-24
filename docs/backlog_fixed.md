# Backlog: what's fixed (look here before fixing anything)

Kyle, 18 Nov 2026: "Update fixed things so they don't get fixed 50 times." Open work is `docs/backlog_nov17_onwards.md`.
When something on it is fixed, or turns out to be fixed already, it comes off that list and goes here in the same
commit: what it was, what fixed it, and the check that keeps it fixed. If an item is listed here, it's done; if it
seems broken again, the guard named beside it is the first place to look.

Secrets stay counts and names only here too.

## 23 Dec 2026 (the last caves, and a player's notes)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Small sets (Kyle: "smaller 2 or 3 piece set bonuses", "a healthy mix of gear for each class") | 61 of them, 178 pieces, picked by hand out of what 29 dungeons already drop, Wailing Caverns to sixty: every armour type and every role the whole way up. No new item was needed (`tools/build_dungeon_sets.py`) | `tools/qa_small_sets.py` wears each one; every bonus was set off in a real fight |
| Haste, crit and dodge from trinkets, relics and enchants landed at ten times what the card said: "60 Haste Rating" gave 60% haste | A worn proc's ratings are turned into percent like the gear's own | Fired and read back: 60 is 6% |
| Three raid pieces left a burn or a mend that did 1 damage a turn, because it had only a share of your power and the engine skipped it | They work, and every share-of-power proc was sized to be worth wearing | Fired in a fight |
| Skills whose words promised things they never did. The Starcaller's Scattered Stars were left by nothing and spent by one spell; Shadowburn, Chaos Bolt, Solar Nova and Aeroblast did plain damage; twelve party buffs landed on the caster alone; about thirty more had a sentence that was never built | Stars are left, spent and doubled (`combat/class_riders.py`), the other bonuses are real, the party buffs reach the party, and where a thing isn't built the words don't claim it. Twelve talents said two or three times what they gave | `tools/qa_text_numbers.py`, in the gate: 3,671 skills and talents, every number in the words has to be one of its own |
| The Aspect of the Huntress took 25% off the Starcaller's damage and gave nothing, and the class was balanced with it on | It leaves stars and costs nothing, and the Warden's and Sentinel's main spells were sized to match everybody else's | `tools/sim_dps_parity.py --class Starcaller` |
| Moonglade's three dungeons were doors that led nowhere, and the Cenarion Circle and the Wakened stopped at Friendly | The Barrow Dens, the Empty Glade and the Drowned Moon (two floors): 21 bosses, 84 pieces, 6 epics, 13 quests, 75 reputation a boss (`docs/moonglade_deeps.md`) | `tools/build_moonglade_deeps_all.py`, `qa_dungeon_packs`, `qa_atlas`, `qa_portals` |
| Kyle: "we need to flesh out crafting from 1-325". A leather healer could craft for 64% of their slots across the levels, a Paladin 55%, and there were hardly any necks, rings, cloaks, trinkets, two-handed maces, fist weapons or tank pieces below 50 | 479 new pieces, every name and line written by hand. Every spec can now have something crafted for every slot at every stretch of levels from 1 to 60. About half are trainer recipes and the rest are found | `tools/build_crafting_fill.py`, `tools/crafting_fill/`, `tools/audit_crafting_path.py` (100% for all 15 kinds of gear) |
| Kyle, on the sea's rep gear: "It's a rep grind and it should be rewarded", "Okay 76 then" | The Deepcallers and the Oaren sell twelve epics each at Exalted, all item level 76, with something for every role. The climb was already about two weeks, so it stays as it is | `tools/build_sea_exalted.py` |
| Kyle: "smaller 2 or 3 piece set bonuses" | The first four are on those shelves: the Long Line, the Bell Watch, First Words and the Slow Tide. They're neck, ring and cloak, so anybody can wear them | `data/items/small_sets.json`, `tools/qa_small_sets.py` in the gate |
| Eleven raid swords and maces that aren't a tank's carried 214 or 428 armour | A tank's weapon in the lookup table was handing its armour to every one after it. They don't now | `tools/build_gallery_zero_loot.py` (`_weapon`) |
| Thirteen of the Fallen Bluff's crafted epics shared pictures | Each has its own | `tools/reward_icons.own_icon`, `tools/qa_crafted_icons.py` |
| Kyle: "I want skill spellbook to actually look like a spellbook. Also option to see all spell ranks" | It's an open book in your class's leather, with a ribbon for each kind of spell and leaves that turn. The right-hand page has everything about the spell you pick and every rank of it, with its level, its numbers and what a trainer asks. "Every rank" lists each rank on its own and "Not learned yet" shows what's coming. Spells drag onto the bars, and bar slots drag onto each other | `ui/screens/skills_screen.py`, `ui/book.py`, `tools/qa_spellbook.py` in the gate |
| Every step looked through all 5,000 quests, and every frame through every tree, for the one or two that mattered | Both lists are picked out once and kept | `world/quest_manager.py` (`_on_now`), `ui/tilemap_renderer.py` (`_can_hide`) |
| Kyle: "we need to test lag and fps". Nobody had measured the game since the maps were redrawn | `tools/frame_test.py` walks about on every map and times it. The ground went down a tile at a time, every button's shading was drawn a line at a time, words were set in type every frame, and 142 recruits were asked where they were 60 times a second. A frame takes half as long now, and 94 still pictures compared before and after are the same to the pixel | `tools/frame_test.py` |
| Mulgore's raid had fourteen drawn bosses and no raid | The Fallen Bluff: six maps, fourteen bosses with a phase each, nineteen kinds of trash with something to say, 183 items, its own crafting, and a rise that's Darkened if you leave it until last | `tools/qa_raid.py`, `tools/qa_raid_loot.py`, `tools/fit_raids.py --report` |
| Bosses were drawn under their health bar in whatever room was left, about 45 pixels in a raid fight | In a boss fight the log keeps to the left, and the boss stands beside it as tall as the screen allows, with its adds in front | `ui/screens/combat_screen.py` (`_draw_big_foes`) |
| A fourth or fifth enemy's card ran under the turn order | The cards stop where the turn order starts | the same file (`_draw_enemy_strip`) |
| The tier 1 raids and leviathans died in 2 to 7 actions a member, and the seven leviathans were one fight | All 16 raid bosses, the Colossus and the seven leviathans fitted to real item level 69-75 gear: about 17 actions a member, each with its own signature and one short phase at 66% and 33%, and an ordinary attack every turn so a tank and healer matter. Careless parties lose; a careful one wins most first bosses at 69 and nearly all of them at 75 | `tools/fit_raids.py --report`, `docs/raid_standard.md` |
| Gallery Zero was rooms floating in the dark, in the old style | Rebuilt on the cave kit: the halls are the inside of one enormous lock, the Long Stair is its keyhole, and the Inner Door stands by itself in the middle of the last room. Same rooms, bosses, packs and way in | `tools/handbuilt_gallery_zero.py`, `docs/raid_standard.md` |
| The Sunless Call's four maps were the old style too, and the way down was one long spiral | Rebuilt: a crescent of reef round a whirlpool, two wrecks caught in its wall above an open hand, a temple shaped like a crown, and the Hush. The boat's as it was | `tools/handbuilt_sunless_call.py` |
| The Underforge's four maps were the old style | Rebuilt, each one something a giant put down: a shield with a hole through it, a hammer, an anvil and a bolt of lightning. Same rooms, bosses, packs and wings | `tools/handbuilt_underforge.py` |
| The Dungeon Atlas only listed dungeons, and seven leviathan hunts gave advice for fights that had changed | The three raids and the seven leviathans have a page each, with stories, abilities and drops, and the hunts' givers tell you what the new fights ask for | `tools/qa_atlas.py`, `tools/build_raid_atlas_lore.py` |
| The leviathans' lairs were bare sea floor with a quest marker | Each shows you what lives there: a ring of nests, a row of divers' helmets, eleven little lights gone out, a pen of mooring posts | `tools/leviathan_lairs.py` |
| The last twenty-two small caves were only just over the bar, and 49 of their bosses had no fight of their own | Rebuilt on the cave kit: a dig in the shape of a doll, a barrow that's a horn, a geode with a mirror in it, a ship at the bottom of a desert. Every secret, recruit and quest spot kept. 49 fights, run through the sim; Zalazane, the Thunder Broodmother, Valorin, Grills and Delvik were softened after it | `docs/cave_rebuild.md`; `tools/qa_secrets.py`, `tools/qa_cave_spots.py` |
| Eighteen old cave scripts were still there beside the new ones | Deleted, with what only they used | `tools/cave_kit.py` is the one way to build a cave |
| "All the buffs should last until you log out" | They do. Food, flasks and elixirs keep their half hour, because they're used up | `tools/qa_buff_scope.py`, `tools/qa_effect_tooltips.py` |
| Nothing on the character sheet said what you can and can't equip | "Can Equip" and "Can't Equip" under the stats | `entities/proficiency.equip_lists` |
| The Tideweaver had one spell until level 8, and other classes were nearly as thin (the Barbarian had two skills before 10). Kyle: "All classes should get about 4-5 skills before lvl 10" | Two new Tideweaver skills, Salt in the Wound and Undertow, and 16 skills in 11 classes taught sooner. Every class has at least five before level 10 and never waits more than four levels for the next | `tools/qa_early_skills.py`, in the gate |
| A Tideweaver talent named Leviathan's Blood, and nothing said what that was | Class passives are on the Skills screen's Core tab, with their real numbers, and the whole text comes up on hover | `data/class_passives.json`, `world/personal_kits._filled` |
| Kyle: "Also values. Like what % increase?" Talents that fire off a hit, a crit or a heal said "restores some mana", and never said that one point of three only works a third of the time | Every one of the 791 has its chance per rank and what it comes to for you. A talent that teaches a skill shows the skill itself. Restores and revives say how much | `tools/qa_talent_numbers.py`, in the gate |
| Five talents (Sustaining Swings, Scars of the Past, Pilfering, Lamenting, Borrowed Time) healed for 10 to 25 times the damage instead of 10 to 25%, and Living Seed healed 0.3% instead of 30% | The numbers are what their text says | the same check |
| Body of Lightning said it filled an ally's Mana and filled the caster's | It fills the ally's | `combat/abilities.py` (restore_resource) |
| Arcane Bionics lowered the healing its party received when it says it raises it | It raises it by 3% | its tooltip reads the stat |
| Kyle: "We don't need clever writing like 'pass a turn and it's gone'" | 116 skills had a line of mood where the explanation should be, and so did most of the Tideweaver's. They say what they do now | `docs/skill_text_standard.md`; `tools/plain_skill_words.py`, in the gate |
| The first launch after an update built all 470 maps again, about four minutes on the test machine | Each map keeps a saved copy of its own, keyed on the files that ran to build it, so an update builds the maps it changed and reads the rest back. One changed town: 28 seconds to the game, from 245 | `tools/qa_map_cache.py`, in the gate; `--world` compares all 470 |
| About 12,000 lines of the first map generators were still in the game, with every map they made drawn by hand since | Gone: `world/zone_generator.py` is the list of maps and nothing else, and four old modules are deleted. Every map comes out the same to the last tile | `tools/qa_map_cache.py --world` |
| Kyle: "don't remove buff durations on consumables. Only player cast skills" | They never lost them, and nothing can now by leaving the time out (`UNSAID_SECONDS`) | `tools/qa_flasks.py`, `tools/qa_buff_scope.py` |
| Thirty-eight bosses failed the check for doing something dangerous | Twenty-three were fine and the check couldn't read their fights; it can now. Thirteen had nothing, and each has a heavy move of its own, with its damage refitted so the fight is no harder overall. Four carried moves they never used | `tools/qa_dungeon_boss_turns.py`, simmed normal and heroic |
| Forty-five things a map's builder had asked for weren't standing anywhere | Every one is placed or cut, and the ceiling is nought. Eleven were doors: the Athenaeum, the Undercroft, the Coral Throne, the Drowned Lantern, Tin Tamat, the Glass Pipes, Azurelode, the Rotroot Deeps and the World Tree's lifts have their own fronts instead of the stock stairs (`Layout.door`) | `tools/qa_authored_pieces_appear.py`, `tools/qa_exits_framed.py` |
| Three water textures showed a line when tiled | The river ice and the rain pool are wrapped; the cyan pool was only re-saved. Maps pick it up when they're next painted | `tools/qa_water_tiles_wrap.py` |
| Working out every achievement took 70 ms | It takes about 7. The check was timing the lists being read off disk, once a session | `tools/qa_quest_marker_speed.py`, limit now 30 |
| Opening the auction house for the first time stopped the game for about 7 seconds | A town with an auctioneer fills the book a few milliseconds a frame while you walk over, so it's full in under 20 seconds and there's nothing to wait for. A half-filled book is never saved | `tools/qa_auction_house.py`, `Market.warm` |
| The Witch Doctor's healing cost twice what anyone else's did: everything but its quickest heal was priced off that quick one | Its other heals cost 30 to 58% less, and its whole kit a little less from 40 up. It keeps a party up about as long as the other healers now, where it used to manage half | `tools/sim_heal_scenarios.py` |
| Wellspring looked 20 to 40% high, the Valkyrie 18% low, and the Cryotherapist a third of a healer | Wellspring's strong on one person and average on a party (7 to 9% over), so it's trimmed 3 to 5% from 20 to 50. The Valkyrie is within 10% at 20, 40 and 60. The Cryotherapist was only being measured without his stance on. A few damage specs were nudged where two different runs agreed | `tools/sim_heal_parity.py`, `tools/sim_dps_parity.py` |
| In the bigger towns the mailbox was at the inn and nowhere near the bank or the auction house | Seven more mailboxes, beside the auctioneers and banks of Orgrimmar, the Undercity, Everlook and Freewind Post. Booty Bay, Ratchet and Steamwheedle Port already had theirs together | `tools/qa_map_mail_auction_icons.py` |
| Only tanks' gear had Stamina past item level 60: 387 of the 441 other pieces at 69 had none, so a mage raided on 1,400 health beside a tank on 19,000. Kyle: "Treat it like wow... On 60+ gear" | Every piece from item level 60 carries some, put on as it's made, so loot, crafted gear and what's already in somebody's bags all have it. Trinkets, idols, librams and totems don't. Heroics and level 60 dungeons hit harder to stay as hard as they were | `entities/item.stamina_floor`, `tools/qa_stamina_60.py` |

## 22 Dec 2026

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "why do you always use the tic 'politely'". It was in the game 329 times, nearly always as the punchline | About 280 lines rewritten one at a time, in the game and in the files that build it | `tools/qa_worn_words.py`, in the gate |
| "Never once" was in 610 sentences, and nearly all of them only meant "never" | Cut to the few where somebody answers with it | the same check |
| Silithus was a brief | Part one: the Salt Road, the Drowned Dunes, the Hivelands and Cenarion Hold, 41 creatures, 52 rare items, 55 people and 28 quests; art from sheets SI1 to SI3 | the push gate; `tools/build_silithus_all.py` runs its builders in order |
| Silithus had no dungeons, faction, crafting or dailies | Tin Tamat (58-60) and the Hive's Throat (60 only, two floors), 15 bosses fitted with the sim, heroic item level 69; the Unjoined with a quartermaster, shelf, tabard, title and camel; 7 materials and 25 recipes; 45 dailies | `tools/qa_faction_rewards.py`, `tools/qa_heroic.py`, `tools/qa_callboard.py`, `tools/qa_dropped_materials.py` |
| Silithus had no secrets, recruit lines or achievements | Nine caches, three Easter eggs and one hidden zone, the Old Sky (four quests, two bosses, a painted night sky); lines from 20 recruits, eight landmarks for the player town | `tools/qa_hidden_zones.py`, `tools/qa_secrets.py`, `tools/qa_banter.py` |
| Un'Goro's quest zones were missing from the achievements | `tools/build_legendary_setpieces.py` run again, with three landmarks of its own | the same builder |
| Un'Goro's lines about its dinosaurs could have been said about the Landlord | A giant's line with no map of its own belongs to Un'Goro's (`world/banter_manager._elsewhere`) | `tools/build_banter_lines.py` |
| Nine more of Caelora's caves (the Reaches, the Tilting Fields, the Stormbelt and the Stonefallen) had about ten things in each, and the Anchor Pit was a spiral | Rebuilt the same way: the Pit's two square terraces now, and all nine bosses have a fight of their own | `tools/audit_interiors.py` |
| Deadwind's two caves and Dawnhaven's four were bare, and the bosses were only big mobs | Rebuilt: a funnel, a drain, an inlet, a cloister, a set of terraces and the square works under the well. All eight bosses have a fight of their own, and the ones in Dawnhaven are gentle because they're the first you meet | `tools/audit_interiors.py` |
| Azshara's two caves, Desolace's three and the Searing Gorge's two were narrow and bare, and Hetaera's Grotto was a spiral | Rebuilt: a street the sea brought up, a racetrack, a salt mirror, a face, the slave galleries with a way out behind the pen, and an island in a lake of fire. All eighteen bosses have a fight of their own | `tools/audit_interiors.py` |
| Seven more of Caelora's caves (the Crownlands', the Rootdark's and the White Expanse's) were tight tubes with about a dozen things in each | Rebuilt: the party grottoes, the wheel of strongrooms, the spore beds, the socket's square galleries, the last stand, the waterworks and the geodes. All seven bosses have a fight of their own | `tools/audit_interiors.py` |
| The last eight of Caelora's caves (the Shardcut's, the Canopy's, the Coffer Ring's and the Lenswold's) were tight and bare | Rebuilt: a mine with a meeting room, a vein that runs out of colour, terraces of pools going dark, a hole with the sky in it. All eight bosses have a fight of their own | `tools/audit_interiors.py` |
| Stoyan's scene in the Flooded Adit ended up inside a wall when the cave was rebuilt, and 40 of the Unmapped's stretches were cut from caves that had changed shape since | The scenes and the stretches are placed again, and the push check looks at both now, so a rebuilt map can't leave one behind | `tools/qa_cave_spots.py` |
| Lava pools in the rebuilt caves could be waded across | They're solid, and so is the hole in the Underhang | `tools/cave_kit.py` (`solid_pools`) |
| Winterspring's three caves were narrow and thinly dressed | Rebuilt: a bath-house, the paw, and the two-door dens with a proper hall at every stage. All nine bosses have a fight of their own | `tools/audit_interiors.py` |
| The World Tree's and Aurelion's seven caves, the Ashvent and the Badlands' two were small, and two of their floors were only a hall and a corridor | Rebuilt, with both two-floor caves done together: ranks of golems, a storm in the floor with four bridges over it, a shaft you can see the forest through, a dragon's backbone. All twenty bosses have a fight of their own | `tools/audit_interiors.py` |
| Ten more caves (the Zukk'ash Hive, the Keel, Windshear Mine, the Wetlands' two and Arathi's five) were small, and Arathi's had props thinned out of them because they were swamped | Rebuilt with room in them and nothing thinned: rows of spoil, a shaft with the sky at the bottom, a pit with racks round it, a stair of lamps going down under the sea. All twenty-two bosses have a fight of their own | `tools/audit_interiors.py` |
| Khaz Varun and the Emberdeep had one kind of prop each, and the Emberdeep's causeways were three tiles wide | Both rebuilt on the cave kit: a street with fronts on it, a forge and a thanes' hall; and a lava lake you can see and can't wade, with every island made of something different and seven-wide causeways | `tools/audit_interiors.py` |
| Mazthoril and Darkwhisper Gorge had about a dozen things on each floor and two-tile passages | All four floors rebuilt on the cave kit, wide enough to move in, each room its own ground | `tools/audit_interiors.py` |
| The Royal Hive's bores were three tiles wide, and the Eldest Sequoia had nineteen things in it over two floors | Rebuilt: eight-wide bores and five kinds of chamber; the trunk on the cave kit, and the crown on its own painting with branches nearly twice as wide | `tools/audit_interiors.py` |
| Vorgrun Hall's two wings had about twenty things each, and the ice round was four tiles wide | Both rebuilt on the cave kit, with a nine-wide round and the titan's chains laid link by link. `docs/place_standard.md` is the standard for every cave and dungeon from here, and `tools/audit_interiors.py --check` holds new ones to it | `tools/audit_interiors.py` |
| The Drowned Palace's two floors had sixteen things each, its crossings were three tiles wide, and the Emberdeep had a strip of lava over its doorway | Rebuilt on the cave kit with a sea you go round, and the kit's way in no longer runs into the lake | `tools/audit_interiors.py` |
| Uldaman's two floors had about twenty things each and four-tile passages | Both rebuilt on the cave kit | `tools/audit_interiors.py` |
| Hearthglen had no houses in it, and the keep was bare rooms with four-tile links | The town has streets, houses, a square and wards, and the keep has a yard, bunks and a hall somebody's living in | `tools/audit_interiors.py` |
| The Spire's Root was three floors of plain stone, and its last one, over the drop, was a room with walls | Rebuilt on the cave kit: the Anchor Heart hangs in open sky now, with its own rock showing underneath it. The cut brace is as bare and as silent as it was | `tools/audit_interiors.py` |
| Jaedenar's tunnels were four tiles wide, half its rooms had two things in them, and the Shadow Council was flying Horde banners | Rebuilt on the cave kit, with a chapel, a library and a pit with both its doors open, under its own colours | `tools/audit_interiors.py` |
| The sea's five dungeons were round rooms on strings, and nothing about one told you it wasn't another | All five rebuilt on the cave kit: a fleet of ships, a ring round a spire, a palace, plates of crust in the vent-fire and a round city. Same bosses, fights and loot | `tools/audit_interiors.py` |
| The Hollow Below had sixteen things in it a floor, and most of the walking was past bare rock | All three layers rebuilt on the cave kit: a kodo's skeleton, a cavern round a lake, and a cracked city with a chained pit in the middle. Same twelve bosses, fights and loot | `tools/audit_interiors.py` |
| The Eighth Ring was a strip of grey rock, and the Ascendant Spire was cream floor with its furniture against the wall | Both rebuilt on the cave kit: the ring hangs in open sky, and the Spire's archive stands in a storm at the end of one bridge. Same bosses, fights and loot | `tools/audit_interiors.py` |
| The Exclusion Zone was meant to be the wheel and the reactor, and on the ground it was tunnels and square rooms | All three floors rebuilt on the cave kit, so the wheel's a wheel, the core stands in its own melt, and you can see the Foot from the corridor all the way round. Same bosses, fights and loot | `tools/audit_interiors.py` |
| The Scarlet Monastery and Stratholme were small square rooms with their furniture along the walls | All four wings and all three of Stratholme's floors rebuilt on the cave kit, bigger and furnished, with houses down Stratholme's streets. Same rooms in the same order, bosses, fights and loot, and no floor that repeats like wallpaper | `tools/audit_interiors.py` |
| The last eight of the old caves were pockets on strings, Night Web's Hollow was a tight spiral, and none of their sixteen bosses had a fight of their own | All eight rebuilt on the cave kit and all sixteen bosses given fights, one thing each and gentle for the starting caves. Same names, people, quests and loot | `tools/audit_interiors.py` |
| Maraudon's three wings were the same round caves on the same thin tunnels | All four maps rebuilt on the cave kit, each with a shape of its own. Same bosses, fights, trash, levels and doors | `tools/audit_interiors.py` |
| Seven more dungeons (eleven maps, the Thunderwell to the Gravity Foundry) were small rooms on thin corridors with one plain floor | All rebuilt on the cave kit, one thing each you'd tell a friend about. Same bosses, fights, trash, levels, doors and secrets. The four content builders that hadn't heard of their heroic-only bosses check clean again | `tools/audit_interiors.py` |
| The Lapidary, the Rotroot Deeps, the Sundered Bastion, the Black Ordu, Scholomance and Thunder Axe Fortress were small rooms on corridors with one plain floor | Nine maps rebuilt on the cave kit, one thing each you'd remember. Same bosses, fights, trash and levels, checked name by name against the old builders. What half the dungeons borrowed from the Lapidary's builder now lives in `tools/dungeon_helpers.py` | `tools/audit_interiors.py` |
| The first fifteen dungeons (the Broodspiral to the Hanging Deep) were dressed well but laid out as plain rooms on corridors | All rebuilt on the cave kit, one thing each you'd tell a friend about. Every old pack and chest was counted across, and the bosses, fights, levels, doors and secrets are the same ones. **That's every dungeon in the game done** | `tools/audit_interiors.py` |
| The four Plaguelands zones were plain squares with trees and ovals on them | Redrawn, each round one big idea (`docs/zone_rebuild.md`), with every quest spot, person, road, fight and secret kept and checked | `tools/zone_pins.py --check` |
| The Badlands, the Searing Gorge and the Burning Steppes (seven zones) were squares of one ground with ovals of rock on them | Redrawn, each round one big idea (`docs/zone_rebuild.md`), with every quest spot, person, road, fight and secret kept and checked | `tools/zone_pins.py --check` |
| The other 47 open zones were nearly all the same shape: a square of one ground with ovals of rock and wood on it (Kyle, 22 Dec 2026: "a lot of zones are almost similar shape") | Redrawn, each round one big idea you'd know it by from the map alone (`docs/zone_rebuild.md`), with every quest spot, person, road, fight and secret kept and checked | `tools/zone_pins.py --check` |
| The last sixteen plain places: nine towns and subzones and seven round sea maps | Each is one thing now: a coffin, a cod, a stitched wound, two tusks, a tree's shadow, a spearhead, a broken plate of desert, a dwarf's face, a window's light, and in the sea a scallop, an anglerfish, a coral, a bitten moon, a turtle, a hook and a keyhole (`docs/zone_rebuild.md`) | `tools/zone_pins.py --check` |
| Sixteen towns were ovals and squares with a crossroads in, and Kargath, Flame Crest and Thorium Point were the same four lobes | Each is one thing you'd know from its map: a wheel, a cog, an eclipse, a cut, crossed axes, a flame, an anvil, a sun, a shield, an eye, the chapel's light, a watch, an emerald, a phoenix, a snow angel and a ship's ribs (`docs/zone_rebuild.md`) | `tools/zone_pins.py --check` |
| Orgrimmar was nine walled boxes on a grid inside a box (Kyle, 23 Dec 2026: "square in square in square lol") | Redrawn as a canyon city: the market in the print of the Doomhammer, seven valleys running out from it like cracks and a back way between each. Everybody has a new spot by something they'd be doing, and everything they say about where things are is right again | `tools/zone_pins.py --check Orgrimmar`, `qa_npcs_clear_of_props` |
| Townsfolk were put as far from everybody else as they'd go, which meant with their backs to the rock | They stand by a house, a stall or a fire (`tools/build_townsfolk.py`) | none |
| Eight zones ran a repeating pattern nearly wall to wall: Durotar, Western Tirisfal, the three Barrens, Stonetalon East, Ashenvale East and East Azshara (Kyle, 23 Dec 2026) | Each has it in one or two patches, about a third of the map at most, with plain country round it. The rule's in `docs/place_standard.md` | none |
| A flight master, innkeeper or shopkeeper with one quest opened straight onto the quest, and Fly was a small button in the corner (Kyle, 23 Dec 2026) | They open on a list with Fly, Shop or the inn at the top and their quests under it | `qa_quest_screen_service_buttons` |
| Your own character sheet didn't show MP5 or HP5 (a friend of Kyle's, 22 Dec 2026) | A Regeneration block, with what each one is when you hover it, there and on every recruit's sheet | `qa_regen_per_turn` |
| Three ways out had no entrance art: Cenarion Hold's gate stood off its road and short of its door, and the stairs in the Hearthdeep and the Golem Vault stood two tiles above theirs | The gate stands on the door, and both stairs have their own country's art | `qa_exits_framed` |
| Rares that walk a round (Un'Goro, Silithus) were counted as lost by the audit | It knows about rounds now | `qa_rare_placement`, `qa_roaming` |
| Baking a zone's ground worked out the height of the land sixteen times over | Once, and the picture's the same to the last pixel | none |
| In the Unmapped, the Curse of the Unwelcome Guest and the Curse of Echoes did nothing when there was a wall or a prop on the one tile beside the boss they tried | They take any open tile beside the boss | `qa_unmapped` |
| The Stormsplit, the Drydock Reach's three caves and the Veyrward March's three had about ten things in each | Rebuilt the same way, and all eight bosses have a fight of their own | `tools/audit_interiors.py` |
| The sea's four caves were nearly empty, and one was a single long passage four wide | Rebuilt the same way, with its own seventy-odd props used at last; all twelve bosses have a fight of their own | `tools/qa_sea_playability.py`, `tools/audit_interiors.py` |
| The Burning Steppes' three caves had good shapes and hardly anything in them, and one of them was a tight spiral | Rebuilt the same way: the spiral's a wide road with holes knocked through it, and all nine bosses have a fight of their own | `tools/audit_interiors.py` |
| The Plaguelands' four caves had good shapes and about ten things standing in each | Rebuilt with `tools/cave_kit.py`: bigger, lit, furnished, a way round in each, and a fight of its own for all eight bosses (`docs/cave_rebuild.md`) | `tools/audit_interiors.py` |
| The Dungeon Atlas showed every heroic drop at item level 66, even in the water's dungeons, which pay 69 | It asks what the boss's own dungeon pays (`world/heroic.item_level_for`) | `world/atlas.drop_item` |
| Every silithid in the game shared nine orange pictures | Silithus's hive is ink-black with its own 12 looks, and the Unjoined are white | `tools/qa_town.py`: every creature drops its look |
| The pass out of Un'Goro was shut, and a notice in Marshal's Refuge said so | It's open, and the notice says who's been through | `tools/qa_portals.py` |

## 21 Dec 2026 (with Un'Goro Crater)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Un'Goro was a brief | Three maps outside, one underground, Marshal's Refuge, the Hall of Sorting, the Plume's Throat, three caves, 42 quests, 7 materials and 26 recipes | the push gate; `tools/build_ungoro_all.py` runs its builders in order |
| Nothing in the open world could walk about where you see it | `world/roaming.py`: King Mosh and the Duchess walk a loop, you feel them and see them first, they chase, and trees stop them | `tools/qa_roaming.py`, in the gate |
| The 48 creatures of Dire Maul couldn't drop their looks | `tools/build_collection.py --write` run again | `tools/qa_town.py`, in the gate: every creature drops its look |
| The crater's 16 rares hit a lone hero up to twice as hard as they should | Fitted with `tools/tune_rares.py`, which takes several names now | `data/balance/rare_tune.json` |
| Un'Goro's secrets were going to be caches and nothing else | One hidden zone, Lost Property (four quests, two bosses, Earth's own props from sheet LP1), four Easter eggs and 12 caches | `tools/qa_hidden_zones.py`, `tools/qa_secrets.py` |
| The Refuge had shopkeepers and nobody living there, and no callboard | 18 residents, a board, and 30 dailies for Fire Plume Ridge and the Understory (`tools/callboard_zones_j.py`) | `tools/qa_townsfolk.py`, `tools/qa_callboard.py` |
| Callboards moved off good spots and stayed on bad ones, some of them under a building | `tools/build_callboard.py` had its free-tile test backwards; it keeps a good spot now and stays clear of buildings | `tools/qa_npcs_clear_of_props.py` |
| A crafting material could drop with nothing to make from it | The check asks | `tools/qa_dropped_materials.py`, in the gate |

## 21 Dec 2026 (with Dire Maul)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The game held over 5 GB of memory from launch: three dictionaries a map, 24.5 million entries, saying which painted picture covers each tile. Three checks died of it (`qa_exits_framed`, `qa_map_vendor_icons`, `qa_start_zones`) | `world/chunk_grid.py` keeps the same answer in two bytes a tile. The whole game now peaks near 1.4 GB, and the three checks run and pass | `tools/qa_chunk_grid.py`, in the gate |
| Quest items that start a quest by `starts_quest_id` never offered it when they dropped (about 53 items) | `combat/combat_engine.py` reads both names for the field | `tools/qa_dropped_materials.py`, in the gate |
| Dire Maul's own gate was drawn, then swept off its doorway by the pass that clears props off exits, and a plain arch put there | `world/portal_art.py` knows the gate is an entrance | `tools/qa_exits_framed.py` |
| Both boats off Feathermoon's pier stood under one arch, so one had no way out drawn | The Shadowprey boat is at (109, 50), and each has its own landing | `tools/qa_exits_framed.py` |
| Eclipse Scrap off Mulgore's creatures landed in the bag as loot, where neither a crafting bench nor a barter stall could see it | A dropped crafting material goes in the material bag (`combat/combat_engine.py`), and old saves' stacks move over on load | `tools/qa_dropped_materials.py`, in the gate |
| Each T0 token slot had one dungeon | Every slot has a second home in the 58 to 60 dungeons (`tools/build_second_token_homes.py`) | `tools/qa_tempest_loot.py` |

## 21 Dec 2026 (before Dire Maul)

| What was wrong | What fixed it | Guard |
|---|---|---|
| About 100 "X% of a stat as Y" talents paid twice (spell power, healing, attack power, armour, haste, crit, block) | `Character._apply_stat_conversions` is the only pass that pays them; the older one keeps dodge and parry | `tools/qa_stat_conversions.py`, in the gate |
| A Warlock's Felguard crashed the game on its first swing (mana pool, energy strikes) | Its strikes use mana and still cost nothing | same check: every pet owns the pool it spends |
| Damage specs had drifted far outside 10% of each other (136 of 216 readings) | Every damage aura recalibrated at 10 to 60, holding the typical spec's damage where it was (`calibrate_spec_auras.py --iterate --hold`): 13 readings are outside now | `tools/sim_dps_parity.py` |

## 21 Dec 2026 (the records audit: done but still listed as open)

Checked against the code on 21 Dec 2026 and taken off the open list.

| Was listed as open | Where it is now |
|---|---|
| Winterspring's two recruits waiting for the zone | Wade and Ximena are placed in Winterspring North and South |
| Callboards and daily quests (the Collection's next wave) | `world/callboard.py`, `world/faction_dailies.py` |
| Feralas, the World Tree and the sky to 60 | Built: Camp Mojache, Feathermoon, the Boughs, the Great Settlement, the Sunward Crown, the Celestial Expanse, Aurelion, the Fading Firmament |
| A sky race's starting zone, 1 to 24 | The Caelora start route: the White Expanse, the Shattered Reaches, the Gilded Canopy, the Lenswold and the Crownlands |
| The forward base, an endless descent | The Unmapped and the player town (`world/unmapped`, `world/town`) |
| Tier 1's three new raids, their names and themes | Gallery Zero, the Sunless Call, the Underforge of the First House (`data/raids/raids.json`); class sets in `data/items/gear_sets.json` |
| Heroics stage 2 (badges, badge gear, heroic-only items) | `data/items/heroic_rewards.json`, `qa_heroic_rewards` |
| Heroics stage 3 (a heroic trick per boss) | `combat/boss_tricks.py`, `data/balance/heroic_tricks.json` |
| Skull zone and frontier zone heroics at 68 and 69 | `world/heroic.py` `hidden_place` |
| The turn timeline | `ui/screens/combat_screen.py` `_draw_turn_timeline` |
| The caster and tank shield split | `tools/curve_pass.py` `NON_TANK_SHIELD` |
| Quest rewards off the item curve | `tools/curve_pass.py` puts every item on one curve; the gate fails anything off it |
| Quest mail | `world/quest_mail.py` |
| Recruit personal quests | `world/recruit_quests.py`, `tools/recruit_quests_content.py` |
| Reworking found gear with your trade (research from duplicates) | `world/rework.py`, Kyle's calls of 2 Dec 2026 |
| Environment effects: shade, weather, particles, ambient life, sky | `ui/tilemap_renderer.py` (`_draw_shade`, `_draw_weather`, `_draw_particles`, `_draw_life`, `_draw_sky`) |
| Mulgore acts 1 to 7 | Built; only the Fallen Bluff raid is open |
| Winterspring | Built (four zones, Everlook, Mazthoril, Darkwhisper Gorge) |
| Recruit bond lines failing qa_recruit_bonds (113 findings) | Rewritten 21 Dec 2026; `tools/wave2_text.py` |

## 21 Dec 2026 (the full QA sweep)

| Was | Fixed by | Guarded by |
|---|---|---|
| The Leviathan dodged 81% in blues and 123% in raid epics: Spirit counted as dodge twice, and over the ceiling | Counted once; the ceiling is gone (Kyle never asked for one) and the rates put a fresh 60 at about 45 to 50% | `qa_fresh_60` |
| 1,010 items were another item under a new name | Each has stats of its own on the same curve | `tools/vary_clones.py`, in the gate |
| 18 ratings under 5, and fractions and armour-as-a-stat on ten new suffix pieces | Whole numbers, ratings of 5 or more | `qa_rating_stats`, `qa_whole_number_gear` |
| Tideweavers could heal and not revive | The Tide Gives Back | `qa_revival` |
| Two pairs of buildings through each other, seven people standing on roofs or out of reach | Moved | `qa_building_overlap`, `qa_npcs_clear_of_props`, `qa_region_south` |
| Pedlars selling food above their level, two gathering nodes and a fish at the wrong level | Swapped for ones that fit | `qa_food_drink`, `qa_node_levels`, `qa_fishing` |
| Recruit skill ranks behind their classes; the Tideweaver's gear plan not in the builder; Smith Bazzu with no shop type | Rebuilt | `qa_kit_ranks`, `qa_starting_gear`, `qa_shops` |
| Long wing names ran off the co-op speedrun board | Cut to fit | `qa_coop_speedruns` |
| Fourteen checks that were out of date or failed on a random miss | Brought up to date | themselves |

## 21 Nov 2026

| Was | Fixed by | Guarded by |
|---|---|---|
| The blood elves had no home, and the Sunreach Conclave's leader waited in Talrendis Landing for an island | Dawnhaven (docs/dawnhaven_brief.md): Amberleaf Glade 1-6, Duskfall Woods 5-9, four caves, Firstlight Spire with the boat to Durotar, 35 quests; Velanthe and her quartermaster moved to the Spire | `qa_start_zones`, `qa_portals`, `tools/build_dawnhaven_quests.py`'s audits, the movable check in `tools/build_dawnhaven_people.py` |

## 20 Nov 2026

| Was | Fixed by | Guarded by |
|---|---|---|
| `qa_factions` failed on the Forsaken (Exalted at 60% of its quest pool) | The Forsaken's boss-quest rep 225 to 175; Exalted is now 64% of the pool | `qa_factions` |
| Kolkar Raider (then 15-17) killed the warrior and the mage over and over at 11-15 | Its range is 14-17 and the Taurajo raider quest sends you at 14-16 (it had been 12-15) | `tools/build_northern_barrens_content.py` FIXES, `qa_low_level_difficulty` |
| The levelling sim fought dungeon, cave and hidden bosses solo (Ragefire's bosses among them) | `tools/sim_campaign.py` counts a quest whose target is only in a dungeon, a hidden place or is a boss as a dungeon quest | |
| Named quest bosses walled every solo levelling spec | They weren't bosses: the sim fought dungeon bosses solo (above), a Razor Hill quest's crates dropped from the 14-17 Kolkar Raider (now Kolkar Crag's 8-12 centaurs, quest 8-11), the Scuttle Coast rolled Silverpine's 16-18 Drowned Deckhand (Durotar's level_overrides, 7-10), and the sim fought objectives in the wrong zone | `qa_quest_target_levels` |
| The levelling and group sims never used defensive cooldowns; the matrix sim froze on every pet's turn and recast ticking DoTs | `sim_viability.fight` casts defensives under 60%; `sim_matrix.fight` runs pet turns, skips a live DoT, keeps a form's buttons. The fire mage's 400 deaths to 60 became about 20 | |
| Mana Shield was a placeholder (-25% damage taken for 2 turns) | A real absorb, 15% of health for 3 turns, ranked 20/36/52; Arcane Shielding's potency scales it | `qa_ability_scoped_fields` |
| The mage was the squishiest class against rares and mobs above it (Kyle chose: "Frost Nova freezes") | Frost Nova hits a row for a little frost damage and freezes it for 2 turns, cooldown 6 (it was a 3-turn slow). Stuns diminish, so a rare or a boss is frozen one turn and then immune for four. Permafrost no longer stretches it. The fire mage's rare wins went from 73% to 91% | `qa_stun_diminishing`, `qa_ability_text` |
| A stun riding on a damage ability skipped stun diminishing returns (it was appended straight onto the target) | It goes through `apply_status_effect` like every other stun (`combat/abilities.py`) | `qa_stun_diminishing` |
| The class sims ranked area spells at full value against one target (Thunder Clap over Heroic Strike under 20, Arcane Explosion as the Arcane Mage's opener) and never opened with a stun | `plan()` weighs an area spell at the engine's 0.6; `stun_now()` opens with a stun the target isn't immune to. Damage auras recalibrated after (5 passes; 6 spec-levels at the clamp) | |
| The rare census: 85 of 258 rares beaten under 60% of the time by one of the warrior, priest and mage, and 141 everyone beat every time | Sim fixes above, then a per-rare damage factor (`data/balance/rare_tune.json`, `tools/tune_rares.py`, 20 fights a class) so the weakest of the three wins 75% or more and nobody walks through: 49 softened, 65 sharpened. After: warrior 99%, priest 97%, mage 91%, none under 60% | `qa_rare_tune` |

## 19 Nov 2026

| Was | Fixed by | Guarded by |
|---|---|---|
| Recruit bonds were parked beyond the pilot three | Waves 2 and 3: every recruit has a bond record, banter and relationships | `qa_recruit_bonds`, `qa_relationships` |
| Sworn skills weren't built | Wave 4: 98 Sworn skills, one per recruit bar Asher | `qa_sworn_skills` |
| The Fallen Bluff's boss art was still listed as waiting | It landed 18 Nov (commit 8808c4c, all four sheets, unsliced); the line came off the art list | |
| No way to call back a recruit who'd gone home | The mailbox's Friends tab: write to anyone you've been out with, they answer by bond and personality and meet you at a town you pick (`world/recruit_mail.py`) | `qa_recruit_mail` |

## 18 Nov 2026

**Standing QA failures** (commit 17b165b)

| Was | Fixed by | Guarded by |
|---|---|---|
| qa_teleport_menu flagged the U key | U is the Collection's key now; the check asks that U opens neither Unstuck nor Teleport | `qa_teleport_menu` |
| qa_world_view_clipped found 929 pixels in the badge strip | It was the experience rate switch, which belongs there; the empty region stops short of it | `qa_world_view_clipped` |
| Timbermaw's Bloodvenom Sample and Fel-Tainted Seed Pouch dropped at 60% for quests wanting 6 | 0.75, in `tools/build_timbermaw_hold.py` and the data | `qa_hunting_and_quest_drops` |
| Ashenvale's Vigil Lights read as promising gear ("take one") | "take a light" | `audit_quest_rewards` |
| Two world epics weaker than blues | Thunderhoof (a mace with only block rating) and Breastplate of the Unbowed (no stamina) got real stat lines; the QA now prices stats on the item curve, which found 8 more hand-authored epics under a blue, put on the curve with their mix kept | `qa_epic_superiority` |

**Small backlog items**

| Was | Fixed by | Guarded by |
|---|---|---|
| No guard against ratings that read as percents | 121 ratings were fractional or under 5 (curve fits had scaled them); rounded, floor 5. `fit_to_curve` keeps ratings whole and at 5 or more from now on | `qa_rating_stats` (`--fix` rounds) |
| An Agility rogue reached the 50% dodge plus parry cap | Agility per 1% dodge at 60 is 14 (was 10); Enveloping Shadows 1% a rank (was 2%). A rogue with every dodge talent: 38% at 40, 41% at 60, still the dodgiest class | `audit_avoidance_and_crit` (a report) |
| Combat log never said when a rune changed a hit's school | " (as Frost)" on the hit line (`Monster.landed_as`, `_landed_note` in `combat/abilities.py`) | |
| Old saves: quest-reward gear kept a 0 sell price | A saved 0 on a quest reward (its `unique_` id) loads as "price me" (`entities/item._saved_price`); recruit kits keep 0 | |
| Crafted intermediates (kits, scopes, pages, sticks, fibre) sold for less than their inputs | `tools/price_intermediates.py`: inputs' worth per one made x 1.10, only ever raised, never a money loop. 101 repriced | `qa_material_prices` check 6 |
| Ragefire Chasm's NPC tile at (100,100) in rock | Already gone by 14 Nov (the cave rebuild); found still listed 18 Nov | `qa_npc_tiles` |
| verify_portals: 19 one-way links out of hidden maps | Hidden maps are entered by secret doors, so their only portal is the way out, by design; `secret_entered()` accepts them without listing any. The other 11 (dungeon fast exits and the boat's loop) are on `ONE_WAY_OK` | `verify_portals` |
| Tarren Mill's flight master had no spot on the town map | Wind-Rider Ghulrak stands under the bat roost | `qa_hillsbrad_quests` |
| Quest directions: 8 WRONG and 32 SILENT (the backlog said 22) | WRONG: three were the audit reading "West Azshara" and "North Felwood" as directions (it skips place names now); five got a direction from the giver (Moonglade, Deadwind, Azshara). SILENT: 29 got one, two fragments rewritten on the way. The 3 left are inside hidden maps and stay on the backlog | `audit_quest_directions --all` (0 WRONG) |
| Battle-screen icons (Kyle, 15 Nov) | The combat hotbar and extra slots draw each ability's and potion's icon, with the hotkey in the corner: cooldown dark with the turns left, "Form"/"Stance" when it needs another, blue when you can't pay. Hover shows name, reach (new: "Ranged, a row of your choice", "Melee, one enemy in the front row", "One ally"...), cost, cast speed, cooldown and damage range; potions got a hover card. Area spells' tooltips said "all enemies" and now say one row, as they hit. Party buffs and debuffs were already icons with hover text. A tooltip from the last fight no longer stays up over the new one | `qa_hotbar_icons` |
| verify_portals: 21 portal tiles "not walkable" | All 21 were secret doors, and every one works in the game. The check built its maps without laying the secrets, which the game always does when it starts; it lays them now. 447 portals, 0 failures | `verify_portals` (PASS) |
| Crafting had nothing at the heroic or raid level, and trades capped at 300 while level 60's materials need 310-320 | Kyle, 18 Nov: "I'll ALWAYS want crafting to be competitive to raiding/Dungeons". A Master tier (cap 325, level 60, 150g, the Artisan trainers) and 94 Master recipes (every spec of every class can use at least 3): two bolts, blues at 66 (trainer, first rung) and epics at 68 (heroic boss patterns, second rung + a gem) in all six gear trades, on the item curve like heroic drops. The Exalted rep patterns got their real ingredients (second rung); Revered first rung; Honored stays pre-60. Also fixed: one Jewelcrafting rep pattern didn't need the jeweler's kit | `tools/build_master_crafting.py`, `tools/qa_master_crafting.py`, `docs/master_crafting.md` |
| Woodworking's level 50-56 tier needed three level-60 woods (Emberwood, Frostheart, Ebonthorn) that grew on no map, so 25 recipes, 9 intermediates and 3 kits could never be made; Sunheart planks sat above their wood | Kyle, 18 Nov: "Nothing sub 60 should use lvl 60 materials." The three woods joined the pre-60 ladder (245, 268, 275) and now grow beside Moonpetal, Starleaf and Stormoak (27 zone tables, each only where its level fits); Sunheart planks at 300. Names, icons, recipes, vendors and quest rewards unchanged. Level 60's woods are now Voidwood and Dreamwillow | `tools/fix_pre60_woods.py`, `tools/qa_no_level60_materials_below_60.py` (every trade) |
| Heroic mode didn't exist (normal dungeons capped at Revered with no way past it) | Stage 1: Normal or Heroic at every dungeon's door at 60, once per market day, level-60 elites, boss drops rebuilt at 66 (worn at 60), trash and side chests at 63, boss chests at 66, coin and vendor trash x1.5, only Dreamsilk, Chronoweave, Manticore and Chimera from the top tiers, rep past Revered and tabards live. Also fixed: the Revered cap read the display name, and combat passes a key, so it never fired in a real fight | `world/heroic.py`, `tools/qa_heroic.py`, `docs/heroic_design.md` |
| Rep gear sat above the raid it should lead into (Revered 67, Exalted 73) | Kyle's level-60 ladder, 18 Nov: Honored 62, Revered 66, Exalted 68. 147 quartermaster items and the 38 rep patterns' made items refitted at the new level with their stat mix and strength kept (none moved more than 5% off its old ratio); prices kept | `tools/relevel_rep_gear.py` (reports "already on the ladder"), `qa_faction_rewards` |
| Dungeon rep went on to Exalted; no way to pick which faction a dungeon pays | Kyle, 18 Nov: normal dungeons stop at Revered (heroics go on), and 16 faction tabards (Friendly, 1g, own slot) move a heroic's kill rep to the faction you wear. Heroic mode itself is the next item. Their art (sheet T1) landed the same day | `world/faction_manager.award_for_kill`, `tools/build_tabards.py`, `world/tabards.py`, `tools/qa_tabards_and_dungeon_cap.py`, `docs/tabards_design.md` |
| The 18 Nov art drop waited on sheets | 17 sheets landed and sliced the same day: H1 (harvest find, junk, salvage and fishing reins icons), H2 (six fishing mounts, rideable now), H3 (Deadwind's own backgrounds for the pass, Ariden's Watch, the Widows' Nest, the Seep and the Exclusion Zone's three floors), H4 to H7 (fifteen AH mounts), H8 (their reins, the AH forms' charms and nine family charms, which took the forms on the wolf charm from 418 to 204), F1 and F2 (every class form in four facings, drawn on the map), F3 to F5 (18 looks in the Collection), the twelve AH forms, the Woodworking epic scroll, and Mohammed Saleh's sprite and portrait (he was on a stand-in) | `tools/asset_pipeline/slice_mount_sheet.py` (now `--grid` and `--out=`), `slice_collection_icons.py --ids=`, `tools/build_collection.py`, `world/collection.class_form_path`, `tools/qa_shapeshift_art.py` |
| Thunder Clap hit one enemy | Kyle, 18 Nov: "Thunderclap should hit one row that the tank is on." It's a melee area ability now, so it hits the front row, the row facing you | `qa_ability_text` |
| 20 player abilities had no icon, two pairs shared one, Greater Heal and Chain Heal on stand-ins | `tools/fetch_missing_ability_icons.py`: the classic ones got their real WoW icon (Kyle: "you CAN find them online"); the CoA ones a Blizzard icon tinted to their class's colour, read off the class icon (Kyle: "colour tint some other stuff to the theme of the class"). Rejuvenation was wearing Swiftmend's idol. Every class's bar: 0 missing, no shared picture but Bear and Dire Bear Form | `qa_hotbar_icons` |
| Junk and salvage fishing pools had sprites and no catches | Built as harvest finds (`docs/harvest_finds_design.md`), with Kyle's quest starters from gathering: 16 starters and 32 quests, junk and salvage pools, Earth junk, salvage with greens and eight fishing-only gear pieces, six fishing mounts and four titles | `qa_harvest_finds` |
| qa_kit_abilities_batch10: seven recruit heals "not growing" | The abilities were fine. The test's recruits were built bare with about 800 health, less than the heals, so every growing heal hit the cap. They get the Stamina for room now | `qa_kit_abilities_batch10` (38 OK) |
| 3 SILENT quests inside hidden maps | Left silent on purpose: a direction there would say where the map is. Not a bug | `audit_quest_directions --all` (they're the 3 it lists) |
| NPCs into towns, part two: trainers, vendors and innkeepers had no check | Measured: all 174 stand in a town (a map with an innkeeper or a class trainer, or a hub). No moves needed; the guard is new | `qa_service_npcs_in_towns` |
| Ariden's Watch and Nighthaven had no mailbox by the inn (missed when they were built, 18 Nov) | `tools/place_market_npcs.py --apply` put one beside each innkeeper | `qa_auction_house` |
| West, Central and East Azshara, Deadwind West and East had fishing but no pool art picked | Each given its water's pools in `world/fishing_pools.py` (rivers, reeds, the drowned coast, the Black Tarn's plague and swamp, the gorge and the seep's glow) | `qa_fishing_pools` |

## 17 Nov 2026 (moved off the backlog 18 Nov)

| Was | Fixed by |
|---|---|
| Timbermaw Warhide's own icon | RC3's last row |
| Art sheets | The two crafting icon-fix sheets (45 icons), the consumables sheet (28), the three crafted-epic sheets (82), enchanting EN1-EN4 (144), recipe sheets RC2-RC3 |
