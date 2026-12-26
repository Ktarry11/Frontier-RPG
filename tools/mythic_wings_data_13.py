"""The thirteenth mythic wings: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how
the rows read. The maps are tools/handbuilt_mythic_wings_13.py and the bosses' scripts combat/encounters/mythic_wings_13.py."""
from tools import handbuilt_mythic_wings_13 as W
from tools.build_underforge_loot import hot, pct, proc

H, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
CLAY, GLASS, GATE, MASONS, HARBOR = W.FLOORS
BOSSES = {
    "The Digger, Who Wasn't Called In": (B, "cv_makers_helper", None, "physical", ("Spade the Size of a Door", "Cuts a Step", "Heaves You Over Its Shoulder", "Stamps It Flat", "Fills Another Barrow", "Listens for the Bell", "They'd Said to Dig Until They Shouted"), True, 2.8),
    "The Rest of the Clay": (B, "st_pumice_golem", None, "physical", ("Takes a Shape", "Takes Yours", "Slumps on You", "Red and Blue and White", "Pulls You In Up to the Elbow", "Tries a Face", "It'd Have Been Good at It, Too"), True, 3.2),
    "Curator Yazreth, Do Not Touch": (C, "cv_demon_clerk", None, "physical", ("White Gloves", "Writes You a Card", "Raps the Glass", "Rings for the Guard", "Dates You to the Fourth Year", "Dusts You Off", "He's Read All of Their Letters"), True, 2.8),
    "The Last Soldier, Under Glass": (UW, "dw_stopped_soldier", None, "physical", ("Sword That Broke at the Gate", "For the Wall", "For the Ones Behind It", "Gets Up Again", "Won't Step Back", "Calls the Roll", "He Thinks It's Still That Morning"), True, 3.2),
    "Warden Grekka, Both Hands on the Wheel": (UW, "uf_first_house_ghost", None, "physical", ("Lets Go With One Hand", "Long Iron Crank", "Tells You to Run", "Puts Her Boot to the Spokes", "Another Quarter Turn", "Shouts Up the Stairs", "She's Counting Them Out, and She's Three Short"), True, 2.8),
    "The River, Leaning on the Door": (B, "sun_drowning_hand", None, "physical", ("Finds the Gap", "Comes In at Head Height", "Brings a Boat With It", "Knocks the Lamps Out", "Goes Back for a Run at It", "All the Way Down From the Hills", "It Was Here Before the Street Was"), True, 3.2),
    "Paymaster Orsine Kelt": (H, "sdb_asc_sapper", None, "physical", ("Bag of Gold to the Jaw", "Values You", "Marks It Down", "Boots on the Table", "Sends for the Cart", "Pockets a Spoon", "He's Sold the Ceiling Already"), True, 2.8),
    "Old Bramwold, Who Laid the Table": (B, "kh_elder", None, "physical", ("Rings the Glass for Quiet", "Great Soup Ladle", "Lifts the Table's End", "Reads Out the Names", "Sits You in Your Place", "Fills Your Cup", "They'd All Said They'd Come Back Next Year"), True, 3.2),
    "Scribe Vezhari, Who Can Read Some of It": (C, "az_naga_sea_witch", None, "physical", ("Reads a Line Out", "Chalks Over It", "Asks You What It Says", "Ink in the Water", "Skips a Bit", "Finds the Same Name Twice", "She's Told Lady Iskarra It's a Curse"), True, 2.8),
    "The Harbormaster": (B, "coral_throne_sentinel", None, "physical", ("Long Stone Arm", "Looks You Up in the Book", "Turns You About", "Swings the Boom Across", "Lights the Way In", "Waits for the Tide", "It's Got Nine Boats Still Out"), True, 3.2),
}
TRASH_ROWS = {
    W.T0A: (B, "cv_clay_beast", (CLAY,), "Swings It", "physical", "Sticks to You", "debuff"),
    W.T0B: (B, "cs_worker_golem", (CLAY,), "Runs You Over", "physical", "Tips You Out", "stun"),
    W.T0C: (BF, "cv_running_bird", (CLAY,), "Very Hard Beak", "physical", "Won't Let Go of You", "bleed"),
    W.T1A: (H, "cv_lacquer_guard", (GLASS,), "Halberd", "physical", "Behind the Rope, Please", "stun"),
    W.T1B: (HR, "cv_cadet", (GLASS,), "Pokes You With a Ruler", "physical", "Asks if You're Real", "debuff"),
    W.T1C: (B, "cv_paving_infernal", (GLASS,), "Drops on You", "fire", "Still Warm", "dot"),
    W.T2A: (UW, "hin_landing_ghost", (GATE,), "Swings the Trunk", "physical", "Puts It Down on Your Foot", "stun"),
    W.T2B: (BF, "ps_bog_eel", (GATE,), "Shocks You", "nature", "Round Your Ankle", "dot"),
    W.T2C: (B, "sun_finger", (GATE,), "Slaps You Down", "frost", "Fills Your Boots", "debuff"),
    W.T3A: (H, "sr_asc_vanguard", (MASONS,), "Shield Rim", "physical", "Puts a Sticker on You", "debuff"),
    W.T3B: (HR, "sr_brace_cutter", (MASONS,), "Short Saw", "physical", "Gets the Edge In", "bleed"),
    W.T3C: (B, "sr_brace_golem", (MASONS,), "Sits You Down", "physical", "Tucks You In", "stun"),
    W.T4A: (H, "coral_brine_court_royal_guard", (HARBOR,), "Ink Roller", "physical", "Presses You Flat", "stun"),
    W.T4B: (UC, "abyss_whisper_wisp", (HARBOR,), "Says Itself", "arcane", "Says It Again", "debuff"),
    W.T4C: (B, "dg_holdfast_colossus", (HARBOR,), "Throws a Rope", "nature", "Makes You Fast", "dot"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Digger, Who Wasn't Called In": [("Digger's Blunt Spade", "main_hand", P, "polearm", "strength_haste"), ("Clay-Caked Waders", "legs", A, "leather", "bear"), ("Barrow-Strap", "waist", A, "mail", "hunter"), ("Yoke of the Long Shift", "shoulder", A, "plate", "tank")],
    "The Rest of the Clay": [("Thumbprint Signet", "ring", A, None, "caster_crit"), ("Unfired Mask", "head", A, "cloth", "nature"), ("Handfuls of the White Seam", "hands", A, "cloth", "healer"), ("Hauberk in Three Colors", "chest", A, "mail", "storm")],
    "Curator Yazreth, Do Not Touch": [("Curator's White Gloves", "hands", A, "cloth", "caster"), ("Magnifier of the Small Print", "off_hand", P, "tome", "shadow"), ("Velvet Rope", "waist", A, "leather", "agility"), ("Robe With a Hundred Pins", "chest", A, "cloth", "battlemage")],
    "The Last Soldier, Under Glass": [("Blade That Broke at the Gate", "main_hand", P, "sword_1h", "strength_crit"), ("Shield of the Last Wall", "off_hand", P, "shield", "bulwark"), ("Helm, Labeled 'Common'", "head", A, "plate", "vanguard"), ("Boots That Didn't Step Back", "feet", A, "plate", "crusader")],
    "Warden Grekka, Both Hands on the Wheel": [("Quarter-Turn Crank", "main_hand", P, "mace_2h", "strength_hit"), ("Warden's Counting Beads", "neck", A, None, "tide_healer"), ("Belt She'd Tied to the Wheel", "waist", A, "plate", "tank"), ("Lantern-String Mantle", "shoulder", A, "cloth", "healer")],
    "The River, Leaning on the Door": [("Scales of the Hill River", "chest", A, "mail", "tide_healer"), ("Flood-Worn Treads", "feet", A, "cloth", "frost"), ("Bracers of the Leaning Water", "wrist", A, "leather", "bear"), ("Brickbreaker", "main_hand", P, "mace_1h", "strength_haste")],
    "Paymaster Orsine Kelt": [("Kelt's Counting Gloves", "hands", A, "leather", "rogue_crit"), ("Coat Lined With Spoons", "chest", A, "mail", "hunter"), ("Short Saw of the Ninth Chair", "main_hand", P, "axe_1h", "strength_hit"), ("Purse-String Belt", "waist", A, "cloth", "arcane_crit")],
    "Old Bramwold, Who Laid the Table": [("Ladle of the First Supper", "main_hand", P, "mace_1h", "healer"), ("Pauldrons That Took the First Stone", "shoulder", A, "plate", "vanguard"), ("Napkin, Giant's", "back", A, None, "crusader"), ("Tread of the Hod Stair", "feet", A, "mail", "mail_caster")],
    "Scribe Vezhari, Who Can Read Some of It": [("Vezhari's Chalk", "main_hand", P, "wand", "shadow"), ("Robe of Four Thousand Names", "chest", A, "cloth", "haste_caster"), ("Rubbing of the Word 'Home'", "off_hand", P, "tome", "high_healer"), ("Coral-Set Bracers", "wrist", A, "mail", "mail_caster")],
    "The Harbormaster": [("Boom-Chain Girdle", "waist", A, "plate", "bulwark"), ("Harbor Lamp, Full Height", "main_hand", P, "staff", "caster"), ("Gauntlets of the Counting-In", "hands", A, "mail", "tide_healer"), ("Mooring-Rope Leggings", "legs", A, "leather", "agility")],
}
TRINKETS = {
    "The Rest of the Clay": ("Lump You Could Make Something Of", "c_haste", "It's always a bit warm. You've done a horse, and it's a very bad horse, and you wouldn't part with it.",
        pct("on_damage_cast", 14, 5, "my13_clay", "Something of Your Own", 4, {"spell_power": 85, "haste": 44}, "Your damaging spells have a 14% chance to grant 85 Spell Power and 4% more haste for 4 turns. Can't happen again for 5 turns.")),
    "The Last Soldier, Under Glass": ("Baker's Letter", "t_block", "He says that the ovens are out, and that he's coming up to the wall, and that he's bringing what bread there is.",
        pct("on_damage_taken", 12, 5, "my13_wall", "Coming Up to the Wall", 4, {"armor_pct": 14}, "When you're struck you have a 12% chance to stand: 14% more armour for 4 turns. Can't happen again for 5 turns.")),
    "The River, Leaning on the Door": ("Number Five Hundred and Ninety-Eight", "s_big", "It's a chalk mark on a bit of slate. She'd made it before he'd got to the top of the steps, because she'd known that he'd come.",
        pct("on_weapon_swing", 12, 5, "my13_count", "That's Everybody", 4, {"attack_power": 238}, "Your attacks have a 12% chance to grant 238 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "Old Bramwold, Who Laid the Table": ("Place Card, Yours", "w_big", "He'd done it while you were fighting. He's asked how you spell it.",
        hot("on_heal_cast", 16, 5, "my13_supper", "Sit Down, You Look Thin", 5, 1.9, "Your heals have a 16% chance to mend the ally again over 5 turns. Can't happen again for 5 turns.")),
    "The Harbormaster": ("Chip With a Name On", "a_crit", "It's one of the nine. You'll know him if you meet him, because he's got a bad knee.",
        pct("on_crit", 16, 4, "my13_home", "Marked Home", 3, {"attack_power": 268}, "Your critical strikes have a 16% chance to grant 268 Attack Power for 3 turns. Can't happen again for 4 turns.")),
}
LORE = {
    CLAY: "Everything in the Yard was made out of the same stuff, and it had to come from somewhere. There's a cart track going out at the back, past the horse's pond, and the ruts are as deep as you are. The Offcut won't go near it. It says that there's a voice down there that asks what it's like.",
    GLASS: "Every class gets taken round the Museum in the spring, and they've got to write about it. The Valedictorian's essay's up on the wall. It says that they'd fought very badly. Professor Nix gave it full marks, and then, underneath, she's written, 'Did you look at his face?'",
    GATE: "The river took the Drag in one night, and nobody drowned. People up in the city'll tell you that it was luck. The Street-Sweeper'll tell you it was Grekka. He'd been the last one up the stairs, and he'd had a broom in one hand and somebody's grandmother in the other, and he'd gone back down to tell her that that was everybody.",
    MASONS: "There's a list cut in the wall by the Foundation Gate, and hardly anybody reads it. It's everyone who worked on the bottom of the city, from the masters down to whoever'd brought the water, and it's in no order at all, because they'd argued about it for a week. It's got one line at the end. It says, 'Supper's at the usual time.'",
    HARBOR: "The Column-Warden's only now remembering what it was made to do. It'll take your head off if you get near the carvings, and the naga think that it's guarding a secret. It isn't. It was there to stop people leaning on the wall while the paint was wet. It's inside that you'd want to look.",
}
BOSS_LORE = {
    "The Digger, Who Wasn't Called In": "They'd shown it where to dig, and they'd told it to keep going until they shouted. They went home for the day. It's dug a pit that you could lose a city in, and it's stacked up enough clay to make the world four times over. It's sure that somebody's going to be very pleased. It stops, now and then, and it listens.",
    "The Rest of the Clay": "It's what was left in the ground. It'd watched all the others go up the track in a barrow, and come back past as horses, and herons, and people. It'd got itself ready every morning. It isn't bitter. It's got a list of what it'd like to be. Lately it's been thinking that if nobody's coming, it could do the thing itself, and it only needs something to copy.",
    "Curator Yazreth, Do Not Touch": "He'd been given the job because nobody else wanted it. He's meant to show the children what they beat. He'd started to read the letters so as to get the dates right. He's got a favorite, and it's from a baker. He moves the green thing round to follow the light, and he's put in the register that it's artificial. He'd be shot.",
    "The Last Soldier, Under Glass": "He was the last one on the last wall, and he'd held it for a day and a night after there wasn't anything on the other side of him. Somebody'd thought that he'd make a good exhibit. They stopped him with his arm up. He's been about to say something for a thousand years. When the glass goes he'll think that you've come over the wall.",
    "Warden Grekka, Both Hands on the Wheel": "She'd got the gate shut by herself, and it wants four. There'd been six hundred people still on the Drag, and she'd stood and counted them past her up the steps. She'd got to five hundred and ninety-seven. She knew which three, too. She'd said that she'd give them another minute.",
    "The River, Leaning on the Door": "It's only a river. It comes down off the hills every spring, and it's got a bed, and somebody'd built a street in it. It's been leaning on that gate since the night that it came. It doesn't mind waiting. It's taken one brick out every year, and it's put them all down very neatly on the other side.",
    "Paymaster Orsine Kelt": "The Hierarch wants the anchor. He hasn't said a word about spoons. Kelt's got four hundred men to pay and nothing to pay them with, and then somebody'd opened a door and there it was. He's had the gold off the first nine chairs. He'd have had the rest by now, but the soup keeps coming back hot, and it's getting on his men's nerves.",
    "Old Bramwold, Who Laid the Table": "He's a Kharad, and he'd carried the first stone down on his back. When they'd laid the last one, everybody who'd worked on it sat down together, and there was singing. They'd said that they'd do it again in a year. He'd stayed behind to keep the candles in. They're long-lived, his people, and he's very good at waiting, and somebody's put their boots on his tablecloth.",
    "Scribe Vezhari, Who Can Read Some of It": "Lady Iskarra wants a weapon, and the walls had started to glow, so somebody had to read them. It'd taken her two years to get the first word, and it was 'Mirelle'. Then it was 'home'. She's read four thousand of them. She's told the Hand that it's a curse, and that it's very dangerous, and that nobody ought to touch it.",
    "The Harbormaster": "It's the thing that all of those halls were built round. It'd stood at the top with a light, and it'd counted them out, and it'd counted them in. When the water came up over the light it'd gone on standing there. There are nine with no mark by them. You've come in by the harbor door, and you aren't in the book, and there's only one kind of boat that isn't.",
}
