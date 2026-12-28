"""The eight mythic wings: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/build_mythic.py. The
maps are tools/handbuilt_mythic_wings.py and the bosses' scripts combat/encounters/mythic_wings.py. The rows read as tools/caverns_deeps_data.py's do.
"""
from tools import handbuilt_mythic_wings as D
from tools.build_underforge_loot import hot, pct, proc

W, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
BOSSES = {
    "Old Scald, Who Kept It Warm": (B, "hz_mar_boss_stonefed", None, "fire", ("Hot Knuckle", "Ladle of Lava", "Bellows Breath", "Spits Cinders", "Tops It Up", "Held Under the Surface", "It's Gone Cold in Here"), True, 2.8),
    "What Was Asleep on the Bottom": (B, "hb_firstborn_ember", None, "fire", ("Heavy Arm", "Rolls Over", "Knee the Size of You", "Shakes Off the Crust", "Stretches", "Picks You Up to Look", "Wants to Go Back to Sleep"), True, 2.8),
    "The Stag Naralex Dreamed": (BL, "md_dreamt_stag", None, "nature", ('Antlers', 'Hooves', 'Runs You Down', 'Shakes Off the Dew', 'Bellows', 'Stands Over the Sleepers', "It's Got His Eyes"), True, 2.5),
    "The Dream With Nobody In It": (C, "md_boss_moondream", None, "arcane", ("Soft Hand", "Where You Left Your Keys", "Falling, Suddenly", "The Stairs Go On", "Everybody You Know Is Here", "Can't Run", "Don't Wake Up"), True, 2.8),
    "The Cellarman, Who Only Sniffs": (W, "strat_boss_magistrate", None, "shadow", ("Corkscrew", "Swirl", "Bottle Over the Head", "Uncorks a Good One", "The Whole Bottom Shelf", "Notes of Iron", "He's Had a Drop"), True, 2.4),
    "The Thirteenth Guest": (BL, "rl_hollowmother", None, "physical", ("Fish Knife", "Other Fish Knife", "Main Course", "Clears the Table", "Howls for the Bill", "Napkin Round Your Neck", "Hasn't Eaten Since the Funeral"), True, 3.2),
    "The Last of the Tide": (B, "dm_boss_hydrospawn", None, "frost", ("Slap", "Undertow", "Shoulder of Water", "Spray", "High Water", "Up Your Nose", "Can't Hold It Much Longer"), True, 2.8),
    "The One Holding Its Breath": (BL, "sun_deepwater_lurker", None, "frost", ("Cheek", "Coil", "Long Look", "Bubbles", "Lets a Little Out", "Wrapped Round Twice", "Going Purple"), True, 2.8),
    "Miss Ondine Fell, the Late Desk": (C, "scholo_boss_ghost_lady", None, "arcane", ("Date Stamp", "Ruler", "Shut on Your Fingers", "Loose Index Cards", "Everybody Out", "Sent to the Back", "It's Past Closing"), True, 2.8),
    "The Longest Overdue": (W, "scholo_boss_librarian", None, "arcane", ("Hardback", "Second Volume", "The Collected Works", "Drops the Lot", "Reads Aloud", "Pressed Flat Between Them", "He's Nearly at the End"), True, 2.6),
    "The Father Who Heard It All": (C, "na_iron_confessor", None, "shadow", ("Iron Rosary", "Little Door Slides Open", "Go On", "Speaks Up", "Tells Everybody", "Knelt On", "He Can't Keep It In"), True, 2.8),
    "Everything You Ever Said in There": (C, "vh_boss_tomb_choir", None, "shadow", ("Your Own Voice", "Somebody Else's Voice", "The Thing You Did", "All at Once", "Louder", "Said Right in Your Ear", "It Was Never a Secret"), True, 3.2),
    "The Warden of an Empty Room": (W, "kh_waking_guardian", None, "holy", ("Ring of Keys", "Elbow", "Stand Against the Wall", "Every Lamp on You", "Lockdown", "Hand on Your Collar", "Somebody's Got to Be in There"), True, 2.8),
    "The Escapee, Back for Its Blanket": (BL, "cv_moth_bear", None, "physical", ("Paw", "Other Paw", "Hugs Too Hard", "Moths", "Turns the Room Over", "Slept On", "It Was Right Here"), True, 3.2),
    "The Hauler That Let Go": (B, "sb_hauler_construct", None, "physical", ("Hook", "Loose Chain", "Swings the Load", "Rivets, Upward", "Drops the Ceiling on You", "Clamped", "It's Only Ever Dropped One"), True, 2.8),
    "Inspector Vauss, Still Falling": (C, "tw_boss_coyle", None, "arcane", ("Clipboard", "Boot, On the Way Past", "Heavier Than He Looks", "Paperwork", "Terminal Speed", "Grabs Your Ankle", "Three Years Down, One to Go"), True, 3.2),
}
L, WK, CE, DY, RE, CO, EC, UP = D.FIRST
from tools import mythic_wings_data_2 as DD2  # noqa: E402  (the second eight)
from tools import mythic_wings_data_3 as DD3  # noqa: E402  (and the third)
from tools import mythic_wings_data_4 as DD4  # noqa: E402  (and the fourth)
from tools import mythic_wings_data_5 as DD5  # noqa: E402  (and the fifth)
from tools import mythic_wings_data_6 as DD6  # noqa: E402  (and the sixth)
from tools import mythic_wings_data_7 as DD7  # noqa: E402  (and the seventh)
from tools import mythic_wings_data_8 as DD8  # noqa: E402  (and the eighth)
from tools import mythic_wings_data_9 as DD9  # noqa: E402  (and the ninth)
from tools import mythic_wings_data_10 as DD10  # noqa: E402  (and the tenth)
from tools import mythic_wings_data_11 as DD11  # noqa: E402  (and the eleventh)
from tools import mythic_wings_data_12 as DD12  # noqa: E402  (and the twelfth)
from tools import mythic_wings_data_13 as DD13  # noqa: E402  (and the thirteenth)
from tools import mythic_wings_data_14 as DD14  # noqa: E402  (and the Old Light's)
from tools import mythic_wings_data_15 as DD15  # noqa: E402  (and Wendway's)
from tools import mythic_wings_data_16 as DD16  # noqa: E402  (and the Vat House's)
from tools import mythic_wings_data_17 as DD17  # noqa: E402  (and Full Fathom Five's)
from tools import mythic_wings_data_18 as DD18  # noqa: E402  (and the Crown's)
from tools import mythic_wings_data_19 as DD19  # noqa: E402  (and Evensong's)
from tools import mythic_wings_data_20 as DD20  # noqa: E402  (and the Long Bone's)
from tools import mythic_wings_data_21 as DD21  # noqa: E402  (and the Well of Embers')
from tools import mythic_wings_data_22 as DD22  # noqa: E402  (and the Warmworks')
from tools import mythic_wings_data_23 as DD23  # noqa: E402  (and the Long Evening's)
from tools import mythic_wings_data_24 as DD24  # noqa: E402  (and Thunvald's, the sea road and the farm road)
from tools import mythic_wings_data_25 as DD25  # noqa: E402  (and the old road and the capital's)
from tools import mythic_wings_data_26 as DD26  # noqa: E402  (and the five behind the North Door)
from tools import mythic_wings_data_27 as DD27  # noqa: E402  (and the four far countries')
from tools import mythic_wings_data_28 as DD28  # noqa: E402  (and the far north's)
BOSSES.update(DD2.BOSSES)
BOSSES.update(DD3.BOSSES)
BOSSES.update(DD4.BOSSES)
BOSSES.update(DD5.BOSSES)
BOSSES.update(DD6.BOSSES)
BOSSES.update(DD7.BOSSES)
BOSSES.update(DD8.BOSSES)
BOSSES.update(DD9.BOSSES)
BOSSES.update(DD10.BOSSES)
BOSSES.update(DD11.BOSSES)
BOSSES.update(DD12.BOSSES)
BOSSES.update(DD13.BOSSES)
BOSSES.update(DD14.BOSSES)
BOSSES.update(DD15.BOSSES)
BOSSES.update(DD16.BOSSES)
BOSSES.update(DD17.BOSSES)
BOSSES.update(DD18.BOSSES)
BOSSES.update(DD19.BOSSES)
BOSSES.update(DD20.BOSSES)
BOSSES.update(DD21.BOSSES)
BOSSES.update(DD22.BOSSES)
BOSSES.update(DD23.BOSSES)
BOSSES.update(DD24.BOSSES)
for _dd in (DD25, DD26, DD27, DD28):
    BOSSES.update(_dd.BOSSES)
TRASH_ROWS = {
    "Crust-Walker": (B, "sg_slag_crawler", (L,), "Hot Claw", "fire", "Cracks Open", "dot"),
    "Bathwater Cinder": (B, "elemental_fire_3", (L,), "Lukewarm Slap", "fire", "Flares Up", "debuff"),
    "Trogg With a Bucket": (W, "trogg", (L,), "Bucket, Swung", "physical", "Bucket, Emptied", "stun"),
    "Sleepwalker, Long Lost": (HR, "md_sleepwalker_b", (WK,), "Briefcase", "physical", "Pushes Past", "stun"),
    "Doe With No Shadow": (BL, "md_dreamt_stag", (WK,), "Antler", "nature", "Looks Right Through You", "debuff"),
    "Drowse-Moth": (BF, "sk_sky_moth", (WK,), "Soft Wing", "nature", "Drowsy Dust", "dot"),
    "Ram That Isn't Real": (BL, "sk_cloud_sheep", (WK,), "Bump", "physical", "Doesn't Look Where It's Jumping", "stun"),
    "Dinner Guest, Seated": (W, "worgen_1", (CE,), "Fork", "physical", "Reaches Across", "bleed"),
    "Worg From Under the Table": (BF, "worg_5", (CE,), "Ankle Bite", "physical", "Begs, Horribly", "bleed"),
    "Shade With the Good Bottle": (UC, "dw_spectral_servant", (CE,), "Topped Up", "shadow", "More, Sir?", "heal"),
    "Spilled Vintage": (B, "wt_sap_ooze", (CE,), "Stains", "nature", "Goes Off", "dot"),
    "Stranded Naga": (W, "fe_naga_guardian", (DY,), "Dry Spear", "physical", "Thrashes About", "bleed"),
    "Sentinel Who Didn't Notice": (UW, "md_drowned_sentinel", (DY,), "Slow Glaive", "frost", "Moves as if It's Underwater", "debuff"),
    "Puddle Crab": (BF, "crab_giant_2", (DY,), "Pinch", "physical", "Sideways at Everybody", "bleed"),
    "Leftover Water": (B, "elemental_water", (DY,), "Splash", "frost", "Runs Together", "heal"),
    "Unreturned Volumes": (C, "cs_bookswarm", (RE,), "Paper Cut", "arcane", "Riffles", "dot"),
    "Fine Collector": (B, "cs_page_golem", (RE,), "Two Copper a Day", "physical", "Compound Interest", "debuff"),
    "Reader at the Back of the Queue": (UC, "az_ghost_arcanist", (RE,), "Tut", "arcane", "Pushes In", "dot"),
    "Shushing Sentinel": (W, "cs_archive_sentinel", (RE,), "Rolled-Up Notice", "physical", "Shhh", "stun"),
    "Penitent With a Lamp": (UC, "na_choir_lantern_bearer", (CO,), "Hot Oil", "fire", "Holds It Up to Your Face", "dot"),
    "Small Lie": (BF, "cs_hollow_shade", (CO,), "Nip", "shadow", "I Never", "debuff"),
    "Large Lie": (B, "cs_ruin_shade", (CO,), "Sits on Your Chest", "shadow", "It Gets Bigger", "stun"),
    "The Father's Clerk": (C, "scarlet_priest", (CO,), "Pen Nib", "holy", "Reads It Back", "heal"),
    "Sentinel Facing In": (W, "kh_sentinel_construct", (EC,), "Shoulder", "physical", "Turns Round", "stun"),
    "Keeper of the Spare Key": (W, "kh_temple_guardian", (EC,), "Heavy Key", "physical", "Locks Something", "buff"),
    "Lamp That Looks Inward": (C, "cs_lens_warden", (EC,), "Glare", "holy", "Picks You Out", "dot"),
    "Headcount Drone": (HR, "ug_sorting_drone", (EC,), "Prod", "arcane", "One Too Many", "debuff"),
    "Drone, Wrong Way Up": (HR, "ae_repair_drone", (UP,), "Rivet Gun", "physical", "Fixes You to the Floor", "stun"),
    "Dropped Construct": (B, "ae_broken_construct", (UP,), "Loose Arm", "physical", "Bits Come Off", "bleed"),
    "Falling Stock": (B, "sc_fallen_anchor_stone", (UP,), "Corner", "physical", "Lands", "stun"),
    "Loose Gear": (HR, "wt_gear_drone", (UP,), "Teeth", "physical", "Spins Off", "bleed"),
}
TRASH_ROWS.update(DD2.TRASH_ROWS)
TRASH_ROWS.update(DD3.TRASH_ROWS)
TRASH_ROWS.update(DD4.TRASH_ROWS)
TRASH_ROWS.update(DD5.TRASH_ROWS)
TRASH_ROWS.update(DD6.TRASH_ROWS)
TRASH_ROWS.update(DD7.TRASH_ROWS)
TRASH_ROWS.update(DD8.TRASH_ROWS)
TRASH_ROWS.update(DD9.TRASH_ROWS)
TRASH_ROWS.update(DD10.TRASH_ROWS)
TRASH_ROWS.update(DD11.TRASH_ROWS)
TRASH_ROWS.update(DD12.TRASH_ROWS)
TRASH_ROWS.update(DD13.TRASH_ROWS)
TRASH_ROWS.update(DD14.TRASH_ROWS)
TRASH_ROWS.update(DD15.TRASH_ROWS)
TRASH_ROWS.update(DD16.TRASH_ROWS)
TRASH_ROWS.update(DD17.TRASH_ROWS)
TRASH_ROWS.update(DD18.TRASH_ROWS)
TRASH_ROWS.update(DD19.TRASH_ROWS)
TRASH_ROWS.update(DD20.TRASH_ROWS)
TRASH_ROWS.update(DD21.TRASH_ROWS)
TRASH_ROWS.update(DD22.TRASH_ROWS)
TRASH_ROWS.update(DD23.TRASH_ROWS)
TRASH_ROWS.update(DD24.TRASH_ROWS)
for _dd in (DD25, DD26, DD27, DD28):
    TRASH_ROWS.update(_dd.TRASH_ROWS)
TRASH = {f: {n: (r[0], r[1]) for n, r in TRASH_ROWS.items() if f in r[2]} for f in D.FLOORS}
TRASH_KITS = {n: (r[3], r[4], r[5], r[6]) for n, r in TRASH_ROWS.items()}
TRASH_ART, SUMMONS = {}, {}
ORDER = {f: [b[2] for b in D.PLANS[f]["bosses"]] for f in D.FLOORS}
#: every one of a wing's bosses drops epics
FINALS = {f"{f} {i}": b for f in D.FLOORS for i, b in enumerate(ORDER[f])}

A, P = "armor", "weapon"
LOOT = {
    "Old Scald, Who Kept It Warm": [("Lake-Skimmer's Long Ladle", "main_hand", P, "mace_2h", "strength_crit"), ("Gloves for Testing the Water", "hands", A, "cloth", "fire"), ("Tidemark Girdle", "waist", A, "plate", "tank_any"), ("Warm Side of the Rock", "back", A, None, "healer")],
    "What Was Asleep on the Bottom": [("Crust It Slept Under", "chest", A, "plate", "bulwark"), ("Molten Pillow", "off_hand", P, "tome", "fire"), ("The Lake's Own Plug", "main_hand", P, "fist_weapon", "agility"), ("Striders for a Dry Lake", "feet", A, "mail", "hunter_crit")],
    "The Stag Naralex Dreamed": [("Mantle of Dream-Moss", "shoulder", A, "cloth", "high_healer"), ("Hooves That Left No Print", "feet", A, "leather", "agility"), ("Bell From Another Morning", "neck", A, None, "spirit_caster"), ("Antler-Topped Crook", "main_hand", P, "staff", "wildheart")],
    "The Dream With Nobody In It": [("Hood of Someone Else's Dream", "head", A, "cloth", "arcane_crit"), ("The Coat You Were Wearing", "chest", A, "leather", "healer"), ("Key You Couldn't Find", "main_hand", P, "dagger", "caster_crit"), ("Ring From the Good Dream", "ring", A, None, "tank_any")],
    "The Cellarman, Who Only Sniffs": [("Corkscrew of the Good Cellar", "main_hand", P, "dagger", "rogue_crit"), ("Cellarman's Leather Apron", "waist", A, "leather", "bear"), ("Sleeves Rolled to the Elbow", "wrist", A, "cloth", "shadow"), ("Cobwebbed Vintage Greaves", "legs", A, "plate", "strength_hit")],
    "The Thirteenth Guest": [("Chair at the Head of the Table", "off_hand", P, "shield", "tank_weapon"), ("Carving Knife for Thirteen", "main_hand", P, "sword_1h", "strength_haste"), ("Pelt of the Uninvited", "shoulder", A, "leather", "assassin"), ("Napkin Ring, Bitten", "ring", A, None, "agility")],
    "The Last of the Tide": [("Hauberk of the Held-Back Sea", "chest", A, "mail", "tide_healer"), ("Brine-Heavy Treads", "feet", A, "plate", "crusader"), ("A Good Handful of Sea", "off_hand", P, "tome", "healer"), ("Low-Water Bracers", "wrist", A, "leather", "assassin")],
    "The One Holding Its Breath": [("Lungfish-Scale Leggings", "legs", A, "mail", "tide_healer"), ("Longbow Strung With Gill", "ranged", P, "bow", "hunter_precise"), ("Collar of the Last Bubble", "neck", A, None, "haste_caster"), ("Helm From the Bottom of the Well", "head", A, "plate", "plate_healer")],
    "Miss Ondine Fell, the Late Desk": [("Miss Fell's Date Stamp", "main_hand", P, "mace_1h", "caster_crit"), ("Spectacles on a Chain", "neck", A, None, "caster_crit"), ("Cardigan of the Late Desk", "chest", A, "cloth", "spirit_caster"), ("Quiet Shoes", "feet", A, "leather", "rogue_crit")],
    "The Longest Overdue": [("Nine Hundred Years of Fines", "waist", A, "mail", "hunter_precise"), ("The Book Itself", "off_hand", P, "tome", "precise_caster"), ("Straps for Forty Volumes", "shoulder", A, "plate", "crusader_crit"), ("Bookend With a Blade In It", "main_hand", P, "sword_2h", "strength_crit")],
    "The Father Who Heard It All": [("Grille From the Little Window", "off_hand", P, "shield", "shield_tank"), ("Stole With Everything On It", "shoulder", A, "cloth", "shadow"), ("Iron Rosary of the Father", "wrist", A, "plate", "strength"), ("Listening-Side Hood", "head", A, "leather", "assassin")],
    "Everything You Ever Said in There": [("Tongue-Tied Wand", "ranged", P, "wand", "shadow"), ("Gag of the Kept Secret", "head", A, "mail", "tide_healer"), ("The Weight Off Your Chest", "chest", A, "plate", "strength_haste"), ("Whispering Handwraps", "hands", A, "leather", "feral")],
    "The Warden of an Empty Room": [("Warden's Ring of No Keys", "ring", A, None, "strength_hit"), ("Halberd of the Night Watch", "main_hand", P, "polearm", "agility"), ("Shoulders That Turned Round", "shoulder", A, "mail", "hunter_crit"), ("Duty Roster, One Name", "off_hand", P, "tome", "high_healer")],
    "The Escapee, Back for Its Blanket": [("The Blanket Itself", "back", A, None, "tank_any"), ("Mittens the Size of Shields", "hands", A, "plate", "shield_tank"), ("Leggings Slept In for an Age", "legs", A, "leather", "bear"), ("Cot-Leg Cudgel", "main_hand", P, "mace_1h", "agility")],
    "The Hauler That Let Go": [("Crane-Hook Cleaver", "main_hand", P, "axe_1h", "strength_hit"), ("Dropped-Load Legguards", "legs", A, "mail", "mail_caster"), ("Safety Harness, Unclipped", "waist", A, "cloth", "haste_caster"), ("Pads for Landing On", "shoulder", A, "leather", "healer")],
    "Inspector Vauss, Still Falling": [("Hard Hat, Upside Down", "head", A, "plate", "strength_crit"), ("Inspector's Flapping Trousers", "legs", A, "cloth", "frost"), ("Clipboard of the Long Drop", "off_hand", P, "shield", "plate_healer"), ("The Quick Way Down", "main_hand", P, "axe_2h", "bruiser")],
}
#: one more each on the eight last bosses
TRINKETS = {
    "What Was Asleep on the Bottom": ("Warm Pebble From the Bottom", "t_health", "It's been in the lake for longer than there's been a mountain round it.",
                                      pct("on_damage_taken", 12, 5, "my_warm_pebble", "Still Warm", 4, {"armor_pct": 13}, "When you're struck you have a 12% chance to warm up: 13% more armour for 4 turns. Can't happen again for 5 turns.")),
    "The Dream With Nobody In It": ("Yourself, Asleep", "c_haste", "It's a tiny painting. It's breathing.",
                                    proc("on_damage_cast", 13, 5, "Your damaging spells have a 13% chance to come true twice: up to 2 other enemies take 42% as much Arcane damage. Can't happen again for 5 turns.", splash_damage={"pct": 0.42, "school": "arcane", "max_targets": 2})),
    "The Thirteenth Guest": ("Howl, Corked", "a_crithaste", "The label says, 'Do Not Open Indoors.'",
                             pct("on_weapon_swing", 12, 5, "my_corked_howl", "Uncorked", 4, {"attack_power": 200, "haste": 55}, "Your attacks have a 12% chance to pull the cork: 200 Attack Power and 5.5% more haste for 4 turns. Can't happen again for 5 turns.")),
    "The One Holding Its Breath": ("One Good Breath", "w_haste", "You can feel it pushing at the stopper.",
                                   hot("on_heal_cast", 16, 5, "my_good_breath", "One Good Breath", 5, 1.85, "Your heals have a 16% chance to give the ally One Good Breath, healing them again over 5 turns. Can't happen again for 5 turns.")),
    "The Longest Overdue": ("Bookmark Between the Last Two Pages", "c_crithaste", "He never found out how it ended.",
                            pct("on_damage_cast", 14, 5, "my_last_page", "Turns the Page", 4, {"spell_power": 125}, "Your damaging spells have a 14% chance to turn the page: 125 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "Everything You Ever Said in There": ("What You Didn't Say", "c_big", "It's a small, heavy box. You know what's in it.",
                                          pct("on_crit", 16, 4, "my_unsaid", "Get It Off Your Chest", 3, {"spell_power": 150}, "Your critical strikes have a 16% chance to let it out: 150 Spell Power for 3 turns. Can't happen again for 4 turns.")),
    "The Escapee, Back for Its Blanket": ("Moth-Eaten Corner", "bear", "It's the best bit of the blanket. It let you have it.",
                                          pct("on_damage_taken", 12, 5, "my_blanket", "Tucked In", 4, {"dodge_rating": 90}, "When you're struck you have a 12% chance to be Tucked In: 90 more Dodge Rating for 4 turns. Can't happen again for 5 turns.")),
    "Inspector Vauss, Still Falling": ("Incident Report", "s_crithit", "It's three years long, and most of it's just the word 'aaah'.",
                                       pct("on_crit", 16, 4, "my_incident", "Reported", 3, {"attack_power": 275}, "Your critical strikes have a 16% chance to file a report: 275 Attack Power for 3 turns. Can't happen again for 4 turns.")),
}

LORE = {
    L: "There's always been a lake of fire under Orgrimmar. One night it went down, a hand's width at a time, and it left a ring on the rock for every hour. The troggs were delighted. Then they found "
       "out what had been lying on the bottom of it.",
    WK: "Naralex wasn't the first druid to lie down in these caves, and he had the sense to post a guard. There'd been a whole circle of them, before him, who hadn't. They wanted to see a morning with nobody's war in it. It's still going on. They've been asleep for so long that it'd kill them to be woken.",
    CE: "Arugal kept a good cellar. He didn't care for wine. Every time that somebody was changed he had the first howl drawn off and corked, with the name and the year, and he was very proud of how they were "
        "coming on.",
    DY: "The sea's been in this temple for ten thousand years. It isn't now. It's been pulled back from five aisles and a well, and it's stood up at the far end, shaking. Something's breathed in, and it can't "
        "do that for ever.",
    RE: "The Athenaeum's never written off a book. If you don't bring it back they send somebody, and if you've died they send somebody anyway. The Late Desk's behind the shelves, where the ordinary readers don't "
        "have to see it.",
    CO: "There's a small room in the cathedral where you could say what you'd done, and then you'd feel better. Nobody ever asked where it went. There's a pipe under the seat.",
    EC: "The Titans built a prison under Uldaman for one prisoner. There's a ring of guards round it, and none of them's looked at anything else since. The door's open and the cell's empty. Nobody's wanted to be "
        "the one to say so.",
    UP: "Everything in the Gravity Foundry's been dropped at some time, and some of it fell the wrong way. It's all still up there. The Ascendancy sent an inspector to have a look at it, three years ago.",
}
BOSS_LORE = {
    "Old Scald, Who Kept It Warm": "Somebody's got to stoke a lake. He's done it by hand since before there were orcs, and he had it just how the sleeper liked it. Then the troggs pulled the plug out to see what it did. He's not "
                                   "angry. He's very, very worried.",
    "What Was Asleep on the Bottom": "It lay down on the bottom of the lake when the world was hot all over, and it pulled the fire up over its head. It's never done anybody any harm. It's just had its covers taken off, though, and it's "
                                     "looking for whoever did it.",
    "The Stag Naralex Dreamed": "He dreamed it to look after the others, and he made it out of the best of what he could remember. Then his own dream went wrong, and it felt it go. It's got his eyes. It's still guarding them, and it's guarding them from everybody.",
    "The Dream With Nobody In It": "One of them died in the middle of it, and the dream went on without her. It's got a house in it, and a summer, and somebody calling from the kitchen. It only needs a person. It'll be so good to you if you'll stay.",
    "The Cellarman, Who Only Sniffs": "He was told never to drink the stock, and he never has. He pulls the cork, and he has a sniff, and he writes it down. He's been doing it for eleven years. He's got hair on the backs of his hands "
                                      "now, and he's put that down as well.",
    "The Thirteenth Guest": "Arugal had twelve to dinner the night that he changed them. The thirteenth place was for his son. Nobody was sitting there when the lights went out, and somebody was when they came back on, and she's "
                            "never told them who she is.",
    "The Last of the Tide": "When the sea was pulled out of here one wave didn't make it to the door. It's all on its own, and it's going down a bit every day, and it's been throwing itself at the wall to get to the rest.",
    "The One Holding Its Breath": "It lives at the bottom of the well, and it breathes once in an age. It's in the middle of one. The whole sea's come in with it. When it's done it'll have to let go, and it knows what's upstairs, so it's "
                                  "been trying very hard not to.",
    "Miss Ondine Fell, the Late Desk": "She died at the desk, and nobody'd filled in the form to replace her. She's perfectly fair. It's two copper a day, and she doesn't take the date that you died on as an excuse.",
    "The Longest Overdue": "He took out forty volumes nine hundred years ago, and he's on the last one. He's read it slowly, because he knows what'll happen when he gets to the end. He's got two pages left. You're putting him off.",
    "The Father Who Heard It All": "For thirty years he sat on the other side of the little window, and he never told a soul. It was all supposed to go through him. It turns out that some of it stuck, and he's so full now that it comes out "
                                   "of him when he moves.",
    "Everything You Ever Said in There": "It's every sin that anybody ever got rid of. They all ran down to the same place and grew together, and there's nobody in there but voices. It knows yours. You've never been in that box in your "
                                         "life, and it knows yours.",
    "The Warden of an Empty Room": "It walked round one morning and the cell was empty. It thought about that for four hundred years. Then it wrote 'Present' in the book, as it had every other day, and it's done that ever since. "
                                   "And now here you are, and there's a bed free.",
    "The Escapee, Back for Its Blanket": "It got out, and it got clean away. It had the whole world to go to, and it couldn't sleep. It'd had that blanket since it was small. So it dug all the way back in, and it's going "
                                         "to be out of here again in a minute, as soon as somebody gets off the corner.",
    "The Hauler That Let Go": "It moved stock for the foundry for sixty years and it only dropped one load. The load went up. The hauler watched it go, and it couldn't bear it, so it unclipped itself and went after it.",
    "Inspector Vauss, Still Falling": "He leaned through the hatch to see how far it went. He's been falling for three years, and he comes past every couple of minutes. He's kept very good notes. He's stopped asking for help, and "
                                      "lately he's started to aim.",
}
for _mine, _theirs in ((LOOT, DD2.LOOT), (TRINKETS, DD2.TRINKETS), (LORE, DD2.LORE), (BOSS_LORE, DD2.BOSS_LORE), (LOOT, DD3.LOOT), (TRINKETS, DD3.TRINKETS), (LORE, DD3.LORE), (BOSS_LORE, DD3.BOSS_LORE),
                      (LOOT, DD4.LOOT), (TRINKETS, DD4.TRINKETS), (LORE, DD4.LORE), (BOSS_LORE, DD4.BOSS_LORE),
                      (LOOT, DD5.LOOT), (TRINKETS, DD5.TRINKETS), (LORE, DD5.LORE), (BOSS_LORE, DD5.BOSS_LORE),
                      (LOOT, DD6.LOOT), (TRINKETS, DD6.TRINKETS), (LORE, DD6.LORE), (BOSS_LORE, DD6.BOSS_LORE),
                      (LOOT, DD7.LOOT), (TRINKETS, DD7.TRINKETS), (LORE, DD7.LORE), (BOSS_LORE, DD7.BOSS_LORE),
                      (LOOT, DD8.LOOT), (TRINKETS, DD8.TRINKETS), (LORE, DD8.LORE), (BOSS_LORE, DD8.BOSS_LORE),
                      (LOOT, DD9.LOOT), (TRINKETS, DD9.TRINKETS), (LORE, DD9.LORE), (BOSS_LORE, DD9.BOSS_LORE),
                      (LOOT, DD10.LOOT), (TRINKETS, DD10.TRINKETS), (LORE, DD10.LORE), (BOSS_LORE, DD10.BOSS_LORE),
                      (LOOT, DD11.LOOT), (TRINKETS, DD11.TRINKETS), (LORE, DD11.LORE), (BOSS_LORE, DD11.BOSS_LORE),
                      (LOOT, DD12.LOOT), (TRINKETS, DD12.TRINKETS), (LORE, DD12.LORE), (BOSS_LORE, DD12.BOSS_LORE),
                      (LOOT, DD13.LOOT), (TRINKETS, DD13.TRINKETS), (LORE, DD13.LORE), (BOSS_LORE, DD13.BOSS_LORE),
                      (LOOT, DD14.LOOT), (TRINKETS, DD14.TRINKETS), (LORE, DD14.LORE), (BOSS_LORE, DD14.BOSS_LORE),
                      (LOOT, DD15.LOOT), (TRINKETS, DD15.TRINKETS), (LORE, DD15.LORE), (BOSS_LORE, DD15.BOSS_LORE),
                      (LOOT, DD16.LOOT), (TRINKETS, DD16.TRINKETS), (LORE, DD16.LORE), (BOSS_LORE, DD16.BOSS_LORE),
                      (LOOT, DD17.LOOT), (TRINKETS, DD17.TRINKETS), (LORE, DD17.LORE), (BOSS_LORE, DD17.BOSS_LORE),
                      (LOOT, DD18.LOOT), (TRINKETS, DD18.TRINKETS), (LORE, DD18.LORE), (BOSS_LORE, DD18.BOSS_LORE),
                      (LOOT, DD19.LOOT), (TRINKETS, DD19.TRINKETS), (LORE, DD19.LORE), (BOSS_LORE, DD19.BOSS_LORE),
                      (LOOT, DD20.LOOT), (TRINKETS, DD20.TRINKETS), (LORE, DD20.LORE), (BOSS_LORE, DD20.BOSS_LORE),
                      (LOOT, DD21.LOOT), (TRINKETS, DD21.TRINKETS), (LORE, DD21.LORE), (BOSS_LORE, DD21.BOSS_LORE),
                      (LOOT, DD22.LOOT), (TRINKETS, DD22.TRINKETS), (LORE, DD22.LORE), (BOSS_LORE, DD22.BOSS_LORE),
                      (LOOT, DD23.LOOT), (TRINKETS, DD23.TRINKETS), (LORE, DD23.LORE), (BOSS_LORE, DD23.BOSS_LORE),
                      (LOOT, DD24.LOOT), (TRINKETS, DD24.TRINKETS), (LORE, DD24.LORE), (BOSS_LORE, DD24.BOSS_LORE),
                      (LOOT, DD25.LOOT), (TRINKETS, DD25.TRINKETS), (LORE, DD25.LORE), (BOSS_LORE, DD25.BOSS_LORE),
                      (LOOT, DD26.LOOT), (TRINKETS, DD26.TRINKETS), (LORE, DD26.LORE), (BOSS_LORE, DD26.BOSS_LORE),
                      (LOOT, DD27.LOOT), (TRINKETS, DD27.TRINKETS), (LORE, DD27.LORE), (BOSS_LORE, DD27.BOSS_LORE),
                      (LOOT, DD28.LOOT), (TRINKETS, DD28.TRINKETS), (LORE, DD28.LORE), (BOSS_LORE, DD28.BOSS_LORE)):
    _mine.update(_theirs)
