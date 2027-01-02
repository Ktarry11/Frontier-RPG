# Backlog: what's fixed (look here before fixing anything)

Kyle, 18 Nov 2026: "Update fixed things so they don't get fixed 50 times." Open work is `docs/backlog_nov17_onwards.md`.
When something on it is fixed, or turns out to be fixed already, it comes off that list and goes here in the same
commit: what it was, what fixed it, and the check that keeps it fixed. If an item is listed here, it's done; if it
seems broken again, the guard named beside it is the first place to look.

Secrets stay counts and names only here too.


## 1 Jan 2027 (evening): items on the bar, and talents before their skills

- **Clicking a Storied item on the skills bar closed the game** (William, the Trogg's Throwing Rock). The fight hands an item the party and Storied items didn't take it. Fixed in `world/storied_uses.py`.
- **Every usable thing checked the same way** (Kyle: "Fix other on use items that'd follow similar paths"): `tools/qa_bar_items.py` uses all 965 from the number keys, the click-only slots and the bags. It also turned up: Storied items that heal or buff the whole party only reached whoever used them in a fight; cures were used up with nothing to cure; revives, the Recall Beacon and carried curios did nothing and said nothing; in co-op a friend's Storied charges never went down.
- **Talents that opened long before their skill** (William on Storm Temper, then Kyle): 225 opened more than 3 levels early. `tools/fix_talent_order.py` moved talents within 84 trees, 5 are left that nothing could change places with. Storm Temper is learned at 14 (was 18), Withering Venom at 18 (was 20). A talent's box says when its skill is learned if you don't have it yet. `tools/qa_talent_order.py` keeps it that way. Run `fix_talent_order.py --write` after any tool that rebuilds a tree.
- **The talents no swap could fix** (Kyle: "If nothing can swap, feel free to move the talent up and make a new talent perhaps"). The first check missed two kinds: the bottom rows, and talents with the same name as their skill. 18 talents moved to the row nearest their skill and 18 new ones took their places; 5 whose skills come at 44 or later now help an earlier skill too (`tools/late_talents.py`). `tools/qa_talent_order.py` measures every row now: none open more than 3 levels early, 5 in the last two rows, apart from 3 that also give something else straight away.

## 31 Dec 2026 (GitHub's history)

- **The old pictures are out of GitHub's history** (Kyle: "Sure. Go for that. We download the zip each time"): 145,216 old versions of pictures, 6.18 GB, which takes the whole history from 9.7 GB to 3.93 GB. Every commit is still there, and so is every version of the code, the data and the writing, every picture that's in the game, and all 807 painted sheets on `art-sources`. Commit ids from before today have changed, so an old id in a doc won't be found. An old commit may show an earlier version of a picture, or be missing one. **Never push from a copy made before 31 Dec 2026**: it'd bring the old pictures back.

- **The Pump House is The Millward Waterworks** (Kyle read the Atlas's "The Pumphouse", 11-14, as the 21-23 one). The dungeon's listing was right: there was also a level 21-23 cave with almost the same name. Old saves are put right (`world/zone_renames.py`), and `tools/qa_human_names.py` fails two places that only differ by a space.
- **Nine quests that nobody could finish can be finished.** Four in the Lenswold that want a boss in the Meridian Athenaeum, Stormwright Yrvald in the Storm-Well, two from the Undercity's prestige road (their kills are in the Scourge Cave and the Plague Depths), "Passage Paid" (the drowned crews walk the Outer Reef while you're on it now) and the Amber Glut, whose first spot was in solid wood. `tools/audit_quests.py` plays all 8,604 quests through the real engine, and it had gone blind: it couldn't do quest fights, step-by-step quests, callboard jobs, recruits' quests or anything that only walks for a quest. It can now, with every gate open, and all 8,604 finish. The Priest's weapon quest also had two spots on top of each other at Faol's Rest, and the wrong one won (`step_at` in `world/quest.py`).
- **Every talent point does something.** 27 talents had ranks that changed nothing, because a few percent off a short cooldown rounds to the same number of turns. Each rank now also makes those skills a bit stronger, or cheaper if they do no damage. Hammer of Justice and Divine Shield can't be cut below the one-turn floor any more, so Improved Hammer of Justice and Sacred Duty take one turn a rank instead of two. `tools/fix_dead_ranks.py` did it and `tools/qa_talent_words.py` holds it.
- **Twelve trees had two talents with the same name.** The one that doesn't teach the skill has a name of its own now.
- **The class weapon quests name what you're carrying.** 32 lines said things like "Deliver clwq dark staff." (`_quest_item_name` in `ui/screens/quest_dialog_screen.py`, `tools/qa_quest_objective_lines.py`).
- **Lesser Retaliation enchants start at the copper rod**, like every other Lesser enchant, and Payback's filed with the enchants of its own level.
- **The Warden's trinket, Loose Shadow, answers to Sentinel Glaive too.** It only answered to 22% of what a Warden casts.
- **Five checks that cried wolf read what the player reads now**: `audit_talents`, `check_talent_balance`, `qa_talent_clean_numbers`, `qa_ability_text` and `qa_enchanting` all pass.
- **Every dungeon has a heroic-only boss** (Kyle: "All Dungeons need heroic boss and extra 2 + wing for mythic"). Thirty-nine didn't, mostly the ones built since 17 December. Each has two mechanics, a third on mythic, four drops, Atlas lore and its own recolored art (`tools/heroic_bosses_data_2.py`, `combat/encounters/heroic_only_2.py`, fitted by `tools/fit_heroic_only.py`). Every dungeon already had its mythic wing with two bosses. `tools/qa_heroic_only_spots.py` holds both.
- **Powdermaster Juno Felk isn't a stag.** The galleon's powdermaster was drawn as one, because her name has "elk" in it.
- **The Sunken Grotto fights like a dungeon** (Kyle: "Should be a dungeon. So it needs fixed packs right"; "I think he's getting random spawns"). He was. The Grotto, Widow's Lair, Ambermill Tower and Shadowpine Altar were built on the cave kit with their trash left to random rolls as you walk. All four have packs standing in the rooms now: 16, 19, 20 and 22. `tools/qa_dungeon_packs.py` had been skipping any map set to random, so it never said; it fails them now.
- **Dungeons below level 30 fight in packs of 3 to 4** (Kyle, 17 Nov: "we keep them 3-4 below 30"). The hand-built ones were all being filled to 4 or 5 whatever their level, 28 maps besides the four above. `pad_packs` in `world/dungeon_packs.py` goes by the dungeon's level now, and the same check holds it.
- **The Sunken Grotto has a heroic-only boss**, Inkmaw, with four drops (`tools/build_old_heroic_bosses.py`). Its mythic wing with two bosses was already there.
- **Hearthglen has enough mastiffs** for the quest that asks for six of them; it had five.
- **A heal under level 30 is worth its mana** (Kyle, for the friend with Freja: "Her mana/heal ratio is almost one to one and low"). Healers paid about a mana for every health until 38. Now it's about two health for one, and a heal's up to 30% bigger under 32 (`early_thrift` in `combat/mana_economy.py`, `early_heal` in `combat/ability_scaling.py`, `tools/calibrate_early_heals.py`). `tools/qa_mana_curve.py` measures all 14 healers at 12, 20 and 30. Freja heals for 5% more than any other of her spec (`HEAL_BY_RECRUIT`).
- **Every innkeeper sells food and water** (Kyle: "Always within level band and big cities selling from 1 to 60"). 51 of the 130 had no shop at all, Razor Hill's and Orgrimmar's among them. One rule now, from the levels of the place they're in (`world/inn_pantry.py`, `tools/qa_inn_food.py`). The fruit, the broth and the bread have the right pictures too.
- **Names and descriptions read like a person wrote them** (Kyle: "Full audit bro. Whole game to the end of T2", "Just ask yourself "would a soft fleshy human say this""). 5,900 pieces of gear, 402 quest titles, 360 recruit skills, 82 Legionnaire skills and talents, 188 enchants, 2,800 creature attacks and boss mechanics, 880 creatures, the class weapons, sets and quest items. Every food, drink, potion, bomb, trinket, skill and talent says its numbers. The fight log says what an attack did ("Old Tusk takes Kyle's helmet") in `combat/enemy_words.py`. Old saves carry the new names. `docs/naming_standard.md`, `tools/qa_human_names.py`.
- **A fresh zip starts in under a minute.** Nothing's saved in a new folder, so the first launch built all 889 maps, which took over ten minutes on the test machine. The maps ship ready-made now (`assets/world_maps`, 10 MB, written by `tools/ship_maps.py`, checked by `tools/qa_ship_maps.py`): 47 seconds the first time, and 8 after that. **Run `tools/ship_maps.py` last, before every commit that goes to main.**
- **No food or drink in a fight** (Kyle: "remove food from combat"). It isn't on the bar in a fight, it can't be used, and it's back on the bar afterwards (`NOT_IN_A_FIGHT` in `entities/consumable.py`).
- **Recruits have their own trades** (Kyle: "they can arrive with 1 main profession and maybe 1 secondary profession... they'll never discard their main profession"). `data/npcs/recruit_trades.json` says who has what, `world/recruit_trades.py` hands it out at a skill that fits their level. They can learn others, the Craftsman's Codex doesn't work on them, and you level theirs like anything else. Gathering goes to the lowest skilled recruit who can do it. For crafting you pick the face.
- **Signature recipes** (Kyle: "The unique craft must reflect the profession. That is critical bro", "they can't be game breaking", "Can we get 2 signature crafts at each tier? But split. So 50, 75, 125, 150, 200, 225, 275, and 300"). Eight for every recruit, 1,280 in all, written by hand in `tools/signature_list.py` and `tools/signature_list_two.py` and built by `tools/build_signatures.py`. A smith's are weapons and armor, an enchanter's are enchantments, a runecrafter's are runes and so on, with stats for their spec, on the ordinary budget for the skill. Somebody who gathers makes his out of Cooking or Survival. Only that recruit can make them, on the Signature page of the Professions screen, and nothing sells or drops one. `tools/qa_signatures.py` makes and uses all of them.
- **A feast and a keg for the whole party at every level** (Kyle: "we need cooking feasts that buff whole party", "And kegs"). 36 of them, 18 feasts and 18 kegs, from level 10 to 58, where the first used to be at 32 (`tools/build_feasts.py`). One use feeds everybody, a feast's buff and a keg's stack, and the table or the keg stands beside you on the map until you leave (`world/camp.lay`).
- **The Fallen Bluff's locked until you've beaten the other three raids** (Kyle: "You get the items from the other 3 raids"). The last boss of Gallery Zero, the Sunless Call and the Underforge each leaves a part for the lift, and Torvah's new quest, Parts for the Lift, opens the raid (`world/raid.part_of`, `tools/qa_fallen_bluff_lock.py`).
- **A skill's base number is never above what it does with your gear** (Kyle: "Things should never be below baseline ever... it's like things have negative scaling"). The base came straight off the rank table, so it left out an area's share and the spec's own factor and took a good weapon for granted. It's worked out with the same formula now, for you with nothing on (`Ability.base_line`). What skills do hasn't changed. `tools/qa_base_and_gear.py` reads every spec's tooltips.
- **Plain words on the screens and in every Legionnaire skill** (Kyle: "do you know the word "Rewards" exists lol", "Sometimes simple is fine bro"): Objectives, Rewards, Choose one, Hit Chance, dual wield.
- **Riposte: a Legionnaire tank's dodges and parries hit back for half a Retaliation and build 4 Force** (William and Kyle: "Reduced retaliation maybe?"), and Payback Stance says how hard his Retaliation hits.
- **The Legionnaire's tank class weapon is a shield** (Kyle: "the class weapon will be a shield", the flavor line's his and so's the picture). Ferrumar, the Last Word: when he blocks it can hit back, weaken the attacker and raise his Retaliation. `world/class_weapons.turn` moves it between the arm and the hand, and `mend` puts a save from when it was a sword right.
- **Threads: 75 quests that tie the countries under level 40 together** (Kyle: "This world should be more connected... most zones feel very sandbox and less...spiderweb", "Like wow had the ashenvale quests where you had to gather shipments from other towns"). Every one's given by somebody who was already there, and wants a thing from somewhere else or takes one there. Written in `tools/threads_content.py`, built and checked by `tools/build_threads.py` (`data/quests/threads.json`). Before this, 40 of the maps under 40 had no quest that left them or came in; what's left is dungeons, hidden places and prestige countries.
- **First Aid is Survival now, with 67 recipes** (Kyle: "Maybe we can have it turn into a survival profession that adds a bit more like tents to rest in?", "I like the tent ideas and tracking."). It's still `first_aid` in the data and in saves. The I key, or the badge under the map, opens it (`ui/survival_panel.py`).
  - **Tents** (`world/camp.py`): six, made once and kept. Pitch one anywhere outdoors and everybody's whole again, wakes rested under 60, and gets a little Stamina and Spirit for an hour at 60. Once every 20 minutes. The first camp in each country teaches 2 Survival, and there are five achievements.
  - **Tracking** (`world/tracking.py`): pick what you want to meet and you'll meet it 3 to 6 times as often. Rares take 75 skill, and one you've never beaten is only "Something rare".
  - **Bandages**: Kyle's sheet of 36, a plain and a heavy one of 18 cloths, and many of the cloths do something of their own. One goes on your hotbar and you pick who it's for, and that person can't be bandaged again for 15 turns, though every other heal still works on them (Kyle: "Don't make them smart heal"). Recruits only use one that you've put on their own hotbar, and their spellbook lists what's in your bags now.
  - Five field kits, dressings, splints, salts and numbing pastes, and five trainers' quests. `tools/build_first_aid.py`, `tools/qa_first_aid.py`, `tools/qa_survival.py`. The Dry Throat challenge stops bandages now, the way it always said it did.
- **Play Frontier.bat** (`tools/windows/`): for friends on Windows. It gets the game into C:\Games\Frontier with git, brings their saves over, and after that it only downloads what's changed and starts the game. 1 Jan 2027: it downloads in about 100 small pieces, tries each again when the internet drops, and carries on where it stopped if the window's closed (Kyle's first try died a third of the way through). It had also stopped before starting the game; fixed. Run from start to finish in Wine against GitHub with the connection being cut on purpose. Not run on a real Windows machine yet.

## 30 Dec 2026 (Thunvald's factions, a lot more crafting, mana, and high keys)

- **Every recipe that makes something you use says what it does on its own line**: bombs, gadgets, cures, splints and smelling salts were blank, and that was 91 of them (`_in_short` in `ui/screens/professions_screen.py`). The Healer's House is First Aid's hall in your own town (`world/town/halls.py`).
- **All of Thunvald's been walked** (`tools/tour_thunvald.py`): 130 maps, 607 people, 940 quests taken and handed in, and every spot that a quest sends you to, all over the game with `--all`. It found one quest that nobody could've finished ("Put It Back" wanted a spot that was off the edge of Booty Bay's map), and it's fixed.
- **More fish, and more to do with them**: 18 fish and 20 dishes. Twelve are from 10 to 288, each in its own kind of water, and six are Thunvald's, which hadn't got any fishing at all (`tools/build_fishing_more.py`, `tools/qa_fishing.py`).
- **First Aid**, a third trade that costs nobody a slot: 17 bandages and dressings, three splints and three kinds of smelling salts, from 1 to 350. A bandage heals over three turns and isn't on the potion's wait. Whoever teaches Alchemy teaches it (`tools/build_first_aid.py`, `tools/qa_first_aid.py`).
- **Recruits have trades** (Kyle: "Also recruits can't do professions yet."). Pick a face at a profession trainer or on the Professions screen, and it's their skill, their recipes and their three trades, out of your bags. Out in the world, whoever's with you who can mine, pick, skin, fish or disenchant something does it when you can't (`world/party_trades.py`, `tools/qa_party_trades.py`).
- **Who's Around** (Kyle: "like the wow version of a /who inside the zone youre in and up to one zone linked to your zone"): a tab on the Party screen (`world/whos_around.py`, `tools/qa_whos_around.py`).
- **The download's 2.47 GB, down from 3.48** (Kyle: "Try to push everything down under 2.5 if you can while maintaining quality"), and that's with all of Thunvald in it. 69,000 pictures were stored again, and samples of the maps, creatures, people and screens were looked at next to what they were at twice life size (`tools/convert_chunks_webp.py --again`, `tools/compress_art.py`).
- **Retaliation, for runecrafters and enchanters** (Kyle: "we need to add retaliation runes and enchantments for crafting", "And potions or gems?"): 39 of them. The Rune of Retaliation, the Rune of the Flinch, the Capstone Rune of the Grudge, scrolls for the chest, gloves and shield, one for a weapon that hits back by itself, two gem cuts, four elixirs, a flask and two potions. They raise a Legionnaire's Retaliation and anybody else's thorns, ripostes and answered blocks alike (`tools/build_retaliation.py`, `tools/qa_retaliation.py`).
- **Sets to find on the way to 60** (Kyle: "Why don't we splice in a lot of leveling sets throughout the world", "like our sets don't have to be just armor!", "Let's do our home brew"): 29 suits from level 8 to 55, 13 pairs of weapons, and six of those pairs that go together into one epic weapon with a right-click and come apart again the same way, enchants and all. All 149 pieces are new and all the names are the game's own (`tools/build_road_sets.py`, `world/joined_weapons.py`, `tools/qa_road_sets.py`).
- **The achievements had fallen behind.** 61 zones with ten quests or more had no story achievement, and nothing counted the raids' three harder difficulties, the keystones, Storied finds, sets, joined weapons, the kings of Thunvald, or a trade past 300. There are 1,860 now and 191 more when Thunvald opens (`tools/build_zone_stories.py`, `tools/qa_achievements.py`).
- **Gates, caves, docks and doors** (Kyle: "I notice a lot of redundancy", "Ensure portals to new zones are not just....middle of zone for no reason"): seven sheets of his, 168 pictures (`docs/gates_and_caves_art_prompts.md`, `tools/slice_gates_and_caves.py`). One picture used to do 415 doors and now none does more than 33. About 1,400 doors in the whole game have a look that goes with their country, or with what the place is (`tools/build_door_looks.py`, `world/door_looks.py`), roads that leave east or west have a pair of posts, and the ways out show light and no sky, so they're right at night too. Boats, bells and wrecks vary as well. Nineteen gates that stood in open ground were moved to a cliff, a shore or the edge of the map (`tools/find_gate_spots.py`, `world/homebrew_zones.py`). `tools/qa_door_looks.py` keeps all of it that way.
- **The full check run over T2 (78 checks)** found five things, all fixed: the island's eleven factions had blank tabards, and each has an emblem of its own now (`tools/thunvald_tabards.py`); their food sold for less than the auction house needs it to; the 44 pieces of gear that the island's factions teach couldn't be upgraded, because they named a material with no kit; a Restoration druid could cast Healing Touch 45 to 63 times on one bar, after a talent pass made it 40% cheaper (it's 22% again, and Tranquil Spirit heals for more as well); and the Dungeon Atlas still quoted the raid numbers from before the bosses were refitted to last about twenty turns.
- **Day, night and weather in the open world** (Kyle: "So can we get day/night and weather in game?"): 162 maps in 34 regions, on the clock that the town and the auction house run on, so a day's an hour of play. Windows and lamps come up at night, a fight's painting has the same hour and sky, and the corner of the map says both (`world/daylight.py`, `ui/sky_light.py`). The weather's mild and it suits the country (Kyle: "So logic is CRITICAL"): snow and never rain in Winterspring, next to nothing in Durotar, and storms only over a jungle or off an ocean. `tools/qa_daylight.py` holds it to that.
- **A T2 raid boss lasts about 20 turns on every difficulty** (Kyle: "A raid boss should be about 20+ turns, no?"). Normal was fitted first, and Uncharted, Untamed and Unbound after it, 126 fights in all (`tools/fit_raid_tiers.py`, `data/raids/tiers.json`).
- **What you're wearing, next to what you could buy or pick** (a friend of Kyle's, at the auction house: "they don't show me a comparison of what I am wearing currently"). The auction house, the vendors and the quest rewards have a face for everybody in the party to compare with, what it'd change, and damage per second on every weapon (`ui/compare_cards.py`). A green arrow in the auction house's list means that it's an upgrade for somebody.
- **A recipe says who knows it already**, at the top of its card, and "Known" beside its name in the auction house's list (`ui/recipe_tooltip.py`).
- **What a recruit brings to eat and drink is in your bags** (a friend: "They have been but I can't access it"). It had stayed in the recruit's own, and no screen shows those. An old save's comes over when it's loaded (`world/pockets.py share()`, `tools/qa_pockets.py`).
- **Every talent says plainly what it does** (Kyle: "Let's make every talent crystal clear"). About 90 of them had wrong numbers in their text, so it's written from the talent's own numbers now (`combat/talent_words.py`), for all 2,955. The Legionnaire's "what you give back" is Retaliation everywhere.
- **Skills and effects in a talent's text are links** (Kyle: "we embedded a hyperlink that you can hover over"): blue, underlined, and pointing at one opens its own card (`combat/talent_links.py`, `ui/screens/talent_tree_screen.py`). General things such as Frost damage aren't links.
- **Talents that did nothing, or next to nothing.** Seven took a share off a cooldown so short that it rounded back to the same number, six gave everything at the first point, two threat talents (a Druid's and a Warlock's) turned threat negative, and about 180 more were worth too little for a point. Two of the Tideweaver's gave 10% chance to hit a point and give 3%. `tools/qa_talent_words.py` checks the words, the numbers and every link.
- **Four things a friend of Kyle's found playing** (30 Dec): Roasted Meat and the other six plain foods only gave their stats, so they weren't in the Eat (F) slot and didn't heal. They do both now, and Spiced Wine is a drink. A ruined farmhouse and a hay bale had a white box painted round them, and both pictures are gone. A hidden way in went dark again as soon as you'd walked over it: once it's found it stays lit, and standing on any way through says "Press Space to go through".
- **Eleven factions for Thunvald** (`docs/thunvald_factions.md`): 110 pieces of gear, 44 patterns, 88 scrolls, eleven mounts, tabards and titles. Shut with the rest.
- **Every quest in Thunvald was paying Orgrimmar or the Forsaken** (642 of them). They pay the people who asked (`tools/build_thunvald_factions.py`, `tools/qa_factions.py`).
- **"Tabard of Small Table"**: a faction with "The" in its name keeps it on its tabard now, all 27 of them.
- **Thunvald's crafting is 339 recipes** in eleven trades, up from 150 (`docs/thunvald_crafting.md`, `tools/qa_thunvald_crafting.py`).
- **The mechanics on high Mythic keys hardly hurt.** They grow with the key, and all ten keys are fitted again (`docs/mythic_keys.md`, `tools/qa_mythic_keys.py`).
- **Healers stopped being able to run out of mana** somewhere in T1. Intellect and Spirit still give all of their power and crit, but past a point they give less mana (`entities/mana_curve.py`, `tools/qa_mana_curve.py`). No spell costs more than it did.
- **A raid boss who bled out in the middle of its short phase left the phase behind.** Whoever was in the Mourning Mother's cloak had to finish what was in there alone, at five times her health. The phase goes when the boss does (`combat/encounters/raid.py`; `tools/qa_short_ends.py` kills all 56 raid bosses that have one in the middle of it).
- **More than half of jewelcrafting was taught by a trainer.** Twenty of Thunvald's cuts turn up on people up there instead (`tools/qa_recipe_sources.py`, which knows about Thunvald's own drops now).
- **Thunvald's mythic gear cost what T1's does.** Fifty Crowns would've bought an item level 86 chest, so whoever had been saving could've had a set on opening day. It costs what raising an old one that far would, and its heroic pieces are three times the Marks (`world/shelf_prices.py`, `tools/qa_thunvald_gate.py`).
- **Thunvald's one solid island on the world map** (Kyle: "So why is the entire T2 island not one complete map and it has gaps bro?"), and it's got his painting. The countries had been put down as loose squares while they were being built.
- **Every country in Thunvald has battle paintings of its own**, all off Kyle's sheets, and so do the raid fights that were borrowing them.
- **The T2 sets, weapons and armor have their own icons**, off Kyle's thirteen sheets (`tools/t2_loot_icons.py`, and `--check`).

## 29 Dec 2026 (the rest of T2, and it's all shut with Thunvald)

- **The Three Nights** (8 bosses), **Longfall** (4), **the Eighteen Thrones** (13) and **the Nine of Thunvald**: `docs/three_nights_raid.md`, `docs/longfall_raid.md`, `docs/eighteen_thrones_raid.md`, `docs/t2_hunts.md`. With Himmelhval that's the 42 bosses that Kyle agreed. Checked by `tools/qa_raid.py`, `qa_raid_tiers.py`, `qa_raid_loot.py` and `qa_t2_hunts.py`.
- **A fight's painting changes with its phases**, in every T2 raid (`tools/raid_scenes.py`).
- **The T2 class sets**, one for every class and a version for every spec (`docs/t2_class_sets.md`, `tools/qa_t2_sets.py`), and four more ranks for the class weapons.
- **Crafting goes to 350** (`docs/thunvald_crafting.md`, `tools/qa_thunvald_crafting.py`; `tools/qa_craft_walk.py` walks it).
- **Sixteen countries were asking for an herb that doesn't exist**, so those spots were empty. The new herb's there now, and the check looks at every zone's list.
- **A material's tooltip could name a country that hasn't opened** ("Gathered in ..."). It leaves them out (`world/material_sources.py`).

## 29 Dec 2026 (the first T2 raid)

- **Himmelhval is built,** and it's shut with the rest of Thunvald (`docs/himmelhval_raid.md`). Eight bosses in three phases or so each, and no two ask for the same thing; four maps; eighteen kinds of trash, and each one does a small version of what its map's boss does. 158 pieces of loot at item level 86 (89 off the last), a mount, a key and two quests. All four difficulties are fitted, against a party in what they'd really have on.
- **A tier 2 raid says its own item level at the door** (`item_level` in `data/raids/raids.json`, `world/raid.item_level`). They'd all have said 75.
- **A raid in a country that's shut keeps quiet too:** nothing in the achievements or the Atlas until it opens (`tools/qa_thunvald_gate.py` checks the raids as well now).
- **Nine things from the class weapon quests had no picture.** They've got one (`tools/qa_item_icons_present.py`).

## 28 Dec 2026 (a new class)

- **The Legionnaire, class 32,** from an idea by a friend of Kyle's. Plate, and physical underneath, and he runs on Force: one bar that every spec fills its own way. **Requital** is a tank who hits back at whatever hits him, always, in fire, frost, storm or stone, and it's about 60% of his damage. **Ravager** builds Force by swinging and spends all of it on one blow, and the next swings carry on into a second enemy. **Cataclysm** draws back and throws, and what a throw leaves on the ground changes the next one. 55 skills, 84 talents, a T0 and a T1 set with a version for each spec, a class book with three trinkets, and a place of his own in the Constellation. The rules are all in `combat/force.py`; `tools/build_legionnaire.py`, `_talents.py`, `_sets.py`; `tools/sim_legionnaire.py` plays him, and `tools/qa_legionnaire.py` checks that he does what he says. Kyle: "Remember this tank is a retaliation tank before anything else! So it will have an element of passive play. With elemental complexity." So he does about half to nine tenths of his damage with only his shield up, and the last row plays itself: his bar spills over at everybody, his own blows carry the element too, and he picks himself up when he's nearly down. Kyle painted all of his pictures the same day: 143 icons, both sets, the class icon, the stamp in the spellbook and the helmet behind his stars (`tools/slice_legionnaire_art.py`).
- **Six Legionnaire recruits** (156 to 161 in `docs/recruits/README.md`), each in a newer zone that had nobody: Davit Sargsyan in the Underbed, Brody Kowalchuk in Auberdine, Amadou Sarr in the Wandering Wood, Adnan Begic in the Backwater, Vikram Dahiya in the Undelivered and Itzel Solares in Arrebol. Two to a spec. Everything a recruit has: three traits and a Sworn skill, a two-way arc, a three-part quest with a fight in it, eight arguments, nine group scenes, six friendships, letters, a keepsake, and a house in The Claim. Kyle's own art. (`tools/build_legionnaire_recruits.py`, with what they say in `tools/legionnaire_recruits/`.)
- **He sits where he should with the others:** all three specs close to the middle at every tenth level (`data/balance/spec_auras.json`), and as hard to kill as a Warrior or a Guardian (`tools/sim_tank_survival.py`).
- **A class can join the Constellation without moving anybody's stars** (`LATE` in `tools/stars/classes.py`). The Legionnaire's part is out between two arms of the spiral, and his landing is one step from everybody else's. All 17,773 older stars are exactly where they were.
- **The class paintings show through the talent panel.** The blue panel used to cover nearly all of them. Now each scene comes through inside the gold frame, for all 32 classes (`through_panel` in `ui/backdrops.py`; `THROUGH` is how strongly). The Legionnaire has a painting of his own.
- **Twelve talent pictures were cut badly,** with black bars down the side or half of the picture gone. They're whole again.

## 28 Dec 2026 (morning)
- **Party Buffs on the Party screen crashed the game,** since last night's change to the stat book. It opens again. `tools/qa_effect_tooltips.py` opens it.
- **Every dungeon in Thunvald has its mythic wing:** sixteen maps, 32 bosses with fights of their own, 48 new creatures, 144 drops and trinkets, 32 Storied pieces, and one new trick for each of the 96 ordinary bosses (`tools/handbuilt_mythic_wings_24.py` to `_27.py`, `docs/mythic_design.md`). Locked with the rest of Thunvald.
- **Mythic keys go up to +10,** one ladder for the whole game. The older dungeons go past +4 once the Fallen Bluff's been beaten on Unbound. The player picks the key: the door starts on the last one you ran, and any key that you've beaten anywhere is open everywhere (`world/mythic.py`, `tools/qa_mythic_keys.py`).
- **A mythic wing can't be left off the list of dungeons any more** (`world/zone_classification.py` reads them from `world/mythic.WINGS`).
- **Three of Thunvald's Storied daggers were never in the game,** over a typo in the rows. They are now.
- **More than four hundred two-handers couldn't be put on.** Staves, polearms and big weapons from quests, rares and bosses (most of them level 20 and up) said "two_hand" for their slot, and a character has no such place, so clicking them did nothing. They go in the main hand now, the ones already in somebody's bags too (`entities/item.py`). `tools/qa_every_slot_fits.py` checks all 31,830 pieces, and `tools/finish_zones.sh` runs it.
- **Thunvald has its callboards:** one in each of the fifteen countries' towns and one in the capital, and 225 notices, fifteen a country (`tools/callboard_zones_n.py` to `_q.py`), with a heroic daily for each of its sixteen dungeons. No board anywhere has any of them until Thunvald opens (`world/callboard._shut`, checked a whole year of days by `tools/qa_thunvald_gate.py`).
- **A callboard puts the notices about where you're standing first.** They'd been mixed in with every other zone's.
- **The Constellation's paths are easy to see now.** A friend of Kyle's: "they can be difficult to see. Some of the paths vanish due to the coloring". Every path and small star has a dark edge under it, the colors are a good deal brighter (what you could take next is the brightest, after what's lit), and the names are drawn over the paths. `ui/screens/constellation_screen.py`, PATHS.

## 28 Dec 2026 (overnight: the four far countries)

- **The marks quartermasters had Thunvald's heroic drops for sale while it was locked.** Anybody could've bought them. A shelf leaves out what's from somewhere that you can't go yet now, and that goes for the dungeons behind a prestige too (`world/vendor_stock.not_yet`). `tools/qa_thunvald_gate.py` checks every shop.
- **A dungeon's heroic-only piece is at the level that its heroic pays.** Twenty-nine of them were item level 66, whatever the dungeon was: Thunvald's, the prestige dungeons', and Moonglade's and Silithus's. Three trinkets among them did nothing, and now they do.
- **A few named places lay under bigger ones, so nothing in them was ever theirs:** all of Nordglim's, and one or two in each of seven others. The big one goes first in the list now, and `tools/qa_town_safe.py` checks.
- **Thunvald's sixteen smiths each have a piece or two that only they sell**, like every other smith. `tools/finish_zones.sh` is the whole order of what to run after new zones, and every check.
- **The long check, run after the four were in, found four things, and they're fixed:** two gem patterns had lost their vendors (`tools/build_heroic_rewards.py` took them off, and it puts them back itself now), eleven rare pieces of Thunvald's shared their exact stats with another, two pieces had names that read like loot prefixes, and Isbrodd was drawn a little over Regndal on the continent's map. `tools/vary_clones.py` can now vary a healer's piece that's all healing and mana. **Run `tools/qa_quest_overhaul.py` after every batch of zones: the shorter list doesn't cover it.**

- **Glodmark, Nordglim, Isbrodd and Dypnatt**, and that's all of Thunvald's step 3 (item level 80 to 83), still behind the lock. A town on an anvil, a town on runners, a town on one rope, and a town that's a net. Each has a dungeon with a heroic-only boss, two caves, 20 or 21 quests with one chain that leaves the country, three rares and ten Storied pieces (`docs/thunvald_plan.md` has the list).
- **One of Stenhald's cellar paintings had a pale edge** left over from being cut out. It's gone.

## 27 Dec 2026 (overnight: the North Door's open)

- **Regndal**, the first country of Thunvald's step 2, still behind the lock (`docs/regndal_brief.md`): a rainforest with a town on ropes, a dungeon, two caves, 22 quests, 19 townsfolk, three rares, ten Storied pieces. Stenhald's North Door goes to it.
- **Holmgang, Stenmel, Tordenvik and Myrvann**, and that's all of step 2 (item level 77 to 81). They go on from Regndal: a lake of duels, a white desert where the sand used to be statues, a coast where they farm the lightning, and a fen that isn't on any map. Each has a town of its own, a dungeon with a heroic-only boss, two caves, 19 to 23 quests with one chain that leaves the country, three rares and ten Storied pieces (`docs/thunvald_plan.md` has the list).
- **The Unmapped came up empty from its second depth on.** Yesterday's rule that what's dead stays dead was remembering the last depth's. Each depth starts fresh again (`world/dungeon_memory.py`, `tools/qa_unmapped.py`).
- **A plank at the end of Skarhavn's pier couldn't be walked on.** A door's frame is only drawn, and it doesn't hold a tile shut any longer (`world/npc_clearance.py`).

## 27 Dec 2026 (Kyle's first evening as a Tideweaver)

- **Messages over the map went before you could read them.** They stay up for as long as they take to read (`notice_time`), the next one waits its turn, and you can click one away or hold it with the mouse. What companions say stays longer too.
- **A mythic wing's way out took you out of the whole dungeon**, so you'd miss a last boss that came after it. It puts you back at the wing's door while he's standing, and what's dead stays dead until you're outside (`world/dungeon_memory.py`, `tools/qa_dungeon_memory.py`).
- **Mythic gear says which key it's from** ("Mythic +1"), and you can hover over a mythic run's name and its affixes, on the map and in a fight, to read what they do.
- **Companions' rings** had no picture, and they'd only go in the first ring slot. Both are put right for the ones that people have already.
- **Every recipe has a card when you hover over it**, gems and figurines too.
- **Companions repeated a pep talk at every dungeon's door.** A moment that comes round again and again waits for about thirty other scenes, and what's been said is kept in the save.
- **Companions aren't so "feed me".** They come with food and potions for their level, and now and then with an enchantment (about half of them) or a rune (about a third). Leave one at home for a day or more of the market's and they've filled their bags again and maybe seen to something else. They never touch what you gave them. `world/pockets.py`; `tools/qa_pockets.py`.
- **Everybody has the stat book.** Stats on the Party screen opens the hero's own book at whoever's picked, with everybody's faces down the side to turn to. The old list of numbers that ran under the buttons is gone, and so is the gold frame.
- **"bro got acromegaly"**: 91 of the 160 portraits aren't square, and the Party screen squashed them to fit. It takes the square of them now.
- **"binding second hearthstone does nothing"**: the bind worked, and the only way to use it was a button in the Collection. It has half of the Hearth button now, and Shift+H.
- **Storied things go on past Chapter 5**: 6, 7 and 8 (item level 78, 81 and 84), for a raid cleared on Uncharted, Untamed and Unbound, 40 Waymarks each. It says "Chapter 7" and never "of" anything, and each five chapters have a color of their own (`world/storied.HUES`). The Story Book shows five at a time.
- **Levels 1 to 9 are evened out.** The hidden evening-out of the damage specs was only ever measured from level 10, and under that 111 of 216 were more than 10% off the middle, from 0.56 to 1.77 of it. They're measured at 3, 6 and 9 now (`data/balance/spec_auras.json`), and about 30 are out, nearly all of them by under 20%. Before the first talent point you get the middle of your class's (`combat/ability_scaling._no_spec`). `tools/sim_dps_parity.py --levels 3,6,9 --turns 15`.
- **The constellation is a galaxy**: 17,774 stars (12,768 before), on six arms and in the dark between the rings, 17 new kinds of rule, and eight ways between the arms: three snakes that look nothing like each other, two ladders, a railway, a bridge and a kite. `tools/build_constellation.py`, `tools/stars/more.py`; `tools/qa_prestige.py`.
- **Every big star has a name of its own** (558 of them, `tools/stars/titles.py`), where they'd been "Arms Warrior: Stats" or four options with "or" between them. What it's for is on the line underneath. Long titles wrap.
- **"we should have an option to see a total count of what stats we got from our prestige"**: Everything My Stars Give Me, on the constellation, for each character. `world/star_totals.py`; `tools/qa_star_totals.py` checks that everything a star can give has words.
- **"hitting begin again after doing Atlas's quest does nothing"**: it began whoever's sky you were looking at, the question whether you're sure was hidden under the buttons, one of the places to wake up covered the top of the button, and when it had worked nothing said so. It's you unless you pick somebody else, the question's in the open, and a card says what happened.
- **10 points a prestige, and 25% more experience each up to 150%**, with a switch. **A world buff every week** (`world/world_buff.py`).
- **The quest list stops above the Home button** with a full party.
- **The Tideweaver's shared spells are on her specs' ribbons**, and the spellbook says where a spec's skills come from when you haven't got one.
- **A plain Attack is the same thing for everybody.** Cultist, Primalist, Runemaster, Starcaller, Stormbringer, Sun Cleric and Venomancer had 42 damage of their own left in it, so a Stormbringer's staff out-hit a Tinker's polearm. Its card says one thing once too.
- **`tools/qa_odd_one_out.py`** compares a class with all of the others: the plain Attack, what a talent point's worth, and whether a spec's own skills beat a plain swing. It found Hammer of Wrath, Exorcism and Sentinel Glaive hitting too softly (raised; Sentinel Glaive's card also claimed two things that it never did), and four talents worth far less than the same kind elsewhere (Scalding Light, Lightbreaker, Dark Ranger and Duskwood Renegade, raised).

- **Last-row talents do something now** (a last-row talent worth 8 Mana a turn, another worth 2% crit). The Tideweaver had eight like that and they're all rewritten: less damage taken at the crest, a big heal the first time a hit nearly kills you, High Water setting off your currents, Mana for holding the crest, crits that lay Pressure, more damage at 5 Pressure, row spells that grow with the number of enemies, and Rogue Wave always striking critically out of a full Groundswell. Also Marked for Death (Beast Mastery), Gate of the Sun and Vindicator (Sun Cleric) and Power Engraving (Runemaster). Damage stays inside 3% of the middle of the pack (`tools/sim_dps_parity.py`). `tools/qa_capstones.py` tries each one with and without.
- **A talent says which spells it works on.** "Your blood spells" and "your finishers" are followed by a line with their names (`combat/talent_text.affects`), on 174 talents.
- **Current is Cleansing Current**, since Mending Current is a different spell, and every heal that counts as a current says so. "Heal once at once" is gone.

| What | What fixed it | What keeps it fixed |
|---|---|---|
| "if we still have the item, we can buy it back... now two players have the same storied item" | `world/storied._places` read worn gear as the save's words for it, so a Storied thing you had on counted as lost. It looks at what's worn now, and `put_by()` looks at recruits who've gone home, your cellar and the post as well | `tools/qa_storied.py` one_of_each |
| "after buying it back the option to buy it back again is gone" | You can buy it back every time that it's really gone | the same |
| "this reads as me getting 4 quest items not as getting 1 and having 4" | The loot window says how many the fight gave you, and "4 of 8" (or "13 in bags") at the end of the row. Two drops of one cloth are one row | `tools/qa_loot_counts.py` |
| "it should show who in our party can use it and who it'd be an upgrade for" | `ui/gear_fit.strip`: a face and a line for each, under every quest reward and under the card of any gear in the loot and chest windows. The reward cards have the item's picture on them too. A caster's piece counts as an upgrade for a healer now | the same |
| "when i killed a rare in the starting zone Diego commented that we completed a full dungeon" | `world/conversations.on_fight_won` took any boss at all for a dungeon. It's a dungeon's last boss now | the same |
| "i cant see my level" | A title took the level's place on the hero's frame. It has a line of its own now (`ui/unit_frame.py`) | |
| "why do only some of these have hover over effects to show what each stat gives? like i have 15 sp, how?" | Every row of the character sheet has one: what it does, then what gives it, measured (`ui/stat_tooltips.py`). They'd only been joined up on the Party screen | `tools/qa_sheet_tooltips.py` |
| "anyway we can click the blue thing and it shows where the subzone is? im lazy" | Any line in the journal that says where something is opens the map on it, with the place lit up, and shutting the map goes back to the journal. A boss on a dungeon's lower floor shows the way in from outside (`world/quest_spots.py`) | `tools/qa_quest_map_links.py` |
| "Why is each class not uniform?" | They are, but for the Tideweaver's Spirit, which was Kyle's own choice (20 Dec). The stat cards say where a class's spell power comes from | `tools/qa_stat_tooltips.py` |
| "pets should get an icon too" | `ui/pet_face.py`: the picture of the spell that makes it, or the beast that a Hunter tamed, in the turn order, on the targeting list and on the pet's own bar | |
| "its weird that a large rare pushes itself to the right when its not under its hp tab" | One big foe has its name and bar over its head now | `tools/qa_enemy_strip_fits.py` |
| "can we make the quest accept screen a bit less.... "meh" like....its boring" | `ui/quest_page.py`: whoever you're talking to stands on the left, in the place where they live, and every reward has its picture. The navy cloth and the candlelit desk stay, and nothing's cartoony (Kyle: "i dont want to lose the elegant blue background", "i do like the improved reward screen though") | `tools/qa_dialogue_layout.py`, `tools/qa_reward_cards.py` |
| "also hots dont work out of combat" | A heal over time was counted in combat turns, so out here it took its mana and waited for the next fight. It ticks every three seconds on the road and on the Cast screen, and it shows beside the buffs | `tools/qa_hots_outside.py` |
| "we should have how many outtings are left on this page and also their mood" | Mood and Outings are at the top of the Party screen's Relationships tab | `tools/qa_party_screen_tabs.py` |

## 27 Dec 2026 (a recruit's Gear screen)

| What | What fixed it | What keeps it fixed |
|---|---|---|
| "recruit inventory should be their overworld sprite": Diego was a stock blacksmith | `ui/figure.py` looked recruits up with a function that doesn't exist, and a catch-all hid it, so everybody got a stock body for their race. It draws the recruit's own picture now | `tools/qa_recruit_figure.py` |
| His name was cut off on the little plate ("Diego Salaza") | A first name goes on the plate when the whole of it won't fit. It's all there at the top of the screen | |

## 27 Dec 2026 (one hit kills everything at level 1)

| What | What fixed it | What keeps it fixed |
|---|---|---|
| "why is salt lash one-shotting things at lvl1" | It isn't the skill: Saltlash takes about 13% of a Deathknell creature at level 1, in the middle of what all the classes' first skills do. The Testing menu's one-hit kills switch is kept outside the characters, so it stays on for a new one. Every fight says so in its log now while it's on | the line in `ui/screens/combat_screen.py` |

## 27 Dec 2026 (Thunvald, behind a lock)

Kyle: "you can wire in the portals and lock it behind clearing Fallen Bluffs on Unbound. Just so people don't go there." The plan and what's still to do is `docs/thunvald_plan.md`.

| What | What fixed it | What keeps it fixed |
|---|---|---|
| There wasn't a second continent | The first step of Thunvald, level 60 and item level 74 to 76: six countries and the capital, each with a dungeon and two caves: **Skarhavn, Vidmark, Sunnavang, Kvernfoss, Barskog, Haugland and Stenhald** (a brief for each in docs). All three roads meet at the capital now | the usual checks |
| Thunvald's battle backgrounds were props stood on a floor, and they looked like cartoons | Kyle painted 32 ("bro these are too cartoony"), and the other 25 borrow a painting in another light (`tools/thunvald_paintings.py`) | `qa_combat_backgrounds` |
| The capital was made of village cottages | Kyle's four sheets: landmarks, city buildings, street things, and 24 ordinary giants. 141 more people live on the continent, and every giant's got a picture that suits who they are (a good many of the women had beards) | `qa_townsfolk`, `qa_npc_appearance` |
| Three ways in, one from each continent | A skiff at Aurelion, a zeppelin in Durotar and a giants' stair in the Hinterlands (`world/homebrew_zones.py`) | `tools/qa_portals.py` |
| Nobody should get in yet, or hear about it | `world/zone_gates.ZONE_NEEDS_RAID`: shut until you've beaten the Fallen Bluff on Unbound, and until then it's not in the dungeon finder, the Atlas, the achievements, the Storied count, a friend's letters or on the world map | `tools/qa_thunvald_gate.py` |
| A cutscene for each way in (Kyle's twelve paintings) | `world/cutscenes.py` WAYS_IN: a scene can belong to a door now, and there's a keepsake for each that plays it again | |
| Giants were our size | 2.1 to 3 times ours, on the map and in a fight | `ui/tilemap_renderer.py` KHARAD_TALL |

## 27 Dec 2026 (Arrebol)

| What | What fixed it | What keeps it fixed |
|---|---|---|
| Caelora was thin between 22 and 24 | **Arrebol**, off the Crownlands: every sunset comes down as dust and leaves a stripe on the hills. A town, a dungeon of five bosses and a heroic one, two caves, a mythic wing, 28 quests, 3 rares, 20 Storied pieces (`docs/arrebol_brief.md`) | the zone checks, `qa_mythic`, `qa_storied`, `qa_quest_overhaul` |
| A cave's floor could only change color along its tiles, so rings came out as steps | `floor_shapes` in `tools/cave_kit.py`, with contours, petals and heaps | the painting |

## 27 Dec 2026 (what a friend sees you as)

Kyle: "a druid in bearform can still be in bear form but rocking a creature sprite skin?"

| What | What fixed it | What keeps it fixed |
|---|---|---|
| A creature skin over a shapeshift form | It already worked: the skin's drawn over the form, and the form, its numbers and its abilities stay. It had no check | `qa_coop_worn` |
| In co-op a friend was always drawn in their own body: no shapeshift form, no creature skin, no mount | They're sent with the rest of the look (`world/collection.py` worn_now, `coop/session.py`, `ui/coop_overlay.py`) | `qa_coop_worn` |
| The co-op monkeys called the harness's switched-off saving a refused save | They ask first (`tools/monkey_play.py`, `tools/coop_player.py`) | two linked games, 27,000 steps, no crash |

## 27 Dec 2026 (last bosses, old checks, and 220 quests)

- **Thirty-two last bosses have pictures of their own** (`docs/t1_boss_art_prompts.md`, `creature_sprites.LAST_BOSSES`): they'd been wearing somebody else's, or an old one in new colors. Every dungeon's last boss is his own now. Four raid bosses were on the list by mistake and keep the paintings that they had.
- **`tools/gate_known.txt` is empty.** All 18 checks that were failing on 26 Dec pass. What was really wrong: a new character came out looking like the last one that was made, item cards were a little see-through, eight ore and wood nodes didn't fit their zone, a ring had no tool for its recipe, two crafted things shared an epic's icon, 180 ratings read as a percent, two Erythra shops sold stock from ten levels down, and pillars stood inside each other in the Tallows. The rest were checks that had gone out of date.
- **220 more quests that open with a prestige**, 497 in all: Wide Roads, Salt Roads, By the Wayside, Up Country, Second Ends and Round Again (`tools/wide_roads.py`, `salt_roads.py`, `wayside.py`, `upcountry.py`, `second_ends.py`, `round_again.py`).

## 27 Dec 2026 (Erythra, and the world maps painted)

- **Erythra**, 27-30, prestige 5 (`docs/erythra_brief.md`): a town, the Warmworks and its mythic wing, two caves, three rares, 24 quests, 18 Storied pieces. Prestige 5 has four maps. The snow falls in a beat on the screen (`world/zone_effects.py`).
- **All five world maps are Kyle's paintings** (`assets/ui/world_map/*.webp`, `docs/world_map_art_prompts.md`). Every zone's marker sits where the painter put the zone (`data/world/world_map_painted.json`). Where you haven't been is under mist. What's underground has a panel at the side.
- **The Far Shores had half a map.** The sea is on one now, and the Unwound Hours' tab is there from the start. Kyle: "What about the farshore", "Far shore also has CoT though bro. We need that map".
- **The names don't flood it.** Zoomed right out there's one name for each country (Winterspring, the Barrens), then the dungeon and cave markers, then every zone and town. Kyle: "We need to find a way so the map isn't flooded with text".

## 27 Dec 2026 (real names for the zones behind a prestige)

Kyle: "Currently they're descriptions and not names". The Round Road is **Wendway**, the Colorless Country is **Madderfell**, the Petrified Sea is **Malachar**, the Upside-Down Forest is **Underbough**, the Drowned Cathedral is **Vespermere**, the Bone Country is **Ossara** and the World Below the World is **Nadir**. Files and picture folders keep their working titles. Saves are turned over as they load (`core/save_system.py` new_names). A new zone gets a name before it's built.

## 27 Dec 2026 (keys to +4, and what the gate caught)

- **Mythic +2, +3 and +4** in all 109 dungeons with a wing: item level 78, 80 and 82, opened one at a time by beating the wing, picked at the door. Crowns raise mythic gear up to the highest key you've beaten (`docs/mythic_keys.md`). Guard: `qa_mythic_keys`.
- **Heroic and mythic bosses were about to drop their ordinary items**: the raid difficulties' "normal" was read as a difficulty in dungeons too. Caught by `qa_mythic` before it went out; `qa_heroic` asks the way a fight does now.
- **24 more prestige quests**: 16 in the cities (`tools/city_roads.py`: six in Orgrimmar, six in the Undercity, four in Aurelion) and eight dungeons gone back into (`tools/deep_ends.py`), at prestige 1 to 10. 277 in all.
- Four new zones grew herbs that don't exist, two of their trainers taught trades that don't exist, one wing's way out was painted over by a door, and the Tideweaver's damage trinket left out the spell that Tempest casts most.

## 27 Dec 2026 (prestige-only zones: Prestige 1 finished, Prestige 5 begun)

Kyle: "Try to have about 4-5 maps per prestige band." Each has a town, a dungeon with a heroic-only boss, a mythic wing, two caves, three rares, Storied pieces and 21 to 26 quests.

| Zone | Levels | Prestige | Dungeon | Brief |
|---|---|---|---|---|
| The Upside-Down Forest | 31-34 | 1 | The Crown | docs/upside_down_brief.md |
| The Colorless Country | 43-46 | 1 | The Vat House | docs/colorless_country_brief.md |
| The Petrified Sea | 51-54 | 1 | Full Fathom Five | docs/petrified_sea_brief.md |
| The World Below the World | 37-40 | 5 | The Well of Embers | docs/world_below_brief.md |
| The Bone Country | 47-50 | 5 | The Long Bone | docs/bone_country_brief.md |
| The Drowned Cathedral | 56-59 | 5 | Evensong | docs/drowned_cathedral_brief.md |

Guards: qa_prestige, qa_portals, qa_mythic, qa_storied, qa_quest_overhaul.

## 26 Dec 2026 (eighteen checks that had been failing)

| What | How |
|---|---|
| Barnaby Coldbyre, the clerk in Booty Bay who starts The Hush off, was placed off the edge of the map, so nobody could hand the quest in to him | On the wharf at (63, 33) |
| No quick way out past the last boss of 58 dungeons with a mythic wing | `tools/build_fast_exits.py` does the wings too (`data/world/wing_exits.json`). Guard: `qa_dungeon_fast_exits` |
| Tideweaver healers gave their party no Mana | Tidebond gives health and Mana. Guard: `qa_long_party_buffs` |
| Two trainers taught trades that don't exist | Post Office in the snow globe teaches Tailoring, and the wishing well's clerk teaches Enchanting. Guard: `qa_profession_trainers` |
| 15 smiths had no piece of their own to sell | `tools/build_shop_uniques.py --write`. Guard: `qa_shops` |
| Four elixirs had no picture, and three gems and a herb had a square behind them | `tools/tint_missing_consumable_icons.py`. Guards: `qa_item_icons_present`, `qa_gems_from_ore`, `qa_gather_icons_clean` |
| Six people stood under a building's roof | Moved. Guard: `qa_npcs_clear_of_props` |
| Three quest items dropped too seldom for how many were wanted | 75%. Guard: `qa_hunting_and_quest_drops` |
| Fourteen zones' fishing pools were the default ones | Chosen. Guard: `qa_fishing_pools` |
| The Big Slow One's questions ran into the Close button | One question fewer. Guard: `qa_dialogue_layout` |
| Six checks that were wrong about the game | Put right: recruits in dungeons, Atlas's cave, Storied trinkets, the old quest log's layout |

## 26 Dec 2026 (The Round Road, and mythics that go past 73)

- **The Round Road** (Prestige 1, levels 22 to 25): the zone, its town Number One, 23 quests, The Eighty-Eighth with its heroic, two caves, 20 Storied things, and a mythic wing (The Other Way Round) with two bosses. Everything in it came from art that we already had, and four sheets of its own.
- **Prestige dungeons pay more than the Far Shores**: their heroics give item level 72 at Prestige 1 and 74 at Prestige 5, and their mythic is a +1, item level 76 (`world/heroic.py`, `world/mythic.py`, `docs/mythic_design.md`). Guards: `tools/qa_mythic.py`, `tools/qa_dungeon_finder.py`.
- `tools/gate.sh` runs every check, two at a time, and lists what's new. `tools/gate_known.txt` holds what was failing already.

## 26 Dec 2026 (stable for a new player)

| What | How |
|---|---|
| Kyle: "ensure small github download", "Ensure quality even with compressions they look good" | The 46,653 pieces of map ground went from 2.29 GB to 1.77 GB (`tools/convert_chunks_webp.py --again`). Each new piece is measured against the old one, over the whole of it and at its worst patch; one that would show gets a gentler setting, and 4,351 stayed as they were |
| Kyle: "double check the UI and QoL things too" | Every menu opened on a level 1 character and looked at. Picking a target's on the battlefield (it was a black page). Quests, saves, the Esc menu and the barber are navy and gold. Enemy names have a plate behind them. The party screen said rows change damage, which they don't. Shorthand's written out. The spellbook has a key, V |
| Shoot and Wand on the bar of a class that can hold neither | Only a class that can use one starts with it (`combat/abilities._can_ever_use`) |
| Kyle: "Ensure frame rates. In major cities, each town" | `tools/frame_test.py --towns`: 102 cities and towns, 6.7 ms a frame, and the slowest is 13.8 ms where 16.7 is 60 a second |
| Kyle: "How sensitive does our game need to be to play co-op? 100% identical versions?" | A friend on another update can still join, and both sides are told in chat which build each has. A zip from GitHub now knows its own build number (`BUILD.txt`, `.gitattributes`), so it shows on the title screen |
| Does a new character carry anything over? | `tools/qa_new_character.py`: no. `tools/sim_newcomer.py`: alone at level 1, every class wins at least five fights in six |

## 26 Dec 2026 (193 more prestige quests, two more monkeys, and bosses that had been walled up)

- **193 more quests that only open when you prestige**, in ten batches: `tools/second_roads.py` (11 to 18), `middle_roads.py` (Ashenvale to the Wetlands), `far_roads.py` (the Badlands to Un'Goro), `high_roads.py` (the Steppes to the Plaguelands), `sky_roads.py` (Caelora), `deep_roads.py` (the sea and the Unwound Hours), `odd_roads.py` (the homebrew zones), `under_roads.py` (18 dungeons, two or three bosses each), `home_roads.py` (the first twenty levels, again) and `long_roads.py` (the middle and the high country, again). 253 in all: kills, things to gather, bosses, fights of their own, talks and errands, at prestige 1 to 10.
- `tools/build_climb_story.py` takes things to gather (`ITEMS`) and named bosses now, and finds every fight's place before it writes a file.
- **Two monkeys** (`tools/monkey_ways.py`): the delver walks every piece of the Unmapped to its boss, and the settler places everything that The Claim can build. The settler was clean.
- **Sixteen pieces of the Unmapped had their boss shut in a secret room** (the delver found it): the piece was cut from a map where the false wall lets you through, and once it's been cut out it's only a wall. `tools/build_unmapped_clips.py` leaves secret rooms out, and walks every piece it cuts before it keeps it. 3,385 pieces.

## 26 Dec 2026 (first steps again, Storied things for people who've come back, and keeping The Claim and the Unmapped up to date)

- **28 more prestige quests** (`tools/first_steps_again.py`): the four places that people start in, and the towns just after. Three a place at prestige 1, one more at 3, one more at 5. `tools/build_climb_story.py` takes any number of batches now; each is a file of its own.
- **37 Storied items that aren't there until you've prestiged** (`tools/storied_rows/10_again.txt`; `@3` over a row is how many times it takes). They aren't counted in the Collection before that either.
- **The Unmapped** is cut from 596 maps now (it was 369), so everything built since 23 Dec is in it.
- **The Claim** has 167 more props to build with, from every zone since 11 Dec. What's left out is by name now, so new art can't shift it.
- **`tools/qa_kept_up.py`** fails when either of those is behind the game, and says what to run.

## 26 Dec 2026 (the first quests that only open when you prestige, Asher's looks, and a monkey that climbs)

- **A story across climbs**: six letters and 20 quests that open at prestige 1, 2, 3, 5, 10 and 20 (`tools/build_climb_story.py`, `tools/qa_climb_story.py`). Its fights grow with your stars.
- **Asher**: four looks with a portrait each, changing as you climb (`world/asher.look`). A sixth letter at 60 asks you to Eclipsed Taurajo before you go up the Bluffs. Four more letters and 12 quests come at prestige 1, 4, 7 and 10 (`tools/build_asher_road.py`).
- **Letters after a prestige**: one that you've already followed up doesn't come again, its quest stays done, and what came after it opens again with whoever gives it (`world/prestige.by_letter`).
- **Six mounts** from prestige 5 and 20, the challenges Cruel Road, Alone and Never Fall, and eight different challenges kept (sheet PM1).
- **The climber monkey** (`tools/monkey_ways.py --way climber`): prestiges over and over with seven companions, and counts every epic all the way through. It found a crash when somebody levelled with full bags and something waiting in the chest, and white clothes piling up in companions' bags at every prestige. Both are put right.
- `tools/sim_quest_fight.py --level`: a quest fight against a party of its own level, with the fight's own tune.

## 26 Dec 2026 (prestige: nobody loses anything, and challenges)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Gear could be lost for good: a companion who caught up with you while they were at home had what they'd outgrown thrown away, and one whose save wouldn't load was made again from nothing | It all goes in Atlas's Chest, a tab of the bank with everybody's names on what's theirs (`world/atlas_chest.py`). What a prestige took off goes back on by itself | `qa_prestige` counts every named piece through a prestige, going home, catching up, a save and 60 again |
| Companions had to prestige one at a time, and one at home at 60 couldn't come with somebody at level 1 | Everybody with you begins again when you do, the ones at home keep up with your level, and nobody's more than three prestiges behind you | `qa_prestige` |
| The Claim's recall stone made you wait | It doesn't, once you've prestiged | none |
| One set of stars at a time | Six saved builds, changed for nothing | none |
| No reason to climb it a different way | Seventeen challenges, picked at level 1 and dropped whenever you like, that pay points, titles and achievements at 60 (`world/challenges.py`). The Difficulty window's locked while one's on | `qa_challenges` |
| No achievements for any of it | 47 of them, in Prestige and Challenges | `qa_challenges` |

---

## 26 Dec 2026 (the Prestige sky, rebuilt)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Prestige was percentages: it made a build stronger, and never made a new one | 12,768 stars (it had 5,639): abilities borrowed from other classes, 219 disciplines that change how a fight goes, raw stats, stars that work for whoever lights them (`docs/prestige_built.md`) | `qa_prestige`, the `stargazer` monkey |
| Choices were two options, and sometimes one of them was for another job | Four for every big star, all for the same job, and no downsides outside the keystones | `tools/build_constellation.py` refuses fewer than four |
| You could only go down from where you began, and every class's part looked the same | One spec goes up, the rest go down, lanes go to both sides, and a landing goes anywhere. The whole sky's bent, and no two clusters match | the builder's own checks |
| No way to plan a build before you could pay for it | "Plan a Build", saved with the character | `qa_prestige` |

---

## 26 Dec 2026 (Kyle's thirteen sheets, and a hidden level)

| What was wrong | What fixed it | Guard |
|---|---|---|
| 166 of the 677 dungeon bosses wore a picture that half the game wears: Aku'mai, Kresh and Mutanus were bears | Kyle drew 96 and 95 are on the bosses they were drawn for (`tools/slice_t1_finish.py`, `tools/t1_finish_names.py`). Lord Serpentis is still waiting for his | `qa_creature_sprites` |
| 29 of the homebrew maps, and Darkshore and the Hinterlands, borrowed somewhere else's fight background | 24 painted for them (`world/homebrew_zones.py`) | `qa_combat_backgrounds` |
| The Prestige sky was dots and lines | A figure of light behind each class's stars, a medallion for each keystone, crossing and legend, and a painted night (`ui/sky_art.py`) | `qa_prestige` |
| Atlas and Helada had stand-in pictures, and his cave told a story that wasn't his | Kyle's own art, a portrait when you talk to him, and the cave and his words put right | `tools/build_prestige_content.py` |
| None of the homebrew dungeons had a hidden level | The first has one, for 45 to 47, with two bosses and two Storied items | `qa_hidden_zones` |

---

## 26 Dec 2026 (behind the Old Light, and mythic bosses that nobody'd measured)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The Cut had no mythic wing, and the Old Light had no hidden places | The Slow Room, with the Runner and What the Salt Has Kept, a new ability each for the Cut's seven, and a skull zone (the Valley of Doves, 37 to 39) with a frontier zone past it (Eighteen Floors Down, 40 to 42) | `qa_mythic`, `qa_hidden_zones` |
| About 270 bosses in dungeons built since the first mythics had never been measured on mythic, and most of them hit far too hard there | Each one fitted by fights, the way that the first lot were | `tools/sim_mythic.py --old --new` |

---

## 26 Dec 2026 (the Old Light)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Caelora had one zone between 34 and 36 | The Salt Mirror (33 to 35) and the Red Lagoon (35 to 37): a salt flat that holds the sky you used to have, and the red country above it. Saltholm, the Cut on two floors, two caves, 30 quests with a choice at the end, 21 Storied items (`docs/old_light_brief.md`) | `levelling_zone`, `qa_quest_overhaul` |
| 173 lines in the Hush, Desolace and Dire Maul quests showed a backslash and an "n" on the screen where there should've been a new line | Put right in the quests and in the tools that write them | `qa_quest_overhaul` |

---

## 26 Dec 2026 (nine more hidden places)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Seven of the homebrew zones had no skull zone or frontier zone (Kyle: "you're not forgetting skull and frontier zones and Dungeons I hope") | Seven skull zones and two frontiers, from 11 to 49, and each one is somewhere on Earth: the Black Beach, the Sixteen Lakes, the Crater Floor, the Skeleton Coast, the Turlough, the Wet Season, the Garden Under the Roof, and past two of those the Tsingy and the Flooded Forest. 58 creatures with their own abilities, 18 bosses, 90 boss items, 30 quests and nine heroic-only epics | `qa_hidden_zones`, `qa_hidden_heroics`, `qa_secrets` |

---

## 26 Dec 2026 (everybody writes)

| What was wrong | What fixed it | Guard |
|---|---|---|
| 70 friends had no letters, so they never wrote | Seven each, in their own voices: 1,078 letters from 154 people, and no two of them say the same thing | `build_friend_letters`, `qa_friend_post` |

---

## 26 Dec 2026 (Asher)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "He will be something that will appear numerous times from 1-60 as he mails the player asking for assistance" | Five letters, about ten levels apart: Dreadmist Peak, the Demon Wastes, the Monastery's gate, the Altar of Zul and the Felbrand Crater. Fifteen quests, six fights, and he's at the foot of the Fallen Bluffs at the end | `qa_asher_road` |
| "When you go to assist him he will join your party and force someone on the bench for the duration of the quest. He gets a shit load stronger as the game progresses" | He's in the party while there's work to do and you're where it is, and whoever sat down gets up again after. A new ability every ten levels, and from 1.2 to about 2.8 times an ordinary damage dealer | `qa_asher_road`, `sim_asher` |

---

## 26 Dec 2026 (Prestige)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "very PoE like..so absolutely monstrous in size. For you and recruits. Everyone will start different zones" | The constellation: 5,639 stars, every class with its own picture and its own part of the sky, all 100 specs with stars of their own, 24 keystones, and a screen to look round it (X). `docs/prestige_built.md` | `qa_prestige`, `sim_prestige` |
| Prestige was a button at 60 for one talent point | Atlas writes after the first heroic, and teaches it in his cave in Winterspring. Back to level 1 with everything but your levels, 5 points a time and more from big clears, and how deep you can go depends on what's been cleared | `qa_prestige` |
| A pet's strength didn't follow its owner's when that changed with the pet already out | It does for stars | `sim_prestige` |

---

## 25 Dec 2026 (the mail)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "The mailbox is underutilized for our game and the recruits should behave closer to real humans" | `world/friend_post.py`. About every four levels one of your friends writes: something out of a dungeon (a present, or cash on delivery at a friend's price if it's good), materials or a recipe when you take up a trade or get to 100 in it, an order that you can fill for money from the mailbox, a word after a big boss, or only that they haven't seen you. 84 recruits have seven letters each in their own words (`tools/friend_letters/`), and nobody writes the same one twice | `qa_friend_post` |
| "Some quests you complete for people might send you gifts afterwards" | `world/thank_yous.py`: sixteen people write a day or two after you've helped them, to say how it turned out, with something to eat or drink | `qa_friend_post` |
| "Random dungeon finder too. Random heroic and mythic too" | Three buttons along the top of the Atlas, each one picking from what you've cleared on that difficulty. Mythics have "Find a group" now as well | `qa_dungeon_finder` |

## 25 Dec 2026 (the dungeon finder)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "a dungeon finder for Dungeons you've already done... For when players are feeling lazy" | `world/dungeon_finder.py`, on the pages of the Dungeon Atlas. A cleared dungeon (Normal or Heroic, never a hidden place, a raid or a mythic) has a button on its page. It fills whatever your party's missing from your bench, then friends, then 28 strangers in their own gear (`data/npcs/finder_strangers.json`), puts you inside the door, and puts you back where you were when you walk out | `qa_dungeon_finder` |

## 25 Dec 2026 (Auto-Battle)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle, for a friend: "make recruits act on their own... so you don't need to play them. I can not stress enough how this can be activated or deactivated" | `combat/autoplay.py`. A switch on the Menu, off for everybody; with it on, each companion gets their own button on the Party screen, off too; and a tag on their card in a fight takes them back for that fight. They're middling on purpose ("I don't want auto to be better than players though"): a party of them wins about two in three of the same dungeon bosses that a careful player wins seven in ten of, one in four on heroic, and one in eight in a raid. Your own character is always yours | `qa_autoplay`, `tools/sim_autoplay.py` |

## 25 Dec 2026 (the seventh eight mythics)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Forty-eight mythic dungeons | Fifty-six, each with a wing of its own (`tools/handbuilt_mythic_wings_7.py`), 24 more Storied items | `qa_mythic` |

## 25 Dec 2026 (walking between maps)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Every zone change made a soft-edged copy of every piece of ground that was never drawn, and held three copies of the floor | Each piece is loaded once, held once, and kept as a solid picture when it is one: zone changes took about half as long, and a map holds a third as much ground (`ui/sprite_loader.py`) | `qa_ground_once` |
| The tracker read all six thousand quests on every frame | The log is kept until a quest changes (`world/quest_manager.py`) | `qa_ground_once` |
| Twelve Storied items lay where nobody could get to them: walls, doors and people had been put there since (the magpie monkey found two) | All twelve have been laid down again, somewhere that you can walk to | `qa_storied.py --places` |
| Counting what Python had put aside took 60 to 125 ms, twice a zone | It is counted every other zone (`core/game_state.py`) | |

## 25 Dec 2026 (eight dungeons and their wings)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Eight homebrew dungeons were drawn as things: a boot, a cat, a dandelion clock, an ear, an egg, a sun with a cloud, a child's drawing of a house, a jug. Their mythic wings were a sock, a ball of wool, a clover, a fish hook, a fried egg, an umbrella, a kettle and a drip | A giant's camp, the den behind his chimney, a hall of lamps, the inside of the wave, a woven nest, a weather house, a farmhouse in the arms of a tree and a drowned temple, each with a wing that belongs to it. The Waking Side and Late Returns were redrawn too (`docs/place_standard.md`) | qa_mythic |

## 25 Dec 2026 (fourteen more)

| What was wrong | What fixed it | Guard |
|---|---|---|
| An hourglass, a horseshoe, a snowflake, a heart, a diamond, an envelope, a lighthouse, a padlock, a cradle, a moon, a warning sign, a candle, a wishbone and an axe | A waiting crypt, a burned camp, a hall with a sky in it, a grave, a cutting hall, a sorting office, a lamp at the bottom of a shaft, sealed stacks, a singers' hall, an unlit dome, a reactor hall, a gate chapel, a rib walk and a cut in the ground (`docs/place_standard.md`) | qa_mythic |

## 25 Dec 2026 (and eight more)

| What was wrong | What fixed it | Guard |
|---|---|---|
| A betting shop, a cot room, a hand, a wedding ring, a bunch of grapes, a key, a bottle and an ear | A fighting pit, the cages where storms are broken, a held gate, a gallery of husbands, a satyr cellar, a boarding house, the ninth tank and the hollow where a god fell (`docs/place_standard.md`) | qa_mythic |

## 25 Dec 2026 (eight more of the old ones)

| What was wrong | What fixed it | Guard |
|---|---|---|
| An axe, an apple, a question mark, a helmet, an anchor, a pick, an acorn and a row of bubbles | A barrow, an examination hall, the unnamed cells, a relic vault, a condemned slip, a far heading in a mine, the hollow of the Eldest and a magma chamber (`docs/place_standard.md`) | qa_mythic |

## 25 Dec 2026 (eight old mythic wings redrawn as places)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The first eight of the gag maps: a cup, a ship's wheel, a crown, a keyhole, a spade, a hat, a jack-in-the-box and a swan | Redrawn and rewritten as a burial vault, a flooded hold, a frozen court, the far side of a seal, a plague pit, a sealed study, a workshop and a garden gone wild (`docs/place_standard.md`) | qa_mythic |

## 25 Dec 2026 (the gag zones)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Eleven open maps were drawn as a snow globe, a fireplace, a penny, a shooting star, an ox's skull, a fiddle, a wave from the side, a kite, a birdcage, a leaf and a mitten (Kyle: "Avoid gag maps. This is still a serious rpg", and "Don't lose too much creativity") | They're a valley under glass, a giant's longhouse, an island with a fallen queen on it, a crater, canyon country, a fishing cove, a hill of water, an island in the sky, an aviary, a wood by a lake and a white valley. Their people, stories and quests are the same, and the words that gave the joke away have changed. The Long Shadow kept its shadow, because that's the wonder of the place | `tools/levelling_zone.py` |
| The last two gag maps were the back and the front of an envelope, with the seal, the stamp, the postmark and the address on them | A chalk dale with a red hill fort in it, and a high down with a blue court, an old double ring, a black tarn, and what's left of somebody's writing cut in the turf (`tools/handbuilt_home_undelivered.py`, `tools/handbuilt_home_long_address.py`) | qa_portals |
| Twelve small caves were a crook, a cowbell, a drum, an accordion, a raindrop, a bell, a crab, an ink bottle, a bucket, a cake, a cracker and a nut | They're a lambing cave, a cave that hums, a blowhole, a cave the sea breathes through, and so on | qa_cave_spots |
| Ten of them have new names, and a save made in one would have dropped you at the start of the world | The old names are put right when a save loads (`world/zone_renames.py`) | |

## 25 Dec 2026 (the last twenty-nine mythics)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Twenty-nine dungeons with a heroic still had no mythic wing | Batches ten to thirteen (`tools/handbuilt_mythic_wings_10.py` to `_13.py`). Every dungeon that should have a wing has one now, 101 of them, and the whole list's in `docs/mythic_design.md` | qa_mythic |

## 25 Dec 2026 (the ninth eight mythics)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Eight more dungeons had no mythic wing | A stair that only shows at low tide, a granary, an empty chair, the bottom of a dig, an asking room, a volunteers' ward, a row of kings and a room that came out right (`tools/handbuilt_mythic_wings_9.py`) | qa_mythic |
| The last rooms of new wings were a floor and a boss (Kyle: "So a balance between real place, some iconic looks, and gorgeousness and memorable") | Every new wing has a landmark behind its last boss and a ring of things round it, and the rule's written down (`docs/place_standard.md`, "Real, iconic, gorgeous") | none |

## 25 Dec 2026 (the eighth eight mythics, and no more gag maps)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Eight more dungeons had no mythic wing, and the first drawings of them were gags | Eight wings that are places: a summit, a roost, a chapel, a store, a gallery, a nursery, a tomb and an inn (`tools/handbuilt_mythic_wings_8.py`), and the rule's in `docs/place_standard.md` | qa_mythic |

## 25 Dec 2026 (the Hush)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The second of the two zones that Kyle asked for off the Underdark | The Hush, 40-44: two open maps, Coldbyre, a dungeon on two floors with a sixth boss on heroic, a cave, 28 quests, 18 Storied items and the Fold, a fourth new faction (`docs/hush_brief.md`) | `tools/levelling_zone.py hush` |

## 25 Dec 2026 (the Tallows, and three factions)

| What was wrong | What fixed it | Guard |
|---|---|---|
| There was nothing past the place in the Crystalline Underdark where the light stops, and Kyle asked for two zones off it | The Tallows, 37-41: two open maps, Wick End, a five-boss dungeon with a sixth on heroic, a cave, 30 quests, 16 Storied items, off Kyle's sheets KW1 to KW6 (`docs/tallows_brief.md`). Kobolds are people now (`world/race_registry.py`) | `tools/levelling_zone.py tallows` |
| Every quest in the homebrew zones paid Orgrimmar, so the ogres and the beach trolls had no standing of their own (Kyle: "Don't forget you can build new factions too") | The Revantusk, the Long Table and the Kept Flame: a card background, a tabard, a banner, a mount, a shelf, a title and enchants each, and dungeons that pay their rep (`tools/build_town_factions.py`) | `tools/qa_faction_rewards.py`, `tools/qa_integration.py` |
| Four older factions had no card background | The Unbroken Horn, the Unclaimed, the Unjoined and the Long Hunt have theirs (sheet FA2) | none |

## 25 Dec 2026 (the Hinterlands)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The Eastern Kingdoms were thin from 48 to 51, and Kyle put the Hinterlands next | Hinterlands West and Hinterlands East: two open maps, Revantusk, two dungeons one on top of the other (Jintha'Alor, and the undead under it that Kyle asked for), each with five bosses and a sixth on heroic, two caves, 34 quests, 21 Storied items (`docs/hinterlands_brief.md`) | `tools/levelling_zone.py hinterlands` |

## 25 Dec 2026 (the world map, and six hidden places)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The world map had zones lying on top of each other, and the new ones were floating out in the ocean (Kyle: "Shouldn't we have the zones where they are?") | Every continent's laid out again, with each zone against the zones that its roads and doors go to. A place under the ground or down a well has a dotted line to its door | `tools/qa_quest_overhaul.py` fails on an overlap or a zone off the edge |
| Mulgore was still marked "not built yet", so Narache, the Bloodhoof Approach, Western Mulgore and the Fallen Bluff Approach weren't on the world map (Kyle spotted it). Everlook, Moonglade, the Undercity, Menethil and the Understory weren't either | They're all placed, and the old "planned" boxes are gone. Zoomed in, every town says its name | `not_placed` in `data/world/world_map_baked.json` |
| Refuge Pointe had an inn, twenty people and Moor Adders | It's safe, and so is every one of the 98 towns | `tools/qa_town_safe.py` |
| The new zones had only two hidden places between them | Six more: four skull zones, and two frontier zones behind two of them, with six quest-givers, 20 quests, 12 bosses and six heroic-only epics. Kyle isn't told where | `tools/qa_hidden_zones.py` |

## 25 Dec 2026 (Darkshore)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kalimdor was thin from 13 to 18, and Kyle asked for WoW originals with a Frontier twist | Darkshore North, Auberdine and Darkshore South: three open maps, a town, a four-boss dungeon with a fifth on heroic, two caves, 32 quests, 21 Storied items. Ratchet's boat docks at the town, and the town's the way between the two halves (`docs/darkshore_brief.md`) | `tools/levelling_zone.py darkshore` |

## 25 Dec 2026 (the Snow Globe)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Two ways to get from 6 to 11, and nothing for Christmas | The Snow Globe and the Mantelpiece: two open maps, a village, a three-boss dungeon with a fourth on heroic, two caves, 28 quests, 18 Storied items (`docs/snow_globe_brief.md`) | `tools/levelling_zone.py snow_globe` |

## 25 Dec 2026 (the Wishing Well, and the sixth eight mythics)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Not much to do in Kalimdor at 20 to 25 but Ashenvale and the Southern Barrens | The Penny and the Falling Star: two open maps, a town, a four-boss dungeon with a fifth on heroic, two caves, 32 quests, 19 Storied items (`docs/wishing_well_brief.md`) | `tools/levelling_zone.py wishing_well` |
| Forty mythic dungeons | Forty-eight, each with a wing of its own (`tools/handbuilt_mythic_wings_6.py`) | `qa_mythic` |

## 25 Dec 2026 (the Standing Sea)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The Eastern Kingdoms had Stranglethorn or Arathi for the mid 30s, and not much else | Under the Wave and the Standing Sea: two open maps, a town, a four-boss dungeon with a fifth on heroic, two caves, 32 quests, 21 Storied items (`docs/standing_sea_brief.md`) | `tools/levelling_zone.py standing_sea` |
| The game could stop at launch after an update, with "Tilemap has no attribute 'interaction_layer'" | A map's own saved copy can have its layers packed, and the reader hadn't always been told how to open them (`ZoneManager` tells it now, before it reads any of them) | `tools/bake_zone_maps.py` on a tree with some maps rebuilt; `qa_map_cache` |
| Rebuilding the hidden places' content took the Unwound Hours' own herbs and ore off twelve maps | `build_hidden_content.write_node_pools` only fills in a hidden place that hasn't got any, and it can't touch another map | `qa_town` (materials that nothing grows) |

## 25 Dec 2026 (the fifth eight mythics)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Thirty-two mythic dungeons | Forty, each with a wing of its own (`tools/handbuilt_mythic_wings_5.py`) | `qa_mythic` |
| The homebrew levelling zones hadn't got one hidden place between them | Two new skull zones, with their own bosses, heroic-only epics and quests (`tools/build_home_hidden.py`). Counts only here | `qa_hidden_zones`, `qa_hidden_heroics` |
| Twenty-five people who say that they're old, or whose name does, were drawn young: Nan Marrow is 91, and she had a girl's sprite | They've all got an old person's sprite now, in the data and in the tool that builds each of them | Look at the face sheet (`world/race_registry.sprite_base_path`) before giving somebody a number |

## 25 Dec 2026 (the Wandering Wood)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Hardly any dungeons under 20 in the Eastern Kingdoms | The Wandering Wood and the Winter Ground: two open maps, a town, a three-boss dungeon with a fourth on heroic, two caves, 32 quests, 18 Storied items (`docs/wandering_wood_brief.md`) | `tools/levelling_zone.py wandering_wood` |

## 25 Dec 2026 (the Long Shadow)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kalimdor had next to nothing from 25 to 30 | The Long Shadow and the Old Herd: two open maps, a town, a four-boss dungeon with a fifth on heroic, two caves, 35 quests, 20 Storied items (`docs/long_shadow_brief.md`) | `tools/levelling_zone.py long_shadow` |
| Arriving in the middle of a map that's a chasm or a harbor left you standing in the wall (the Rootdark, Where Theramore Was) | The search for solid ground gave up after 15 tiles, and now it looks over the whole map (`world/zone_manager._find_nearest_walkable`) | the tourist monkey |

## 24 Dec 2026 (the Slack Tide, the fourth eight mythics, and the pictures)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The low forties had one road through Caelora | The Slack Tide and the Thunderhead: two open maps, a town, a four-boss dungeon with a fifth on heroic, two caves, 33 quests, 22 Storied items (`docs/slack_tide_brief.md`) | `tools/levelling_zone.py slack_tide` |
| Twenty-four mythic dungeons | Thirty-two, each with a wing of its own (`tools/handbuilt_mythic_wings_4.py`) | `qa_mythic` |
| Every fight background seen in a session stayed in memory, twice, and a long session reached 2.4 GB | The picture shelves let go of the oldest (`ui/combat_background_loader.py`, `ui/backdrops.py`, `ui/recruit_portrait.py`); the brawler monkey now stays level at 1.45 GB | the brawler monkey's memory line |

## 24 Dec 2026 (the Backwater)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Few dungeons under 25, and nothing between Silverpine and Hillsbrad but a road | The Backwater and the Headwaters: two open maps, a town, a four-boss dungeon with a fifth on heroic, two caves, 39 quests, 24 Storied items (`docs/backwater_brief.md`) | `tools/levelling_zone.py backwater` |

## 24 Dec 2026 (the Low Sky)

| What was wrong | What fixed it | Guard |
|---|---|---|
| One way through 43-50 for most people, and no home-made zone up there | The Low Sky: two open maps, a town, a five-boss dungeon with a sixth on heroic, two caves, 39 quests, 24 Storied items (`docs/low_sky_brief.md`) | `tools/levelling_zone.py low_sky` |

## 24 Dec 2026 (the third eight mythics, and a leak)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Two monkeys grew past 3 GB: every save loaded left the old game's auction house in memory, frozen out of the garbage collector's sight, and loading in the same zone never cleaned up at all | A new player object, or a lot frozen since the last time, thaws first (`core/game_state._settle_memory`). 43 loads: 1.9 GB and level, where it was 3 GB and climbing | none yet |
| Sixteen mythic dungeons | Twenty-four, each with a wing of its own (`docs/mythic_design.md`, `tools/handbuilt_mythic_wings_3.py`) | `qa_mythic` |

## 24 Dec 2026 (Dustwallow Marsh)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Nothing between the Barrens and the sea, and few zones at 36-45 | Dustwallow Marsh: three open maps, an ogre town, a dungeon on three floors, two caves, 50 quests, 38 Storied items (`docs/dustwallow_brief.md`) | `tools/levelling_zone.py dustwallow` |
| No ogre townspeople art (Kyle: "we don't have ogre npc sprites") | His DW1 sheet, 24 of them, and ogres stand a third taller than everybody else | `qa_npc_appearance` |
| "Caverns of Time" was somebody else's name | The Unwound Hours, everywhere in the game (Kyle, 24 Dec) | none |

## 24 Dec 2026 (the loot screen, and easier living)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "should we have a loot screen upon combat victory?", with auto loot, rules for what's picked up, and a way to make room | The window at the end of a fight (`ui/victory_window.py`, `world/loot_rules.py`): what it paid, what dropped with a card on every line, your own rules, and "Make room" with full bags. Your rules save with the character | `tools/qa_victory_window.py` |
| Nothing said how a fight went | Who did what: damage, healing and damage taken for each of the party, in the same window (`combat/fight_meter.py`). Only a fight with a player watching keeps count | `tools/qa_tracker_and_meter.py` |
| You had to open the journal to see what you were doing | The quest tracker under the party (`ui/quest_tracker.py`). A click opens the quest, the heading folds it, and the journal can take one off. There's no arrow to a quest, on purpose | `tools/qa_tracker_and_meter.py` |
| No way to mark a spot | A click on the zone map leaves a pin, with an arrow and a distance to it | `tools/qa_tracker_and_meter.py` |
| The auction house froze for 4 to 12 seconds the first time (the monkeys) | The first fill is about twice as fast, and more of it's done while you walk over | `tools/qa_auction_house.py` |
| Launch unpacked 530 maps, about 340 MB and half the load | A map's layers stay packed until somebody walks in (`world/packed_layers.py`): launch 6.6 s to 2.9 s here, 990 MB to 650 MB | none yet |
| The Undelivered ran from 24 to 29 on one map (Kyle: "anything with more than a 4 to 5 level range should hopefully be split") | Two maps, both redone as chalk downland: The Undelivered (24-27) and The Long Address (26-29). The rules are in `docs/place_standard.md` | `tools/levelling_zone.py` refuses a map that runs too far, and a creature outside its map's levels |
| "A save changed max health" (the monkeys) | A false alarm: a skill's buff goes at a save on purpose. They compare health without buffs now, and the student saves every class | `tools/monkey_ways.py student` |

Looked at and left out: a lock on items and a mark on new ones. Buyback, the question before you destroy something and the loot screen cover both.

## 24 Dec 2026 (better quests, and eight more mythic wings)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "not everything is kill 6 x. Gather 6 x", and quests should send you to other zones | Both new zones' quests reworked: riddles, scripted fights, doing things in the right order (a new kind of objective, `steps`), choices, and a chain across two continents. The rules are in `docs/place_standard.md` Then Kyle asked for a mixture, "50% kill/gather", so 28 kill and gather quests went in and 26 others got one on the way: every new zone's at half | `tools/levelling_zone.py` refuses a zone outside 45% to 55% |
| Caelora had no dungeon between 12 and 18 | The Open Cage (14-18): a birdcage half a mile high, the village of Husk, the Clutch, the Bell, 36 quests (`docs/open_cage_brief.md`) | `tools/levelling_zone.py open_cage` |
| The Eastern Kingdoms had one or two places to be between 24 and 29 | The Undelivered (24-29): the back of an envelope, where every letter goes that never got there, the town of Postmark, the Dead Letter Office, the Inkwell, 36 quests that take you to four other towns (`docs/undelivered_brief.md`) | `tools/levelling_zone.py undelivered` |
| A door with its own picture (a mythic wing's, a homebrew zone's) got a second one drawn over it | The framing pass leaves those alone (`world/exit_frames.py`) | qa_exits_framed |
| Only eight dungeons had a mythic | Eight more: Razorfen Kraul, Durnholde Keep, the Thunderwell, Thunder Axe Fortress, Scholomance, the Eighth Ring, the King's Second Funeral, the Pumphouse. Sixteen bosses, 60 new abilities on the old ones (`docs/mythic_design.md`) | qa_mythic; `tools/build_mythic.py` refuses a name that's somebody else's |
| Pictures were kept for ever, so a long session took over 2 GB | The two picture stores in `ui/sprite_loader.py` have a limit, and let go of what hasn't been drawn for longest | measured over 140 maps |
| Reset on the talent screen crashed with nobody selected | It does nothing then | found by a monkey |

## 24 Dec 2026 (the first two homebrew levelling zones)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kalimdor was thin on dungeons under level 15 | The Underbed (9-14): a river bed with the river still going by overhead, the town of Keel-Up, the Pumphouse, the Long Drop, 36 quests (`docs/underbed_brief.md`) | `tools/levelling_zone.py underbed` refuses bad data; qa_portals, qa_atlas, qa_storied |
| The Eastern Kingdoms were thin on dungeons under level 18 | The Quiet Kingdom (12-16): a ghosts' queue, the wake at Kingswake, the King's Second Funeral, the Paupers' Vault, 32 quests (`docs/quiet_kingdom_brief.md`) | the same, `tools/levelling_zone.py quiet_kingdom` |
| Every new zone needed its own copy of the builders | One builder (`tools/levelling_zone.py`) and one table that every other table reads (`world/homebrew_zones.py`) | the builder's own checks |

## 24 Dec 2026 (the Caverns of Time)

| What was wrong | What fixed it | Guard |
|---|---|---|
| Kyle: "Mythic 1 are ilvl 73... a mix of affixes, new abilities, obviously some numbers etc....but new dungeon wings", "we need a mythic currency" | Mythic 1 in eight dungeons (`docs/mythic_design.md`): eight sealed wings with sixteen bosses, a new ability on all 67 old ones, three affixes a market day, Frontier Crowns and a shelf of 339 pieces, a Mythic page in the Atlas, 24 Storied finds and 11 achievements | `qa_mythic` |
| The Caverns of Time's 35 dungeon bosses dropped one piece a kill, not the two they're written for | Two, as at sea (`entities/boss_loot.py`) | |
| A herb or an ore that had come up on the same spot as a Storied thing took the key, for good if you hadn't got its trade (the magpie monkey) | What's lying there comes first | `monkey_ways.py --way magpie` |
| On a heroic run the top of the map still gave the dungeon's own level | It says Heroic, or Mythic and the day's affixes | looked at in the game |
| The heroic's side chests gave pieces that didn't say Heroic | They do | |
| Seven consumables wore the wrong picture: a skin of water and a spring flask were salmon fillets, honeyed mead a web, one mead a steak, the lantern a statue, and two repair kits a pink and a blue spider | Each has a picture of what it is, from art already in the game | |
| Kyle: "they can be on use items... a storied potion that restores mana and HP but has 3 charges. Or a storied item that's a bag" | 65 flasks, horns, bombs, wards, bags and toys (`world/storied_uses.py`) | `qa_storied` |
| Kyle: "Let's give him a building he stands next to as well. Also his own icon" | His reading house in the three capitals, and his book on the map | `qa_storied` |
| Loading another save with fewer bank tabs while the bank was open on a later one crashed it (a monkey) | The bank goes back to the first tab | `monkey_ways.py --way hoarder` |
| Kyle: "We need a new npc that awakens stories", "click on an item and see the chapter upgrade path", "identical across zones. Like a MerchantTusk style" | The Storykeeper in Orgrimmar, the Undercity and Aurelion (80 Waymarks for the first awakening, 40 for each after, and several at once for the sum), a map icon for him, and the Story Book (`ui/story_book.py`) | `qa_storied` |
| Kyle: "we need a screen that opens up a loot screen", "Should also do that with treasure chests" | `ui/loot_window.py` for Storied finds and chests; what doesn't fit goes by post; hovering loot on the victory screen shows its card | `monkey_ways.py --way magpie` |
| Kyle: "Make the heroic Tag or the storied tag bold and green" | `card_tags` in `ui/screens/inventory_screen.py`, used by the bags, the auction house and the bank; heroic drops are marked as they fall | |
| The bank's card gave a name and a level and nothing else | It's the same card as in the bags | `qa_bank` |
| Kyle: "worldforged", then "Storied works", "Make 1000s if you want", "10-15% or so stronger than regulars" | 988 hand-written pieces in 501 places, each tied to where it lies, with five chapters, a small sparkle, and a Collection tab of the character's own that buys them back (`docs/storied_design.md`, `world/storied.py`) | `qa_storied` |
| Recipes cost skill times 4 copper whatever they taught: a level 60 epic pattern was 13 silver (found by `tools/feel.py`) | `recipe_manager.shop_price` goes by quality too | `qa_craft_walk`, `qa_shops` |
| Four cooked drinks sold for more than their parts cost, so money could be made at a vendor with no end | Their sell prices came down | `feel.py --part crafting` |
| 27 alchemy recipes asked for herbs 20 or more levels above them, and the frontier's leathers and cloths were priced at the wrong level | Herbs of the right level, and prices by the level a thing really drops at | `qa_craft_walk`, `qa_material_prices` |
| Kyle: "finish updating and polishing UI..mostly menu screens to be in line with how nice the spellbook is", then "I still want to keep the theme of gold and navy", "elegant... Still a bit of old school rpg vibe" | Kyle's sheets UI1 to UI4 of 24 Dec 2026, dyed navy with gold trim (`tools/slice_ui_kit.py` navy_and_gold, drawn by `ui/kit.py`). Every menu: bags, bank, shops, auction house, mail, collection, talents, professions, party, maps, Atlas, travel, cast, enchanting, sockets, soul, pets, totems, forms, character creation, and the title with his crest. The character sheet and quest log are open books. Every Close is the red wax seal | `qa_screen_layout`, and each screen's own check |
| Kyle: "I don't like the equipment stand... Can we have the character there instead" | The Gear screen shows whoever it is, drawn big (`ui/figure.py`). The older orc looks had bits of checkered background left between their feet, on the map too, and don't now (`tools/clean_look_edges.py`) | looked at in the game |
| Kyle, on Blood Craze giving its chance four times over: "How can we deal with this redundancy" | A talent says what it does once, with every rank in it: "33/66/100% chance when struck: 73 healing a turn for 3 turns". The rank you have is gold. All 2,263 talents, whether they were written per rank or as a total (`combat/talent_text.py`). Reverberation took off five turns where it says one, and Potent Mixes gave 3% healing where it says 8 | `qa_talent_numbers` |
| A talent's description lay across the middle of the tree, and a long letter ran off the bottom of its page | The description stands beside its talent; a long letter's written smaller | looked at in the game |
| Kyle: "Did we audit the full 1-325 to be robust?" | Every profession walked a point at a time: there's always something that a trainer or shop sells that still teaches you, from materials you can get at that level | `qa_craft_walk` |
| **Raids didn't work in a group.** Each game laid out its own copy, and what you killed together counted for nobody but the leader | A raid is one run, every map of it, going by the leader's week. Their key lets the group in, a kill is on everybody's week, the last boss's key drops for each of you, and gear is rolled for. A friend who has already beaten a boss this week can help with it again but gets nothing more from it (`coop/dungeon.py`, `coop/fight.py`, `world/raid.py`) | `tools/qa_coop_raid.py`: two whole games in their own processes (`tools/coop_player.py`) |
| Kyle: "ensuring that everything being built is seamlessly integrated, like crafting, drops, even sprite drops, auction house updates, collection tab updates" | An audit of the lot. The auction house's own traders were selling loot off raid bosses, leviathans and level 60 dungeons (item level 69 to 78), and they'd never heard of what Silithus, Un'Goro and Dire Maul's creatures drop for crafting. Both are put right. All 4,868 kinds of creature have a look to collect | `qa_integration`, in the gate: a new zone, faction, raid or creature fails it until the rest of the game knows about it |
| Kyle: "with new factions we need new tabbards and new mounts. We should have raid only mounts." | Sheets RM1 to RM3 of 24 Dec 2026 (`docs/raid_mount_art_prompts.md`). Six tabards were tinted guild shirts and have their own emblems. The Unclaimed have a mount at Exalted (they were the only faction without), and the Long Hunt's stag and the Unjoined's camel have pictures of their own. Seven mounts only drop off raid bosses, the leviathans and the Seven Under the Lodge, and two more off a heroic dungeon's last boss | `qa_integration`, `qa_collection_mounts` |
| Raids had no achievements | A Raids page in the Collection: each raid cleared, cleared with nobody down, five for one boss, and two for the mounts. Six titles | `qa_integration` |
| A boss's drop was lost if your bags were full, even one that you can only fight once a week | A boss's rare and epic things, and any mount or charm, go to your mailbox. The victory screen says so | `qa_bags_full_notice` |
| Most mounts were drawn shorter than the people on them, and everybody sat in the middle of the animal wherever its saddle was | Bigger, with the raids' the biggest, and the saddle's own place where it isn't in the middle (`ui/sprite_loader.py` MOUNT_SADDLE) | looked at in the game's own drawing |
| The spellbook was drawn in code | Kyle's sheets SB1 to SB4 of 24 Dec 2026: a painted book in each class's leather, a candlelit desk, silk tabs, brass frames, and an ink drawing for each of the 31 classes (`tools/slice_spellbook_art.py`). The Witch Hunter had been left off the leather list | `qa_spellbook` |
| Kyle: "how will we keep the game... not bloated on downloads from github" | The download was 3.3 GB and is about 780 MB smaller. Every picture over 24 KB that wasn't already is stored as WebP at quality 92, under the same name (`tools/compress_art.py`; `--check` says what's new since) | `compress_art.py --check` |
| Kyle: "pull downranked skills onto their action bar... just like wow to help account for mana issues" | Drag any rank you know from a spell's table (or from "Every rank") to a slot. It stays at that rank, with an R3 in the corner, and shares its cooldown with the spell. A lower rank costs the same share of the mana as it does of the work, up to a tenth less. The table shows what each rank costs (`combat/lower_rank.py`) | `qa_lower_ranks`, in the gate |
| The Caverns of Time was built with borrowed pictures | Kyle's 18 sheets of 24 Dec 2026 are in: 48 creatures and the seven bosses, 26 people, 90 props, 16 buildings, 72 grounds, 27 icons and 12 backdrops, five of them Dire Maul's own, and Moonglade's bosses have their own faces. Twelve maps and three dungeon floors painted again with it (`tools/slice_caverns_sheets.py`, `tools/install_caverns_art.py`) | `qa_creature_sprites`, `qa_portals`, `qa_authored_pieces_appear` |
| Three pairs of buildings stood through each other in Orgrimmar, one in Pyrewood and two tents at Grom'gol | Moved | `qa_building_overlap` |
| The red carpet in two dungeons had a grey line across it at every repeat | New velvet, with no seam | looked at in the game |
| **The full sweep of 24 Dec 2026: all 361 checks, one at a time; 36 failed.** Kyle: "look over smoke tests, class balance, skills etc." | What they'd found is in the rows below, and what's left is on the open list | - |
| Over a thousand townsfolk had the wrong body: night elves, dwarves, gnomes and goblins shared one list of looks between men and women, a look past the end of the list was always the last one, and one face could turn up eight times in a town | Everybody wears a look that's theirs, and no more than two in a place match while others go spare (`world/faces.py`) | `qa_npc_appearance` |
| Thirty-nine trinkets from the last week's zones were plain stats (Kyle: "exciting trinkets that have effects rather than just stat sticks") | Each has an effect, on new shapes too: burns, splashes, wards, haste, a heal that lingers. All 39 were set off one by one (`tools/build_item_effects.py`) | `qa_trinket_procs` reads the effects table now |
| The Caverns' Academy Cadet had overwritten the Drydock Reach's, so a level 60 walked about in a level 44 zone | The Caverns' is the Cadet of the Ninth | `qa_quest_target_levels`; the Caverns' builder refuses a name that's a different level elsewhere |
| Coming back out of four hidden places put you inside the rock | You land on the hollow's own floor | `qa_hidden_zones` |
| Orgrimmar's Frontier Quartermaster stood inside a tent, and the Cathedral's heroic boss in a wall | Moved | `qa_heroic_rewards`, `qa_heroic_only_spots` |
| The Frontier Quartermasters didn't sell the Caverns' heroic pieces, five smiths had no piece of their own, and the Caverns' materials sold for too little | They do, they have, and they're on the curve | `qa_heroic_rewards`, `qa_shops`, `qa_material_prices` |
| Two quest drops fell too rarely, four bosses did nothing dangerous, the ten Caverns waters had no fishing pools chosen, and two factions promised more reputation than a quest can pay | All four put right | `qa_hunting_and_quest_drops`, `qa_dungeon_boss_turns`, `qa_fishing_pools`, `qa_factions` |
| The callboard had nothing for the Caverns of Time | 105 notices written by the people who live there, fifteen for each of its seven ages, and a board in the Long Lodge and each of its three towns (`tools/callboard_zones_l.py`, `callboard_zones_m.py`) | `qa_callboard`, `tools/build_callboard.py --check` |
| The map screens were flat squares, and any zone without its own colour was grass green, so Silithus, Winterspring and the Red Court all came out the same | Every map in the game (502) is now a small painting of the zone itself, on the zone map, next door and on the world maps, with names that read over any ground. 16 MB in all. Secrets are painted over in the file and nothing by a hidden door is drawn (`ui/zone_map_art.py`, `tools/bake_zone_maps.py`) | `bake_zone_maps.py --check` in `qa_quest_overhaul`; `bake_world_maps.py` repaints whatever's changed |
| Names on the world map printed over each other, and the arrow keys showed the Caverns' page to somebody who'd never been | Names make room or wait for you to zoom in, and the page stays shut until you've been down | looked at on screen |
| Sixteen hidden places shared a name with another one, so finding either marked both, and one had been walled off by a new door | Every one has its own name, and the Caverns' were placed again | `qa_secrets` refuses two with the same name |
| Moonglade said 53-55 over quests that run 55-60 | It says 55-60 | - |
| Kyle: "massive multi-zone and multi-continant quests too! Like 10+ quest chains for one quest", and the first two were both for level 60 | The Lent Copper (46-50): thirteen quests, two continents, starting with Acolyte Shalara at Feathermoon, and one of five hand-made epics at the end (`tools/world_chains_copper.py`) | `qa_world_chains` plays it end to end |
| Nobody had fought the Caverns' open ground in the sims | A geared player wins 97-100% against one, 63-90% against two and 0-17% against three (50% in the Unfinished Hills), the same as Silithus and the sea | measured 24 Dec, 30 fights a cell |
| The tanks and healers hadn't been measured since party buffs started reaching the party | Tanks in dungeon blues: the party wins 98% of fights and every tank holds. Healers: within about 10% of each other, except the Tideweaver at level 40, about 30% high in this sim, which stacks every current on one hurt target; it's level with the rest at 30, 50 and 60 | `sim_tank_survival`, `sim_heal_parity` |
| The Caverns' three towns on the way down | First Fire, Lanternwake (called Lanternmere for an hour, which was too close to an older place's name) and the Last Open Shop: three maps, 36 people, an inn, shops and a mailbox in each (`tools/build_caverns_towns.py`) | `qa_portals`, `qa_service_npcs_in_towns`, `qa_npcs_clear_of_props` |
| Two maps whose names differ only by a leading "The" share their people, their shops and their nodes | The new town was renamed | `qa_portals` refuses two maps with the same key |
| Three of the Caverns' doors had no building round them: a lighthouse, a gatehouse and a shop front were looked for in the wrong folder | A building can be a way in now | `qa_portals` refuses a map prop with no picture on disk |
| Pink specks round the great tree's leaves and roots | Cleaned off both trees | looked at in the game |
| The Caverns of Time's seven raid-like bosses (Kyle: "raid-like ilvl 75 bosses", "Morrigan champion can be the hardest boss") | One an age, each a weekly for the Long Hunt with its own reason to go: `combat/encounters/caverns_bosses.py`, 77 epics at 75 made by hand, three a kill, fitted to raid gear. A careful party in 69s wins one fight in two to three in four, and only a party in 75s has a chance at the Champion. When he falls she walks out, and takes back every drop | `tools/qa_caverns_bosses.py` |
| The Caverns of Time's five heroic dungeons (Kyle: "Ilvl 69 Dungeons") | The Makers' Yard, the Hour That Stuck (three floors), the Festival House, the Ninth Generation and the Old Drag (two floors): 35 bosses, 145 pieces at 69 with 13 small sets among them, 31 kinds of trash, 11 quests. Each boss fitted by `tools/fit_caverns_deeps.py` | `tools/build_caverns_deeps.py`'s own checks, `qa_portals`, `qa_heroic` |
| Crafting 300-325 in the Caverns (Kyle: "It'll contain crafting 300-325") | `tools/build_caverns_crafting.py`: 32 materials, 23 pieces of gear, 8 enchantments, 10 brews and meals. Its theme's time, so five pieces build up the longer a fight goes on and the food lasts an hour | `qa_materials`, `qa_enchanting`, `qa_jewelcrafting`, `qa_recipe_sources` |
| Eight demons in the Long Burning crashed the game as the fight started: they'd been given a body type that doesn't exist | They use one that does | `qa_quest_overhaul` refuses a creature with a body type nobody's written |
| Earth street lamps, price tags and all, in three of the Caverns' maps | Lamps of the right place | looked at in the game |
| Two enchantments worth twice what the formula says, three consumables and materials with no picture | `build_ungoro_patterns.py`, `build_silithus_patterns.py`, tinted pictures | `qa_enchanting`, `qa_item_icons_present` |

## 23 Dec 2026 (the last caves, and a player's notes)

| What was wrong | What fixed it | Guard |
|---|---|---|
| The Caverns of Time, the first part (Kyle, 23 Dec 2026: "So one hub to different times but each time goes deeper") | The Long Lodge and the first three ages: six maps, 65 people, 58 creatures with 20 rares, 80 rare drops, 60 quests and 10 dailies. A letter from yourself comes in the post at 60 and sends you to the stair in the Abyssal Sands. The Long Hunt is a faction with a shelf, two small sets, 12 epics at item level 76 and a mount. Creatures borrow old pictures until sheets CC1 and CC2 come | `tools/build_caverns_all.py`, `tools/qa_quest_overhaul.py`, `tools/qa_portals.py` |
| The Caverns of Time, the ages underneath (Kyle: "each time goes deeper") | The Stopped Sea, the Long Burning, the Grown-Over City, Under the Drag and the Red Court: five maps, 38 people, 54 creatures with 19 rares, 76 rare drops and 44 more quests, so 104 in the zone. The cracks open once Oryon's told you her name. The Long Burning is the Lantern Provinces a thousand years on and the Grown-Over City is our own Orgrimmar, both drawn from the same shapes. Six more dailies, eleven more caches and five more hidden people | `tools/build_caverns_all.py`, `tools/qa_quest_overhaul.py`, `tools/qa_portals.py`, `tools/qa_secrets.py` |
| Kyle, on the world where none of them ever arrived: "Every one has a reaction" | Every recruit but Asher has two lines for the Quiet Azeroth, one for walking in and one for answering somebody else, written for them alone. Somebody in the party always speaks there and somebody always answers. The five open maps have 13 caches and five hidden people between them | `tools/quiet_banter.py`, `tools/qa_banter.py`, `tools/build_caverns_secrets.py`, `tools/qa_secrets.py` |
| Massive quest chains across zones and continents (Kyle: "Like 10+ quest chains for one quest") | Two for level 60. The Long Call is sixteen quests through fourteen zones, drum to drum round the world, and starts with Drummer Hotah at Camp Taurajo. The Man Who Sold the Moon is fifteen quests through thirteen, and starts with Grenna Coalhand at Menethil Harbor. Each ends in a title and one of five item level 68 epics made for it (`tools/world_chains_long.py`) | `tools/qa_world_chains.py` plays both end to end |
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
| Thunvald's last two built countries had 21 and 22 quests, no callboard and no mythic wing; and its dungeons had all been fitted with a party in item level 66, so nothing up there could touch you | Sotviken and Hjarteslag have 35 quests each in chains (7 and 4 to take when you arrive), 30 notices, two heroic dailies, two mythic wings (the Tin Room, the Pipe Loft) and four Storied pieces. All eighteen dungeons are fitted to the gear you'd be wearing (`tools/fit_expansion.py`), and a boss's warned hits grow with it (`combat/windup._worn`): they were a set size for level 60 gear. A dungeon's second floor counts as its dungeon now (`world/zone_classification.run_name`); its heroic would have paid item level 66 (28 Dec 2026) |
| Thunvald's last country, Kongsfall, was only a brief | Built: the map with the line of people in it, 35 quests in chains (6 to take when you arrive), a two-floor dungeon, two caves, 3 rares, 15 notices, 14 Storied pieces and a mythic wing. Its bosses wear Kyle's own pictures, and so will the T2 raids' |
| A Thunvald boss's own number ("bosses" in `monster_difficulty.json`) only reached its ordinary blows, never its mechanics | `combat/windup._worn` passes the boss's name, and "hits_normal" and "hits_heroic" are for the mechanics. The 42 fitted before it aren't changed |
| Skarhavn had 23 quests, with 11 of them to take the moment you arrived, and no king's stone | 35 in chains, with 4 to take when you arrive, and its king's stone is out where the rams scratch |
| A new character made while the game was still running began with the last one's secrets found, caches empty, scenes watched and roaming giants beaten (Kyle's friend, 29 Dec) | `core/own_world.py`: a new character starts with none of it, and a save that it had already happened to is put right the first time that it's loaded. Storied finds were always each character's own. `tools/qa_new_character.py` checks both |
| Once you're 60 a quest's experience was worth nothing, anywhere in the game (Kyle, 29 Dec: "Be nice if there was an exp to gold conversion for when players are max level") | It's paid in gold: 6 copper a point, off what the quest is worth at your level, so a gray one pays next to nothing. A party that's only part of the way there gets its share of both. The quest page and the journal show the gold and leave out the experience | `tools/qa_exp_to_gold.py` |
| Thunvald's quests paid less than Silithus's, and nearly all of them gave greens (Kyle, 29 Dec: "Make rewards worth it since there's no exp at this level too") | Three to four times the gold, a blue at the end of every chain, and two choices of epics a country, half of them trinkets that do something (`tools/expansion_rewards.py`) |
| Fourteen of Thunvald's countries had 19 to 23 quests, up to 14 of them there to take when you walked in, and no king's stones | All nineteen have 30 to 35 in chains, with 3 to 7 to take when you arrive, and every country has its king's stone |
| Stenhald said that the king's dinner was 412 years ago, and everywhere else the chain that it came after was 800 | It's 812 |
| A two-handed axe showed as an upgrade for a sword and shield tank. An upgrade only looked at the class and the item level | `ui/gear_fit.weigh()` goes by the spec, the job (tank, healer, damage) and how they fight, and it knows a sidegrade from an upgrade. Quest cards, loot, vendors and the co-op roll card all use it. `tools/qa_gear_fit.py` |
| Thunvald's seven older dungeons only had the one floor | Each has a second, with a shape of its own and its last boss on it (`tools/deep_layouts.py`) |
| A Starcaller Sentinel couldn't get a belt anywhere in the T1 raids | Stargazer's Plated Cord, off the Fallen Bluff's trash. `tools/qa_raid_loot_for_everybody.py` holds every tier's raids to it: every spec, every slot |
| Nothing in your bags said that it was an upgrade, only loot, quests and vendors (found by a friend, 29 Dec) | A green arrow on the item, and who it's for beside its card (`ui/gear_fit.arrow`, `under_card`) |
| Thunvald's open country was no harder than Winterspring, and a full group never lost anybody in its scripted fights | Fitted to the gear you'd be wearing (`tools/fit_expansion_open.py`) |
| Quests between item level 20 and 29 gave six strength shields, against 22 before that | Eight more, all for tanks (`tools/extra_quest_rewards.py`; a rebuilt zone gets its own back) |
| Class weapons, asked for on 29 Dec: a chain of quests for one class, and a weapon that changes form and gets stronger | The system, and the first three classes with eight party quests each (`docs/class_weapons.md`) |
| The spec list left out the Enhancement Tank, the Cryotherapist and the second Feral build | `world/builds.py` is every build of every class, 107 of them, and `tools/qa_builds.py` holds the sets and the class weapons to it |
| Class weapons for the other 29 classes | All 32 classes have one: 201 party quests, 107 forms, each with its own stats, effect and flavor text, and a last fight with a rule of its own, and Kyle's icon on every one (`docs/class_weapons.md`) |
| Elemental and Restoration Shamans carried a staff or a tome (Kyle, 29 Dec: "All 3 specs use shields") | A one-hand mace and a shield, and a caster's or healer's shield rolls their stats now and not only Stamina (`tools/build_spec_gear.py`, `entities/loot_generator.py`) |
