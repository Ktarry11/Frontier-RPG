"""The sea's five dungeons: who's in them, what they hit with and what they drop (tools/build_sea_dungeons.py builds it).

Kyle, 10 Dec 2026: "5 unique Dungeons each with 7+ bosses (or more) so we get variety of loot for all classes/spec".
Heroic only: everything is level 60 and elite, and the bosses drop item level 69 (world/heroic.HEROIC_ONLY). Each boss
drops two of its four, so a party of five sees ten pieces from a dungeon of five bosses' worth of work.

BOSSES: name -> (template, placeholder sprite until Kyle's DG sheet, its DG sprite, school,
                 (basic, second, heavy, spread, big area hit, big single hit, phase name), aoe spread?, multiplier)
LOOT: boss -> four (name, slot, kind, type, identity); every piece of a dungeon's last boss is epic.
"""
from tools import handbuilt_sea_dungeons as D

#: trash, per dungeon: name -> (template, sprite)
TRASH = {
    D.FLEET: {"Drowned Deck-Crewman": ("undead_warrior", "abyss_drowned_deepcaller"),
              "Barnacled Marine": ("undead_warrior", "abyss_drowned_thrall"),
              "Hold Lurker": ("beast_large", "sea_wreck_lurker"),
              "Wreck Moray": ("beast_fast", "sea_reef_moray")},
    D.SPIRE: {"Spire Myrmidon": ("humanoid_warrior", "kelp_brine_court_myrmidon"),
              "Spire Siren": ("humanoid_caster", "kelp_brine_court_siren"),
              "Spire Tidehunter": ("humanoid_ranged", "kelp_brine_court_tidehunter"),
              "Coilspawn Broodling": ("beast_fast", "kelp_coilspawn"),
              "Spire Ward-Stone": ("elemental_caster", "coral_throne_sentinel")},
    D.THRONE: {"Throne Royal Guard": ("humanoid_warrior", "coral_brine_court_royal_guard"),
               "Court Tidecaller": ("humanoid_caster", "coral_brine_court_tidecaller"),
               "Palace Eelmaster": ("humanoid_warrior", "coral_brine_court_eelmaster"),
               "Pit Eel": ("beast_fast", "coral_crowned_eel"),
               "Older City Sentinel": ("elemental_bruiser", "coral_throne_sentinel")},
    D.CHIMNEYS: {"Vent Scuttler": ("beast_fast", "abyss_vent_crawler"),
                 "Smoker Spawn": ("elemental_bruiser", "abyss_smoker_elemental"),
                 "Drowned Expeditioner": ("undead_warrior", "abyss_drowned_deepcaller"),
                 "Chimney Gulper": ("beast_large", "abyss_gulper_eel"),
                 "Scald Sprite": ("elemental_caster", "abyss_smoker_elemental")},
    D.LANTERN: {"Dimmed Warden": ("humanoid_warrior", "abyss_drowned_deepcaller"),
                "Lantern Wisp": ("elemental_caster", "abyss_whisper_wisp"),
                "Sealed-City Thrall": ("undead_warrior", "abyss_drowned_thrall"),
                "Well Horror": ("beast_large", "abyss_trench_horror")},
}
#: the two new trash on the DG sheets
TRASH_ART = {"Spire Ward-Stone": "dg_spire_ward_stone", "Scald Sprite": "dg_scald_sprite"}

BOSSES = {
    # ---------------------------------------------------------------------------------------- the Drowned Fleet
    "Bosun Corrigan, the Barnacle-Bound": (
        "undead_warrior", "abyss_drowned_thrall", "dg_bosun_corrigan", "physical",
        ("Boarding Axe", "Chain Swing", "Anchor Chain", "Deck Sweep", "Belay That", "Keelhaul", "Bosun's Fury"),
        True, 2.6),
    "The Weeping Figurehead": (
        "elemental_caster", "sea_witch", "dg_weeping_figurehead", "frost",
        ("Splintered Grasp", "Brine Tears", "Lament of the Bow", "Cold Spray", "The Bow Breaks the Water",
         "Wept Upon", "She Weeps Harder"), True, 2.6),
    "Old Grindtooth": (
        "beast_large", "kelp_hall_moray", "dg_old_grindtooth", "physical",
        ("Snap", "Gnash", "Out of the Muzzle", "Thrash", "Cannon-Deck Thrash", "Rusted Teeth", "Old and Hungry"),
        True, 2.6),
    "Number Nine": (
        "elemental_bruiser", "abyss_the_hollow_diver", "dg_number_nine", "physical",
        ("Grabber Claw", "Drill Bore", "Rivet Spray", "Drill Sweep", "Every Valve Open", "Full Pressure",
         "Nobody Inside"), True, 2.6),
    "Ezra Vane, the Whaler's Ghost": (
        "undead_caster", "abyss_drowned_deepcaller", "dg_ezra_vane", "frost",
        ("Ghostly Harpoon", "Line Snap", "Harpoon Through", "Whale-Oil Mist", "There She Blows", "Flensing Knife",
         "He Never Came Home"), True, 2.6),
    "The Drowned Chaplain": (
        "undead_caster", "abyss_drowned_deepcaller", "dg_drowned_chaplain", "shadow",
        ("Bell Clapper", "Drowned Psalm", "The Bell Tolls", "Funeral Water", "Burial at Sea", "Last Rites",
         "The Last Sermon"), True, 2.6),
    "The Tallyman": (
        "undead_caster", "abyss_whisperspawn", "dg_the_tallyman", "shadow",
        ("Nail Fingers", "Scratch a Mark", "Counted", "Tally Marks", "Every Name in the Hold", "Struck Off",
         "The Count Quickens"), False, 2.6),
    "Admiral Halloway Grey": (
        "undead_warrior", "coral_captain_nerezza", "dg_admiral_grey", "physical",
        ("Naval Cutlass", "Spyglass Strike", "Admiral's Cutlass", "Broadside", "Fire as She Bears", "Strike the Colours",
         "Down With the Ship"), True, 3.0),
    # ---------------------------------------------------------------------------------------- the Tide-Spire
    "Spire-Captain Nethiss": (
        "humanoid_warrior", "kelp_commander_ithrissa", "dg_spire_captain_nethiss", "physical",
        ("Coral Sword", "Second Blade", "Four-Armed Rend", "Whirling Blades", "Hold the Spire", "Shield Bash",
         "Captain's Rage"), True, 2.6),
    "Hisska the Brood-Tender": (
        "humanoid_caster", "kelp_brine_court_siren", "dg_hisska", "nature",
        ("Hooked Staff", "Brood Venom", "Egg-Sac Burst", "Spawning Cloud", "Wake the Whole Brood",
         "Mother's Sting", "For the Brood"), False, 2.6),
    "The Holdfast Colossus": (
        "elemental_bruiser", "kelp_kelp_lurker", "dg_holdfast_colossus", "nature",
        ("Root Slam", "Frond Lash", "Holdfast Crush", "Frond Sweep", "The Roots Let Go", "Bladder Burst",
         "The Forest Floor Moves"), True, 2.6),
    "Siren Lyssara": (
        "humanoid_caster", "kelp_brine_court_siren", "dg_siren_lyssara", "arcane",
        ("Conch Note", "Drowning Song", "High Note", "Chorus", "A Song for Drowning", "Lured Away",
         "The Last Verse"), True, 2.6),
    "Tidehunter Vashaal": (
        "humanoid_ranged", "kelp_brine_court_tidehunter", "dg_tidehunter_vashaal", "physical",
        ("Barbed Harpoon", "Net Toss", "Harpoon Throw", "Shark-Tooth Bleed", "The Hunt Is Called",
         "Gutting Strike", "Smells Blood"), False, 2.6),
    "The Column-Warden": (
        "elemental_bruiser", "coral_throne_sentinel", "dg_column_warden", "arcane",
        ("Stone Palm", "Spiral Weight", "Column Fall", "The Carvings Wake", "Older Than the Court",
         "Pressed Into the Stone", "It Remembers"), True, 2.6),
    "Lady Iskarra, the Queen's Hand": (
        "humanoid_caster", "sea_brine_court_sea_witch", "dg_lady_iskarra", "frost",
        ("Eel-Staff Strike", "Eel-Staff Torrent", "The Queen's Hand", "Cold Current", "The Queen's Displeasure",
         "Frozen Brine", "Cold Water Rising"), True, 3.0),
    # ---------------------------------------------------------------------------------------- the Coral Throne
    "Gate-Captain Zhaal": (
        "humanoid_warrior", "coral_brine_court_royal_guard", "dg_gate_captain_zhaal", "physical",
        ("Spear Thrust", "Shield Wall", "Spear Through the Gap", "Gate Sweep", "None Shall Pass", "Impaled",
         "Hold the Gate"), True, 2.6),
    "Eelmaster Ssorvek": (
        "humanoid_warrior", "coral_brine_court_eelmaster", "dg_eelmaster_ssorvek", "physical",
        ("Hooked Rod", "Kessa Bites", "Dragged Under", "Eel Frenzy", "Feeding Time", "Coiled Crush",
         "Kessa, Kill"), True, 2.6),
    "Tidecaller Nyssa": (
        "humanoid_caster", "coral_brine_court_tidecaller", "dg_tidecaller_nyssa", "arcane",
        ("Conch Blast", "A Note That Stays", "Song of the Deep Court", "Choral Wave", "The Whole Court Sings",
         "Shattering Note", "Crescendo"), True, 2.6),
    "The Coral Executioner": (
        "humanoid_warrior", "coral_brine_court_royal_guard", "dg_coral_executioner", "physical",
        ("Coral Axe", "Chain Lash", "The Headsman's Swing", "Chain Sweep", "Sentence Carried Out",
         "Off With It", "The Block Is Waiting"), True, 2.6),
    "Court Sorceress Ilvaree": (
        "humanoid_caster", "sea_brine_court_sea_witch", "dg_court_sorceress_ilvaree", "arcane",
        ("Pearl Bolt", "Four Pearls", "Sealed in a Pearl", "Pearl Storm", "Every Pearl in the Library",
         "Arcane Pressure", "The Library Burns"), True, 2.6),
    "The First Sentinel": (
        "elemental_bruiser", "coral_throne_sentinel", "dg_first_sentinel", "arcane",
        ("Stone Fist", "Script Flare", "Crushing Palm", "The Old Script Burns", "It Remembers Its Makers",
         "Pulled Down", "The Old City's Anger"), True, 2.6),
    "Prince Thalassar": (
        "humanoid_rogue", "coral_brine_court_eelmaster", "dg_prince_thalassar", "physical",
        ("Twin Coral Cuts", "Flourish", "Princely Riposte", "Blade Dance", "Heir to the Throne", "Royal Disdain",
         "Mother's Son"), False, 2.6),
    "Queen Sythara": (
        "humanoid_caster", "coral_captain_nerezza", "dg_queen_sythara", "frost",
        ("Trident Strike", "Six-Handed Tide", "Trident of the Court", "Frozen Court", "Kneel", "Crowned in Ice",
         "The Old City Wakes"), True, 3.0),
    # ---------------------------------------------------------------------------------------- the Black Chimneys
    "Chimney-Mother": (
        "beast_large", "abyss_vent_crawler", "dg_chimney_mother", "physical",
        ("Pincer", "Crushing Claw", "Shell Slam", "Bacterial Bloom", "The Eggs Hatch", "Pinned in the Claw",
         "For Her Eggs"), False, 2.6),
    "Smoulderheart": (
        "elemental_bruiser", "abyss_smoker_elemental", "dg_smoulderheart", "fire",
        ("Rock Fist", "Sulphur Crust", "Chimney Slam", "Black Smoke", "The Stack Blows", "Mineral Burn",
         "Smoking Hotter"), True, 2.6),
    "Expedition Leader Sefa Tuilagi": (
        "undead_warrior", "abyss_the_hollow_diver", "dg_sefa_tuilagi", "physical",
        ("Diving Knife", "Pressure Harpoon", "Brass Helm Butt", "Harpoon Volley", "The Expedition Answers",
         "Something Else Is Talking", "Not Sefa Any More"), True, 2.6),
    "The Gulper King": (
        "beast_large", "abyss_gulper_eel", "dg_gulper_king", "physical",
        ("Gulp", "Swallowed Whole", "Hinged Jaw", "Tail-Light Lash", "Digesting", "Gut Squeeze",
         "Still Hungry"), True, 2.6),
    "The Long Chain": (
        "elemental_caster", "abyss_darklight_siphonophore", "dg_long_chain", "nature",
        ("Stinging Line", "Every Bell Lights", "Tentacle Wrap", "Drifting Stings", "It Coils Up",
         "Paralysing Sting", "The Chain Tightens"), False, 2.6),
    "The Deepglass Warden": (
        "elemental_bruiser", "abyss_smoker_elemental", "dg_deepglass_warden", "physical",
        ("Glass Edge", "Faceted", "Glass Blade", "Shard Storm", "Shards in the Wound", "Light Through Glass",
         "Cracked and Brighter"), True, 2.6),
    "Kettleheart, the Vent's Core": (
        "elemental_bruiser", "abyss_the_vent_king", "dg_kettleheart", "fire",
        ("Magma Fist", "Boil Over", "Pressure Spike", "Scalding Plume", "The Kettle Bursts", "Molten Grip",
         "Past Bearing"), True, 3.0),
    # ---------------------------------------------------------------------------------------- the Drowned Lantern
    "The Door-Warden Who Waited": (
        "humanoid_warrior", "abyss_drowned_deepcaller", "dg_door_warden", "physical",
        ("Pale Glaive", "Sweep of the Door", "Glaive Through", "Silt Storm", "None Pass the Door",
         "Silt of Centuries", "She Waited So Long"), True, 2.6),
    "The Last Lamplighter": (
        "humanoid_caster", "abyss_whisper_wisp", "dg_lamplighter", "shadow",
        ("Lamp-Pole Strike", "Wrong Light", "Cage Flare", "Moth Light", "Light the Lamps", "Burned by the Dark",
         "Every Lamp at Once"), False, 2.6),
    "The Dimmed Chorister": (
        "humanoid_caster", "abyss_whisperspawn", "dg_dimmed_chorister", "shadow",
        ("Stitched Hum", "The Stitched Song", "The Note Comes Back", "Muffled Chorus", "Hush, Now",
         "A Throat Full of Light", "The Stitches Give"), True, 2.6),
    "The Hollow Archivist": (
        "humanoid_caster", "abyss_whisperspawn", "dg_hollow_archivist", "arcane",
        ("Tablet Blow", "Spilled Script", "Filed Away", "Leaking Light", "The Record Is Nearly Full",
         "Written Into Stone", "Nothing Left to Keep"), True, 2.6),
    "The Keeper Who Stayed": (
        "humanoid_caster", "abyss_trench_horror", "dg_keeper_who_stayed", "holy",
        ("Heavy Hand", "He Keeps Your Light", "Too Much Light", "Swollen Glow", "The Light Comes Out",
         "Kept", "Bursting"), True, 2.6),
    "The Thrall-Mother": (
        "undead_warrior", "abyss_drowned_thrall", "dg_thrall_mother", "shadow",
        ("Many Hands", "Grasping Arms", "Pulled Under", "The Drowning Spreads", "More of Them", "Smothered",
         "All of Them at Once"), False, 2.6),
    "The Elder of the Unlit Light": (
        "humanoid_caster", "abyss_whisper_wisp", "dg_elder_unlit_light", "shadow",
        ("Council Tablet", "No Light Left", "The Council Has Decided", "Grey Pronouncement",
         "The Vote Is Taken", "Unlit", "The Council Is Unanimous"), True, 2.6),
    "The First Lantern": (
        "elemental_caster", "abyss_trench_horror", "dg_first_lantern", "shadow",
        ("Tendril Lash", "Tendril Sweep", "Coral Bars Close", "Pulse of Cold Light", "The Lantern Opens",
         "Caged", "It Counts"), True, 3.0),
}
#: each dungeon's bosses in order, the last one last
ORDER = {f: [b[2] for b in D.FLOOR[f]["bosses"]] for f in D.FLOORS}
FINALS = {f: D.FLOOR[f]["final"] for f in D.FLOORS}
#: the kit's summons, named for the encounter's "adds" mechanics (combat/encounters/sea_dungeons.py)
SUMMONS = {
    "Bosun Corrigan, the Barnacle-Bound": ("All Hands", "Drowned Deck-Crewman"),
    "Spire-Captain Nethiss": ("Myrmidons, Hold", "Spire Myrmidon"),
    "Hisska the Brood-Tender": ("Wake the Brood", "Coilspawn Broodling"),
    "Gate-Captain Zhaal": ("Close the Gate", "Throne Royal Guard"),
    "Eelmaster Ssorvek": ("Loose the Eels", "Pit Eel"),
    "Queen Sythara": ("Guard!", "Throne Royal Guard"),
    "Chimney-Mother": ("The Eggs Hatch", "Vent Scuttler"),
    "Expedition Leader Sefa Tuilagi": ("The Expedition Answers", "Drowned Expeditioner"),
    "The Last Lamplighter": ("Light the Lamps", "Lantern Wisp"),
    "The Thrall-Mother": ("More of Them", "Sealed-City Thrall"),
}

A, W = "armor", "weapon"
LOOT = {
    # ------------------------------------------------------------------------------------------ the Drowned Fleet
    "Bosun Corrigan, the Barnacle-Bound": [
        ("Corrigan's Boarding Axe", "main_hand", W, "axe_1h", "strength_haste"),
        ("Barnacle-Crusted Breastplate", "chest", A, "plate", "tank"),
        ("Bosun's Pea Coat", "chest", A, "leather", "feral"),
        ("Pearl-Eye Pendant", "neck", A, None, "hunter_crit")],
    "The Weeping Figurehead": [
        ("Figurehead's Lament", "off_hand", W, "tome", "tide_healer"),
        ("Flaking Gilt Mantle", "shoulder", A, "cloth", "frost"),
        ("Figurehead's Broken Shackles", "wrist", A, "plate", "crusader"),
        ("Bow-Wave Leggings", "legs", A, "mail", "mail_caster")],
    "Old Grindtooth": [
        ("Grindtooth's Broken Fang", "main_hand", W, "dagger", "assassin"),
        ("Moray-Skin Jerkin", "chest", A, "leather", "agility"),
        ("Cannon-Deck Greaves", "feet", A, "plate", "strength"),
        ("Hooked-Lip Ring", "ring", A, None, "strength_crit")],
    "Number Nine": [
        ("Salvage Drill Arm", "main_hand", W, "fist_weapon", "rogue_crit"),
        ("Riveted Diving Helm", "head", A, "plate", "shield_tank"),
        ("Pressure-Suit Gauntlets", "hands", A, "mail", "hunter_precise"),
        ("Cut Air Hose Belt", "waist", A, "leather", "wildheart")],
    "Ezra Vane, the Whaler's Ghost": [
        ("Vane's Whaling Harpoon", "main_hand", W, "polearm", "agility"),
        ("Oilskin of the Lost Whaler", "chest", A, "mail", "hunter"),
        ("Try-Pot Gloves", "hands", A, "cloth", "fire"),
        ("Scrimshaw Charm", "neck", A, None, "spirit_healer")],
    "The Drowned Chaplain": [
        ("Chaplain's Bell-Clapper", "main_hand", W, "mace_1h", "holy"),
        ("Weed-Green Cassock", "chest", A, "cloth", "high_healer"),
        ("Burial-at-Sea Sandals", "feet", A, "leather", "healer"),
        ("Hooded Lantern Cowl", "head", A, "cloth", "shadow")],
    "The Tallyman": [
        ("The Tallyman's Nail", "ranged", W, "wand", "void"),
        ("Rope-Knotted Leggings", "legs", A, "leather", "rogue_crit"),
        ("Tally-Scratched Pauldrons", "shoulder", A, "plate", "strength_hit"),
        ("Sackcloth Shroud", "back", A, None, "caster_crit")],
    "Admiral Halloway Grey": [
        ("The Admiral's Cutlass", "main_hand", W, "sword_1h", "strength_crit"),
        ("Grey's Brass Spyglass", "ranged", W, "gun", "hunter_crit"),
        ("Coral-Crusted Dress Coat", "chest", A, "cloth", "arcane"),
        ("Epaulettes of the Lost Fleet", "shoulder", A, "mail", "tide_healer")],
    # ------------------------------------------------------------------------------------------ the Tide-Spire
    "Spire-Captain Nethiss": [
        ("Nethiss's Shell Shield", "off_hand", W, "shield", "shield_tank"),
        ("Four-Arm Bracers", "wrist", A, "mail", "agility"),
        ("Myrmidon Captain's Helm", "head", A, "plate", "strength"),
        ("Crowned-Eel Signet", "ring", A, None, "precise_caster")],
    "Hisska the Brood-Tender": [
        ("Brood-Tender's Hooked Staff", "main_hand", W, "staff", "nature"),
        ("Egg-Sac Harness", "chest", A, "leather", "wildheart"),
        ("Venom-Stained Gloves", "hands", A, "leather", "assassin"),
        ("Hatchling-Coil Bracelet", "wrist", A, "cloth", "spirit_healer")],
    "The Holdfast Colossus": [
        ("Holdfast Root-Maul", "main_hand", W, "mace_2h", "bruiser"),
        ("Kelp-Woven Legguards", "legs", A, "leather", "bear"),
        ("Gas-Bladder Girdle", "waist", A, "mail", "mail_caster"),
        ("Amber-Eye Pendant", "neck", A, None, "tank_any")],
    "Siren Lyssara": [
        ("Lyssara's Spiral Conch", "off_hand", W, "tome", "caster_crit"),
        ("Siren-Silk Robe", "chest", A, "cloth", "arcane_crit"),
        ("Veil-Fin Treads", "feet", A, "cloth", "healer"),
        ("Gold Circlet of the Song", "head", A, "mail", "tide_healer")],
    "Tidehunter Vashaal": [
        ("Vashaal's Barbed Harpoon", "main_hand", W, "polearm", "hunter"),
        ("Weighted Net Launcher", "ranged", W, "crossbow", "hunter_precise"),
        ("Shark-Hood Cowl", "head", A, "leather", "agility"),
        ("Shark-Tooth Necklace", "neck", A, None, "rogue_crit")],
    "The Column-Warden": [
        ("Spiral-Carved Column Staff", "main_hand", W, "staff", "arcane"),
        ("Pale Stone Gauntlets", "hands", A, "plate", "tank"),
        ("Glyph-Lit Mantle", "shoulder", A, "leather", "healer"),
        ("Cold Cyan Band", "ring", A, None, "haste_caster")],
    "Lady Iskarra, the Queen's Hand": [
        ("Staff of the Queen's Hand", "main_hand", W, "staff", "frost"),
        ("Gold-Scale Gown", "chest", A, "cloth", "precise_caster"),
        ("Iskarra's Coral Greaves", "legs", A, "plate", "crusader_crit"),
        ("Violet Tide Cloak", "back", A, None, "agility")],
    # ------------------------------------------------------------------------------------------ the Coral Throne
    "Gate-Captain Zhaal": [
        ("Zhaal's Gate-Spear", "main_hand", W, "polearm", "strength_hit"),
        ("Coral Tower Shield", "off_hand", W, "shield", "tank_weapon"),
        ("Fin-Crested Greathelm", "head", A, "plate", "tank_any"),
        ("Gate-Captain's Sabatons", "feet", A, "mail", "hunter_crit")],
    "Eelmaster Ssorvek": [
        ("Ssorvek's Hooked Rod", "main_hand", W, "mace_1h", "strength_haste"),
        ("Eel-Handler's Gloves", "hands", A, "leather", "feral"),
        ("Kessa's Shed Skin", "back", A, None, "rogue_crit"),
        ("Pit-Keeper's Belt", "waist", A, "plate", "plate_healer")],
    "Tidecaller Nyssa": [
        ("Nyssa's Great Conch", "main_hand", W, "staff", "tide_healer"),
        ("Pearl-Braided Cowl", "head", A, "cloth", "spirit_caster"),
        ("Song-Light Bracers", "wrist", A, "mail", "mail_caster"),
        ("Choir-Ring of the Court", "ring", A, None, "high_healer")],
    "The Coral Executioner": [
        ("The Headsman's Coral Axe", "main_hand", W, "axe_2h", "strength_crit"),
        ("Executioner's Black Hood", "head", A, "leather", "assassin"),
        ("Chain-Wrapped Legplates", "legs", A, "plate", "strength"),
        ("Block-Side Wristwraps", "wrist", A, "cloth", "shadow")],
    "Court Sorceress Ilvaree": [
        ("Ilvaree's Pearl Wand", "ranged", W, "wand", "arcane_crit"),
        ("Sea-Silk Court Robes", "chest", A, "cloth", "haste_caster"),
        ("Fin-Crown of the Library", "head", A, "cloth", "fire"),
        ("Pearl-Sealed Girdle", "waist", A, "leather", "healer")],
    "The First Sentinel": [
        ("Sentinel-Script Greatsword", "main_hand", W, "sword_2h", "strength_haste"),
        ("Old City Stonemail", "chest", A, "mail", "hunter_crit"),
        ("Gauntlets of the Older City", "hands", A, "plate", "crusader"),
        ("Cyan Script Choker", "neck", A, None, "arcane")],
    "Prince Thalassar": [
        ("Thalassar's Left Blade", "main_hand", W, "sword_1h", "agility"),
        ("Thalassar's Right Blade", "main_hand", W, "dagger", "rogue_crit"),
        ("Princely Gold Hauberk", "chest", A, "mail", "hunter_precise"),
        ("Heir's Coral Circlet", "head", A, "leather", "wildheart")],
    "Queen Sythara": [
        ("Trident of the Brine Court", "main_hand", W, "polearm", "strength_crit"),
        ("Sythara's Crowned-Eel Crown", "head", A, "cloth", "frost"),
        ("Six-Armed Regalia", "chest", A, "plate", "plate_healer"),
        ("Signet of the Queen", "ring", A, None, "agility")],
    # ------------------------------------------------------------------------------------------ the Black Chimneys
    "Chimney-Mother": [
        ("Yeti-Crab Pincer", "main_hand", W, "fist_weapon", "agility"),
        ("Bacteria-Furred Bracers", "wrist", A, "leather", "nature"),
        ("Egg-Clutch Legguards", "legs", A, "mail", "tide_healer"),
        ("Pale Shell Pauldrons", "shoulder", A, "plate", "tank")],
    "Smoulderheart": [
        ("Smoker's Black Maul", "main_hand", W, "mace_2h", "strength"),
        ("Sulphur-Crust Shoulders", "shoulder", A, "mail", "hunter"),
        ("Smoke-Hair Cowl", "head", A, "cloth", "fire"),
        ("Glowing Crack Band", "ring", A, None, "caster_crit")],
    "Expedition Leader Sefa Tuilagi": [
        ("Sefa's Pressure Harpoon Gun", "ranged", W, "gun", "hunter"),
        ("Brass Deep-Diving Suit", "chest", A, "plate", "strength_hit"),
        ("Expedition Log Satchel Strap", "waist", A, "cloth", "spirit_healer"),
        ("Tatau-Wrapped Handguards", "hands", A, "leather", "rogue_crit")],
    "The Gulper King": [
        ("Gulper's Hinged Jaw", "off_hand", W, "shield", "shield_tank"),
        ("Tail-Light Wand", "ranged", W, "wand", "fire"),
        ("Gullet-Hide Boots", "feet", A, "leather", "feral"),
        ("Gulper-Skin Cloak", "back", A, None, "strength_crit")],
    "The Long Chain": [
        ("Siphonophore Lash", "main_hand", W, "dagger", "dark_haste"),
        ("Bell-Light Robe", "chest", A, "cloth", "healer"),
        ("Stinging Tendril Gloves", "hands", A, "mail", "mail_caster"),
        ("Chain of Glowing Bells", "neck", A, None, "nature")],
    "The Deepglass Warden": [
        ("Deepglass Blade", "main_hand", W, "sword_2h", "strength_crit"),
        ("Faceted Glass Greaves", "legs", A, "plate", "shield_tank"),
        ("Glass-Shard Jerkin", "chest", A, "leather", "assassin"),
        ("Light-Through-Glass Lens", "off_hand", W, "tome", "precise_caster")],
    "Kettleheart, the Vent's Core": [
        ("Heart of the Kettle", "main_hand", W, "staff", "fire"),
        ("Magma-Forged Warplate", "chest", A, "plate", "strength_haste"),
        ("Chimney-Ring Mantle", "shoulder", A, "leather", "agility"),
        ("Pressure-Seal Hauberk", "chest", A, "mail", "hunter_crit")],
    # ------------------------------------------------------------------------------------------ the Drowned Lantern
    "The Door-Warden Who Waited": [
        ("The Warden's Pale Glaive", "main_hand", W, "polearm", "tank_weapon"),
        ("Silt-Crusted Scale Leggings", "legs", A, "mail", "agility"),
        ("Pale Scale Breastplate", "chest", A, "plate", "crusader_crit"),
        ("Door-Warden's Seal", "ring", A, None, "tank")],
    "The Last Lamplighter": [
        ("Lamplighter's Long Pole", "main_hand", W, "staff", "shadow"),
        ("Pearl-Cage Lantern", "off_hand", W, "tome", "spirit_caster"),
        ("Grey Lamplighter's Gloves", "hands", A, "cloth", "hex"),
        ("Moth-Light Wristguards", "wrist", A, "leather", "agility")],
    "The Dimmed Chorister": [
        ("Stitched-Song Wand", "ranged", W, "wand", "shadow"),
        ("Chorister's Fin-Robes", "chest", A, "cloth", "spirit_healer"),
        ("Throat-Light Choker", "neck", A, None, "holy"),
        ("Hushed Treads", "feet", A, "mail", "hunter_precise")],
    "The Hollow Archivist": [
        ("Archivist's Spiral Tablet", "off_hand", W, "tome", "arcane"),
        ("Hollow-Shell Mantle", "shoulder", A, "cloth", "precise_caster"),
        ("Leaking-Light Girdle", "waist", A, "mail", "tide_healer"),
        ("Record-Keeper's Boots", "feet", A, "plate", "plate_healer")],
    "The Keeper Who Stayed": [
        ("Kept Light", "main_hand", W, "mace_1h", "high_healer"),
        ("Swollen Gold Raiment", "chest", A, "leather", "wildheart"),
        ("Fin-Crest Crown", "head", A, "mail", "hunter"),
        ("Stored-Light Cloak", "back", A, None, "holy")],
    "The Thrall-Mother": [
        ("Many-Handed Cleaver", "main_hand", W, "axe_1h", "strength_crit"),
        ("Drowned-Bodies Bulwark", "off_hand", W, "shield", "tank_weapon"),
        ("Silt-Grey Wrappings", "legs", A, "cloth", "void"),
        ("Grasping Gauntlets", "hands", A, "leather", "bear")],
    "The Elder of the Unlit Light": [
        ("Council Tablet of the Unlit", "off_hand", W, "tome", "hex"),
        ("Unlit Council Robes", "chest", A, "cloth", "dark_haste"),
        ("Grey-Violet Circlet", "head", A, "plate", "crusader"),
        ("Elder's Cold Signet", "ring", A, None, "spirit_healer")],
    "The First Lantern": [
        ("The First Lantern's Bar", "main_hand", W, "staff", "spirit_caster"),
        ("Bone-Coral Cage Helm", "head", A, "plate", "tank_any"),
        ("Tendril-Hung Vestments", "chest", A, "leather", "rogue_crit"),
        ("Cold-Light Pendant", "neck", A, None, "haste_caster")],
}
#: two of a boss's four drop each kill
DROPS_PER_KILL = 2

#: the Atlas: each dungeon's lore, and a line per boss
LORE = {
    D.FLEET: ("Ships from every sea there ever was came down on the Outer Reef when the world turned over, and the "
              "reef kept them. Whalers out of Nantucket, Kul Tiran men-of-war, a goblin salvage barge and things nobody "
              "can name lie hull on hull under the Brass Graveyard. The crews stayed at their stations. Something in "
              "the holds has been counting them ever since, and lately it's started counting the divers too."),
    D.SPIRE: ("The naga didn't build the Tide-Spire. They found it in the Holdfasts: a ring of halls round a spire of "
              "pale stone, carved in spirals nobody living can read, already old when the Brine Court was young. Queen "
              "Sythara gave it to her Hand, Lady Iskarra, and Iskarra made it an outpost. The kelp has grown in through "
              "every window, and the carvings in the middle have started to glow again."),
    D.THRONE: ("Queen Sythara's palace was grown from living coral over a city that was here first. The Court's "
               "guards hold the gate, her eelmasters keep the pits, her singers and her sorceress have their courts "
               "along the avenue, and her son waits for the throne. Under all of it is the older city, and its last "
               "sentinel, which the naga have bolted into their service. The Oaren won't say whose city it was. They "
               "don't have to."),
    D.CHIMNEYS: ("Out past the Glow Plains the black smokers have built a roof over themselves out of their own "
                 "minerals, and under it the water's hot enough to cook in. A Deepcaller expedition went in to map the "
                 "vents two months ago, and only its leader's voice came back out, on a line that wasn't connected to "
                 "anything. The things that live in the Chimneys like the heat. The thing at the middle of them makes "
                 "it."),
    D.LANTERN: ("Some of the Oaren didn't leave with the rest. They went down into the trench, into the city on the "
                "Lantern Floor, and sealed the door behind them from the inside. The council in Tidelight says they "
                "stayed to keep something. Lastglow's wardens have listened at that door for longer than the Court has "
                "existed, and for all that time there was nothing to hear. Now the lights inside have gone the wrong "
                "colour, and something in there has started counting."),
}
BOSS_LORE = {
    "Bosun Corrigan, the Barnacle-Bound": "He kept the deck of a Liverpool merchantman for thirty years. The barnacles "
                                          "have kept him for longer.",
    "The Weeping Figurehead": "She was carved for a ship's bow and named for the captain's wife. When the ship went "
                              "down, she pulled free and walked.",
    "Old Grindtooth": "A moray older than the wrecks, who moved into a cannon on the gun deck and treats the whole deck "
                      "as his.",
    "Number Nine": "Grindla's ninth salvage suit. The diver inside it was never found. The suit came back on its own.",
    "Ezra Vane, the Whaler's Ghost": "A Nantucket harpooner who went over the side in 1841 and came up here, still "
                                     "holding his iron.",
    "The Drowned Chaplain": "He rang the ship's bell for every burial at sea. He's still ringing it, and the drowned "
                            "still come.",
    "The Tallyman": "Nobody built it and nobody sailed with it. It turned up in the holds, and it counts.",
    "Admiral Halloway Grey": "He brought a whole fleet onto this reef, and he hasn't forgiven the sea, the reef or his "
                             "crews.",
    "Spire-Captain Nethiss": "Iskarra's captain, who holds the Barracks Ring with four blades and no patience.",
    "Hisska the Brood-Tender": "She raises coilspawn in the old pools for Grandmother Coil, and she loves every one of "
                               "them.",
    "The Holdfast Colossus": "The kelp that grew in through the spire's windows woke up, and it's very big.",
    "Siren Lyssara": "Iskarra's singer, whose songs have drowned more Deepcallers than any blade in the Court.",
    "Tidehunter Vashaal": "He hunts sharks for sport and divers for the queen. He prefers the sharks.",
    "The Column-Warden": "The spire's own guardian, older than the naga, and only now remembering what it was built to "
                         "do.",
    "Lady Iskarra, the Queen's Hand": "Sythara's Hand, who speaks for the queen in the kelp and enjoys it.",
    "Gate-Captain Zhaal": "He's held the Throne Door for forty years, and no one's walked through it uninvited.",
    "Eelmaster Ssorvek": "The queen's eelmaster, and his favourite, Kessa, who's never once been on a lead.",
    "Tidecaller Nyssa": "The Court's first singer. The whisper under her songs is the part she didn't write.",
    "The Coral Executioner": "Nobody's seen his face. Everybody who's met him has seen his axe.",
    "Court Sorceress Ilvaree": "She keeps the queen's library of pearls, and a few of the pearls have people in them.",
    "The First Sentinel": "The older city's last guardian, chained into the naga's service. It hasn't forgotten who "
                          "made it.",
    "Prince Thalassar": "Sythara's son, fast and vain and dangerous, and in a hurry to be king.",
    "Queen Sythara": "The Brine Court's queen, who wants the whole sea and is sitting on a secret.",
    "Chimney-Mother": "A crab as big as a cart, carrying her eggs in the hottest water she can find.",
    "Smoulderheart": "A black smoker that got up and walked. It's still smoking.",
    "Expedition Leader Sefa Tuilagi": "He led the Deepcallers' vent survey. He's still talking on the line, but it "
                                      "isn't his voice.",
    "The Gulper King": "The biggest gulper eel anyone's seen. It can swallow a diver whole, and it has.",
    "The Long Chain": "One animal, or a colony of a thousand. It's long enough to loop the whole Drift.",
    "The Deepglass Warden": "Black glass that the vents made into a shape and lit from inside. It guards the field it "
                            "came from.",
    "Kettleheart, the Vent's Core": "The heat at the middle of the Chimneys, alive and under enormous pressure.",
    "The Door-Warden Who Waited": "She was told to keep the door until she was relieved. Nobody ever came.",
    "The Last Lamplighter": "He still lights the city's lamps every evening. They just don't light the way they should.",
    "The Dimmed Chorister": "Somebody stitched her mouth shut to stop her singing. Her light sings anyway.",
    "The Hollow Archivist": "He kept the sealed city's records, and the records ate him from the inside out.",
    "The Keeper Who Stayed": "He kept the city's light when everyone else's went out, and he's kept far too much of it.",
    "The Thrall-Mother": "The drowned of every age in the trench, sailors and divers and Oaren, grown into one.",
    "The Elder of the Unlit Light": "The last of the sealed city's council, and the one who voted to stay.",
    "The First Lantern": "The great lantern of the sealed city. Whatever the Oaren stayed to keep is inside it.",
}
