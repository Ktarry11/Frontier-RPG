"""The outer sky (26 Dec 2026, Kyle: "Expand it out to 10000 stars and variety! ... This will eventually expand to T5+"): past the classes' pictures, rings of
disciplines, each with a rule of its own in the middle, and it's a choice. Anybody can walk into any of them.

FIRST and SECOND are 62 each (gates 2 and 3), THIRD 31 (gate 4), and FAR has 16 for each of the tiers that aren't in the game yet (gates 5 to 8).
A line is (name, what it's about). What it's about:
  if:<when> or per:<count>     a family of rules (combat/laws.py): damage, healing, damage taken, and a fourth that suits
  from:<stat>                  that stat adds to another, and you pick which
  a list of (option, payload)  written out
"""
#: the stats behind a conversion: what it can become, and how much of it at the first ring
FROM = {
 "strength": [("Into Spell Power", "spell_power", 10), ("Into Healing Power", "healing_power", 10), ("Into Armor", "armor", 120), ("Into Block Value", "block_value", 20)],
 "agility": [("Into Spell Power", "spell_power", 10), ("Into Healing Power", "healing_power", 10), ("Into Armor", "armor", 140), ("Into Haste", "haste", 20)],
 "intellect": [("Into Attack Power", "attack_power", 30), ("Into Healing Power", "healing_power", 10), ("Into Armor", "armor", 200), ("Into Critical Strikes", "crit", 25)],
 "spirit": [("Into Spell Power", "spell_power", 12), ("Into Attack Power", "attack_power", 30), ("Into Armor", "armor", 220), ("Into Haste", "haste", 30)],
 "stamina": [("Into Attack Power", "attack_power", 10), ("Into Spell Power", "spell_power", 3), ("Into Healing Power", "healing_power", 4), ("Into Armor", "armor", 90)],
}
FIRST = [
 ("The Long Breath", "if:late"), ("First Light, First Blow", "if:early"), ("The Narrow Bridge", "if:duel"), ("The Market Square", "if:crowd"), ("The Bandaged Hand", "if:hurt"),
 ("The Good Morning", "if:hale"), ("Both Hands Full", "if:dual"), ("Both Hands on One", "if:great"), ("The Round Shield", "if:board"), ("The Borrowed Coat", "if:borrowed"),
 ("Strong as an Ox Cart", "from:strength"), ("Quick as a Swallow", "from:agility"), ("Bright as a Window", "from:intellect"), ("Still as a Well", "from:spirit"), ("Stout as a Barrel", "from:stamina"),
 ("The Other Skin", "if:form"), ("The Dog at the Door", "if:pet"), ("The Empty Purse", "if:dry"), ("The Full Purse", "if:brim"), ("The Quick Word", "if:swift"),
 ("The Long Sentence", "if:slow"), ("Bread and Butter", "if:plain"), ("The Good Silver", "if:rare"), ("Something New Each Time", "if:change"), ("The Same Old Song", "if:again"),
 ("The Glass Coat", "if:shielded"), ("Moss Underfoot", "if:mending"), ("The Fever Dream", "if:ailing"), ("Ink and Iron", "if:spell_after_blade"), ("Iron and Ink", "if:blade_after_spell"),
 ("A Kind Word and a Fist", "if:after_heal"), ("A Fist and a Kind Word", "if:after_hit"), ("The Paint Box", "if:prism"), ("Slow Rot", "per:dots"), ("Slow Rain", "per:hots"),
 ("The Kennel", "per:pets"), ("The Head Count", "per:foes"), ("The Full Table", "per:friends"), ("The Tally Stick", "per:crits"), ("The Bruise Book", "per:scars"),
 ("The Tool Belt", "per:kinds"), ("Tick, Tock", "per:turns"), ("The Gift Horse", "per:gifts"), ("The Travelling Coat", "per:classes"), ("The Three Pockets", "per:borrowed"),
 ("The Whole Rainbow", "per:schools"), ("Good Works", "per:mended"),
 ("Fire in the Hands", [("Burn Them", "g:fire_damage_pct:9"), ("Burn Clean", "law:burn:16"), ("Burn Back", "@hurt 25 1 > bonusfire 140"), ("Burn Bright", "@crit 30 2 > buff haste 14 2")]),
 ("Frost on the Glass", [("Bite", "g:frost_damage_pct:9"), ("Slow Them Down", "@hit 20 2 > foe haste -12 2"), ("Numb", "@hurt 25 2 > ward 6"), ("Deep Cold", "g:crit_damage_spell:14")]),
 ("Rain on the Roots", [("Storm", "g:nature_damage_pct:9"), ("Grow", "g:hot_star:12"), ("Bark", "g:armor_pct:7"), ("Sap", "r:hp5:18; r:mp5:8")]),
 ("Dark Under the Stairs", [("Creep", "g:shadow_damage_pct:9"), ("Feed", "@crit 30 1 > leech 30"), ("Wither", "g:dot_damage:12"), ("Company", "g:pet_damage:14")]),
 ("Candles in the Nave", [("Judge", "g:holy_damage_pct:9"), ("Forgive", "g:healing_done_star:7"), ("Shelter", "law:party_taken:2"), ("Remember", "law:death_save:25")]),
 ("Chalk on the Board", [("Prove It", "g:arcane_damage_pct:9"), ("Show the Working", "@hit 18 2 > turn all 1"), ("Shorter Way", "g:all_ability_cost_pct:7"), ("Rub It Out", "law:recall:6")]),
 ("The Whetstone Song", [("Edge", "g:physical_damage:6"), ("Point", "g:armor_penetration_pct:12"), ("Weight", "g:crit_damage_physical:14"), ("Hilt", "g:parry:2; g:block:3")]),
 ("The Weather Eye", [("See It Coming", "g:dodge:4"), ("Let It Come", "g:damage_taken_pct:-4"), ("Send It Back", "law:thorns:25"), ("Sit It Out", "r:hp5:26")]),
 ("The Lucky Coin", [("Heads", "g:crit_chance:4"), ("Tails", "g:haste:7"), ("On Its Edge", "law:recall:7"), ("In Your Pocket", "law:refund:9")]),
 ("The Common Pot", [("Salt", "law:party_dmg:3"), ("Broth", "law:party_heal:4"), ("Bread", "law:party_taken:3"), ("Seconds", "law:pulse:3")]),
 ("The Open Door", [("Come In", "law:mend:10"), ("Sit Down", "law:selfish:22"), ("Eat Something", "law:overheal_shield:35"), ("Stay the Night", "g:hot_star:12")]),
 ("The Head Start", [("Armored", "law:opening_shield:18"), ("Awake", "law:opening_pool:40; g:haste:3"), ("Angry", "law:first_strike:55"), ("Warned", "law:if_early_taken:16")]),
 ("The Butcher's Bill", [("Paid by the Head", "law:reaping:6"), ("Paid in Kind", "law:kill_heal:8"), ("Paid Forward", "law:overkill:90"), ("Paid in Full", "g:low_health_damage_pct:14")]),
 ("The Second Helping", [("Once More", "@hit 16 1 > bonus 70"), ("Once More, Kindly", "@heal 25 1 > spread 30"), ("Once More, With Swords", "@swing 14 1 > extra"), ("Once More From the Top", "law:every_third:28")]),
 ("The Night Watch", [("Lamp", "law:if_needed_heal:16; law:if_needed_dmg:8"), ("Bell", "law:if_fallen_dmg:16; law:if_fallen_taken:8"), ("Boots", "law:second_wind:30"), ("Coat", "g:magic_damage_taken_pct:-6")]),
]
SECOND = [
 ("Old Enough to Know Better", "if:late"), ("Before They've Sat Down", "if:early"), ("Two Chairs, One Table", "if:duel"), ("Standing Room Only", "if:crowd"), ("Seven Stitches", "if:hurt"),
 ("Eight Hours' Sleep", "if:hale"), ("A Knife for Each Hand", "if:dual"), ("The Barn Beam", "if:great"), ("The Cellar Door", "if:board"), ("Somebody Else's Handwriting", "if:borrowed"),
 ("The Blacksmith Who Read", "from:strength"), ("The Dancer Who Prayed", "from:agility"), ("The Scholar Who Fought", "from:intellect"), ("The Monk Who Ran", "from:spirit"), ("The Cook Who Wouldn't Fall", "from:stamina"),
 ("Fur on the Inside", "if:form"), ("It Followed Me Home", "if:pet"), ("Down to the Last Penny", "if:dry"), ("Rainy Day Money", "if:brim"), ("Over Before You Blink", "if:swift"),
 ("Worth the Wait, They Said", "if:slow"), ("Everyday Boots", "if:plain"), ("Best Boots", "if:rare"), ("The Magpie", "if:change"), ("The Woodpecker", "if:again"),
 ("Two Coats in Winter", "if:shielded"), ("Tea on the Stove", "if:mending"), ("Sick and Still Working", "if:ailing"), ("The Bishop's Sword Hand", "if:spell_after_blade"), ("The Soldier's Prayer", "if:blade_after_spell"),
 ("Sorry, and Then Not Sorry", "if:after_heal"), ("Not Sorry, and Then Sorry", "if:after_hit"), ("Every Shelf in the Shop", "if:prism"), ("A Garden of Bad Things", "per:dots"), ("A Garden of Good Things", "per:hots"),
 ("Mouths to Feed", "per:pets"), ("They Brought Friends", "per:foes"), ("You Brought Friends", "per:friends"), ("The Winning Streak", "per:crits"), ("The Old Fighter", "per:scars"),
 ("The Well-Packed Bag", "per:kinds"), ("Longer Than You'd Think", "per:turns"), ("Dressed by Six Aunts", "per:gifts"), ("Stamps in the Passport", "per:classes"), ("Never Gave It Back", "per:borrowed"),
 ("Seven Kinds of Weather", "per:schools"), ("The Kindness Habit", "per:mended"),
 ("To the Boss's Door", [("Big Ones", "law:if_boss_dmg:14"), ("Small Ones", "law:if_small_dmg:20"), ("Fresh Ones", "law:if_fresh_foe_dmg:20"), ("Finished Ones", "g:low_health_damage_pct:18")]),
 ("The Hospital Tent", [("The Worst First", "law:triage:24"), ("The Ones With Bandages", "law:if_tended_heal:15"), ("The Ones With Shields", "law:if_warded_heal:16"), ("The Doctor", "law:if_own_heal:35; law:selfish:15")]),
 ("The Pile of Trouble", [("Heap It Up", "law:if_piled_dmg:20"), ("Name It", "law:if_marked_dmg:15"), ("Hold It Down", "law:if_stunned_dmg:30"), ("Let It Work", "law:afflicted:15")]),
 ("The Quarry", [("Granite", "r:armor:420"), ("Slate", "r:stamina:30"), ("Marble", "r:hp5:40"), ("Flint", "r:attack_power:34; r:block_value:14")]),
 ("The Library Steps", [("Upstairs", "r:spell_power:24"), ("Downstairs", "r:healing_power:34"), ("The Reading Room", "r:mp5:20"), ("The Locked Shelf", "r:intellect:16")]),
 ("The Long Run", [("Hills", "r:agility:18"), ("Flat", "r:haste_rating:70"), ("Downhill", "r:crit_rating:55"), ("Home Stretch", "r:attack_power:36")]),
 ("Four Good Meals", [("Breakfast", "r:strength:16; r:stamina:10"), ("Dinner", "r:agility:16; r:stamina:10"), ("Tea", "r:intellect:14; r:stamina:10"), ("Supper", "r:spirit:16; r:stamina:10")]),
 ("The Deep Bench", [("Everybody Hits", "law:party_dmg:5"), ("Everybody Mends", "law:party_heal:7"), ("Everybody Ducks", "law:party_taken:4"), ("Everybody Eats", "law:pulse:5")]),
 ("Spare Parts", [("Spare Time", "law:recall:10"), ("Spare Change", "law:refund:14"), ("Spare Blood", "law:blood_price:25; g:max_health_pct:5"), ("Spare Life", "law:death_save:40")]),
 ("The Bramble Hedge", [("Thorns", "law:thorns:40"), ("Berries", "@hurt 30 2 > shield 60"), ("Roots", "law:hardening:4"), ("Wasps", "@hurt 30 1 > bonusnature 200")]),
 ("The Pub on the Border", [("Their Rules", "law:if_borrowed_dmg:20; law:if_borrowed_heal:20"), ("Our Rules", "g:all_damage:5; g:healing_done_star:5"), ("House Rules", "law:per_classes_dmg:3; law:per_classes_heal:3"), ("No Rules", "law:per_schools_dmg:4")]),
 ("A Better Class of Burglar", [("In", "law:first_strike:90"), ("Out", "g:dodge:6"), ("Through", "g:armor_penetration_pct:18"), ("Away", "@kill 100 0 > buff haste 20 2")]),
 ("The Fire Brigade", [("Buckets", "law:burn:24"), ("Ladders", "law:mend:16"), ("Axes", "law:if_needed_dmg:20"), ("Blankets", "law:if_needed_taken:12")]),
 ("The Beekeeper", [("Stings", "g:dot_damage:16"), ("Honey", "g:hot_star:16"), ("Smoke", "@hit 20 2 > foe dealt -8 2"), ("The Queen", "g:pet_damage:20; g:pet_health:20")]),
 ("The Bell Ringers", [("First Bell", "law:every_third:36"), ("Second Bell", "law:every_fourth:50"), ("Third Bell", "law:fourth_free:1"), ("Last Bell", "law:if_late_dmg:16; law:if_late_heal:16")]),
]
THIRD = [
 ("The Man Who Had Everything", [("Every Tool", "law:per_kinds_dmg:4; law:per_kinds_heal:4"), ("Every Friend", "law:per_friends_dmg:5; law:per_friends_heal:5"), ("Every Gift", "law:per_gifts_dmg:3; law:per_gifts_heal:3"), ("Every Scar", "law:per_scars_dmg:2; law:per_scars_taken:2")]),
 ("Blood in the Holy Water", [("Healing That Hurts", "law:burn:40"), ("Hurting That Heals", "law:mend:28"), ("Healing That Heals", "law:selfish:40; g:healing_done_star:8"), ("Hurting That Hurts", "g:all_damage:11")]),
 ("The Sword That Went to School", [("Intellect in the Arm", "law:attack_power_from_intellect:70"), ("Strength in the Voice", "law:spell_power_from_strength:22"), ("Agility in the Voice", "law:spell_power_from_agility:22"), ("Spirit in the Arm", "law:attack_power_from_spirit:70")]),
 ("The Tree That Wore Armor", [("Bark", "law:armor_from_spirit:500"), ("Rings", "law:armor_from_intellect:450"), ("Sap", "law:per_hots_taken:3"), ("Shade", "law:party_taken:6")]),
 ("The Nurse With the Knife", [("Stitch, Then Cut", "law:if_after_heal_dmg:30"), ("Cut, Then Stitch", "law:if_after_hit_heal:30"), ("Both at Once", "law:mend:20; law:burn:20"), ("Neither, for Now", "law:if_change_dmg:18; law:if_change_heal:18")]),
 ("The House Always Wins", [("Loaded Dice", "g:crit_chance:9"), ("Marked Cards", "law:recall:16"), ("Free Drinks", "law:refund:22"), ("The Back Room", "g:crit_damage_pct:26")]),
 ("The Zoo Fire", [("Lions", "g:pet_damage:34"), ("Elephants", "g:pet_health:50; law:if_pet_taken:8"), ("Monkeys", "law:per_pets_dmg:8"), ("The Zookeeper", "law:if_pet_dmg:14; law:if_pet_heal:14")]),
 ("The Shape That Fits", [("Teeth", "law:if_form_dmg:18"), ("Hide", "law:if_form_taken:12"), ("Heart", "law:if_form_heal:18"), ("Skin and Bones", "law:armor_from_agility:260; g:dodge:3")]),
 ("Nine Bad Coughs", [("Catching", "@hit 30 1 > splash 40"), ("Lingering", "law:per_dots_dmg:4"), ("Deep in the Chest", "g:dot_damage:26"), ("Contagious Laughter", "law:per_dots_heal:4; g:dot_damage:8")]),
 ("The Well That Runs Uphill", [("Never Empty", "law:refund:14; g:max_mana_pct:14"), ("Always Empty", "law:if_dry_dmg:30; law:if_dry_heal:30"), ("Always Full", "law:if_brim_dmg:20; law:if_brim_heal:20"), ("Who Needs Water", "g:all_ability_cost_pct:18")]),
 ("The Last House on the Street", [("Lock the Door", "law:if_hurt_taken:26"), ("Leave It Open", "law:if_hurt_dmg:36"), ("Board the Windows", "law:death_save:60"), ("Put the Kettle On", "law:second_wind:55")]),
 ("The Orchestra", [("Strings", "law:party_dmg:9"), ("Woodwind", "law:party_heal:12"), ("Brass", "law:party_taken:6"), ("Percussion", "law:every_fourth:80")]),
 ("The Glass Cannon Factory", [("More Glass", "law:if_hale_dmg:24"), ("More Cannon", "law:if_slow_dmg:28"), ("Smaller Cannons", "law:if_swift_dmg:26"), ("Quality Control", "law:if_hale_taken:14")]),
 ("The Thousand Cuts", [("The First", "law:first_strike:160"), ("The Next", "law:same_target:6"), ("The Rest", "law:relentless:4"), ("The Last", "g:low_health_damage_pct:34")]),
 ("The Museum of Shields", [("Glass", "law:opening_shield:40"), ("Light", "law:overheal_shield:80"), ("Paper", "law:if_shielded_dmg:26; law:if_shielded_heal:26"), ("Wood", "g:block:8; g:block_value_pct:30")]),
 ("The Snake Oil Cart", [("Drink It", "r:hp5:80"), ("Sell It", "r:mp5:45"), ("Spill It", "g:aoe_damage:30"), ("Rub It In", "law:if_ailing_dmg:26; law:if_ailing_heal:26")]),
 ("Weather for Sale", [("Fire and Ice", "g:fire_damage_pct:16; g:frost_damage_pct:16"), ("Thunder and Dark", "g:nature_damage_pct:16; g:shadow_damage_pct:16"), ("Sun and Stars", "g:holy_damage_pct:16; g:arcane_damage_pct:16"), ("A Bit of Each", "law:if_prism_dmg:28")]),
 ("The Long Table", [("The Head", "law:if_boss_dmg:22"), ("The Middle", "law:per_foes_dmg:7; law:per_foes_heal:7"), ("The Foot", "law:if_duel_dmg:26; law:if_duel_taken:8"), ("The Children's End", "law:if_small_dmg:40; law:overkill:120")]),
 ("The Smuggler's Tunnel", [("One Way", "law:if_borrowed_dmg:40"), ("The Other Way", "law:if_borrowed_heal:40"), ("Both Ways", "law:per_borrowed_dmg:6; law:per_borrowed_heal:6"), ("No Way", "law:per_borrowed_taken:5")]),
 ("The Clock With No Hands", [("Early", "law:if_early_dmg:34; law:if_early_heal:34"), ("Late", "law:if_late_dmg:26; law:if_late_heal:26"), ("Whenever", "g:haste:16"), ("Again", "@hit 25 1 > turn all 1")]),
 ("The Giant's Porridge", [("Too Hot", "g:max_health_pct:18"), ("Too Cold", "g:damage_taken_pct:-11"), ("Just Right", "g:all_stats_pct:8"), ("All of It", "r:stamina:60; r:hp5:40")]),
 ("The Hedge Knight", [("Lance", "law:if_great_dmg:20"), ("Pair of Swords", "law:if_dual_dmg:20"), ("Old Shield", "law:if_board_taken:12"), ("Borrowed Horse", "g:all_damage:8; g:haste:4")]),
 ("The Doctor Is In", [("Next, Please", "g:healing_done_star:14"), ("Take Two of These", "g:hot_star:24"), ("Who's Dying", "law:triage:44"), ("Who's Paying", "g:heal_cost_pct:22")]),
 ("The Doctor Is Out", [("Self Help", "law:pulse:10"), ("Bed Rest", "law:if_mending_taken:16"), ("Fresh Air", "law:if_mending_dmg:24"), ("House Calls", "law:mend:28")]),
 ("The Two-Handed Game", [("Blade, Then Book", "law:if_spell_after_blade_dmg:36; law:if_spell_after_blade_heal:36"), ("Book, Then Blade", "law:if_blade_after_spell_dmg:36"), ("Only Blades", "g:physical_damage:14"), ("Only Books", "g:spell_damage:14")]),
 ("The Crowded Lifeboat", [("Women and Children", "law:party_taken:6"), ("The Band Plays On", "law:party_dmg:9"), ("Row", "g:haste:16"), ("Somebody Has to Swim", "law:if_fallen_dmg:50; law:if_fallen_heal:50")]),
 ("The Tax Collector", [("From the Living", "@crit 45 1 > leech 40"), ("From the Dead", "law:reaping:14"), ("From the Rich", "law:if_fresh_foe_dmg:32"), ("From Everybody", "@hit 30 1 > leech 25")]),
 ("The Quiet Neighbour", [("Never Seen", "g:dodge:9"), ("Never Heard", "law:if_plain_dmg:24; law:if_plain_heal:24"), ("Never Asked", "law:if_rare_dmg:28; law:if_rare_heal:28"), ("Never Forgets", "law:thorns:80")]),
 ("The Beacon Keeper", [("One Lamp for Two", "law:beacon_ticks:60; g:hot_star:8"), ("Under the Lamp", "law:if_shielded_heal:26"), ("Climb the Stairs", "law:per_hots_heal:5"), ("Keep It Lit", "law:if_tended_heal:22")]),
 ("The Prizefighter", [("Head Down", "law:per_turns_dmg:4"), ("Chin Up", "law:per_turns_taken:3"), ("On the Ropes", "law:if_hurt_dmg:24; law:if_hurt_taken:12"), ("The Bell", "law:second_wind:40; g:haste:6")]),
 ("Everything I Own", [("Raw Muscle", "r:strength:34; r:attack_power:30"), ("Raw Nerve", "r:agility:34; r:crit_rating:50"), ("Raw Mind", "r:intellect:28; r:spell_power:26"), ("Raw Soul", "r:spirit:34; r:healing_power:44")]),
]
#: the tiers that aren't in the game yet: 16 names each. What's in them is the third ring's rules again, two at a time and bigger (build_constellation)
FAR = {
 5: "The Copper Moon|The Drowned Choir|The Salt Road|The Lantern Tree|The Broken Yoke|The Winter Court|The Patient Wolf|The Upside-Down Tower|The Glass Harvest|The Barefoot King|The Ember Garden|The Ink Sea|The Hollow Bell|The Sleeping Giant|The Red Thread|The Unlocked Door".split("|"),
 6: "The Iron Orchard|The Blind Cartographer|The Second Sun|The River Under the River|The Bone Loom|The Quiet Riot|The Paper Crown|The Storm Cellar|The Moth and the Lamp|The Last Ferryman|The Golden Hour|The Wolf Who Paid|The Rusted Halo|The Garden of Knives|The Long Division|The Kindest Cut".split("|"),
 7: "The Weight of Feathers|The Thirteenth Hour|The Crooked Ladder|The Honest Thief|The Unfinished Bridge|The Salted Earth|The Singing Sword|The Empty Throne|The Midnight Baker|The Tide Table|The Cathedral of Teeth|The Slow Lightning|The Borrowed Face|The Widow's Portion|The Fifth Season|The Open Grave".split("|"),
 8: "The End of the Map|The Mother of Storms|The Unwritten Law|The Sky Beneath|The Crownless|The Hundred Hands|The Name You Had|The Fire That Remembers|The Weightless Stone|The Final Rehearsal|The Door in the Sea|The Unbroken Circle|The Hungry Dark|The Shepherd of Stars|The Only Way Out|The First Word".split("|"),
}
#: a third and a fourth for every class's great star, in ring order of the classes (tools/stars/classes.py has the first two)
GREAT = {
 "Warrior": [("Whatever's in Reach", "g:aoe_damage:16; law:if_crowd_dmg:6"), ("The Wall Behind the Blade", "law:hardening:3; g:block_value_pct:12")],
 "Barbarian": [("Eat, Then Fight", "law:second_wind:35; g:max_health_pct:5"), ("Throw Everything", "law:per_kinds_dmg:3")],
 "Guardian": [("Sing While You March", "law:party_dmg:4"), ("Shoulder to Shoulder", "law:party_taken:3; law:per_friends_taken:1")],
 "Knight of Xoroth": [("Burn the Stable", "g:fire_damage_pct:14"), ("Ride Through It", "law:if_hurt_taken:14; law:kill_heal:6")],
 "Templar": [("The Third Verse", "law:per_kinds_heal:2; law:per_kinds_dmg:2"), ("Vow of Patience", "law:if_late_taken:8; law:if_late_dmg:8")],
 "Paladin": [("Open Hands, Heavy Hammer", "law:mend:14; law:burn:14"), ("Stand Under This", "law:party_taken:3; law:opening_shield:10")],
 "Sun Cleric": [("Noon in Every Room", "law:burn:22"), ("Shade for the Tired", "law:pulse:4; g:healing_done_star:3")],
 "Priest": [("Between the Pages", "law:if_after_hit_heal:20; law:if_after_heal_dmg:20"), ("Say It Softly", "law:if_swift_heal:14; law:if_swift_dmg:14")],
 "Bloodmage": [("Somebody Else's Blood", "@crit 40 1 > leech 40"), ("Every Vein", "law:per_dots_dmg:3")],
 "Warlock": [("Read the Small Print", "law:per_dots_dmg:3"), ("Old Friends Below", "law:if_pet_dmg:9; g:pet_health:20")],
 "Felsworn": [("Leash in Your Teeth", "law:if_form_taken:7; law:if_form_dmg:7"), ("Two Blades, One Mind", "law:if_dual_dmg:11")],
 "Cultist": [("Listen Longer", "law:per_turns_dmg:2"), ("Look Away", "g:magic_damage_taken_pct:-6; law:opening_shield:10")],
 "Necromancer": [("Winter Below Ground", "g:frost_damage_pct:14"), ("Everybody Works", "law:per_pets_dmg:5")],
 "Reaper": [("A Clean Field", "g:aoe_damage:16; law:overkill:60"), ("Not Your Turn", "law:death_save:30; law:if_hurt_taken:8")],
 "Witch Doctor": [("Stir It Twice", "law:refund:9; law:recall:5"), ("Dolls for Everyone", "law:if_marked_dmg:13")],
 "Venomancer": [("Something in the Water", "@hit 25 1 > splash 25"), ("Good Medicine", "g:hot_star:14; law:mend:6")],
 "Rogue": [("Never Where You Were", "g:dodge:5; @avoid 50 1 > buff dmg 10 2"), ("Nobody Saw a Thing", "law:first_strike:55; law:if_early_dmg:6")],
 "Witch Hunter": [("Silver for All of Them", "law:if_boss_dmg:10; law:if_small_dmg:10"), ("Read Them Their Sins", "law:if_marked_dmg:13")],
 "Ranger": [("Three Arrows, One Breath", "law:every_third:28"), ("Eyes in the Trees", "g:crit_chance:3; law:if_fresh_foe_dmg:8")],
 "Hunter": [("Two of You", "law:if_pet_dmg:10; g:pet_damage:8"), ("Walk Alone", "law:if_plain_dmg:12")],
 "Primalist": [("The Ground Remembers", "law:thorns:22; law:per_scars_dmg:1"), ("The Ground Forgives", "law:mend:10; law:party_heal:3")],
 "Druid": [("Every Leaf's a Shield", "law:per_hots_taken:1; law:per_hots_heal:2"), ("Whatever Shape It Takes", "law:if_form_dmg:8; law:if_form_heal:8; law:if_form_taken:4")],
 "Shaman": [("Stone on Stone", "g:damage_taken_pct:-4; law:thorns:14"), ("Four Winds, One Voice", "law:per_schools_dmg:3; law:per_schools_heal:3")],
 "Stormbringer": [("Build It Up", "law:per_crits_dmg:3"), ("Let It Pass Over", "law:if_early_taken:14; g:haste:3")],
 "Tideweaver": [("Rip Current", "law:if_change_dmg:12; law:if_change_heal:12"), ("Deep and Slow", "law:per_turns_heal:2; law:per_turns_taken:1")],
 "Pyromancer": [("Feed It", "law:relentless:3"), ("Bank the Coals", "law:if_rare_dmg:16")],
 "Mage": [("Ask It Nicely", "g:all_ability_cost_pct:8; law:recall:4"), ("Ask It Loudly", "law:if_slow_dmg:15")],
 "Starcaller": [("Both Faces of the Moon", "law:mend:12; g:healing_done_star:4"), ("The Dark Side", "law:if_change_dmg:12")],
 "Chronomancer": [("Yesterday's Bruise", "law:second_wind:35; law:recall:4"), ("Tomorrow's Fire", "law:per_turns_dmg:2")],
 "Runemaster": [("Carve It Deeper", "law:if_again_dmg:13"), ("Carve It Wider", "g:aoe_damage:16; law:per_schools_dmg:2")],
 "Tinker": [("Hit It With the Spanner", "law:if_plain_dmg:13"), ("Read the Manual", "law:if_rare_dmg:16; law:if_rare_heal:16")],
 "Legionnaire": [("Nobody Behind You", "law:hardening:3; law:party_taken:2"), ("The Ground Gives Way", "g:aoe_damage:16; law:if_crowd_dmg:6")],
}
CROSS = {
 "warpath": [("Louder", "law:party_dmg:4"), ("Older", "law:per_scars_dmg:1; law:per_scars_taken:1")],
 "covenant": [("Give It Early", "law:opening_shield:16; law:party_taken:2"), ("Give It Teeth", "law:burn:24")],
 "pact": [("Compounded", "law:per_dots_dmg:3"), ("Signed in Red", "law:blood_price:20; @crit 30 1 > leech 25")],
 "predator": [("Never Be There", "g:dodge:5"), ("Two Traps, One Rabbit", "law:if_marked_dmg:13")],
 "primal": [("Bend", "g:damage_taken_pct:-4; g:dodge:2"), ("Burn Off the Old Growth", "g:fire_damage_pct:10; g:nature_damage_pct:10")],
 "nexus": [("In Your Head", "g:all_ability_cost_pct:8"), ("Out Loud", "law:if_prism_dmg:14")],
}
LEGENDS = {
 "colossus": [("The Avalanche", "law:per_foes_dmg:8; g:aoe_damage:20"), ("The Deep Foundation", "law:armor_from_stamina:300; law:thorns:60")],
 "divine": [("The Burning Bush", "law:burn:60; law:mend:30"), ("The Long Vigil", "law:pulse:12; law:party_heal:10")],
 "archmage": [("Every Book Open", "law:per_schools_dmg:9"), ("The Pocket Watch", "law:recall:25; g:haste:8")],
 "harbinger": [("The Hundredth Curse", "law:per_dots_dmg:7; g:dot_damage:12"), ("The Good Servant", "law:per_pets_dmg:12; g:pet_health:40")],
 "hunter": [("The Empty Forest", "law:if_duel_dmg:34; g:dodge:4"), ("The Full Snare", "law:if_marked_dmg:26; law:if_stunned_dmg:30")],
 "ascendant": [("Every Shape You've Been", "law:if_form_dmg:22; law:if_form_heal:22; law:if_form_taken:10"), ("The Borrowed Sky", "law:per_borrowed_dmg:9; law:per_borrowed_heal:9; law:per_classes_dmg:3; law:per_classes_heal:3")],
}
#: the two disciplines that lie nearest each class, on the first ring
BESIDE = {
 "Warrior": ("Both Hands on One", "The Whetstone Song"), "Barbarian": ("Both Hands Full", "The Bandaged Hand"), "Guardian": ("The Round Shield", "The Full Table"),
 "Knight of Xoroth": ("Fire in the Hands", "The Bruise Book"), "Templar": ("Candles in the Nave", "Strong as an Ox Cart"), "Paladin": ("Iron and Ink", "The Open Door"),
 "Sun Cleric": ("The Good Morning", "Good Works"), "Priest": ("A Kind Word and a Fist", "The Glass Coat"), "Bloodmage": ("Stout as a Barrel", "The Fever Dream"),
 "Warlock": ("Slow Rot", "Dark Under the Stairs"), "Felsworn": ("First Light, First Blow", "The Tally Stick"), "Cultist": ("Ink and Iron", "The Long Sentence"),
 "Necromancer": ("The Kennel", "The Butcher's Bill"), "Reaper": ("The Narrow Bridge", "The Long Breath"), "Witch Doctor": ("The Common Pot", "The Tool Belt"),
 "Venomancer": ("Moss Underfoot", "The Market Square"), "Rogue": ("The Quick Word", "The Empty Purse"), "Witch Hunter": ("The Good Silver", "The Night Watch"),
 "Ranger": ("Quick as a Swallow", "The Head Start"), "Hunter": ("The Dog at the Door", "The Head Count"), "Primalist": ("The Weather Eye", "A Fist and a Kind Word"),
 "Druid": ("The Other Skin", "Slow Rain"), "Shaman": ("The Whole Rainbow", "Rain on the Roots"), "Stormbringer": ("The Second Helping", "The Same Old Song"),
 "Tideweaver": ("Still as a Well", "The Full Purse"), "Pyromancer": ("The Paint Box", "Bread and Butter"), "Mage": ("Frost on the Glass", "Bright as a Window"),
 "Starcaller": ("Something New Each Time", "The Gift Horse"), "Chronomancer": ("Tick, Tock", "The Lucky Coin"), "Runemaster": ("Chalk on the Board", "The Three Pockets"),
 "Tinker": ("The Travelling Coat", "The Borrowed Coat"),
}
#: how much a rule of the two families is worth at the first ring: damage for `if`, a step for `per`
IF_WORTH = {"hurt": 16, "hale": 10, "early": 16, "late": 12, "duel": 11, "crowd": 9, "shielded": 12, "mending": 10, "dry": 15, "brim": 12, "form": 7, "pet": 8, "dual": 7, "great": 7, "board": 7,
            "ailing": 12, "change": 9, "again": 10, "after_heal": 16, "after_hit": 16, "borrowed": 15, "swift": 12, "slow": 13, "rare": 13, "plain": 11, "spell_after_blade": 15, "blade_after_spell": 15, "prism": 12,
            "clean": 12, "weary": 19, "lone": 11, "whole": 11, "front": 9, "back": 9, "blessed": 10, "debut": 12, "wide": 9, "narrow": 8}
PER_WORTH = {"hots": 2, "dots": 2, "foes": 3, "friends": 2, "pets": 3, "turns": 1, "kinds": 2, "crits": 2, "scars": 1, "mended": 2, "borrowed": 4, "classes": 3, "gifts": 2, "schools": 3, "curses": 2, "worries": 4, "fallen_foes": 3, "empty": 1, "wounds": 1}
#: what the options of those are called
HITS = ("Hit Harder", "Bigger Swings", "Make It Hurt", "Lean In")
HEALS = ("Mend Better", "Kinder Hands", "Pour It On", "Patch It Up")
STAYS = ("Stand Longer", "Harder to Shift", "Shrug It Off", "Dig In")
MIXED = ("A Bit of Everything", "Never Mind Which", "Both, Please", "Jack of It All")
#: instead of the ones that a rule can't be about
SPARE = [("Keep the Change", "law:refund:6; g:haste:2"), ("Sharp Eyes", "g:crit_chance:3; g:crit_damage_pct:4"), ("Steady Feet", "g:damage_taken_pct:-3; r:stamina:6")]
