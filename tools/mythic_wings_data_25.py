"""The mythic wings of Thunvald's old road and its capital: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by
tools/mythic_wings_data.py, which says how the rows read. The maps are tools/handbuilt_mythic_wings_25.py, the bosses' scripts are combat/encounters/mythic_wings_25.py and the
creatures' pictures are tools/thunvald_wings_art.py."""
from tools import handbuilt_mythic_wings_25 as W
from tools.build_underforge_loot import pct

HW, HC, B, EC, BL, BF, UW = "humanoid_warrior", "humanoid_caster", "elemental_bruiser", "elemental_caster", "beast_large", "beast_fast", "undead_warrior"
LANE, GRAVE, TABLE = W.FLOORS
BOSSES = {
    "The One Who Knocks": (UW, "tw_knocker", None, "frost", ("Knuckles", "Knocks Again", "Tries the Latch", "Calls Through the Keyhole", "Leans on the Door", "Counts to Ten", "Somebody's In"), True, 2.8),
    "The Door That's Never Been Opened": (B, "tw_door", None, "shadow", ("Iron Ring", "Swings the Wrong Way", "Goes Dark in the Window", "Creaks", "Doesn't Know You", "Hinges Give", "They Can Hear You"), True, 3.2),
    "The Dog Who Dug It": (BF, "tw_grave_dog", None, "physical", ("Good Strong Paws", "Earth in Your Eyes", "Has You by the Boot", "Digs Another", "Shakes Himself", "Looks Up at You", "He Was a Good Dog"), True, 2.6),
    "The First One They Ever Put In": (UW, "tw_first_in", None, "nature", ("Hand Full of Flowers", "Sits Up", "Asks What Year It Is", "Turns Over", "Pulls the Grass Up to His Chin", "Wants to Know Who Won", "He'd Only Lain Down"), True, 3.2),
    "The Hound Who's Had All of Them": (BL, "tw_bone_hound", None, "physical", ("Cracks It Open", "Growls Round a Bone", "Under the Chair", "Begs", "Goes for the Marrow", "Turns Round Three Times", "There's a Bit Left on You"), True, 2.8),
    "What's Been Holding On to Their Ankles": (BL, "tw_ankles", None, "shadow", ("Cold Fingers", "Tightens Up", "Under the Hem", "Pulls Your Bootlace", "Pinch in the Dark", "Drums on the Floorboards", "Nobody Ever Looks Down Here"), True, 3.2),
}
TRASH_ROWS = {
    W.T0A: (HC, "tw_window", (LANE,), "Waves You Away", "shadow", "Draws the Curtains", "debuff"),
    W.T0B: (BF, "tw_stray", (LANE,), "Snaps at Your Heel", "physical", "Wants to Come In Too", "bleed"),
    W.T0C: (EC, "tw_step_cold", (LANE,), "Gets In at the Collar", "frost", "Stamps Its Feet", "dot"),
    W.T1A: (UW, "tw_bearer", (GRAVE,), "Lowers You Gently", "physical", "All Together, Now", "stun"),
    W.T1B: (B, "tw_ringstone", (GRAVE,), "Leans", "physical", "Leans a Bit Farther", "debuff"),
    W.T1C: (BF, "tw_first_owl", (GRAVE,), "Without a Sound", "physical", "Asks You Who", "bleed"),
    W.T2A: (BL, "tw_drumstick", (TABLE,), "Rolls Over You", "physical", "Still Hot", "dot"),
    W.T2B: (HW, "tw_boot", (TABLE,), "Taps", "physical", "Comes Down on the Beat", "stun"),
    W.T2C: (BF, "tw_napkin_rat", (TABLE,), "Tucks In", "physical", "Has the Crackling Off You", "bleed"),
}
A, P = "armor", "weapon"
LOOT = {
    "The One Who Knocks": [("Knuckle-Duster of the Tenth House", "main_hand", P, "fist_weapon", "agility"), ("Mittens Worn Through at the Knuckle", "hands", A, "cloth", "shadow"), ("Boots With Snow Down Them", "feet", A, "leather", "healer"), ("Collar Turned Up", "shoulder", A, "plate", "strength_hit")],
    "The Door That's Never Been Opened": [("Door-Bar of the Last House", "main_hand", P, "mace_2h", "strength_crit"), ("Iron Latch-Plate", "off_hand", P, "shield", "vanguard"), ("Cloak Off Their Coat-Hook", "back", A, None, "caster_crit"), ("Helm With One Lit Window", "head", A, "mail", "mail_caster")],
    "The Dog Who Dug It": [("Collar With the Name Worn Off", "neck", A, None, "agility"), ("Legguards With Mud to the Knee", "legs", A, "mail", "hunter"), ("Gloves for Digging", "hands", A, "leather", "bear"), ("Girdle He'd Have Buried", "waist", A, "cloth", "fire")],
    "The First One They Ever Put In": [("Spear He Took In With Him", "main_hand", P, "polearm", "strength_haste"), ("Robe Gone Blue With Flowers", "chest", A, "cloth", "spirit_healer"), ("Ring of Plaited Grass", "ring", A, None, "haste_caster"), ("Bracers Nobody's Seen Before", "wrist", A, "plate", "tank")],
    "The Hound Who's Had All of Them": [("Marrowbone, Cracked", "main_hand", P, "mace_1h", "strength_haste"), ("Shoulderguards With Toothmarks", "shoulder", A, "leather", "rogue_crit"), ("Belt of Dropped Rinds", "waist", A, "mail", "tide_healer"), ("Slippers He Never Got Round To", "feet", A, "cloth", "arcane_crit")],
    "What's Been Holding On to Their Ankles": [("Hook for a Giant's Bootlace", "main_hand", P, "dagger", "rogue_crit"), ("Greaves With Finger-Marks", "feet", A, "plate", "bulwark"), ("Hauberk From Under the Hem", "chest", A, "mail", "storm"), ("Wristwraps That Pull", "wrist", A, "cloth", "holy")],
}
TRINKETS = {
    "The Door That's Never Been Opened": ("Key to the Last House", "t_dodge", "It fits. You've turned it, and you've heard the bolts go back, and you've not gone in.",
        pct("on_damage_taken", 12, 5, "my25_key", "Bolted Behind You", 4, {"armor_pct": 14}, "When you're struck you have a 12% chance to have the door shut on it: 14% more armor for 4 turns. Can't happen again for 5 turns.")),
    "The First One They Ever Put In": ("Dog's First Bone", "a_crit", "He buried it here before he buried anybody. He'd be pleased if you threw it.",
        pct("on_crit", 16, 4, "my25_bone", "Good Boy", 3, {"attack_power": 270}, "Your critical strikes have a 16% chance to grant 270 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "What's Been Holding On to Their Ankles": ("Somebody's Left Bootlace", "s_big", "It's nine feet long, and it's still tied. Every so often there's a tug on it.",
        pct("on_weapon_swing", 12, 5, "my25_lace", "Up You Get", 4, {"attack_power": 156, "haste": 47}, "Your attacks have a 12% chance to grant 156 Attack Power and 4% more haste for 4 turns. Can't happen again for 5 turns.")),
}
LORE = {
    LANE: "There's a law up here that you open to anybody who knocks. They're proud of it, and they've got a right to be, because in four hundred years there were only ten doors in the lane that ever stayed shut. The Hunt keeps count of that kind of thing. It's put the ten of them together, in here, and it's left the lamps on, so that anybody can see how warm it was.",
    GRAVE: "They'll tell you that the barrow was built for the kings. It was built because there was already somebody here. There's a dip in the grass, and a ring of stones that nobody's cut, and it's older than the word for king. All the rest of them wanted to be near him. Not one of them ever asked who he was.",
    TABLE: "They sat down to eat eight hundred and twelve years ago, and they've not been able to get up. The Kharad put it down to the oath, and there's a good deal in that. But one of the servers was after a spoon, once, and she got down on her knees and had a look. She came up very quickly. She said that it wasn't only the oath.",
}
BOSS_LORE = {
    "The One Who Knocks": "He'd walked a long way, and he knocked ten times. He was very cold by the fifth. You can hear that it's the same knock at every door, three and then one, the way that you'd do it if you knew them. He doesn't want to hurt anybody. He's only forgotten that there's any other way of getting a door to move.",
    "The Door That's Never Been Opened": "There were people in there. They'd heard him, and they'd all stopped talking, and somebody had put a hand over the baby's mouth. He went away in the end. They told each other that it must've been the wind. The door knew that it wasn't, and it's been a door with that behind it ever since.",
    "The Dog Who Dug It": "He'd lain down on the grass, and he hadn't got up, and it was going to snow. There wasn't anybody else there. So the dog did what he knew how to do with something that mattered. It took him all night. He's been keeping the hole tidy for six thousand years, and he's never been told that he can stop.",
    "The First One They Ever Put In": "Nobody'd ever died here before. He was the first who did it where anybody could find him, and they stood about, and they didn't know what to do. Somebody put a flower on him. You can laugh at that, but everything else came after it: the stones, and the songs, and the kings. He slept through all of it. He's a bit put out that nobody's woken him.",
    "The Hound Who's Had All of Them": "He was a puppy when they sat down. He's had every bone that's come off that table since, and the boar grows back, and so there's another one tomorrow. He's the size of a barn. He's the only one in the whole hall who's thoroughly enjoyed it, and he'd take it very badly if you went and let them all go home.",
    "What's Been Holding On to Their Ankles": "It came in under the table to get warm, on the first night. It was small then, and it was frightened of the noise, and it got hold of the nearest thing. It's had a lot of ankles to hold on to since. It doesn't know that it's the reason. It thinks that they're all staying because they like the company.",
}
