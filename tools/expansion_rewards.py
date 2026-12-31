"""What a quest on Thunvald is worth (Kyle, 29 Dec 2026: "Make rewards worth it since there's no exp at this level too").

Nobody who gets there has any use for experience, so the gold and the gear have to do all of the work. tools/levelling_zone.py calls finish() on a zone past level 60:

GOLD      by the zone's step (docs/thunvald_plan.md), half as much again when there's a boss in it, and a quarter as much again at the end of a chain.
BLUES     whatever ends a chain, or has a boss in it, gives a blue. The errands in between still give greens.
PRIZES    two quests a zone give a choice of epics at the level of the zone's heroic dungeon. The end of the zone's story gives gear for five kinds of player. The king's stone
          gives one of four trinkets, for a tank, a healer, somebody who hits things and somebody who casts, and every one of them does something.

A row of PRIZES: a trinket is (name, stat line, what it says, effect, the effect's name, what the effect needs); a piece is (name, slot, armor or weapon type, stat line, what it says).
The stat lines are tools/build_fallen_bluff_loot.LINES, the effects entities/item_effects.effect().
"""
STEP = {13: (5, 79), 16: (6, 81), 19: (7, 83), 22: (8, 85)}         # QUEST_LIFT: gold for an ordinary quest, item level of the prizes
ACC = "accessory"

PRIZES = {
    # ------------------------------------------------------------------------------ step 1
    "skv_put_it_back": (0.52, [
        ("Harbormaster's Gaff", "two_hand", "polearm", "s_crit", "It's for bringing things in, and for pushing them off again."),
        ("Skarhavn Gutting Knife", "main_hand", "dagger", "a_haste", "It's been sharpened so often that it's half as wide as it was."),
        ("Long Pipe Stem", "main_hand", "wand", "c_crit", "He never lit it. He only liked to have something to point with."),
        ("Pilot's Oilskin", "back", "cloth", "w_haste", "There's a loaf in the pocket. It's been kept quite dry."),
        ("Breadcrock Bulwark", "off_hand", "shield", "t_block", "If you've eaten their bread, then nobody in that harbor's allowed to hit you."),
    ]),
    "skv_verse_one": (0.55, [
        ("Sigvat's Harbor Chain Link", "t_defblock", "There ought to have been a chain across the mouth of it. This is the only one that he ever had made.", "block:ward", "Room Aboard", None),
        ("Latecomer's Lamp", "w_mp5", "Somebody's to see that there's oil in it.", "heal:linger", "Left It Lit", None),
        ("Worn Oarlock", "s_ap", "You could row to the end of the world with that, and somebody nearly did.", "swing:again", "Second Stroke", None),
        ("Empty Berth Bell", "c_haste", "It rings when there's somebody coming who hasn't been asked.", "sp_haste", "Fair Wind In", None),
    ]),
    "vdm_they_stood_up": (0.12, [
        ("First Wagon Tire Iron", "main_hand", "mace_1h", "s_haste", "It's changed more wheels than there've been winters."),
        ("Flat Country Bow", "ranged", "bow", "a_crithit", "You could loose an arrow in the morning, and go and find it after lunch."),
        ("Parasol Handle", "two_hand", "staff", "c_big", "The shade came off it years ago. It's still got a good deal of sun in it."),
        ("Shade-Walker's Hat", "head", "leather", "w_pure", "It moves over a little, about once an hour."),
        ("Old King's Bootnail", "neck", ACC, "t_dodge", "It was holding up a man as tall as the weather. It'll do for you."),
    ]),
    "vdm_verse_sixty_one": (0.09, [
        ("Arnkel's Knucklebone", "t_health", "It's got a very small tremble in it. It hasn't once gone backward.", "hit:mend", "Came Anyway", None),
        ("Thumb-Worn Wax", "m_crit", "It's the verse that everybody hums, since they can't remember how it goes.", "hp_proc", "Everybody Joins In", None),
        ("Finger-Bone of a Frightened King", "a_big", "Your hand's quite steady, when you're holding it.", "crit:stat", "Went Forward", "attack_power"),
        ("Noon Bell's Clapper", "c_pen", "It only ever strikes the once.", "sp_splash", "Noon", "arcane"),
    ]),
    "snv_harvest_home": (0.13, [
        ("Red Harvest Scythe", "two_hand", "polearm", "s_big", "There's one furrow in that country with nothing on it at all. It started here."),
        ("High Table Bread Knife", "main_hand", "sword_1h", "a_crit", "It'll go through a crust as thick as a door."),
        ("Harvest Feast Pitcher", "off_hand", "tome", "w_crit", "You can read the whole of the harvest on it, if you turn it slowly."),
        ("Straw Star", "neck", ACC, "c_spirit", "Somebody small made it. Somebody very large hung it up."),
        ("Threshing-Floor Greaves", "legs", "plate", "t_parry", "There've been a hundred harvests beaten out on them."),
    ]),
    "snv_the_empty_chair": (0.10, [
        ("Chair Rung", "t_def", "You wouldn't think that it'd hold. It's held for eight hundred years.", "ward_hit", "Kept You a Place", None),
        ("Roald's Spoon", "w_big", "It's plain wood, and it's never been used for anything but soup.", "heal:share", "Enough for Everybody", None),
        ("Bread King's Flail-Knot", "s_bighit", "He was as thin as a rake. Nobody ever saw him miss.", "swing:strike", "Once More for the Husks", "physical"),
        ("Last Crumb", "c_crithaste", "He'd have seen that everybody'd had some first.", "spell:mana", "Seconds", None),
    ]),
    "kvf_the_quiet": (0.50, [
        ("Gunnhild's Second-Best Pick", "two_hand", "axe_2h", "s_pen", "She gave you the best one last time, and you never brought it back."),
        ("Millwright's Dividers", "main_hand", "fist_weapon", "a_pen", "They'll walk across a stone and tell you where it's going to break."),
        ("Mill Damsel Rattle", "main_hand", "mace_1h", "c_bighaste", "It doesn't stop talking. You find that you've started to answer."),
        ("Shawl of the Drying Green", "shoulder", "cloth", "w_mp5", "It says 'Good morning' on the one side, and on the other it says 'Have you got any yeast?'"),
        ("Sluice-Board Bulwark", "off_hand", "shield", "t_defblock", "There was a river leaning on it, and it didn't let go of a drop."),
    ]),
    "kvf_the_sign_for_it": (0.56, [
        ("Windowsill Chip", "t_pardo", "There's been a river going over it since before there was a town, and it's still got half of a word on it.", "dodge:stat", "Heard That Coming", "parry_rating"),
        ("Stone Shell", "m_haste", "You put it up to your ear, and it's listening.", "heal_haste", "I've Heard You", None),
        ("Murgash's Spare Drumstick", "s_hastecrit", "It goes in the gaps.", "swing:stat", "In the Gaps", "haste"),
        ("Runa's Chalk", "c_hit", "It's nearly gone. She only ever writes down what she means.", "sp_proc", "Beautiful Writing", None),
    ]),
    "bsk_eleven_lamps": (0.62, [
        ("Halla's Door Bolt", "main_hand", "sword_1h", "s_crithit", "It kept somebody out for fifty-one years. It's had a good long think, and it's changed its mind."),
        ("Green Huntsman's Knife", "main_hand", "dagger", "a_crithaste", "It's been sharpened all the way down. He's only got the one name left to do."),
        ("Lamp-Pole of the Lane", "two_hand", "staff", "w_haste", "It doesn't say, 'We're here.' It says, 'It's this way.'"),
        ("Coatrack Coat", "chest", "leather", "bear_def", "It was put in for a boy. It's been let out a good deal."),
        ("Hood of the Blue Hour", "head", "cloth", "c_shfr", "It's always three o'clock, inside of that."),
    ]),
    "bsk_the_making_of_us": (0.31, [
        ("Bent Feast-Night Nail", "s_hit", "There were eight hundred and ninety-one of them. This was the last one out.", "swing:sunder", "One for Eirvind", None),
        ("King Tree Seed", "w_pure", "It's the size of your thumb. It's in no hurry.", "mana_heal", "You Wait", None),
        ("Clenched Root", "t_def", "She held on to it the whole way down.", "tank_use", "Still Standing", None),
        ("Black Ring Splinter", "c_naarc", "It's as thin as a hair, and it's burned right in.", "spell:strike", "One Bad Year", "arcane"),
    ]),
    "hgl_backs_to_the_north": (0.27, [
        ("Kettil's Gran's Good Spade", "two_hand", "axe_2h", "s_hastecrit", "It knows where it is."),
        ("Long-Wool Rope Dart", "ranged", "thrown", "a_ap", "There's a blue thread down the middle of it, so that you know who to blame."),
        ("Law-Speaker's Pointer", "main_hand", "wand", "c_haste", "It goes along under the words, and it doesn't skip any."),
        ("Baker's Shroud", "shoulder", "cloth", "m_haste", "There's always a bun after."),
        ("Fourth King's Door", "off_hand", "shield", "t_hit", "It weighs four tons. You only want your little finger."),
    ]),
    "hgl_off_the_list": (0.08, [
        ("Clutched Stone", "t_dodge", "It's black side up. It's the last one that there was to count.", "block:stat", "Said No", "armor"),
        ("Pasted Page", "m_mp5", "It goes Halfdan, and then it's Gudrod, and then it's Ivar.", "heal:mana", "In the Good Ink", None),
        ("Scratching Nail", "a_hit", "He'd have had to get down on his knees to do it.", "crit:burn", "I Didn't", "physical"),
        ("Ballot Token", "c_pen", "It's white on the one side. It keeps on turning over when you're not looking.", "sp_haste", "Counted Twice", None),
    ]),
    "stn_we_see_it": (0.04, [
        ("Lastword Dagger", "two_hand", "sword_2h", "s_big", "It's been on the wall for a hundred years, and nobody's ever had to say it."),
        ("Mind Your Fingers", "main_hand", "axe_1h", "a_crithit", "It's good advice, whichever end of it you've got."),
        ("Long Fire Poker", "two_hand", "staff", "c_nafi", "It's a mile from this end to that, and it's reached all of it."),
        ("Slippers of the Morning Shout", "feet", "cloth", "w_crit", "You stand there in them, and you say it, and you mean it."),
        ("Rug Edge Belt", "waist", "leather", "bear", "He'd sewn weights in it. They're very good for keeping your feet on the ground."),
    ]),
    "stn_eighteen_pegs": (0.07, [
        ("Notched Peg", "t_parry", "He was nervous. He went, all the same.", "parry:stat", "Went All the Same", "strength"),
        ("Hatted Bone Token", "m_crit", "Somebody's coat's still on the hook.", "heal:stat", "Coat's Still Warm", "spirit"),
        ("Horn Cup Chip", "a_pen", "It's got to be a question, and it's got to be true.", "crit:sunder", "Fair Question", None),
        ("Royal Wax Seal", "c_crit", "There were eighteen of them. She did every one in her own hand.", "spell:stat", "In Her Own Hand", "haste"),
    ]),
    # ------------------------------------------------------------------------------ step 2
    "rgn_all_of_it": (0.42, [
        ("Sure-Hand's Spare Hook", "two_hand", "polearm", "s_penhit", "She kept the one that she'd never used. It's still got the ribbon on."),
        ("Snake-Kicker Spurs", "feet", "leather", "a_bighaste", "He eats snakes, and he kicks like a mule."),
        ("Storm in a Teacup", "off_hand", "tome", "c_bighaste", "It's raining in there, very small, and only on the one side."),
        ("Third Step Blanket", "back", "cloth", "w_big", "It's big enough for the two of them. It always was."),
        ("Dry Cupboard Lid", "off_hand", "shield", "t_def", "It goes 'fup.'"),
    ]),
    "rgn_he_said_hed_do_it": (0.55, [
        ("Rain King's Rope Ring", "t_block", "They'd drilled right through the middle of him, and he never said a word.", "block:mend", "Give It Here", None),
        ("Fingertip Teardrop", "w_mp5", "It isn't yours. He's only minding it.", "heal:linger", "Had a Good Cry", None),
        ("Hundred-and-Twelfth Knot", "s_haste", "It's six hundred years of mornings, and it's all in the one rope.", "swing:strike", "All the Way Down", "nature"),
        ("Nursery Rhyme Charm", "c_haste", "'Who's got it?' somebody says. You flick it out of the door.", "sp_dot", "Out of the Door", "nature"),
    ]),
    "hlm_everybody_up": (0.58, [
        ("Dueling Axe", "main_hand", "axe_1h", "s_ap", "It's exactly as good as the other one. There'd been a ruler."),
        ("Peace-Knotted Longsword", "two_hand", "sword_2h", "p_big", "It takes ages to undo. You've got to use your teeth."),
        ("Brawler's Early Knuckles", "main_hand", "fist_weapon", "a_crit", "It's two hundred of those, off the left foot."),
        ("Ring-Caller's Neckcloth", "neck", ACC, "w_haste", "It's for keeping your voice warm. It carries four miles."),
        ("Coat Off a Champion's Peg", "chest", "cloth", "c_hit", "Somebody's held that for forty years, and brushed it, with nobody in it."),
    ]),
    "hlm_in_the_matter_of": (0.61, [
        ("First Ring Hazel Twig", "t_pardo", "It's gone wild. Nobody's ever fought inside of it.", "parry:ward", "Not on My Own", None),
        ("Mord's Half Log", "w_pure", "There's room on it for one more.", "heal:share", "Budge Up", None),
        ("King Bjornar's Mouthguard", "s_crithit", "He lost, and he lost, and he lost. They all thought the world of him.", "crit:mend", "Got Up Again", None),
        ("Hooded Frog Figurine", "c_crithaste", "She's still got it. Well, it isn't that frog.", "spell:slow", "Something in Your Hood", None),
    ]),
    "stm_whos_that": (0.11, [
        ("Quarryman's Long Bar", "two_hand", "mace_2h", "s_crit", "It's for when a block doesn't want to be anybody."),
        ("Eyelash Chisel", "main_hand", "dagger", "a_pen", "It's got a new edge on it. Somebody'll be needing it back."),
        ("Embroidered Bench-Cloth", "back", "cloth", "w_mp5", "She'd carried every one of them on that, so that they'd not be cold."),
        ("First Mason's Plumb Line", "main_hand", "wand", "c_big", "It hangs quite straight. It's the rest of it that's crooked."),
        ("Stonecutter's Sheet Gauntlets", "hands", "plate", "t_parry", "They're very good at lifting something without waking anybody."),
    ]),
    "stm_what_did_she_do": (0.13, [
        ("Granite Dog's Tag", "t_health", "It says 'Stay.' He's thinking about it.", "hit:ward", "Good Dog", None),
        ("Smudged Slate", "m_haste", "WE LOST A COMMA, it says.", "heal:mana", "Read It Out Loud", None),
        ("Paper From King Orvar's Pocket", "a_haste", "THE BOY WITH THE BUCKET IS LEIF.", "crit:stat", "I Know Who You Are", "agility"),
        ("Stone Dust Pouch", "c_hit", "There were forty of them up there, and they'd each thought that they were the only one.", "spell:mark", "Was It You as Well", None),
    ]),
    "trd_open_the_lids": (0.60, [
        ("Weathervane Rod", "two_hand", "polearm", "s_hastecrit", "You set it facing the cloud. It'd sooner be facing home."),
        ("Spare Spoon of Audgeir's", "main_hand", "dagger", "a_bighaste", "It's very good at lids."),
        ("Open Jar", "off_hand", "tome", "c_crithaste", "There's nobody in it. It's still a bit warm."),
        ("Rubber-Legged Stool", "off_hand", "shield", "t_defblock", "You keep your feet up, and you hold on."),
        ("Bell-Ringer's Mittens", "hands", "cloth", "m_crit", "There's a feather in the left one."),
    ]),
    "trd_what_the_pins_are": (0.58, [
        ("Tenth Pin", "t_dodge", "It's a man with his arm up. He's got the other one round somebody.", "hit:strike", "Let It Be Me", "nature"),
        ("Birthday Cake Crumb", "w_haste", "There's cake either way.", "heal:stat", "Either Way", "healing_power"),
        ("Bathhouse Glass", "a_ap", "It's gone right down into it, and it's still going.", "swing:splash", "The Rest of It", "nature"),
        ("Small Shy Spark", "c_nafi", "It doesn't like it when it's loud.", "spell:strike", "If You'd Care To", "nature"),
    ]),
    "myr_we_live_here": (0.36, [
        ("Bent Hook Maul", "two_hand", "mace_2h", "s_bighaste", "It goes down when you lean on it, and it comes up again after."),
        ("Punt Pole", "two_hand", "staff", "c_bighaste", "It goes nearly straight, at the end."),
        ("Sunken Muster Crossbow", "ranged", "crossbow", "a_penhaste", "It's been in the peat for three hundred years. It's as good as the day that it asked the way."),
        ("Heron-Down Mantle", "shoulder", "leather", "w_mp5", "It's like being forgiven."),
        ("Crownless Badge Ring", "ring", ACC, "t_hit", "There's a round place where it used to be."),
    ]),
    "myr_she_tied_it_there": (0.40, [
        ("Gate Hinge Pin", "t_block", "There's no wear on it at all.", "hit:slow", "Mind the Step", None),
        ("Third Lamp of Nanna's", "m_mp5", "You go round, and there's always somebody else up.", "heal:linger", "Somebody Else Up", None),
        ("Blind-Tied Knot", "a_crit", "She'd only have to have got as far as 'may go.'", "dodge:stat", "Let It Go", "attack_power"),
        ("Bottled Pool Water", "c_frarc", "It's got a lovely shoreline. It isn't there.", "sp_splash", "Not There", "frost"),
    ]),
    # ------------------------------------------------------------------------------ step 3
    "glo_the_pour": (0.03, [
        ("Hallstein's Second Hammer", "two_hand", "mace_2h", "s_big", "It's worn on the left. There's nobody ever told her."),
        ("Red-Hot Forge Tongs", "main_hand", "fist_weapon", "a_haste", "They've got it in for you. They've got it in for whoever you're holding, as well."),
        ("Night Shift Stoking Wand", "main_hand", "wand", "c_fishadow", "It's got one end that you hold, and it's got one end that you'd better not."),
        ("Apple-Pocket Apron", "chest", "leather", "w_big", "It's Patience's. She's ever such a good keeper."),
        ("Riveted Plate Offcut", "off_hand", "shield", "t_health", "That was his best. He was so proud of that."),
    ]),
    "glo_number_one": (0.05, [
        ("King's Practice Punch", "t_parry", "He's hit it a bit too lightly, and he's had another go.", "parry:strike", "Every Smith Signs It", "fire"),
        ("Warm Hearthstone", "m_crit", "The top one's hot, and the bottom one's got somebody's brother in it.", "heal_hot", "Just Right", None),
        ("Night Shift Token", "s_pen", "It's been worn thin by somebody's thumb.", "swing:rage", "Double Shift", None),
        ("Spoonful of Blue Glass", "c_big", "Somebody asked for it.", "spell:burn", "Can You Do Blue", "fire"),
    ]),
    "nor_the_first_one": (0.45, [
        ("Soup Sledge Runner", "two_hand", "axe_2h", "s_crithit", "It only turns left. You get used to it."),
        ("Shed-Timber Bow", "ranged", "bow", "a_crithaste", "It's still green at the tips. It'll go off in about a week, and it's been saying so for years."),
        ("Nordglim Lamplighter's Staff", "two_hand", "staff", "c_naarc", "There's a hand on the glass, as plain as a leaf."),
        ("Sleeping Child's Coat", "chest", "cloth", "w_haste", "She's quite all right in there. She's got a spoon."),
        ("Front Foot's Boot", "feet", "leather", "bear_crit", "You just do the one, and then you'll be all right after that."),
    ]),
    "nor_he_never_left_us": (0.08, [
        ("Somebody Else's Bag", "t_health", "It isn't his. He's only at the back with it.", "hit:mend", "Nobody Left Behind", None),
        ("One-Eyed Coal", "w_mp5", "It's the same fire. You can't tell which bit's which.", "hp_use", "Till We Get There", None),
        ("Right-Hand Mitten", "s_haste", "Somebody'll be coming along behind.", "crit:stat", "The Other One", "strength"),
        ("Nine, Counted", "c_shfr", "It comes up like somebody throwing open a door.", "sp_haste", "It Was the Feet", None),
    ]),
    "isb_sign_the_book": (0.54, [
        ("Old Climber's Alpenstock", "two_hand", "polearm", "s_ap", "She's been to the top forty-five times. She looked round, on the last one."),
        ("Birthday Cake Knife", "main_hand", "dagger", "a_crithit", "It was only ever meant for the cake."),
        ("Pencil on a String", "main_hand", "wand", "c_crithaste", "You put down what you saw. You could just do the bump."),
        ("Hut Rug Cloak", "back", "cloth", "m_mp5", "He'd tucked her up in it. He was frightened, that's all."),
        ("Balcony Shutter", "off_hand", "shield", "t_dodge", "There's nothing to see, it says. Somebody's rubbed out the first part."),
    ]),
    "isb_its_only_me": (0.52, [
        ("Knotted Chain", "t_def", "You put yourself down in a good dip, and you hang on.", "tank_use", "Sit Down and Hold On", None),
        ("One Tug", "w_crit", "It's only me.", "heal:share", "All on the One Rope", None),
        ("Goat-Swallowed Spike", "a_pen", "It's come out sharper. It always does.", "swing:sunder", "Six to a Foot", None),
        ("Dated Jar", "c_spirit", "It's like when you put something down, and your arms float up.", "mana_cast", "Your Arms Float Up", None),
    ]),
    "dyp_which_way_up": (0.66, [
        ("Broken Anchor Axe", "two_hand", "axe_2h", "s_big", "It went through on Sunday. It's been very quiet about it."),
        ("Kettil's Test Shackle", "main_hand", "fist_weapon", "a_crithit", "He's hung off that by one hand, with a sandwich in the other."),
        ("Upside-Down Bowl", "off_hand", "tome", "c_haste", "It gets together in the bottom, and it has a sort of a shiver."),
        ("Spare Blanket Mantle", "shoulder", "cloth", "w_pure", "It was put round you before you'd stopped bouncing."),
        ("Umbrella Yard Shield", "off_hand", "shield", "t_block", "You can put a potato on it."),
    ]),
    "dyp_ill_be_under_him": (0.64, [
        ("Giant's Left Glove", "t_parry", "He'd told somebody to expect him by the Sunday.", "block:mend", "I'll Catch You", None),
        ("Sky-Blue Shard", "w_crit", "It was somebody's shawl. There's a town hung off it.", "heal:share", "Everybody on the Net", None),
        ("Blue-Lined Cup", "a_haste", "She wasn't even looking. She just put out her hand.", "dodge:stat", "Both Hands", "haste"),
        ("Falling Apple", "c_pen", "It's got to hit the wall.", "spell:mark", "Out by the Wall at Ten", None),
    ]),
    # ------------------------------------------------------------------------------ step 4
    "sot_in_the_window": (0.14, [
        ("Barbless Harpoon", "two_hand", "polearm", "s_bighaste", "They've filed it off. It's for leaning on, now, while you look at her."),
        ("Lamplighter's Long Hook", "main_hand", "axe_1h", "a_bighaste", "It's put out nine thousand lamps. It was very gentle about it."),
        ("Street-Long Candle", "two_hand", "staff", "c_crithaste", "There's a bit of everybody's in it."),
        ("Augusta's Doorstep Slippers", "feet", "cloth", "m_holy", "She was the first one out. She stood there in front of all of them."),
        ("Breastplate of the Relieved Watch", "chest", "plate", "t_health", "Somebody came and told him that he could stop."),
    ]),
    "sot_ten_paces": (0.16, [
        ("First Ship's Rib", "t_block", "She's no bigger than a barge. She went out all the same.", "block:sunder", "Broke the Ice", None),
        ("Aurvald's Unburnt Oil", "w_haste", "It's one spoonful, in a stoppered bottle. He couldn't bring himself to.", "hp_use", "Kept for Somebody", None),
        ("Edvard's Whistle", "a_crithaste", "He's blown it every night since he was seven. It's having a rest.", "crit:again", "On Your Feet", None),
        ("King's Night-Light", "c_big", "He'd lost all of his boys to the dark. He was never going to lose another.", "sp_use", "Not Dark Now", None),
    ]),
    "hja_by_herself": (0.60, [
        ("Lost Fishhook Axe", "two_hand", "axe_2h", "s_crithit", "It was in there for a very long time. You'd hardly know that there'd been a mark."),
        ("Blunted Flensing Knife", "main_hand", "sword_1h", "a_crit", "There were twenty-six of them up there every night, and each one thought that he was the only one."),
        ("Lightningback Dagger", "main_hand", "dagger", "c_haste", "It's a small storm. She's got plenty of them."),
        ("Leeward Fin Cloak", "back", "cloth", "w_pure", "It's the one place on her where there's never any wind."),
        ("Ring of the Middle Pond", "ring", ACC, "t_hit", "It opens, just by a crack, and it's gold. It finds you, and it goes shut again."),
    ]),
    "hja_first_of_the_kings": (0.63, [
        ("Shaving of the First Link", "t_parry", "He said that he'd not let go of it. You try and take it off somebody who's holding it.", "tank_use", "Not Letting Go", None),
        ("Cushion of Moss", "m_mp5", "They made her somewhere soft to put her chin.", "heal_hot", "Somewhere Soft", None),
        ("Ulla's Tuning Fork", "a_ap", "You hit it, and it does the top part.", "ap_haste", "The Top Part", None),
        ("Tin of Heartbeats", "c_spirit", "You open the lid, and you wait.", "spell:burn", "The Other Half", "nature"),
    ]),
    "hja_nobodys_hands": (0.10, [                       # the first raid's own (docs/himmelhval_raid.md)
        ("Band-Breaker's Maul", "main_hand", "mace_1h", "t_block", "There were four of them round it. This went through the last one."),
        ("Long Evening Staff", "two_hand", "staff", "c_bighaste", "She was the last of the old whalers. She's a very nice walking stick."),
        ("Sail-Needle of the Twenty-Six", "main_hand", "dagger", "a_pen", "They sewed it all up again. It only took them the one night, this time."),
        ("Lost Doorway Pearl", "neck", ACC, "w_crit", "She rolled it out to you after you'd gone by, and she never said a word about it."),
        ("Ring of the Quiet Drum", "ring", ACC, "s_hastecrit", "You keep on wanting to tap it on things. You don't."),
    ]),
    "skv_let_go_of_it": (0.55, [                       # Longfall's
        ("Skarhavn Rope Belt", "waist", "cloth", "c_bighaste", "It goes round you eleven times. The knots are numbered."),
        ("Overboard Kettle", "off_hand", "tome", "m_mp5", "You did bring it up. You haven't told him yet."),
        ("Harbormaster's Level", "main_hand", "mace_1h", "t_defblock", "It's got a bubble in it, and it's exactly in the middle, and he'd like you to notice."),
        ("Pickpocketed Ring", "ring", ACC, "a_bighaste", "It's got a name on the inside. There's nobody left who'd answer to it."),
        ("Pier-End Greataxe", "two_hand", "axe_2h", "s_hit", "It was there in case. It's been there in case for four hundred years."),
    ]),
    "hja_somebody_ought_to_tell_her": (0.72, [          # and the second's
        ("Feast Jug", "off_hand", "tome", "c_bighaste", "It's got a map of the hall scratched on the bottom, and a very small whale."),
        ("Moor-Watcher's Longbow", "ranged", "bow", "a_crit", "There were only the two of them up there all night, it and whoever was holding it."),
        ("Crown-Tipper", "two_hand", "mace_2h", "s_hit", "Up, and to the left. It made a lovely noise on the stairs."),
        ("Old Druid's Handkerchief", "back", "cloth", "w_big", "He says that it was the pollen."),
        ("Journey's End Ring", "ring", ACC, "t_parry", "There's a bad bit in the middle. You go round it, and you come out by the light."),
    ]),
    "kon_let_go_now": (0.12, [                         # the Eighteen Thrones'
        ("Socks of the Lantern King", "feet", "cloth", "m_holy", "He came out in them. He says that he won't be needing them where he's going, and it's bed."),
        ("Letter-Carrier's Mace", "main_hand", "mace_1h", "c_pen", "You'd got one for each of them. You said it kindly."),
        ("King-Catcher's Net", "back", "cloth", "a_pen", "Dypnatt sent it with their love. There's a crown-shaped hole in it."),
        ("Ring of the Other End", "ring", ACC, "s_ap", "Nobody's pulling."),
        ("Chain Weight Maul", "two_hand", "mace_2h", "p_crit", "It took four of you to get it off his arm."),
    ]),
    "kon_eighteen_keyholes": (0.13, [
        ("Greatsword of a King's Second", "two_hand", "sword_2h", "s_bighit", "He's stood outside that door with it since they went in."),
        ("Doorkeeper's Crossbow", "ranged", "crossbow", "a_big", "It's never been loosed. He'd only have to put it down, and the line would go on by."),
        ("Gilded Queue Ticket", "neck", ACC, "c_big", "The number's very high."),
        ("Usher's Velvet Gloves", "hands", "cloth", "w_big", "They've pointed at the end of the line for so long that they do it by themselves."),
        ("Audience Hall Gate-Bar", "off_hand", "shield", "t_pardo", "It's what they put across the door, when they'd all got in."),
    ]),
    "kon_what_he_swore": (0.11, [
        ("Last King's Broom Straw", "t_dodge", "In case he should want it.", "hit:weaken", "Mind the Step", None),
        ("Kept Promise Token", "w_crit", "It doesn't weigh anything. You'd think that it would.", "heal_haste", "He'd Be There", None),
        ("Dented Gate Plate", "s_penhit", "You can put your fist in it. It fits somebody else's.", "swing:mark", "Let Us Out", None),
        ("Calling Card", "c_frarc", "There's one line on it, in very good handwriting. 'We can all hear it.'", "sp_dot", "We Can All Hear It", "arcane"),
    ]),
}


def _piece(row, ilvl, hue):
    import tools.build_gallery_zero_loot as GZ
    from entities.item_effects import RARITY, effect
    from tools.build_fallen_bluff_loot import _make
    from tools.reward_icons import own_icon
    ta, tw = GZ._templates()
    if row[1] in ("main_hand", "two_hand", "off_hand", "ranged", "back", "neck", "ring", "head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet"):
        name, slot, kind, line, says = row
        d = _make((name, slot, kind, line, says, None), ta, tw, ilvl)
    else:
        name, line, says, kind, nm, arg = row
        d = _make((name, "trinket", ACC, line, says, None), ta, tw, ilvl)
        d.update(effect(kind, ilvl, RARITY["epic"], nm, arg))
    d["required_level"] = 60
    if d["slot"] == "two_hand":
        d["slot"] = "main_hand"
    own_icon(d, "thv_" + name, hue, 0.45)
    return d


def finish(quests, lift):
    """Put the gold and the prizes on a zone's quests. Returns what's wrong."""
    gold, ilvl = STEP[lift]
    bad = []
    for q in quests:
        boss = any(o["type"] == "kill_boss" for o in q["objectives"])
        q["reward_gold"] = int(gold * 10000 * (1.5 if boss else 1.25 if not q.get("next_quest_id") else 1.0))
        if q["quest_id"] in PRIZES:
            hue, rows = PRIZES[q["quest_id"]]
            q["reward_gold"] = gold * 4 * 10000
            q["unique_item_defs"] = [_piece(r, ilvl, hue) for r in rows]
            q["gear_reward_gear_level"], q["gear_reward_rarity"] = ilvl, "epic"
    names = [r[0] for _h, rows in PRIZES.values() for r in rows]
    bad += [f"two prizes are called {n}" for n in {n for n in names if names.count(n) > 1}]
    return bad
