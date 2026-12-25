"""The third eight mythic wings: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how
the rows read. The maps are tools/handbuilt_mythic_wings_3.py and the bosses' scripts combat/encounters/mythic_wings_3.py."""
from tools import handbuilt_mythic_wings_3 as W
from tools.build_underforge_loot import hot, pct, proc

H, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
FIST, WEDDING, HICCUP, HERD, TOYS, HAT, FLAKE, HEART = W.FLOORS
BOSSES = {
    "The Garrison of One": (UW, "rl_empty_helm", None, "physical", ("Pike, Down the Stairs", "Shield, Then the Boot", "Halt and Be Recognized", "Fires From Every Window", "Changes the Guard", "Bars the Door on You", "Nobody's Relieved Him"), True, 2.8),
    "The Stone King of Arathor": (B, "kh_waking_guardian", None, "physical", ('Flat of the Hand', 'Edge of the Hand', 'Half a Crown', 'Comes Down Like a Gate', 'Shakes the Whole Keep', 'Closes His Fist', 'He Was Set to Keep It'), True, 3.2),
    "The Twelfth Suitor": (HR, "scholo_boss_noble_lord", None, "shadow", ('Sword Cane', 'Back of the Hand', "Won't Hear It", 'Shows You the Ring', 'Stands in the Way', 'Straightens His Collar', "It'll Be Different With Him"), True, 2.6),
    "The First Husband": (BL, "cs_rare_golden_weaver", None, "physical", ('Fang', 'Other Fang', 'Where She Bit Him', 'Ties You Up', 'Out of the Dark', 'Drags You Along the Wall', 'He Looked Back'), True, 3.0),
    "The Geyser Under the Ridge": (B, "kh_bound_storm", None, "physical", ("Spits", "Spits Again", "Every Forty Minutes", "Hot Water, Straight Up", "Fills the Room With Steam", "Holds It In", "It's Never Been Late Before"), True, 2.8),
    "The Next Eruption": (B, "dg_kettleheart", None, "physical", ("Hot Knuckle", "Hotter Knuckle", "The Floor Lifts", "Holds It", "Throws the Floor at You", "Swallows You", "It's Nearly Time"), True, 3.2),
    "The Grey Mare, Still Smoking": (BL, "hg_scarlet_charger", None, "physical", ("Both Back Feet", "Teeth, for a Horse", "Rolls Her Eyes", "Straight Through the Fence", "Sparks Off Every Shoe", "Runs You Along the Wall", "She's Looking for Her Foal"), True, 2.8),
    "The One They Were All Following": (BL, "sb3_horse_queen", None, "physical", ("Front Hoof", "Other Front Hoof", "Calls Them On", "Nine Thousand Behind Her", "Burning Mane", "Rides You Down", "She Never Looked Back"), True, 3.0),
    "The Doll Nobody Collected": (C, "hg_boss_lady_marden", None, "shadow", ("Little China Fist", "Hatpin", "Says 'Mama'", "Unpicks a Seam", "Turns Her Head Right Round", "Holds Your Hand Too Hard", "She's Been Paid For"), True, 2.6),
    "The Toymaker's Masterpiece": (HR, "rl_king_of_no_kingdom", None, "physical", ("Backhand", "Too Fast to See", "Bends the Wrong Way", "Off the Ceiling", "Comes Apart, Comes Together", "Winds Himself Tighter", "He's Got a Real Boy's Eyes"), True, 3.0),
    "The Archmage's Familiar": (BF, "cs_meadow_hare", None, "physical", ("Kicks", "Bites to the Bone", "Behind You", "Was Never There", "Looks at the Door", "Cries Like a Child", "It Won't Let You Go In There"), True, 2.8),
    "What Was Reaching Back": (B, "dw_many_arms", None, "physical", ("A Hand", "Another Hand", "Finds Your Wrist", "Feels Along the Floor", "Takes Your Face in Its Hands", "Pulls", "It's Been Offered So Many Things"), True, 3.0),
    "The Snowman, Nine Thousand Years Old": (B, "ps_boss_walking_glacier", None, "frost", ("Stick Arm", "Other Stick Arm", "Packs It Down Hard", "Head Comes Off", "Snowball, With a Stone In", "Rolls You Up in It", "Somebody Promised to Come Back"), True, 2.8),
    "The First Winter": (C, "rl_rime_king", None, "physical", ("Bite", "Harder Bite", "It Gets Dark at Four", "Nothing Grows", "Snowed In", "Stops You Where You Stand", "There Hadn't Been One Before"), True, 3.2),
    "The Flower That Grew Anyway": (B, "rd_black_bloom", None, "nature", ("Thorn", "Leaf, Edge On", "Turns Its Face to You", "Pollen All Over", "Roots Under the Whole Floor", "Closes at Night", "Nobody Asked It To"), True, 2.8),
    "Grief, Wearing Her Face": (B, "mar_boss_theradras", None, "physical", ("Stone Hand", "Both Stone Hands", "Says His Name", "The Mountain Comes In", "Cries, and It's Gravel", "Holds On to You Instead", "She Can't Put It Down"), True, 3.2),
}
TRASH_ROWS = {
    W.SW: (UW, "revenant_1", (FIST,), "Old Pike", "physical", "Stands His Ground", "buff"),
    W.OE: (C, "cs_animated_ledger", (FIST,), "Paper Edge, in Triplicate", "arcane", "By Order Of", "debuff"),
    W.OH: (BF, "cw_marble_hound", (FIST,), "Loyal Bite", "physical", "Won't Leave Him", "bleed"),
    W.GB: (BF, "dw_widow_hatchlings", (WEDDING,), "Nibbles", "nature", "All Over You", "dot"),
    W.UW_: (UC, "cv_courtier", (WEDDING,), "Reaches Out of the Silk", "shadow", "Begs You", "debuff"),
    W.FG: (BF, "ms_broodling", (WEDDING,), "Spins", "nature", "Covers Your Face", "stun"),
    W.BJ: (B, "elemental_fire_2", (HICCUP,), "Pop", "fire", "Catches", "dot"),
    W.AS: (B, "elemental_fire_4", (HICCUP,), "Glows White", "fire", "Calls Up the Rest", "buff"),
    W.HRK: (B, "golem_stone_3", (HICCUP,), "Rolls Over You", "physical", "Sets Where It Lands", "stun"),
    W.HS: (BF, "pl_skeletal_warhorse", (HERD,), "Hoof", "physical", "Runs Right Through You", "stun"),
    W.HBY: (UW, "hb_unburied_rider", (HERD,), "Catch-Pole", "physical", "Whistles Them In", "buff"),
    W.HF: (BF, "cs_honeywing_wasp", (HERD,), "Horsefly Bite", "nature", "Won't Be Brushed Off", "bleed"),
    W.WS: (H, "cw_checkpoint_construct", (TOYS,), "Tin Sword", "physical", "Closes Ranks", "buff"),
    W.SB: (BL, "rl_borrowed_bear", (TOYS,), "Glass Eye, Real Claws", "physical", "Big Squeeze", "stun"),
    W.ST: (B, "cs_wandering_orrery", (TOYS,), "Whirr", "arcane", "Hums Inside Your Teeth", "debuff"),
    W.DV: (BF, "cs_stormcrest_gull", (HAT,), "Goes for Your Eyes", "physical", "Wings in Your Face", "bleed"),
    W.CA: (C, "cs_page_golem", (HAT,), "Words Off the Page", "arcane", "Reads You", "debuff"),
    W.GA: (HR, "cv_court_lady", (HAT,), "Reaches for the Door", "physical", "Goes Straight Through You", "stun"),
    W.KS: (UW, "kh_ancestral_spirit", (FLAKE,), "Stiff Arm", "frost", "Five More Minutes", "heal"),
    W.DR: (B, "elemental_air_2", (FLAKE,), "Down the Back of Your Neck", "frost", "Blows the Lamp Out", "debuff"),
    W.IM: (B, "crystal_shardling_1", (FLAKE,), "Sharp Bit", "frost", "Slips Under Your Feet", "stun"),
    W.SL: (B, "mar_deepstone_behemoth", (HEART,), "Heavy Pat", "physical", "Leans on You", "stun"),
    W.LN: (C, "cs_pollen_wisp", (HEART,), "Soft Spark", "nature", "Looks After Its Own", "heal"),
    W.VW: (B, "mar_constrictor_vine", (HEART,), "Tendril", "nature", "Once Round the Ankle", "dot"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Garrison of One": [("Pike of the Last Stair", "main_hand", P, "polearm", "strength_hit"), ("Boots That Never Left the Post", "feet", A, "plate", "tank_any"), ("Watchman's Night Cloak", "back", A, None, "agility"), ("Chain of the Unrelieved", "waist", A, "mail", "hunter")],
    "The Stone King of Arathor": [("Finger of the First King", "main_hand", P, "mace_1h", "tank"), ("Gauntlets Out of the Same Stone", "hands", A, "plate", "strength_haste"), ("Palm-Lined Hood", "head", A, "cloth", "high_healer"), ("Ring Off the Little Finger", "ring", A, None, "vanguard")],
    "The Twelfth Suitor": [("Letter He Didn't Leave", "off_hand", P, "tome", "shadow"), ("Twelfth Man's Good Coat", "chest", A, "leather", "rogue_crit"), ("The Ring in His Pocket", "ring", A, None, "precise_caster"), ("Suitor's Sword Cane", "main_hand", P, "dagger", "agility")],
    "The First Husband": [("Fang of the First Husband", "main_hand", P, "sword_1h", "rogue_crit"), ("Veil of the First Mrs.", "head", A, "cloth", "holy"), ("Leggings of Bridal Silk", "waist", A, "leather", "rogue_crit"), ("Shoulders of the One Who Ran", "shoulder", A, "mail", "hunter_precise")],
    "The Geyser Under the Ridge": [("Steam-Lock Pistol", "ranged", P, "gun", "marksman"), ("Leggings of Boiled Hide", "legs", A, "cloth", "haste_caster"), ("Scald-Proof Mitts", "hands", A, "mail", "tide_healer"), ("Stone From the Geyser's Throat", "neck", A, None, "caster_crit")],
    "The Next Eruption": [("First Rock Out", "main_hand", P, "mace_2h", "strength_crit"), ("Robe of the Last Eruption", "chest", A, "cloth", "fire"), ("Bubble-Glass Pauldrons", "shoulder", A, "plate", "strength_hit"), ("Girdle of the Held Breath", "waist", A, "leather", "bear")],
    "The Grey Mare, Still Smoking": [("Bridle-Leather Bracers", "wrist", A, "leather", "agility"), ("Shield Made From a Stable Door", "off_hand", P, "shield", "mail_caster"), ("Grey Mare's Tail", "waist", A, "cloth", "haste_caster"), ("Horseshoe, Still Hot", "ring", A, None, "strength_haste")],
    "The One They Were All Following": [("Bow Strung With Her Mane", "ranged", P, "bow", "hunter"), ("Hoof-Iron Greatboots", "feet", A, "plate", "strength_crit"), ("Hauberk of the Front of the Herd", "chest", A, "mail", "storm"), ("Blanket That Smells of Horse", "back", A, None, "healer")],
    "The Doll Nobody Collected": [("Pinafore With a Pocket for Knives", "chest", A, "cloth", "death"), ("Hatpin of the Top Shelf", "main_hand", P, "dagger", "caster"), ("Buttoned China Boots", "feet", A, "leather", "healer"), ("Ticket That Says 'Tuesday'", "neck", A, None, "holy")],
    "The Toymaker's Masterpiece": [("Key for Winding Him", "main_hand", P, "axe_1h", "warblade"), ("Mask, Painted From Life", "head", A, "mail", "mail_caster"), ("Gloves With the Joints Sewn In", "hands", A, "leather", "skirmisher"), ("Leggings of Watch-Spring Steel", "legs", A, "plate", "crusader")],
    "The Archmage's Familiar": [("Collar With the Archmage's Seal", "neck", A, None, "agility"), ("Sleeve It Slept In", "wrist", A, "cloth", "arcane"), ("Boots for a Quick Exit", "feet", A, "mail", "hunter"), ("Claw From Under the Door", "main_hand", P, "fist_weapon", "feral")],
    "What Was Reaching Back": [("Wand Left on the Desk", "ranged", P, "wand", "arcane_crit"), ("Hood of the Last Archmage", "head", A, "cloth", "caster"), ("Girdle of the Outstretched Arm", "waist", A, "plate", "warden"), ("Cloak He Left Behind", "back", A, None, "rogue_crit")],
    "The Snowman, Nine Thousand Years Old": [("Two Sticks and a Good Idea", "main_hand", P, "staff", "spirit_healer"), ("Giant's Lost Scarf", "back", A, None, "tank_any"), ("Coal-Button Breastplate", "chest", A, "plate", "vanguard"), ("Mittens on a String", "hands", A, "cloth", "spirit_healer")],
    "The First Winter": [("Icicle From the Very First Eaves", "main_hand", P, "sword_2h", "strength_haste"), ("Crown of the Short Days", "head", A, "plate", "tank"), ("Long Night's Mantle", "shoulder", A, "leather", "bear"), ("Snowed-In Greaves", "legs", A, "mail", "hunter_precise")],
    "The Flower That Grew Anyway": [("Stem Like an Iron Bar", "main_hand", P, "staff", "nature"), ("Petal-Plate Sabatons", "feet", A, "plate", "crusader_crit"), ("Wreath That Won't Wilt", "head", A, "leather", "skirmisher"), ("Pollen-Dusted Cord", "waist", A, "cloth", "nature")],
    "Grief, Wearing Her Face": [("Half of a Stone Heart", "off_hand", P, "shield", "tide_healer"), ("Gravel-Tear Pendant", "neck", A, None, "bulwark"), ("Gloves She Held On With", "hands", A, "plate", "tank"), ("Gown of the Earth's Only Daughter", "chest", A, "cloth", "battlemage")],
}
TRINKETS = {
    "The Stone King of Arathor": ("Orders, Signed and Never Sent", "t_block", "'You may stand down.' It's got his name on it, and it's been in a drawer.",
                           pct("on_damage_taken", 12, 5, "my3_stand", "Stand Fast", 4, {"armor_pct": 13}, "When you're struck you have a 12% chance to Stand Fast: 13% more armour for 4 turns. Can't happen again for 5 turns.")),
    "The First Husband": ("Lock of Her Hair", "a_crit", "It's black, and it's as strong as wire, and it moves when you aren't looking at it.",
                          pct("on_crit", 16, 4, "my3_cake", "Cold Feet", 3, {"attack_power": 150, "haste": 60}, "Your critical strikes have a 16% chance to give you Cold Feet: 150 Attack Power and 6% more haste for 3 turns. Can't happen again for 4 turns.")),
    "The Next Eruption": ("Pebble That Won't Sit Still", "c_nafi", "It jumps, about once a minute. It's getting quicker.",
                          proc("on_damage_cast", 13, 5, "Your damaging spells have a 13% chance to set it off: up to 2 other enemies take 42% as much Fire damage. Can't happen again for 5 turns.", splash_damage={"pct": 0.42, "school": "fire", "max_targets": 2})),
    "The One They Were All Following": ("Nail From Her Shoe", "s_big", "For want of it, all of them were lost.",
                                        pct("on_crit", 16, 4, "my3_nail", "All of Them Behind You", 3, {"attack_power": 270}, "Your critical strikes have a 16% chance to bring the herd up behind you: 270 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "The Toymaker's Masterpiece": ("Mainspring", "a_ap", "It's wound as tight as it'll go. You can feel a heartbeat in it.",
                              pct("on_weapon_swing", 12, 5, "my3_spring", "Wound Up", 4, {"attack_power": 235}, "Your attacks have a 12% chance to wind you up: 235 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "What Was Reaching Back": ("Coin From the Other Side", "c_crit", "It's got a face on it, and it isn't anybody's that you know.",
                                   pct("on_crit", 16, 4, "my3_coin", "Ta-Da", 3, {"spell_power": 150}, "Your critical strikes have a 16% chance to go exactly like you practiced: 150 Spell Power for 3 turns. Can't happen again for 4 turns.")),
    "The First Winter": ("Snowflake in a Locket", "c_hit", "There's only ever been the one like it.",
                         pct("on_damage_cast", 14, 5, "my3_flake", "First Snow", 4, {"spell_power": 125}, "Your damaging spells have a 14% chance to bring the First Snow: 125 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "Grief, Wearing Her Face": ("Flower He Gave Her", "w_crit", "It's stone all the way through now. She kept it anyway.",
                                hot("on_heal_cast", 16, 5, "my3_flower", "Kept Anyway", 5, 1.85, "Your heals have a 16% chance to be Kept, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
}
LORE = {
    FIST: "On the night that Stromgarde fell, a sergeant was sent down here with eleven men, and he was told to hold the room until he was relieved. The war went off somewhere else, and nobody told him. Behind him there's a hall that was old when the keep was built. The first kings are in there. He's never asked what he was guarding.",
    WEDDING: "Matriarch Velaxis has been a widow eleven times. She takes a shape for it that a man would follow into a hole in a hill, and she's kind to them, for the one evening. She keeps them after. They're in the order that she had them, and she comes along in the small hours and tells them about her day.",
    HICCUP: "There's a chamber under the lake of fire, and it's been filling. The hive broke through into the top of it and ran. The Titans had built something here to let the weight off, a little at a time, and it worked for sixty thousand years. It's stopped.",
    HERD: "Ongar burned the Tenth Banner's horses, so that nobody could ride home. There were nine thousand of them. It was a long time ago, and it was a very big fire, and they haven't stopped running from it.",
    TOYS: "The toymaker's son had the fever, and there was grain in the city that nobody ought to have eaten. He shut the shop, and he put a card up, and he went to work. He'd always said that he could make anything. By the time that the prince came to the end of the street with his hammer, he'd very nearly finished.",
    HAT: "The last archmage of Ambermill had found out how to put his arm through the world. He'd take things out of the other side, small ones to start with. A dove, once. He never wondered where they'd come from, or if anybody over there had missed them. There's a note in his hand on the desk, and the writing gets smaller.",
    FLAKE: "It snowed for the first time before there was anybody to see it. Only the one came down. The giants found it when they were digging, and they built a room around it and shut the door, and they told everybody that it was "
           "for their own good.",
    HEART: "Zaetar was a keeper of the woods, and he loved a daughter of the stone, and their own children killed him for it. She buried him with her hands. When she'd finished she couldn't get up again. This is what it did to her.",
}
BOSS_LORE = {
    "The Garrison of One": "There were twelve of them. He's kept the rota going, and he does everybody's turn, and he puts on their helmets when he does it. He'll ask you for the password. It was changed eleven years ago, and nobody "
                           "told him what to.",
    "The Stone King of Arathor": "They carved him when there was only the one human kingdom, and they set him over the undercroft to keep it. He came down when the wall did. He's got one hand left, and he's got half of a face, and he heard somebody outside say 'hold'. It's the only word of theirs that he's ever understood.",
    "The Twelfth Suitor": "He knows what she is. He's seen the gallery, and he's seen the alcove at the end with nobody in it. He's told himself that it'll be different with him. He's got a ring in his pocket, and he'd rather kill you than have you say it out loud.",
    "The First Husband": "He was one of her own kind, and he was the only one who ever got away. He was quick. He got as far as the mouth of the cave, and he looked back. He's never gone further off than that, and he's never come any nearer, and he hates every man in that gallery.",
    "The Geyser Under the Ridge": "It went off every forty minutes for sixty thousand years. It was the only thing holding the mountain down, and it knew it. Something's blocked it from below. It's got all of that behind it now, and it'll go through whatever's in front.",
    "The Next Eruption": "The last one made the crater, and there were forests for a hundred miles, and then there weren't. This is the one that comes after it. It isn't angry. It's only that it's nearly time, and you're standing on it.",
    "The Grey Mare, Still Smoking": "She got out. She went back in for her foal, and she got out again, and she went back in. She can't remember any more which time this is.",
    "The One They Were All Following": "She was only trying to get them to the river. She knew the way in the dark. She hasn't been able to find it since, and there are nine thousand of them behind her, and they think that she knows.",
    "The Doll Nobody Collected": "She was ordered for a birthday, and she was wrapped, and there's a name on the ticket. It was going to be a Tuesday. She's sat by the door every Tuesday since, and she's decided that you'll do.",
    "The Toymaker's Masterpiece": "He walks, and he talks, and he knows his own name. The toymaker used everything that there was left to use. He wound him up, and he said, 'There you are,' and he opened his arms. Nobody's been back in to let the spring down.",
    "The Archmage's Familiar": "It was the first live thing that he ever brought through. It lived in his sleeve for eleven years, and it was there when he leaned in too far. It's got enough sense to be frightened. It's been sat outside that door ever since, biting anybody who tries the handle.",
    "What Was Reaching Back": "Somebody on the other side had noticed that things were going missing. It put its own hand through, to see. It's had an archmage, and it's had a bookcase, and it's had most of the floor. It'd like to know what else you've got.",
    "The Snowman, Nine Thousand Years Old": "A giant made him, on a day off. He's got a scarf, and he's got two good sticks. The giant said that he'd come back tomorrow and do the face.",
    "The First Winter": "There'd never been one before. It came down out of a clear sky, and it didn't know what it was, and everything that it touched went quiet. It thought that they were listening. It's been talking to them ever since.",
    "The Flower That Grew Anyway": "It came up on his grave in the first week. She pulled it out. It came up again. She's pulled it out every day for a thousand years, and it's got quite strong.",
    "Grief, Wearing Her Face": "It isn't Theradras. She's outside, and she's angry, and she can live with that. This is the other thing. She left it down here with him, because she couldn't carry it, and it's kept growing.",
}
