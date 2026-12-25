"""The second eight mythic wings: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how
the rows read. The maps are tools/handbuilt_mythic_wings_2.py and the bosses' scripts combat/encounters/mythic_wings_2.py."""
from tools import handbuilt_mythic_wings_2 as W
from tools.build_underforge_loot import hot, pct, proc

H, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
EAR, BETS, NURSERY, AXE, STAFF, NINTH, THIRD, TANK = W.FLOORS
BOSSES = {
    "Old Wax, Who Blocks the Way": (B, "mar_boss_landslide", None, "nature", ("Soft Fist", "Sticks to You", "Great Slow Lump", "Drips on Everybody", "Fills the Whole Ear", "Up to the Elbows", "Nobody's Cleaned In Here"), True, 2.8),
    "What the Boar God Heard": (BL, "qg_boss_hesk_thornmaw", None, "shadow", ("Tusk", "Other Tusk", "A Thousand Years of Asking", "Every Prayer at Once", "Louder Than That", "Pinned by the Ears", "He Heard You the First Time"), True, 3.2),
    "The Bookmaker, Taking All Bets": (HR, "sc_rare_sefton_marrow", None, "physical", ("Slate, Edge On", "Purse on a String", "Calls In the Debt", "Handful of Coin", "Everybody Pays", "Come Here a Minute", "The House Always Wins"), True, 2.6),
    "The Undefeated": (H, "cs_boss_gilded_commander", None, "physical", ("Short Sword", "Shield Rim", "The One They Came to See", "Round the Whole Ring", "Plays to the Crowd", "Sat Down Hard", "Never Lost, Never Left"), True, 3.0),
    "Matron Volta, Who Raises Them": (C, "cs_boss_hadria_vence", None, "nature", ("Wooden Spoon", "Wipes Your Face", "Straight to Bed", "Lights Out", "What Did I Say About Running", "Held by the Ear", "She's Been Up All Night"), True, 2.8),
    "The Runt of the Storm": (B, "sdb_boss_wind", None, "nature", ("Little Gust", "Bigger Gust", "Doesn't Know Its Own Strength", "Thunder, Its First", "Rains on Everybody", "Picked You Up", "It Wants Its Matron"), True, 3.2),
    "Keeper of the Edge": (B, "ms_boss_grindstone", None, "physical", ("First Pass", "Second Pass", "Down to the Bone", "Sparks Off It", "Rolls the Length of the Haft", "Nose to It", "Round and Round"), True, 3.0),
    "The Axe That Was Here First": (H, "sea_rare_the_unbowed_sentinel", None, "physical", ("Edge", "Flat", "What It's For", "Swings Itself", "Splits the Room", "Wedged", "It's Older Than Hands"), True, 3.0),
    "The Invigilator": (C, "cs_boss_dean_vey", None, "arcane", ("Cane", "Across the Knuckles", "Eyes to the Front", "No Talking", "Locks the Doors", "Takes Your Paper", "He's Counted Every One"), True, 2.6),
    "The Last Examiner": (C, "strat_boss_lich", None, "shadow", ("Bone Saw", "Marks You Down", "Not Good Enough", "Opens You Up", "Turns Up the Lamp", "Shows His Working", "He's Seen All He Needs to See"), True, 2.8),
    "The Draughtsman's First Mistake": (B, "cs_boss_meridian_engine", None, "arcane", ("Wrong Angle", "Other Wrong Angle", "Doesn't Meet in the Middle", "Lines Everywhere", "Crossed Out", "Out of Scale", "It Looked All Right on Paper"), True, 2.8),
    "The Ring Nobody Built": (B, "cs_boss_downward_lens", None, "arcane", ("Half a Bridge", "The Other Half", "Load-Bearing", "Falls Into Place", "Whole District at Once", "Drawn Round You", "It Would've Been the Best One"), True, 3.2),
    "The Undertaker, Measuring You": (UW, "ps_boss_lamplighter", None, "shadow", ("Tape Measure", "Lid", "Six Foot, Near Enough", "Shovelful", "Fits Everybody", "Arms by Your Sides", "He's Never Been Wrong"), True, 2.8),
    "Your Own Good Self": (C, "md_boss_mirror", None, "physical", ("Your Best Side", "Your Other Side", "What You'd Have Done", "All of Your Friends Say So", "The Speech You'd Have Liked", "Takes You by the Shoulders", "Wasn't Ready"), True, 3.0),
    "The Last Man Sent to Look": (H, "sea_wreck_lurker", None, "physical", ("Wrench", "Cold Hand", "Lamp in Your Eyes", "Kicks the Pipes", "Bangs on the Hatch", "Don't Leave Me", "They Said They'd Send Somebody"), True, 2.8),
    "Nine, Up to the Brim": (B, "md_boss_lake", None, "frost", ("Drop", "Another Drop", "The Weight of It", "Up to Your Neck", "Fills to the Top", "Under", "Somebody's Looking Out of It"), True, 3.2),
}
TRASH_ROWS = {
    W.WQ: (UC, "wraith_2", (EAR,), "Mutter", "shadow", "Says Your Name", "debuff"),
    W.QT: (H, "quilboar_3", (EAR,), "Prayer Stick", "physical", "Asks Again, Louder", "buff"),
    W.EM: (BF, "ob_bone_sow_brood", (EAR,), "Nip", "nature", "Burrows", "dot"),
    W.AC: (UC, "spectre_1", (BETS,), "Thrown Cushion", "shadow", "Boos You", "debuff"),
    W.PI: (BF, "ae_construct_hound", (BETS,), "Old Teeth", "physical", "Still Got It", "bleed"),
    W.HB: (HR, "scholo_boss_alchemist", (BETS,), "Elbow in the Ribs", "physical", "Can't Lose", "buff"),
    W.LC: (B, "cs_vapour_wraith", (NURSERY,), "Damp Pat", "frost", "Bursts Into Tears", "dot"),
    W.NN: (C, "md_boss_nurse", (NURSERY,), "Thermometer", "holy", "Tucks It Back In", "heal"),
    W.TT: (B, "cs_squall_wraith", (NURSERY,), "Stamps", "nature", "Screams the Place Down", "stun"),
    W.WP: (UW, "cs_ruin_shade", (AXE,), "Thin Edge", "physical", "Cuts Both Ways", "bleed"),
    W.OA: (UW, "pl_silver_hand_ghost", (AXE,), "Bad Back", "physical", "One More Go", "buff"),
    W.SP_: (B, "elemental_fire_3", (AXE,), "Flick", "fire", "Jumps", "dot"),
    W.SU: (C, "scholo_ghost_servant", (STAFF,), "Rolled-Up Register", "arcane", "Calls the Wrong Name", "debuff"),
    W.HM2: (C, "cs_bookswarm", (STAFF,), "Paper Edge", "arcane", "Three Weeks Late", "dot"),
    W.CD: (B, "cs_crated_specimen", (STAFF,), "Leg", "physical", "Sits on You", "stun"),
    W.AN: (C, "cs_ring_spectre", (NINTH,), "See Note Four", "arcane", "Refer to Drawing", "debuff"),
    W.SC: (HR, "cs_measuring_construct", (NINTH,), "Exactly Six Feet", "physical", "Stands Next to You", "stun"),
    W.EB: (B, "sc_fallen_anchor_stone", (NINTH,), "Smudge", "arcane", "Wasn't There a Second Ago", "stun"),
    W.FW: (UC, "scholo_boss_ghost_lady", (THIRD,), "Pats Your Hand", "shadow", "You Looked So Peaceful", "dot"),
    W.MR: (B, "cs_overgrown_topiary", (THIRD,), "Wire", "nature", "Lilies", "dot"),
    W.YB: (UW, "dw_spectral_stablehand", (THIRD,), "Tape", "physical", "Writes It Down", "debuff"),
    W.SR: (UW, "zombie_6", (TANK,), "Boathook", "physical", "Found You", "stun"),
    W.OD: (B, "cs_water_wisp", (TANK,), "Slosh", "frost", "Runs Back Together", "heal"),
    W.RT: (UC, "cs_drop_shade", (TANK,), "Swings the Lamp", "shadow", "Puts It Out", "debuff"),
}
A, P = "armor", "weapon"
LOOT = {
    "Old Wax, Who Blocks the Way": [("Candle Out of a God's Ear", "off_hand", P, "tome", "spirit_healer"), ("Waxed Greatboots", "feet", A, "plate", "bulwark"), ("Stopper of Old Wax", "neck", A, None, "tank_any"), ("Sticky-Fingered Grips", "hands", A, "leather", "assassin")],
    "What the Boar God Heard": [("Thousand-Year Tusk", "main_hand", P, "polearm", "strength_haste"), ("Hood of the Whispered Name", "head", A, "cloth", "shadow"), ("Bristled Prayer-Mantle", "shoulder", A, "mail", "tide_healer"), ("Answered Prayer", "ring", A, None, "strength_crit")],
    "The Bookmaker, Taking All Bets": [("Bookmaker's Long Purse", "waist", A, "leather", "rogue_crit"), ("Odds-On Slate", "off_hand", P, "shield", "tide_healer"), ("Chalk-Dust Cuffs", "wrist", A, "cloth", "precise_caster"), ("Marked Coin on a Chain", "neck", A, None, "tank_any")],
    "The Undefeated": [("Blade With No Notches In It", "main_hand", P, "sword_1h", "strength_crit"), ("Champion's Sanded Sabatons", "feet", A, "plate", "crusader_crit"), ("Laurels Nobody Asked For", "head", A, "leather", "healer"), ("Hauberk of the Last Man Standing", "chest", A, "mail", "hunter_crit")],
    "Matron Volta, Who Raises Them": [("Matron's Starched Apron", "chest", A, "cloth", "high_healer"), ("Spoon That Everybody's Afraid Of", "main_hand", P, "mace_1h", "healer"), ("Sensible Shoes", "feet", A, "mail", "tide_healer"), ("Keys to the Cot Room", "ring", A, None, "spirit_healer")],
    "The Runt of the Storm": [("Its First Bolt", "ranged", P, "wand", "nature"), ("Blanket With Lightning On", "back", A, None, "haste_caster"), ("Thunder-Cuddled Vest", "chest", A, "leather", "feral"), ("Rained-On Girdle", "waist", A, "mail", "mail_caster")],
    "Keeper of the Edge": [("Shoulders Ground Down to Fit", "shoulder", A, "plate", "tank_any"), ("Whetstone Knuckles", "main_hand", P, "fist_weapon", "rogue_crit"), ("Spark-Scorched Leggings", "legs", A, "cloth", "fire"), ("Band of the Last Pass", "ring", A, None, "strength_hit")],
    "The Axe That Was Here First": [("Chip Off the First Axe", "main_hand", P, "axe_2h", "strength_crit"), ("Handle-Leather Bracers", "wrist", A, "leather", "bear"), ("Helm With a Line Down the Middle", "head", A, "plate", "warden"), ("Splitting-Edge Quiver Strap", "waist", A, "mail", "hunter_precise")],
    "The Invigilator": [("Jacket With the Patches", "chest", A, "cloth", "caster_crit"), ("Chalk Holder of the Blind School", "main_hand", P, "dagger", "death"), ("Bell for the End of Time Allowed", "neck", A, None, "caster"), ("Shoes of the Long Aisle", "feet", A, "leather", "assassin")],
    "The Last Examiner": [("Lancet of the Last Examiner", "ranged", P, "wand", "shadow"), ("Register of the Unsuccessful", "off_hand", P, "shield", "shield_tank"), ("Spectacles That Have Seen It All", "head", A, "mail", "hunter_precise"), ("Inspector's Long Gloves", "hands", A, "cloth", "void")],
    "The Draughtsman's First Mistake": [("Compass With One Leg Short", "main_hand", P, "polearm", "strength_hit"), ("Rolled-Up Plans", "off_hand", P, "tome", "arcane_crit"), ("Ink-Stained Handguards", "hands", A, "mail", "mail_caster"), ("Pauldrons Drawn From Memory", "shoulder", A, "plate", "plate_healer")],
    "The Ring Nobody Built": [("Keystone of the Ninth", "ring", A, None, "arcane"), ("Legplates to Scale", "legs", A, "plate", "strength_crit"), ("Longbow Drawn in White Ink", "ranged", P, "bow", "hunter"), ("Robe With the Measurements On", "chest", A, "cloth", "arcane")],
    "The Undertaker, Measuring You": [("Spade for a Good Deep One", "main_hand", P, "mace_2h", "strength_haste"), ("Undertaker's Tall Hat", "head", A, "cloth", "spirit_healer"), ("Tape-Measure Belt", "waist", A, "plate", "tank"), ("Box That's Your Size", "back", A, None, "tank_any")],
    "Your Own Good Self": [("Your Own Sword, but Better", "main_hand", P, "sword_2h", "strength_haste"), ("Mirror You Look Well In", "off_hand", P, "tome", "holy"), ("The Outfit You'd Have Chosen", "chest", A, "leather", "skirmisher"), ("Flowers From Everybody", "neck", A, None, "healer")],
    "The Last Man Sent to Look": [("Lamp That Stayed Lit", "off_hand", P, "tome", "battlemage"), ("Dive-Boots Full of Tank", "feet", A, "plate", "strength_hit"), ("Rope With Nobody On the End", "waist", A, "leather", "agility"), ("Wrench They Sent Him With", "main_hand", P, "mace_1h", "strength")],
    "Nine, Up to the Brim": [("Glove That Came Up From the Bottom", "hands", A, "leather", "feral"), ("Hatch-Wheel Shield", "off_hand", P, "shield", "haste_caster"), ("Black-Water Robe", "chest", A, "cloth", "frost"), ("Greatstaff Off the Tank Floor", "main_hand", P, "staff", "frost")],
}
TRINKETS = {
    "What the Boar God Heard": ("Something You Asked For Once", "a_ap", "You'd forgotten. He hadn't.",
                                pct("on_weapon_swing", 12, 5, "my2_asked", "Asked and Answered", 4, {"attack_power": 235}, "Your attacks have a 12% chance to be answered: 235 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "The Undefeated": ("Betting Slip With Your Name On", "s_big", "Somebody put everything they had on you, and they never came back for it.",
                       pct("on_crit", 16, 4, "my2_odds", "Long Odds", 3, {"attack_power": 270}, "Your critical strikes have a 16% chance to pay out: 270 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "The Runt of the Storm": ("Rattle With a Storm in It", "c_nafi", "It's very soothing, if you're a thundercloud.",
                              proc("on_damage_cast", 13, 5, "Your damaging spells have a 13% chance to set it off: up to 2 other enemies take 42% as much Nature damage. Can't happen again for 5 turns.", splash_damage={"pct": 0.42, "school": "nature", "max_targets": 2})),
    "The Axe That Was Here First": ("Whetstone Worn to a Pebble", "a_crit", "It's been down that edge every night since before there were nights.",
                                    pct("on_crit", 16, 4, "my2_whet", "Keen", 3, {"attack_power": 150, "haste": 60}, "Your critical strikes have a 16% chance to whet your edge: 150 Attack Power and 6% more haste for 3 turns. Can't happen again for 4 turns.")),
    "The Last Examiner": ("Black Seal of Merit", "c_hit", "He's only ever given out the one.",
                                 pct("on_damage_cast", 14, 5, "my2_star", "Well Done", 4, {"spell_power": 125}, "Your damaging spells have a 14% chance to earn a gold star: 125 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "The Ring Nobody Built": ("Plan of Somewhere Better", "c_crit", "There's a little tree drawn in the corner of it, and a bench.",
                              pct("on_crit", 16, 4, "my2_plan", "As Drawn", 3, {"spell_power": 150}, "Your critical strikes have a 16% chance to go exactly to plan: 150 Spell Power for 3 turns. Can't happen again for 4 turns.")),
    "Your Own Good Self": ("Kind Word at Your Own Funeral", "w_crit", "You weren't supposed to hear it. It's nice to know.",
                           hot("on_heal_cast", 16, 5, "my2_kindword", "Kind Word", 5, 1.85, "Your heals have a 16% chance to pass on a Kind Word, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
    "Nine, Up to the Brim": ("Plug for Number Nine", "t_block", "Whatever you do, put it back.",
                    pct("on_damage_taken", 12, 5, "my2_plug", "Watertight", 4, {"armor_pct": 13}, "When you're struck you have a 12% chance to be Watertight: 13% more armour for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {
    EAR: "The Kraul grew where a god's blood was spilled, and it grew into the shape of him. The quilboar found this part a thousand years ago. They come here to whisper what they want, and they've always wondered whether "
         "anybody was in.",
    BETS: "The lords of Durnholde made men fight for money, and the money was very good. The fights were stopped, and the lords went off, and the pit was bricked up with the crowd still in it. They've been waiting for the "
          "next one to start.",
    NURSERY: "Nobody could catch a storm as big as the one in the Thunderwell. It was brought up by hand. They start them off here, in cots, on warm air and a drop of salt water, and somebody's got to sit up with them.",
    AXE: "The orcs named the fortress after an axe, and it wasn't one of theirs. It was here when they came, standing in a block of stone at the bottom of a hole in the hill. Every warchief's son who's come through Desolace has been brought down to try it. They've built a cairn for each of them.",
    STAFF: "There's only the one examination at Scholomance, and you sit it at the end. If you pass, then they give you a black robe, and you go out and do it to somebody else. If you don't pass, you're still of use to the school. There's a door at the back of the hall for it.",
    NINTH: "The Aetherians built eight rings, and they drew nine. The money ran out, or the sky did. The drawings were very good, and there's somebody who still comes in every day and works on them.",
    THIRD: "There's a funeral booked for after the king's, and they've done it beautifully. They've got your flowers right. They've got your friends. They've even got somebody to be you.",
    TANK: "Nine pumps were put in, and nine tanks. Number Nine was full before anybody'd connected it. They sent a man down to look, and then they sent a man to look for him, and then they welded it shut and took it off the plan.",
}
BOSS_LORE = {
    "Old Wax, Who Blocks the Way": "Nobody's cleaned a god's ears since he died. It's built up. It isn't angry with you, but there's a great deal of it, and it's between you and where you're going.",
    "What the Boar God Heard": "It's every prayer that was ever whispered in here. They went in, and there wasn't anybody to hear them, so they waited, and they leaned on each other, and after a while there was somebody. He's going to "
                               "answer them all now.",
    "The Bookmaker, Taking All Bets": "He took bets on every fight that they ever had here, and he hasn't had to pay out on one. He's got you down at forty to one. He'd like to keep it that way.",
    "The Undefeated": "He won every fight that he was ever put into. When it was over they told him he was free to go, and he asked them who he was fighting next. He's never been beaten, and he'd give anything to know what it's like.",
    "Matron Volta, Who Raises Them": "She's brought up four hundred storms, and she's never lost one. She doesn't hold with visitors. If you wake them then you can be the one to get them off again.",
    "The Runt of the Storm": "It was the smallest of the litter, and nobody thought that it would last the night. Matron kept it in her apron pocket. It's not small now, and it hasn't noticed, and it still wants to be carried.",
    "Keeper of the Edge": "Somebody's got to keep it sharp. It goes up and down the blade every night, and it did it before there was anybody to watch. It'll grind down whatever it's given, and nobody's ever come through that door who didn't give it something.",
    "The Axe That Was Here First": "Nobody made it. There was an axe, and it was a long time before there was anybody to hold one. It's been waiting for a hand that's big enough, and it's got tired of waiting. It gets up by itself now.",
    "The Invigilator": "He was a schoolmaster in Darrowshire, and they kept him on because he was good at it. He walks up and down. He's never helped one of them, and he's never told them what the door's for, and he's counted every one who's gone through it.",
    "The Last Examiner": "He sets the paper, and he marks it, and there's only ever been the one question. It's 'What would you give?' He's been given all sorts. He puts down his pen when you come in, and he takes off his gloves, and he moves the lamp a little closer.",
    "The Draughtsman's First Mistake": "It was meant to be a bridge. He'd held the ruler wrong. He rubbed it out, and he started again, and it's never forgiven him. It's all corners.",
    "The Ring Nobody Built": "It would've been the best of the nine. There was going to be a park. It's seen the other eight go up without it, and it's seen one of them come down, and it's decided that it's going to be built after all, and "
                             "it needs the stone.",
    "The Undertaker, Measuring You": "He can tell your size from across a room. He's written it down already. He's never had to do a box twice, and he's not going to start with you.",
    "Your Own Good Self": "It's you, as they'll say you were. It's braver than you, and it's a good deal kinder, and it's never been late for anything. It's read the speeches. It doesn't see why you should have it back.",
    "The Last Man Sent to Look": "They gave him a lamp and a wrench, and they told him to bang on the hatch when he was done. He's been banging on it. He thinks that you've come to let him out, and he's not going to let go of you until you do.",
    "Nine, Up to the Brim": "It isn't the river. They never found out what it is. It was in the tank when they opened it, right up to the brim, and it was perfectly still, and it had somebody's face in it. It's got several now.",
}
