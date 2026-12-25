"""The third eight mythic wings: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how
the rows read. The maps are tools/handbuilt_mythic_wings_3.py and the bosses' scripts combat/encounters/mythic_wings_3.py."""
from tools import handbuilt_mythic_wings_3 as W
from tools.build_underforge_loot import hot, pct, proc

H, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
FIST, WEDDING, HICCUP, HERD, TOYS, HAT, FLAKE, HEART = W.FLOORS
BOSSES = {
    "The Garrison of One": (UW, "rl_empty_helm", None, "physical", ("Pike, Down the Stairs", "Shield, Then the Boot", "Halt and Be Recognized", "Fires From Every Window", "Changes the Guard", "Bars the Door on You", "Nobody's Relieved Him"), True, 2.8),
    "The Hand That Held": (B, "kh_waking_guardian", None, "physical", ("Flat of It", "Edge of It", "One Finger at a Time", "Comes Down Like a Gate", "Shakes the Whole Keep", "Got You in Its Palm", "It Was Told to Hold"), True, 3.2),
    "The Best Man, Who's Next": (HR, "scholo_boss_noble_lord", None, "shadow", ("Cane, With a Blade In It", "Elbow, With Apologies", "Forgets the Ring", "Tells the Story About the Goat", "Everybody Raise a Glass", "Hides Behind You", "He's Read the Small Print"), True, 2.6),
    "The First Husband": (BL, "cs_rare_golden_weaver", None, "physical", ("Fang", "Other Fang", "Where He Was Bitten", "Ties the Knot", "Round and Round the Dance Floor", "Till Death", "He Got Away Once"), True, 3.0),
    "Old Reliable, Who's Late": (B, "kh_bound_storm", None, "physical", ("Spits", "Spits Again", "Every Forty Minutes", "Hot Water, Straight Up", "Fills the Room With Steam", "Holds It In", "It's Never Been Late Before"), True, 2.8),
    "The Next Eruption": (B, "dg_kettleheart", None, "physical", ("Hot Knuckle", "Hotter Knuckle", "Hic", "Hold Your Breath", "Throws the Floor at You", "Swallows You", "It's Its Turn"), True, 3.2),
    "The Grey Mare, Still Smoking": (BL, "hg_scarlet_charger", None, "physical", ("Both Back Feet", "Teeth, for a Horse", "Rolls Her Eyes", "Straight Through the Fence", "Sparks Off Every Shoe", "Runs You Along the Wall", "She's Looking for Her Foal"), True, 2.8),
    "The One They Were All Following": (BL, "sb3_horse_queen", None, "physical", ("Front Hoof", "Other Front Hoof", "Calls Them On", "Nine Thousand Behind Her", "Burning Mane", "Rides You Down", "She Never Looked Back"), True, 3.0),
    "The Doll Nobody Collected": (C, "hg_boss_lady_marden", None, "shadow", ("Little China Fist", "Hatpin", "Says 'Mama'", "Pulls Out the Stuffing", "Everybody Sit in a Circle", "Holds Your Hand Too Hard", "She's Paid For"), True, 2.6),
    "Jack, Wound Too Tight": (HR, "rl_king_of_no_kingdom", None, "physical", ("Boing", "And Again", "Which Way Is He Facing", "Bounces Off the Ceiling", "Pop", "Back in the Box", "The Handle's Come Off"), True, 3.0),
    "The Rabbit, Who Remembers": (BF, "cs_meadow_hare", None, "physical", ("Back Feet", "Front Teeth", "By the Ears, Then", "Thumps", "Up One Sleeve", "Out of the Other", "Eleven Hundred Shows"), True, 2.8),
    "What's at the Bottom of It": (B, "dw_many_arms", None, "physical", ("Hand", "Another Hand", "Pick One", "Nothing Up Its Sleeve", "Makes You Disappear", "Saws You in Half", "It Isn't a Trick"), True, 3.0),
    "The Snowman, Nine Thousand Years Old": (B, "ps_boss_walking_glacier", None, "frost", ("Stick Arm", "Other Stick Arm", "Packs It Down Hard", "Head Comes Off", "Snowball, With a Stone In", "Rolls You Up in It", "Somebody Promised to Come Back"), True, 2.8),
    "The First Winter": (C, "rl_rime_king", None, "physical", ("Bite", "Harder Bite", "It Gets Dark at Four", "Nothing Grows", "Snowed In", "Stops You Where You Stand", "There Hadn't Been One Before"), True, 3.2),
    "The Flower That Grew Anyway": (B, "rd_black_bloom", None, "nature", ("Thorn", "Leaf, Edge On", "Turns Its Face to You", "Pollen All Over", "Roots Under the Whole Floor", "Closes at Night", "Nobody Asked It To"), True, 2.8),
    "Grief, Wearing Her Face": (B, "mar_boss_theradras", None, "physical", ("Stone Hand", "Both Stone Hands", "Says His Name", "The Mountain Comes In", "Cries, and It's Gravel", "Holds On to You Instead", "She Can't Put It Down"), True, 3.2),
}
TRASH_ROWS = {
    W.SW: (UW, "revenant_1", (FIST,), "Old Pike", "physical", "Stands His Ground", "buff"),
    W.OE: (C, "cs_animated_ledger", (FIST,), "Paper Edge, in Triplicate", "arcane", "By Order Of", "debuff"),
    W.OH: (BF, "cw_marble_hound", (FIST,), "Loyal Bite", "physical", "Won't Leave Him", "bleed"),
    W.GB: (BF, "dw_widow_hatchlings", (WEDDING,), "Nibbles", "nature", "Goes for the Cake", "dot"),
    W.UW_: (UC, "cv_courtier", (WEDDING,), "Clipboard", "shadow", "You're Not on Here", "debuff"),
    W.FG: (BF, "ms_broodling", (WEDDING,), "Bouquet", "nature", "Throws the Rice", "stun"),
    W.BJ: (B, "elemental_fire_2", (HICCUP,), "Pop", "fire", "All Over Your Shirt", "dot"),
    W.AS: (B, "elemental_fire_4", (HICCUP,), "A Bit of a Glow", "fire", "Gets the Crowd Going", "buff"),
    W.HRK: (B, "golem_stone_3", (HICCUP,), "Hurries Past", "physical", "Doesn't Look Where It's Going", "stun"),
    W.HS: (BF, "pl_skeletal_warhorse", (HERD,), "Hoof", "physical", "Runs Right Through You", "stun"),
    W.HBY: (UW, "hb_unburied_rider", (HERD,), "Catch-Pole", "physical", "Whistles Them In", "buff"),
    W.HF: (BF, "cs_honeywing_wasp", (HERD,), "Horsefly Bite", "nature", "Won't Be Brushed Off", "bleed"),
    W.WS: (H, "cw_checkpoint_construct", (TOYS,), "Tin Sword", "physical", "Marches on the Spot", "buff"),
    W.SB: (BL, "rl_borrowed_bear", (TOYS,), "Glass Eye, Real Claws", "physical", "Big Squeeze", "stun"),
    W.ST: (B, "cs_wandering_orrery", (TOYS,), "Whirr", "arcane", "Hums Inside Your Teeth", "debuff"),
    W.DV: (BF, "cs_stormcrest_gull", (HAT,), "Peck", "physical", "Comes Out of Your Collar", "bleed"),
    W.CA: (C, "cs_page_golem", (HAT,), "Seven of Something", "arcane", "Is This Your Card", "debuff"),
    W.GA: (HR, "cv_court_lady", (HAT,), "The Top Half", "physical", "The Bottom Half", "stun"),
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
    "The Hand That Held": [("Stone Finger, Carried Like a Club", "main_hand", P, "mace_1h", "tank"), ("Gauntlets Out of the Same Stone", "hands", A, "plate", "strength_haste"), ("Palm-Lined Hood", "head", A, "cloth", "high_healer"), ("Ring Off the Little Finger", "ring", A, None, "vanguard")],
    "The Best Man, Who's Next": [("Speech He Never Got to Finish", "off_hand", P, "tome", "shadow"), ("Best Man's Waistcoat", "chest", A, "leather", "rogue_crit"), ("The Ring He Forgot", "ring", A, None, "precise_caster"), ("Cane With a Surprise In It", "main_hand", P, "dagger", "agility")],
    "The First Husband": [("Fang That Said 'I Do'", "main_hand", P, "sword_1h", "rogue_crit"), ("Veil of the First Mrs.", "head", A, "cloth", "holy"), ("Garters Spun on the Night", "waist", A, "leather", "rogue_crit"), ("Shoulders of the One Who Ran", "shoulder", A, "mail", "hunter_precise")],
    "Old Reliable, Who's Late": [("Kettle-Spout Pistol", "ranged", P, "gun", "marksman"), ("Steam-Pressed Trousers", "legs", A, "cloth", "haste_caster"), ("Scald-Proof Mitts", "hands", A, "mail", "tide_healer"), ("Whistle Off the Lid", "neck", A, None, "caster_crit")],
    "The Next Eruption": [("First Rock Out", "main_hand", P, "mace_2h", "strength_crit"), ("Robe That's Always Just Been Ironed", "chest", A, "cloth", "fire"), ("Bubble-Glass Pauldrons", "shoulder", A, "plate", "strength_hit"), ("Belt for Holding It In", "waist", A, "leather", "bear")],
    "The Grey Mare, Still Smoking": [("Bridle-Leather Bracers", "wrist", A, "leather", "agility"), ("Shield Made From a Stable Door", "off_hand", P, "shield", "mail_caster"), ("Grey Mare's Tail", "waist", A, "cloth", "haste_caster"), ("Horseshoe, Still Hot", "ring", A, None, "strength_haste")],
    "The One They Were All Following": [("Bow Strung With Her Mane", "ranged", P, "bow", "hunter"), ("Hoof-Iron Greatboots", "feet", A, "plate", "strength_crit"), ("Hauberk of the Front of the Herd", "chest", A, "mail", "storm"), ("Blanket That Smells of Horse", "back", A, None, "healer")],
    "The Doll Nobody Collected": [("Pinafore With a Pocket for Knives", "chest", A, "cloth", "death"), ("Hatpin of the Top Shelf", "main_hand", P, "dagger", "caster"), ("Buttoned China Boots", "feet", A, "leather", "healer"), ("Ticket That Says 'Tuesday'", "neck", A, None, "holy")],
    "Jack, Wound Too Tight": [("The Handle", "main_hand", P, "axe_1h", "warblade"), ("Jester's Bells", "head", A, "mail", "mail_caster"), ("Gloves on a Spring", "hands", A, "leather", "skirmisher"), ("Leggings, Coiled", "legs", A, "plate", "crusader")],
    "The Rabbit, Who Remembers": [("Lucky Foot, Kept On", "neck", A, None, "agility"), ("Sleeve With Something Up It", "wrist", A, "cloth", "arcane"), ("Boots for a Quick Exit", "feet", A, "mail", "hunter"), ("Carrot, Sharpened", "main_hand", P, "fist_weapon", "feral")],
    "What's at the Bottom of It": [("Wand That Was Really a Wand", "ranged", P, "wand", "arcane_crit"), ("Archmage's Second-Best Hat", "head", A, "cloth", "caster"), ("Handkerchief, Handkerchief, Handkerchief", "waist", A, "plate", "warden"), ("Cloak of Where Did He Go", "back", A, None, "rogue_crit")],
    "The Snowman, Nine Thousand Years Old": [("Two Sticks and a Good Idea", "main_hand", P, "staff", "spirit_healer"), ("Giant's Lost Scarf", "back", A, None, "tank_any"), ("Coal-Button Breastplate", "chest", A, "plate", "vanguard"), ("Mittens on a String", "hands", A, "cloth", "spirit_healer")],
    "The First Winter": [("Icicle From the Very First Eaves", "main_hand", P, "sword_2h", "strength_haste"), ("Crown of the Short Days", "head", A, "plate", "tank"), ("Long Night's Mantle", "shoulder", A, "leather", "bear"), ("Snowed-In Greaves", "legs", A, "mail", "hunter_precise")],
    "The Flower That Grew Anyway": [("Stem Like an Iron Bar", "main_hand", P, "staff", "nature"), ("Petal-Plate Sabatons", "feet", A, "plate", "crusader_crit"), ("Wreath That Won't Wilt", "head", A, "leather", "skirmisher"), ("Pollen-Dusted Cord", "waist", A, "cloth", "nature")],
    "Grief, Wearing Her Face": [("Half of a Stone Heart", "off_hand", P, "shield", "tide_healer"), ("Gravel-Tear Pendant", "neck", A, None, "bulwark"), ("Gloves She Held On With", "hands", A, "plate", "tank"), ("Gown of the Earth's Only Daughter", "chest", A, "cloth", "battlemage")],
}
TRINKETS = {
    "The Hand That Held": ("Orders, Signed and Never Sent", "t_block", "'You may stand down.' It's got his name on it, and it's been in a drawer.",
                           pct("on_damage_taken", 12, 5, "my3_stand", "Stand Fast", 4, {"armor_pct": 13}, "When you're struck you have a 12% chance to Stand Fast: 13% more armour for 4 turns. Can't happen again for 5 turns.")),
    "The First Husband": ("Slice of the First Cake", "a_crit", "It's very old, and it's mostly web. It's still got the little man on top.",
                          pct("on_crit", 16, 4, "my3_cake", "Cold Feet", 3, {"attack_power": 150, "haste": 60}, "Your critical strikes have a 16% chance to give you Cold Feet: 150 Attack Power and 6% more haste for 3 turns. Can't happen again for 4 turns.")),
    "The Next Eruption": ("Pebble That Won't Sit Still", "c_nafi", "It hops, about once a minute. It's always a surprise.",
                          proc("on_damage_cast", 13, 5, "Your damaging spells have a 13% chance to set it off: up to 2 other enemies take 42% as much Fire damage. Can't happen again for 5 turns.", splash_damage={"pct": 0.42, "school": "fire", "max_targets": 2})),
    "The One They Were All Following": ("Nail From Her Shoe", "s_big", "For want of it, all of them were lost.",
                                        pct("on_crit", 16, 4, "my3_nail", "All of Them Behind You", 3, {"attack_power": 270}, "Your critical strikes have a 16% chance to bring the herd up behind you: 270 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "Jack, Wound Too Tight": ("Spring, Under Some Pressure", "a_ap", "You'll want to hold it with both hands.",
                              pct("on_weapon_swing", 12, 5, "my3_spring", "Wound Up", 4, {"attack_power": 235}, "Your attacks have a 12% chance to wind you up: 235 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "What's at the Bottom of It": ("Coin From Behind Your Ear", "c_crit", "It was there the whole time.",
                                   pct("on_crit", 16, 4, "my3_coin", "Ta-Da", 3, {"spell_power": 150}, "Your critical strikes have a 16% chance to go exactly like you practiced: 150 Spell Power for 3 turns. Can't happen again for 4 turns.")),
    "The First Winter": ("Snowflake in a Locket", "c_hit", "There's only ever been the one like it.",
                         pct("on_damage_cast", 14, 5, "my3_flake", "First Snow", 4, {"spell_power": 125}, "Your damaging spells have a 14% chance to bring the First Snow: 125 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "Grief, Wearing Her Face": ("Flower He Gave Her", "w_crit", "It's stone all the way through now. She kept it anyway.",
                                hot("on_heal_cast", 16, 5, "my3_flower", "Kept Anyway", 5, 1.85, "Your heals have a 16% chance to be Kept, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
}
LORE = {
    FIST: "On the night that Stromgarde fell, a sergeant was sent down here with eleven men, and he was told to hold the room until he was relieved. The war went off somewhere else. Nobody told him. There's a stone hand at the "
          "back, as big as a barn, that belonged to some king's statue, and it's been holding the ceiling up for him.",
    WEDDING: "Matriarch Velaxis has been a widow eleven times, so she's been a bride eleven times, and she's always done it properly. This is where they have the party. It's still going on. Nobody's allowed to leave before the "
             "bride does.",
    HICCUP: "A volcano doesn't go off all in one go. It's got to work up to it. These are the ones that didn't quite come to anything, all the way up from the first one, and there's one at the top that's going to.",
    HERD: "Ongar burned the Tenth Banner's horses, so that nobody could ride home. There were nine thousand of them. It was a long time ago, and it was a very big fire, and they haven't stopped running from it.",
    TOYS: "The toymaker of Stratholme locked up his shop on the last night, and he told them all that he'd be five minutes. They waited for him very nicely for a year. After that they started to wind each other up.",
    HAT: "Every archmage of Ambermill was given a hat along with the keys, and a note that said, 'Don't.' The last one wrote under it, 'I only wanted to see how far down it went.' It's his handwriting, and it gets smaller.",
    FLAKE: "It snowed for the first time before there was anybody to see it. Only the one came down. The giants found it when they were digging, and they built a room around it and shut the door, and they told everybody that it was "
           "for their own good.",
    HEART: "Zaetar was a keeper of the woods, and he loved a daughter of the stone, and their own children killed him for it. She buried him with her hands. When she'd finished she couldn't get up again. This is what it did to her.",
}
BOSS_LORE = {
    "The Garrison of One": "There were twelve of them. He's kept the rota going, and he does everybody's turn, and he puts on their helmets when he does it. He'll ask you for the password. It was changed eleven years ago, and nobody "
                           "told him what to.",
    "The Hand That Held": "It's from the statue of a king. The rest of him came down with the wall, and the hand didn't. It heard somebody say 'hold', and it's been doing it ever since. It doesn't know which side you're on.",
    "The Best Man, Who's Next": "He caught the garter. He's told his funny story, and he's proposed all of the toasts, twice, and he's doing everything that he can think of to make the party go on for just a little bit longer.",
    "The First Husband": "He's the only one who ever got out of it. He was very quick. He made it as far as the door, and he looked back, and she was laughing. He's come to every one of her weddings since, to see how it's done.",
    "Old Reliable, Who's Late": "It went off every forty minutes for sixty thousand years, and you could've set a clock by it. It's an hour and a half late now. It's dreadfully upset, and it's got a very great deal of hot water.",
    "The Next Eruption": "The last one's upstairs, and it's had its turn. This is the next one. It's been practising. It can do the noise already.",
    "The Grey Mare, Still Smoking": "She got out. She went back in for her foal, and she got out again, and she went back in. She can't remember any more which time this is.",
    "The One They Were All Following": "She was only trying to get them to the river. She knew the way in the dark. She hasn't been able to find it since, and there are nine thousand of them behind her, and they think that she knows.",
    "The Doll Nobody Collected": "She was ordered for a birthday, and she was wrapped, and there's a name on the ticket. It was going to be a Tuesday. She's sat by the door every Tuesday since, and she's decided that you'll do.",
    "Jack, Wound Too Tight": "You turn the handle, and there's a tune, and then he jumps out. Somebody turned the handle and went home. He's heard the tune eleven million times, and he's not been allowed to get to the end of it yet.",
    "The Rabbit, Who Remembers": "He was pulled out by the ears eleven hundred times, and everybody clapped. Nobody's ever clapped for him. They've always been clapping for the hand.",
    "What's at the Bottom of It": "Things go into the hat, and other things come out of it. Somebody's got to be down there, passing them up. It's had a rabbit off you, and a bunch of flowers, and an archmage, and it'd like to know what else you've got.",
    "The Snowman, Nine Thousand Years Old": "A giant made him, on a day off. He's got a scarf, and he's got two good sticks. The giant said that he'd come back tomorrow and do the face.",
    "The First Winter": "There'd never been one before. It came down out of a clear sky, and it didn't know what it was, and everything that it touched went quiet. It thought that they were listening. It's been talking to them ever since.",
    "The Flower That Grew Anyway": "It came up on his grave in the first week. She pulled it out. It came up again. She's pulled it out every day for a thousand years, and it's got quite strong.",
    "Grief, Wearing Her Face": "It isn't Theradras. She's outside, and she's angry, and she can live with that. This is the other thing. She left it down here with him, because she couldn't carry it, and it's kept growing.",
}
