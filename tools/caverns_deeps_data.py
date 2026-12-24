"""The Caverns of Time's five dungeons: who's in them, what they do, what they drop and what the Atlas says. Read by
tools/build_caverns_deeps.py. The maps are tools/handbuilt_caverns_deeps.py and the bosses' scripts combat/encounters/caverns_deeps.py.

BOSSES  name -> (template, picture until there's a sheet, None, school, (swing, second, heavy, spread, big area, big hit, last stand), is it an area, health)
LOOT    four pieces a boss, all item level 69: (name, slot, "armor" or "weapon", type, stat identity of tools/build_crafted_gear.py)
TRINKETS one more on each dungeon's last boss, with an effect of its own
"""
from tools import handbuilt_caverns_deeps as D
from tools.build_underforge_loot import hot, pct, proc

W, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
BOSSES = {
    # ---------------------------------------------------------------- the Makers' Yard
    "The Offcut": (B, "ug_boss_discard", None, "physical", ("Spare Elbow", "Wrong Claw", "Everything It's Got", "Bits Fly Off", "Rattles Itself to Pieces", "Hit With Somebody's Knee", "Holding Together"), True, 2.6),
    "Legs, Assorted": (BL, "cs_boss_specimen_nine", None, "physical", ("Shin", "Another Shin", "Hoof, Paw, Boot", "Stampede of One", "Falls Over Its Own Feet", "The Heavy One", "Can't Stop Dancing"), True, 2.6),
    "The Horse That Was Meant to Be a Fish": (BL, "mar_boss_rotgrip", None, "frost", ("Wet Bite", "Flipper", "Bucks and Rolls", "Pond Water", "Everybody in the Pond", "Dragged by the Sleeve", "Can't Breathe Either Way"), True, 2.6),
    "The Colour That Got Out": (B, "mar_boss_sludge_tyrant", None, "arcane", ("Smear", "Splash of Yellow", "Red, All Over You", "Running Together", "The Whole Pot Goes Over", "Painted Shut", "Brown"), True, 2.6),
    "The Kiln, Still Hot": (B, "dg_smoulderheart", None, "fire", ("Poker", "Hot Brick", "Roar From the Flue", "Sparks", "Glazed", "Held Up to the Door", "White Heat in the Bricks"), True, 2.6),
    "The Wheel": (B, "cs_boss_meridian_engine", None, "nature", ("Clip of the Rim", "Wet Slap", "Spun Out Thin", "Slip Everywhere", "Off Centre", "Thumb in the Middle", "Won't Slow Down"), True, 2.6),
    "The First Attempt": (W, "cs_boss_the_masterwork", None, "physical", ("Open Hand", "Other Open Hand", "Does What You Did", "Too Many Arms", "Tries All of It at Once", "Squeezes to See", "It Wants to Be Finished"), True, 3.0),
    # ---------------------------------------------------------------- the Hour That Stuck
    "The Kettle, Just Boiling": (B, "dg_scald_sprite", None, "fire", ("Hot Spout", "Rattling Lid", "Down the Front of You", "Steam", "Boiled Dry", "Handle, Without a Cloth", "It's Been Ready for Ages"), True, 2.6),
    "Wren Adley, Who's Only Just Started": (HR, "dg_keeper_who_stayed", None, "physical", ("Mop", "Bucket", "Boathook", "Broken Lamp Glass", "Runs Down the Stairs at You", "Slams the Hatch", "It's My First Night"), False, 2.6),
    "The Boat Coming In": (B, "dg_weeping_figurehead", None, "frost", ("Bowsprit", "Loose Rope", "Keel", "Bow Wave", "All Hands", "Run Down", "Nobody's Steering"), True, 2.6),
    "Wren Adley, Half an Hour Later": (HR, "dg_lamplighter", None, "shadow", ("Mop, Again", "Lamp on a Pole", "I Told You Last Time", "Cold Tea", "You Never Listen", "Pushed Down the Stairs", "It's Always My First Night"), False, 2.6),
    "The Gull, the Window, the Glass": (BL, "cs_boss_old_galewing", None, "physical", ("Beak", "Wing in the Face", "Straight In Again", "Feathers and Glass", "Through Every Window There Is", "Goes for the Eyes", "Can't Find the Way Out"), True, 2.6),
    "The Last Stroke": (B, "dg_long_chain", None, "arcane", ("Swinging Bell", "Hum", "Twelve", "Ringing in the Teeth", "Struck", "Clapper in the Chest", "Nearly, Nearly"), True, 2.6),
    "The Keeper of the Stuck Hour": (C, "dm_boss_unspent_hour", None, "holy", ("Brass Hand", "Gold Beam", "Full in the Lamp", "Turning, Turning", "The Same Light as Before", "Shut in the Lamp Room", "It Can't Be Later Than This"), True, 3.0),
    # ---------------------------------------------------------------- the Festival House
    "The Doorman, Who Looked at Your Tongue": (W, "dm_boss_thalendir", None, "physical", ("Long Spoon", "Raised Eyebrow", "Shown the Door", "Sweeps the Step", "There's a List", "By the Collar", "You Really Must Leave"), True, 2.6),
    "The Cook Who Tasted Everything": (W, "dm_boss_naevrin", None, "nature", ("Ladle", "Carving Fork", "Cleaver, Overarm", "Hot Fat", "The Soup, All of It", "Just a Spoonful", "It Needs Something"), True, 2.6),
    "The Lady With All the Red Cards": (C, "dm_boss_isalien", None, "arcane", ("Flicked Card", "Knave", "Four of a Kind", "Fifty-Two of Them", "Cleaned You Out", "I'll See You", "She Can't Be Losing"), False, 2.6),
    "Doctor Maerel, Quite Well, Thank You": (C, "dm_boss_kalendris", None, "shadow", ("Lancet", "Say When It Hurts", "Leeches, Several", "Contents of the Bag", "He's Seen Worse", "Holds Your Nose", "It's Only a Little Cough"), True, 2.6),
    "The Rose That Was Fed": (B, "fr_boss_thornblight", None, "nature", ("Briar", "Long Thorn", "Root Through the Tiles", "Petals, Cutting", "In Full Flower", "Held Close", "Still Hungry"), True, 2.6),
    "The Ninth Dance": (HR, "dm_boss_saelhir", None, "physical", ("Heel", "Dip", "Thrown Across the Floor", "Skirts Like Knives", "Everybody Into the Middle", "Spun by the Wrist", "The Band Won't Stop"), True, 2.6),
    "The Guest Who Brought It": (C, "dm_boss_illyanna", None, "shadow", ("Warm Hand", "Kind Word", "So Glad You Came", "Breath on the Glass", "The Whole Room Blushes", "Come a Little Closer", "Never Felt Better"), True, 3.0),
    # ---------------------------------------------------------------- the Ninth Generation
    "Sergeant Ruk, Who Takes the Register": (W, "fw_boss_hold_warden", None, "fire", ("Rolled-Up Register", "Boot Inspection", "Absent", "Stamps on the Parade Ground", "Bawls You Out", "Stands on Your Foot", "The Whole Class Stays Behind"), True, 2.6),
    "Mistress Vhal, School Dinners": (C, "taf_boss_ishkara", None, "nature", ("Serving Spoon", "Lumps", "Cold Gravy", "Splatter", "Second Helping for Everybody", "Pushed Face Down in It", "There's Plenty Left"), True, 2.6),
    "The Skeleton From the Biology Cupboard": (UW, "scholo_boss_bone_construct", None, "physical", ("Labelled Fist", "Hook on a Chain", "The Funny Bone", "Loose Vertebrae", "All Two Hundred and Six", "Worn as a Hat", "It Isn't in the Diagram"), True, 2.6),
    "Mister Gort, Games": (W, "taf_boss_urzog", None, "physical", ("Whistle on a Rope", "Medicine Ball", "Shoulder First", "Mud", "Everybody on the Ground", "Rope Burn", "Twice Round the Field"), True, 2.6),
    "Professor Nix, Dead Languages": (C, "taf_boss_saelthera", None, "shadow", ("Corrected in Red", "Footnote", "Declension", "Loose Pages", "The Whole Chapter", "Struck With a Dictionary", "Nobody's Left Who Speaks It"), True, 2.6),
    "The Headmistress": (W, "scholo_boss_instructor", None, "physical", ("Cane", "Look Over the Glasses", "Across the Knuckles", "The Whole Row", "Assembly", "By the Ear", "In All My Years"), True, 2.6),
    "The Valedictorian": (C, "fw_boss_twin_warlocks", None, "fire", ("Sharpened Quill", "Textbook Fireball", "Working Shown", "Extra Credit", "Final Paper", "Marked Down", "I Don't Get Things Wrong"), True, 3.0),
    # ---------------------------------------------------------------- the Old Drag
    "The Street-Sweeper": (B, "dg_the_tallyman", None, "nature", ("Bristles", "Handle End", "Into the Gutter", "Two Hundred Years of Leaves", "Clears the Whole Street", "Shovel", "It Was Clean a Minute Ago"), True, 2.6),
    "The Auctioneer, Going Twice": (C, "fz_boss_stopped_man", None, "shadow", ("Gavel to the Knuckles", "Nod", "Lot Forty", "Everything Must Go", "Job Lot", "You, at the Back", "Reserve Not Met"), False, 2.6),
    "Whatever's in Box Eleven": (B, "hb_boss_chained_abomination", None, "shadow", ("Reaches Out", "Feels About", "Shuts on Your Arm", "Smell of the Inside", "The Lid Comes Off", "In You Go", "It Doesn't Like the Light"), True, 2.6),
    "The Champion Nobody Told": (UW, "sm_boss_champion", None, "physical", ("Showy Cut", "Bow to the Stands", "The Finish", "Kicked Sand", "One for the Back Row", "Neck Hold", "They Used to Shout His Name"), True, 2.6),
    "The First Smith": (W, "taf_boss_kazhrok", None, "fire", ("Tongs", "Bellows", "Red Iron", "Scale and Cinders", "Tips the Coals", "Held on the Anvil", "One More Before Dark"), True, 2.6),
    "The First One They Buried": (UC, "ms_boss_orrin_vale", None, "frost", ("Hand Up Through the Stones", "Grave Chill", "Rolls a Stone at You", "Loose Earth", "The Cairn Comes Down", "Sit Down", "Nobody's Been for Years"), True, 2.6),
    "What the City Sat On": (BL, "mar_boss_landslide", None, "physical", ("One Toe", "Falling Rock", "Leans on You", "The Floor Goes", "Shrugs Off a Street", "Under Its Chin", "Up It Gets"), True, 3.0),
}
Y, H1, H2, H3, FH, NG, D1, D2 = D.YARD, D.HOUR, D.HALF, D.MINUTE, D.HOUSE, D.NINTH, D.DRAG, D.CAMP
#: name -> (template, picture, (where), swing, school, area, what else)
TRASH_ROWS = {
    "Pinch-Pot Beast": (B, "golem_stone_2", (Y,), "Blunt Paw", "physical", "Chunks Come Off", "stun"),
    "Wet Clay Hand": (B, "md_moonwater", (Y,), "Wet Grab", "nature", "Slip and Splatter", "debuff"),
    "Eyeless Try": (BF, "um_stitched_stag", (Y,), "Blind Butt", "physical", "Kicks at the Noise", "bleed"),
    "Loose Pair of Wings": (BF, "cs_shardlight_bat", (Y,), "Flap in the Face", "physical", "Clatter of Feathers", "debuff"),
    "Runaway Glaze": (B, "fw_toxic_ooze", (Y,), "Shiny Slap", "arcane", "Sets Hard", "dot"),
    "Lamp-Smoke": (C, "cs_mirror_shade", (H1, H3), "Black Finger", "shadow", "Guttering", "dot"),
    "Oilskin With Nobody In It": (HR, "pl_darrowshire_ghost", (H1, H2), "Empty Sleeve", "frost", "Shakes Off the Wet", "stun"),
    "Minute Hand": (B, "cs_measuring_construct", (H1, H2, H3), "Tick", "physical", "Sweeps Round", "bleed"),
    "Salt-Blown Gull": (BF, "cs_stormcrest_gull", (H2, H3), "Salty Beak", "physical", "The Rest of the Flock", "bleed"),
    "Water on the Stairs": (B, "elemental_water", (H2,), "One Step Higher", "frost", "Slops Over", "debuff"),
    "Somebody's Footsteps": (UW, "dw_dancing_ghost", (H1, H2, H3), "Tread", "shadow", "Up and Down and Up", "heal"),
    "Masked Guest": (C, "dm_noble_lady", (FH,), "Fan", "arcane", "Peal of Laughter", "heal"),
    "Tray-Bearer": (HR, "dm_noble_host", (FH,), "Tray Edge", "physical", "Broken Glasses", "bleed"),
    "Waltzing Pair": (HR, "dw_dancing_ghost", (FH,), "One, Two", "physical", "Three", "stun"),
    "Conservatory Thorn": (B, "cs_thorn_bramble", (FH,), "Prick", "nature", "Whips Round", "dot"),
    "Red Lamp-Moth": (BF, "cs_lantern_moth", (FH,), "Red Dust", "shadow", "Beating at the Glass", "dot"),
    "Aelthas House Guard": (W, "ae_sentinel", (FH,), "Ceremonial Glaive", "physical", "Clears the Floor", "buff"),
    "Final-Year Cadet": (W, "fw_satyr_trickster", (NG,), "Passing Grade", "physical", "Group Project", "stun"),
    "Hall Monitor": (W, "doomguard_1", (NG,), "No Running", "fire", "Walk, Don't Run", "debuff"),
    "Chalk Imp": (C, "imp_1", (NG,), "Thrown Chalk", "fire", "Duster", "dot"),
    "Detention Flame": (B, "elemental_fire_2", (NG,), "An Hour of This", "fire", "And Another Hour", "dot"),
    "Kennel Retriever": (BF, "felhound_3", (NG,), "Brings It Back", "shadow", "Shakes It", "bleed"),
    "Supply Teacher": (C, "fw_council_warlock", (NG,), "Turn to Page One", "shadow", "Settle Down", "heal"),
    "Shutter Rat": (BF, "rat_plague_1", (D1,), "Gnaw", "physical", "Out From Under", "bleed"),
    "Stall-Keeper's Shade": (UC, "az_ghost_guard", (D1,), "Short Change", "shadow", "Closing Down", "debuff"),
    "Rust-Eaten Grunt": (UW, "dm_grunt", (D1,), "Notched Edge", "physical", "Swings Wide", "stun"),
    "Gutter Ooze": (B, "fw_toxic_ooze", (D1,), "Drip", "nature", "Comes Up the Drain", "dot"),
    "First-Camp Shade": (UW, "pl_silver_hand_ghost", (D2,), "Old Spear", "physical", "Shield to Shield", "buff"),
    "Root of the Rock": (B, "golem_stone_2", (D2,), "Stone Knuckle", "nature", "Shifts Its Weight", "stun"),
    "Cave-Blind Wyvern": (BF, "wt_wyvern", (D2,), "Blind Sting", "nature", "Beats the Dust Up", "dot"),
    "Old Campfire Smoke": (C, "cs_mirror_shade", (D2,), "Smoke in the Eyes", "fire", "Embers", "dot"),
}
TRASH = {f: {n: (r[0], r[1]) for n, r in TRASH_ROWS.items() if f in r[2]} for f in D.FLOORS}
TRASH_KITS = {n: (r[3], r[4], r[5], r[6]) for n, r in TRASH_ROWS.items()}
TRASH_ART, SUMMONS = {}, {}
ORDER = {f: [b[2] for b in D.PLANS[f]["bosses"]] for f in D.FLOORS}
#: the last boss of each dungeon, whose four are epic
FINALS = {D.YARD: "The First Attempt", D.HOUR: "The Keeper of the Stuck Hour", D.HOUSE: "The Guest Who Brought It", D.NINTH: "The Valedictorian", D.DRAG: "What the City Sat On"}

A, P = "armor", "weapon"
LOOT = {
    # ---------------------------------------------------------------- the Makers' Yard
    "The Offcut": [("Spare Elbow-Guards", "wrist", A, "plate", "tank_any"), ("Bag of Bits", "waist", A, "leather", "feral"), ("Somebody Else's Knuckles", "main_hand", P, "fist_weapon", "agility"), ("Offcut Mantle", "shoulder", A, "cloth", "caster_crit")],
    "Legs, Assorted": [("Leggings for One of Its Legs", "legs", A, "mail", "hunter_crit"), ("Left Boot of Eleven", "feet", A, "plate", "strength_haste"), ("Shinbone Walking Staff", "main_hand", P, "staff", "wildheart"), ("Garter of the Fourth Leg", "waist", A, "cloth", "healer")],
    "The Horse That Was Meant to Be a Fish": [("Mane With Scales In It", "head", A, "leather", "rogue_crit"), ("Pond-Water Wand", "ranged", P, "wand", "frost"), ("Gilled Gorget", "neck", A, None, "tank_any"), ("Hoof-Finned Treads", "feet", A, "mail", "mail_caster")],
    "The Colour That Got Out": [("Robe With Every Colour Down It", "chest", A, "cloth", "precise_caster"), ("Paint-Stiff Grips", "hands", A, "leather", "healer"), ("Ring of a Blue Nobody's Named", "ring", A, None, "haste_caster"), ("Pigment Pestle", "main_hand", P, "mace_1h", "high_healer")],
    "The Kiln, Still Hot": [("Kiln-Door Shield", "off_hand", P, "shield", "tank_weapon"), ("Fire-Glazed Hauberk", "chest", A, "mail", "tide_healer"), ("Stoker's Long Poker", "main_hand", P, "polearm", "strength_hit"), ("Oven-Cloth Handwraps", "hands", A, "cloth", "fire")],
    "The Wheel": [("Thrown-Clay Breastplate", "chest", A, "plate", "crusader"), ("Rim of the Great Wheel", "off_hand", P, "shield", "plate_healer"), ("Slip-Coated Leggings", "legs", A, "leather", "bear"), ("Potter's Wire", "neck", A, None, "agility")],
    "The First Attempt": [("Hands It Practised On", "hands", A, "plate", "strength_crit"), ("The First Try at a Face", "head", A, "cloth", "spirit_caster"), ("Thumb-Smoothed Cuirass", "chest", A, "leather", "assassin"), ("Maker's Mallet", "main_hand", P, "mace_2h", "strength_haste")],
    # ---------------------------------------------------------------- the Hour That Stuck
    "The Kettle, Just Boiling": [("Lid of the Kettle", "off_hand", P, "shield", "shield_tank"), ("Steam-Pressed Cowl", "head", A, "cloth", "fire"), ("Kettle-Holder Mitts", "hands", A, "mail", "tide_healer"), ("Spout-Iron Dagger", "main_hand", P, "dagger", "caster_crit")],
    "Wren Adley, Who's Only Just Started": [("Wren's First-Night Oilskin", "back", A, None, "agility"), ("New Boots, Too Big", "feet", A, "leather", "assassin"), ("Assistant Keeper's Belt", "waist", A, "plate", "strength_hit"), ("Mop Without a Head", "main_hand", P, "staff", "bear_weapon")],
    "The Boat Coming In": [("Figurehead's Collar", "neck", A, None, "healer"), ("Keel-Iron Legplates", "legs", A, "plate", "tank_any"), ("Rowlock Gauntlets", "hands", A, "mail", "hunter_precise"), ("Splintered Bowsprit", "main_hand", P, "polearm", "hunter_crit")],
    "Wren Adley, Half an Hour Later": [("Wren's Soaked Oilskin", "back", A, None, "spirit_caster"), ("Sash Wrung Out Twice", "waist", A, "cloth", "shadow"), ("The Same Lamp, Lower", "off_hand", P, "tome", "healer"), ("Boathook of the Second Time", "main_hand", P, "axe_1h", "strength_crit")],
    "The Gull, the Window, the Glass": [("Window-Lead Vest", "chest", A, "leather", "rogue_crit"), ("Broken Pane", "main_hand", P, "sword_1h", "agility"), ("White-Feather Shoulders", "shoulder", A, "mail", "mail_caster"), ("Glass-Flecked Cuffs", "wrist", A, "cloth", "precise_caster")],
    "The Last Stroke": [("Bell-Bronze Helm", "head", A, "plate", "crusader_crit"), ("Bell-Rope Cinch", "waist", A, "leather", "healer"), ("Ring That's Still Ringing", "ring", A, None, "strength_haste"), ("Clapper of the Last Bell", "main_hand", P, "mace_1h", "tank_weapon")],
    "The Keeper of the Stuck Hour": [("Lamp-Glass Crown", "head", A, "cloth", "haste_caster"), ("Keeper's Long Watch", "wrist", A, "plate", "plate_healer"), ("The Minute Hand Itself", "main_hand", P, "sword_2h", "strength_hit"), ("Oilskin of One Minute To", "chest", A, "mail", "hunter_crit")],
    # ---------------------------------------------------------------- the Festival House
    "The Doorman, Who Looked at Your Tongue": [("The Doorman's Long Spoon", "main_hand", P, "mace_1h", "strength_hit"), ("White Gloves, Unmarked", "hands", A, "cloth", "high_healer"), ("Doorkeeper's Buttoned Coat", "chest", A, "plate", "tank_any"), ("Cloakroom Ticket Ninety", "neck", A, None, "assassin")],
    "The Cook Who Tasted Everything": [("Cook's Second-Best Cleaver", "main_hand", P, "axe_1h", "agility"), ("Apron With a Taste of Everything", "waist", A, "mail", "tide_healer"), ("Oven-Hot Bracers", "wrist", A, "leather", "bear"), ("Tasting Ring", "ring", A, None, "healer")],
    "The Lady With All the Red Cards": [("Sleeve With a Card In It", "wrist", A, "cloth", "arcane_crit"), ("Queen, Face Down", "off_hand", P, "tome", "precise_caster"), ("Card-Sharp's Slippers", "feet", A, "leather", "rogue_crit"), ("Winner's Signet", "ring", A, None, "caster_crit")],
    "Doctor Maerel, Quite Well, Thank You": [("Doctor's Black Bag", "off_hand", P, "tome", "shadow"), ("Maerel's Sharpest Lancet", "main_hand", P, "dagger", "rogue_crit"), ("Bedside Coat", "chest", A, "leather", "healer"), ("Beaked Physician's Hood", "head", A, "mail", "mail_caster")],
    "The Rose That Was Fed": [("Rose-Stem Longbow", "ranged", P, "bow", "hunter_precise"), ("Greenhouse Greaves", "legs", A, "plate", "strength_crit"), ("Petal-Lined Shoulders", "shoulder", A, "cloth", "spirit_caster"), ("Thornhide Handguards", "hands", A, "leather", "bear")],
    "The Ninth Dance": [("Dancing Slippers of the Ninth", "feet", A, "cloth", "haste_caster"), ("Dress Sword With a Red Tassel", "main_hand", P, "sword_1h", "strength_haste"), ("Masked Fox's Mantle", "shoulder", A, "leather", "agility"), ("Partner's Mail Sash", "waist", A, "mail", "hunter_crit")],
    "The Guest Who Brought It": [("Gown of the Loveliest Guest", "chest", A, "cloth", "shadow"), ("The Mask She Took Off", "head", A, "leather", "feral"), ("Fever-Bright Pauldrons", "shoulder", A, "plate", "crusader"), ("Fan of the First Guest", "main_hand", P, "dagger", "high_healer")],
    # ---------------------------------------------------------------- the Ninth Generation
    "Sergeant Ruk, Who Takes the Register": [("The Register, Rolled Up", "main_hand", P, "mace_1h", "strength_crit"), ("Parade-Ground Sabatons", "feet", A, "plate", "tank_any"), ("Whistle of Sergeant Ruk", "neck", A, None, "strength_haste"), ("Drill-Yard Chain Coif", "head", A, "mail", "hunter_precise")],
    "Mistress Vhal, School Dinners": [("Ladle of Second Helpings", "main_hand", P, "mace_1h", "healer"), ("Gravy-Proof Apron", "waist", A, "cloth", "healer"), ("Oven Gloves, Scorched", "hands", A, "plate", "crusader_crit"), ("Kitchen-Hand's Clogs", "feet", A, "leather", "wildheart")],
    "The Skeleton From the Biology Cupboard": [("Labelled Ribcage", "chest", A, "plate", "shield_tank"), ("Hook From the Cupboard", "main_hand", P, "fist_weapon", "rogue_crit"), ("Wired-Together Bracers", "wrist", A, "mail", "hunter_crit"), ("Bone Number Two Hundred and Six", "ring", A, None, "shadow")],
    "Mister Gort, Games": [("Goalpost", "main_hand", P, "mace_2h", "bruiser"), ("Second-Hand Kit Leggings", "legs", A, "leather", "agility"), ("Muddy Team Sash", "waist", A, "plate", "strength"), ("Houndmaster's Long Whistle", "ranged", P, "gun", "hunter_crit")],
    "Professor Nix, Dead Languages": [("Dictionary of a Dead Tongue", "off_hand", P, "tome", "caster_crit"), ("Gown With Ink on the Hem", "legs", A, "cloth", "shadow"), ("Red-Ink Quill", "ranged", P, "wand", "precise_caster"), ("Marker's Mail Mitts", "hands", A, "mail", "mail_caster")],
    "The Headmistress": [("The Headmistress's Cane", "main_hand", P, "staff", "precise_caster"), ("Black Boots, Polished", "feet", A, "leather", "assassin"), ("Steel-Boned Corset", "chest", A, "leather", "bear"), ("Study-Door Key", "neck", A, None, "high_healer")],
    "The Valedictorian": [("Graduation Robes of the Ninth", "chest", A, "cloth", "fire"), ("Perfect Attendance Medal", "neck", A, None, "tank_any"), ("Prize Sword, Never Used", "main_hand", P, "sword_1h", "strength_hit"), ("Mortarboard With a Steel Rim", "head", A, "plate", "plate_healer")],
    # ---------------------------------------------------------------- the Old Drag
    "The Street-Sweeper": [("Broom of the Long Street", "main_hand", P, "staff", "wildheart"), ("Gutter-Grate Bracers", "wrist", A, "plate", "strength_crit"), ("Leaf-Drift Hood", "head", A, "cloth", "healer"), ("Sweeper's Leather Apron", "waist", A, "leather", "bear")],
    "The Auctioneer, Going Twice": [("Gavel of the Last Sale", "main_hand", P, "mace_1h", "caster_crit"), ("Lot Forty, Unsold", "off_hand", P, "shield", "plate_healer"), ("Bidder's Raised Hand", "hands", A, "leather", "rogue_crit"), ("Unclaimed Mail Mantle", "shoulder", A, "mail", "tide_healer")],
    "Whatever's in Box Eleven": [("Key to Box Eleven", "neck", A, None, "caster_crit"), ("Moth-Eaten Strongroom Cloak", "back", A, None, "strength_hit"), ("Vault-Hinge Legplates", "legs", A, "plate", "crusader"), ("Wraps That Were in the Dark", "wrist", A, "cloth", "spirit_caster")],
    "The Champion Nobody Told": [("Applause", "main_hand", P, "sword_2h", "strength_crit"), ("Sand-Scoured Spaulders", "shoulder", A, "plate", "tank_any"), ("Laurel of the Empty Stands", "head", A, "leather", "agility"), ("Arena Netter's Hauberk", "chest", A, "mail", "hunter_precise")],
    "The First Smith": [("The First Axe Made Here", "main_hand", P, "axe_2h", "strength_haste"), ("Coal-Black Smith's Gloves", "hands", A, "plate", "tank_any"), ("Bellows-Hide Boots", "feet", A, "leather", "healer"), ("Cinder-Caught Ring", "ring", A, None, "fire")],
    "The First One They Buried": [("Shroud of the First", "back", A, None, "healer"), ("Cairn-Stone Cudgel", "main_hand", P, "mace_1h", "tank_weapon"), ("Grave-Goods Girdle", "waist", A, "mail", "mail_caster"), ("Cold-Ground Slippers", "feet", A, "cloth", "frost")],
    "What the City Sat On": [("Scale of What Was Under It", "off_hand", P, "shield", "tank_weapon"), ("Hide Older Than the Street", "legs", A, "leather", "feral"), ("Bedrock Warhelm", "head", A, "plate", "strength_haste"), ("Dust of Two Hundred Years", "shoulder", A, "cloth", "haste_caster")],
}
#: one more each on the five last bosses: (name, LINES key of tools/build_fallen_bluff_loot.py, what it says, the effect)
TRINKETS = {
    "The First Attempt": ("Leftover Clay", "h_crit", "You keep finding that you've made something out of it.",
                        pct("on_weapon_swing", 12, 5, "cvd_leftover_clay", "One You Made Earlier", 4, {"attack_power": 180, "haste": 50}, "Your attacks have a 12% chance to press the clay into shape: 180 Attack Power and 5% more haste for 4 turns. Can't happen again for 5 turns.")),
    "The Keeper of the Stuck Hour": ("A Minute, Unused", "w_haste", "It's in a little glass. You can hear it.",
                                     hot("on_heal_cast", 16, 5, "cvd_spare_minute", "A Spare Minute", 5, 1.7, "Your heals have a 16% chance to give the ally a Spare Minute, healing them again over 5 turns. Can't happen again for 5 turns.")),
    "The Guest Who Brought It": ("Glass She Drank From", "c_crithaste", "There's still a red mark on the rim.",
                                 proc("on_damage_cast", 13, 5, "Your damaging spells have a 13% chance to be catching: up to 2 other enemies take 40% as much Shadow damage. Can't happen again for 5 turns.", splash_damage={"pct": 0.40, "school": "shadow", "max_targets": 2})),
    "The Valedictorian": ("First Prize", "s_crithit", "It's a small brass cup, and it's got her name on it nine times.",
                             pct("on_crit", 16, 4, "cvd_first_prize", "First Prize", 3, {"attack_power": 250}, "Your critical strikes have a 16% chance to win First Prize: 250 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "What the City Sat On": ("One of Its Smaller Teeth", "t_health", "It took two of you to carry it out, and it's smaller now.",
                             pct("on_damage_taken", 12, 5, "cvd_bedrock", "Bedrock", 4, {"armor_pct": 12}, "When you're struck you have a 12% chance to stand on Bedrock: 12% more armour for 4 turns. Can't happen again for 5 turns.")),
}

LORE = {
    Y: "The hills down here were made by somebody, and this is where. There are benches, and pots of colour, and a kiln that's still warm. The makers have gone home for the day. Nobody told "
       "the things on the benches.",
    H1: "There's a lighthouse at the edge of the last sea, and there was one more hour in it than there was anywhere else. It's been going round ever since. Supper's on the table. The new lad's just come on "
        "for his first night.",
    H2: "It's the same room, half an hour on, and the tide's in. You can hear yourself on the floor below, coming up the stairs.",
    H3: "It's nearly the end of the hour. The Keeper's never let it get any further than this, and he's been holding on to it for so long that he's forgotten how to put it down.",
    FH: "Lord Aelthas has the best house on the Moon Road and he's lent it to his cousin for the night. Forty people came. One of them was ill, and everybody's been far too well-mannered to say which.",
    NG: "The Legion won here a thousand years ago, and after that they had to have schools. They teach drill, and dead languages, and how to be cruel to somebody properly. The ninth class sits its last exam "
        "this week. There's nobody left to use any of it on, so they're very pleased that you've come.",
    D1: "When the river came down through Orgrimmar it took the Drag with it, and the rock closed over the top. It's all still here. The shutters are down and the lamps are out, and somebody sweeps it.",
    D2: "Dig under the oldest street in the city and you'll come to a campfire. They'd walked a long way, and they stopped here because the ground was flat. It hadn't been flat the year before.",
}
BOSS_LORE = {
    "The Offcut": "Every bench leaves scraps, and the makers swept theirs into the corner by the door. It's cold by the door. The scraps got close together to keep warm, and then they got up.",
    "Legs, Assorted": "Somebody was working out how many legs a thing ought to have. They tried one, and they tried eleven. They never threw any of them away, and one night the legs all decided to go for a walk.",
    "The Horse That Was Meant to Be a Fish": "It was going to live in the sea. Then somebody changed their mind halfway up. It's got gills and it's got hooves, and it's been very brave about it. It hates being looked at.",
    "The Colour That Got Out": "They made more colours than they needed, and a few of them got left in the pot with the lid off. This one's been out for a while. It's tried being a sunset, and it was too much.",
    "The Kiln, Still Hot": "Everything that's got a warm heart was in here once. The makers banked it down before they left, and they shut the door, and it's been wondering for a very long time what it did wrong.",
    "The Wheel": "It goes round, and things come up out of the middle. That's how it's always been. There's nobody sitting at it now and it can't bear to stop, so it's started on whoever walks past.",
    "The First Attempt": "It's the first time that anybody tried to make a person. There are fingerprints all over it. It's got too many arms, and it's got no idea what they're for, and it's been watching the door for someone "
                       "to come back and finish it.",
    "The Kettle, Just Boiling": "It's been just about to boil since the end of the world. You'd be in a state as well.",
    "Wren Adley, Who's Only Just Started": "He's nineteen, he's got a new coat, and it's his first night. He's been told not to let anybody up the stairs. He's been told it about nine hundred thousand times, and he's "
                                           "never been sure that he's doing it right.",
    "The Boat Coming In": "It was making for the light. It would've been all right if the light had moved, because then the helmsman would've known where he was. It comes in through the wall at half past, every time.",
    "Wren Adley, Half an Hour Later": "It's the same Wren. He's met you already tonight, downstairs. He didn't enjoy it, and nobody's told him yet that you're going to meet him down there again.",
    "The Gull, the Window, the Glass": "There was a gull, and there was a window, and they met. The hour went round, and they met again. After enough of it there wasn't any telling which was which.",
    "The Last Stroke": "The bell's got one stroke left in it. The Keeper won't let it ring, because when it does it'll be the next hour, and there isn't one. It's been holding its breath up there, and it's going to burst.",
    "The Keeper of the Stuck Hour": "He kept the light, and people came home by it. On the last day he looked at the clock, and he thought of everybody who was still out there, and he couldn't do it. He couldn't let it be over "
                                    "with somebody still out. He took hold of the hour with both hands.",
    "The Doorman, Who Looked at Your Tongue": "He heard that there was something going round, so he's checking. Everybody's tongue's been fine all evening. He's started to wonder whether it might be him.",
    "The Cook Who Tasted Everything": "One of the dishes had something wrong with it, so he tried them all to find out which. That was in the afternoon. He's never been so hungry in his life.",
    "The Lady With All the Red Cards": "She hasn't lost a hand since the moon came up. Every card that she turns over is a red one. She knows that there ought to be black ones in there. She doesn't want to stop and look.",
    "Doctor Maerel, Quite Well, Thank You": "They sent for a doctor, very quietly, by the back stairs. He's seen thirty people tonight, and he's told all of them that it's the heat. He's got his gloves on, and he won't say why "
                                            "he can't take them off.",
    "The Rose That Was Fed": "The gardener cut his hand in the spring, and the rose that he bled on flowered in a week. He was so proud. He's not been seen since midsummer, and it's nearly up to the roof.",
    "The Ninth Dance": "There were eight dances on the card. The band's still playing, and people are still dancing, and nobody can remember having asked for this one. Your feet will know it.",
    "The Guest Who Brought It": "Somebody shook hands with a lady in a red coat on the road here. She was charming. She said, 'You do look well.' The guest's been saying it to everyone ever since.",
    "Sergeant Ruk, Who Takes the Register": "He was at the front when the Legion came through, and there was glory in it. Now he calls out two hundred names every morning. If you don't answer to one he'll find you one that you will.",
    "Mistress Vhal, School Dinners": "She used to boil souls. It's the same pot. She's been told that it has to be nourishing these days, and she resents it, and she'll stand over you until you've finished.",
    "The Skeleton From the Biology Cupboard": "It's for the anatomy class, and there's a little label on every bone. Nobody's ever been able to say what it was. The labels are all in different handwriting, and one of "
                                              "them says 'sorry'.",
    "Mister Gort, Games": "The game's got no rules. That's the first thing he tells you, and then he blows the whistle, because you've broken one. The hounds are on both teams.",
    "Professor Nix, Dead Languages": "She teaches the languages of all of the people that they killed. She's the only one left who can speak any of them. Late at night you can hear her in there, doing both sides of a conversation.",
    "The Headmistress": "She's never raised her voice. She's never had to. There's a chair outside of her study, and the seat of it's worn right through, and there are demons a thousand years old who still can't walk past it.",
    "The Valedictorian": "She's come first in everything, every year. She knows forty ways of ending a world, and she was born after there was one to end. She's never met anybody who fights back. She's got so many questions.",
    "The Street-Sweeper": "He swept the Drag every night when there were people in it, and he's never seen that as a reason to stop. It's not the dust that he minds. It's the footprints. There haven't been any for so long.",
    "The Auctioneer, Going Twice": "He's got a full catalogue and an empty room. He'll take a bid from anybody. He took one from a rat last winter, and it was a very good price.",
    "Whatever's in Box Eleven": "The bank kept things for people, and most of them were fetched when the city emptied. Nobody came for number eleven. It's written in the book that the box was dropped off by a lady, and that she'd "
                                "asked for it not to be opened, and that it had been warm.",
    "The Champion Nobody Told": "He was the best there ever was, and he had a bout booked for the evening that everyone went away. He's been standing in the tunnel, waiting for them to call his name. He can't understand why it's "
                                "taking them so long.",
    "The First Smith": "She made nails, mostly. A city's nearly all nails. She'd got as far as the third barrel when somebody came by and said, 'What are we going to call it?', and she said that she was busy.",
    "The First One They Buried": "They'd walked for a year, and he died on the night that they stopped. They put the stones up, and they stayed, because you can't very well leave somebody on their own in a new place. That's why there's a "
                                 "city here. He'd like to know where everybody went.",
    "What the City Sat On": "It lay down for a rest in a red valley, and when it woke up there was a town on it. It didn't mind. It kept still for two hundred years so as not to spill anybody. Then it went quiet up there, and now it's "
                            "wondering if it's all right to turn over.",
}
