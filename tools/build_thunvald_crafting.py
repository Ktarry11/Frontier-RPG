#!/usr/bin/env python3
"""Crafting 325 to 350: Thunvald's. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=.:tools python3 tools/build_thunvald_crafting.py

Kyle, 29 Dec 2026: "Expand out crafting from.325 to 350...I guess new.materials?", "open world in the entire continent should have crafting materials etc.", and then "Not every country. Too much. Treat it like a few new materials max."
So it's four, the same four in every country: STORMVEINED ORE (with a Stormglass in it now and then), STORMWEAVE CLOTH off people, BEHEMOTH LEATHER off beasts, and one herb, the STARPETAL BLOOM. He drew all of their pictures a long time ago, and nothing had ever
used them. What the raids leave behind (cooled_iron_band, unforged_link, drowned_iron, crown_gold) goes into the best of it.

THREE STEPS   328  rare, item level 80, from the trainer      338  rare, item level 83, from the trainer      350  epic, item level 86, and the pattern's on a raid's boss
THE RANK is Grandmaster, and it goes to 350. Nobody's trainer mentions it, or any of this, until Thunvald's open (world/profession_manager.shut).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_sea_patterns as SP  # noqa: E402
import build_sea_recipes as SR  # noqa: E402
import thunvald_crafting_more as MORE  # noqa: E402

A, W, HOUR = "armor", "weapon", 3600
S1, S2, S3 = (328, 80, "rare"), (338, 83, "rare"), (350, 86, "epic")
COUNTRIES = ("skarhavn", "vidmark", "sunnavang", "barskog", "kvernfoss", "haugland", "stenhald", "regndal", "holmgang", "stenmel", "tordenvik", "myrvann", "glodmark", "nordglim", "isbrodd", "dypnatt", "sotviken", "hjarteslag", "kongsfall")
#: the four, as they'll be from now on: id -> what changes in its record
MATERIALS = {
    "ore_stormveined": {"skill_range": [325, 340, 355, 370], "sell_price": 460, "description": "Blue-gray rock with a vein of lightning down the middle, and it's still going. It hums. Thunvald's full of it, and nobody leaves it near a compass."},
    "bar_stormveined": {"skill_range": [325, 340, 355, 370], "sell_price": 920, "description": "You've got to pour it in between the flashes. It's lighter than steel, and your hair stands up."},
    "cloth_stormweave": {"skill_range": [325, 340, 355, 370], "sell_price": 420},
    "bolt_stormweave": {"skill_range": [330, 345, 360, 375], "sell_price": 1300},
    "leather_behemoth": {"skill_range": [325, 340, 355, 370], "sell_price": 460, "description": "It's off something as big as a barn. It's as thick as your hand, and it's been rained on by experts."},
    "herb_starpetal_bloom": {"name": "Starpetal Bloom", "material_type": "herb", "profession": "herbalism", "tier": "endgame", "skill_range": [325, 340, 355, 370], "sell_price": 560, "stack_limit": 20, "icon_id": "starpetal_bloom",
                             "description": "It only opens above the clouds, and it shuts if you talk to it. There's a bit of light left on your fingers afterward."},
}
#: and nine more (Kyle, 30 Dec: "Add 2 more crafting materials for 325 to 350 then expand our crafting more. 1 new material is too little"): two more ores, herbs, cloths and hides, and a wood
_R = [325, 340, 355, 370]
MATERIALS.update({
    "ore_starforged_iron": {"skill_range": [330, 345, 360, 375], "sell_price": 480, "description": "They tip the slag off the edge in Glodmark, and some of it lands on the way down. It's come through the sky once already, and it's not afraid of you."},
    "bar_starforged_iron": {"skill_range": [330, 345, 360, 375], "sell_price": 960, "description": "It's nearly black, and there are sparks in it that never go out."},
    "ore_sunforged_gold": {"skill_range": _R, "sell_price": 470, "description": "It's warm. If you leave it on a windowsill it's warmer."},
    "bar_sunforged_gold": {"skill_range": _R, "sell_price": 940, "description": "The giants use it for door handles, so nobody has cold hands in the morning."},
    "cloth_titanweave": {"skill_range": [330, 345, 360, 375], "sell_price": 430, "description": "It's a giant's shirt, or a corner of one. Every thread's as thick as string."},
    "bolt_titanweave": {"skill_range": [335, 350, 365, 380], "sell_price": 1330, "description": "You've got to unpick it, and comb it, and start again. It'll outlast the loom."},
    "cloth_ghostgauze": {"skill_range": [332, 347, 362, 377], "sell_price": 440, "description": "Somebody's washed a cloud and hung it out. You can see your hand through it, and your hand looks better."},
    "bolt_ghostgauze": {"skill_range": [337, 352, 367, 382], "sell_price": 1360, "description": "Put something heavy on it, or it goes up to the ceiling."},
    "leather_frostwyrm": {"skill_range": [330, 345, 360, 375], "sell_price": 480, "description": "It's still cold. You can keep milk in it."},
    "leather_thunderlizard": {"skill_range": [330, 345, 360, 375], "sell_price": 480, "description": "The stripes are where the lightning went in. It didn't mind."},
    "herb_frostveil_bloom": {"name": "Frostveil Bloom", "material_type": "herb", "profession": "herbalism", "tier": "endgame", "skill_range": [330, 345, 360, 375], "sell_price": 580, "stack_limit": 20, "icon_id": "frostveil_bloom",
                             "description": "It grows under the snow and pushes it up like a hat. Pick it with your gloves on."},
    "herb_sunfire_lily": {"name": "Sunfire Lily", "material_type": "herb", "profession": "herbalism", "tier": "endgame", "skill_range": _R, "sell_price": 580, "stack_limit": 20, "icon_id": "sunfire_lily",
                          "description": "It turns to face the sun, and at night it turns to face whoever's got the lamp."},
    "wood_sylvanheart_tree": {"skill_range": _R, "sell_price": 460, "description": "The heartwood's green, and it stays green. Barskog people say good morning to the tree first."},
    "plank_sylvanheart": {"skill_range": [328, 343, 358, 373], "sell_price": 980, "description": "It bends the way you ask it to, if you've asked nicely."},
})
STAR, SUN, TITAN, GAUZE, WYRM, THUNDER, FROST, LILY = "bar_starforged_iron", "bar_sunforged_gold", "bolt_titanweave", "bolt_ghostgauze", "leather_frostwyrm", "leather_thunderlizard", "herb_frostveil_bloom", "herb_sunfire_lily"
SUNSTONE, STARFALL = "gem_sunstone", "gem_starfall_diamond"
#: where each of them grows. Stormveined Ore and Starpetal are everywhere; the rest have countries of their own
STARS = {"glodmark", "nordglim", "isbrodd", "haugland", "barskog", "holmgang", "stenhald", "skarhavn", "hjarteslag", "sotviken"}
SUNS = {"kongsfall", "sunnavang", "vidmark", "stenmel", "kvernfoss", "regndal", "tordenvik", "myrvann", "dypnatt", "glodmark"}
COLD = {"nordglim", "isbrodd", "skarhavn", "haugland", "barskog", "holmgang", "stenhald", "dypnatt", "hjarteslag", "tordenvik"}
WARM = {"sunnavang", "vidmark", "kvernfoss", "stenmel", "regndal", "glodmark", "kongsfall", "sotviken", "myrvann"}
WOODS = {"barskog", "kvernfoss", "regndal", "sunnavang", "haugland", "dypnatt", "myrvann", "nordglim", "vidmark"}
GROWS = (("ore_stormveined", None, 3), ("herb_starpetal_bloom", None, 2), ("ore_starforged_iron", STARS, 3), ("ore_sunforged_gold", SUNS, 3), ("herb_frostveil_bloom", COLD, 3), ("herb_sunfire_lily", WARM, 3), ("wood_sylvanheart_tree", WOODS, 4))
IRON, LINK, DROWNED, GOLD = "cooled_iron_band", "unforged_link", "drowned_iron", "crown_gold"
BAR, BOLT, HIDE, HERB, GLASS, PLANK = "bar_stormveined", "bolt_stormweave", "leather_behemoth", "herb_starpetal_bloom", "gem_stormglass", "plank_sylvanheart"
#: what each trade puts into a piece at each step. The raid's own is added to the last one
INPUTS = {
    "blacksmithing": ({BAR: 12}, {BAR: 16, GLASS: 1}, {BAR: 20, GLASS: 2}), "leatherworking": ({HIDE: 14, BAR: 2}, {HIDE: 18, BAR: 3}, {HIDE: 22, BAR: 4, GLASS: 1}), "tailoring": ({BOLT: 8}, {BOLT: 11, HERB: 3}, {BOLT: 14, HERB: 6, GLASS: 1}),
    "woodworking": ({PLANK: 12, BAR: 4}, {PLANK: 16, BAR: 6}, {PLANK: 18, BAR: 10, GLASS: 1}), "jewelcrafting": ({BAR: 4, GLASS: 1}, {BAR: 5, GLASS: 2}, {BAR: 6, GLASS: 3}), "engineering": ({BAR: 10, "part_pressure_valve": 2}, {BAR: 12, "part_pressure_valve": 3, GLASS: 1}, {BAR: 16, "part_pressure_valve": 4, GLASS: 2}),
}
RAID_SHARE = 5
#: whose color they're turned to: the whale's, the Three Nights', the deep's, and the kings'
#: the taught pieces whose picture was the wrong thing (a turban on a plate helm), or the same as another's here
PICTURE = {"thc_stormveined_warhelm": "gear_inv_helmet_22", "thc_stormweave_cowl": "gear_inv_helmet_29", "thc_cloudspotters_goggles": "gear_wow_head_goggles_cloth_6", "thc_starforged_gauntlets": "gear_inv_gauntlets_31",
           "thc_sunforged_gauntlets": "gear_inv_gauntlets_10", "thc_thunderlizard_tunic": "gear_inv_chest_leather_08", "thc_thunderlizard_spaulders": "gear_inv_shoulder_15", "thc_ghostgauze_slippers": "gear_wow_boots_cloth_grey",
           "thc_starforged_pistol": "gear_wow_gun_rifle_10"}
#: ...and a few that are a copy of one of the game's, in their own color
TINTED = {"thc_idol_of_the_first_acorn": ("gear_epic_cb_acorn_from_a_dream", .3), "thc_giants_thimble": ("gear_epic_cb_cursed_thimble", .6), "thc_giants_marble": ("cb_pearl", .55), "thc_totem_of_the_weathercock": ("gear_craft_totem_of_the_loud_sky", .58)}
FROM = {"thc_heartsong_hauberk": "gear_epic_crafted_pythonscale_hauberk", "thc_auctioneers_turban": "gear_inv_helmet_63", "thc_threshing_pole": "gear_inv_staff_21", "thc_storm_crown_staff": "gear_inv_staff_26", "thc_last_giant_shield": "gear_epic_shield_2", "thc_unforged_blade": "gear_epic_sword_2h_2", "thc_long_evening_cloak": "gear_epic_fq_banner_cloak_of_the_silver_vow", "thc_house_eaters_goggles": "gear_epic_crafted_sylvanite_gyro_goggles"}
HUES = {IRON: 0.55, LINK: 0.78, DROWNED: 0.46, GOLD: 0.12}
#: (id, trade, name, slot, kind, type, identity, step, what it says, the boss with the pattern, and what that raid leaves behind)
GEAR = [
    ("thc_stormveined_greaves", "blacksmithing", "Stormveined Greaves", "feet", A, "plate", "strength_hit", S1, "They spark when you're in a hurry.", None, None),
    ("thc_stormveined_girdle", "blacksmithing", "Stormveined Girdle", "waist", A, "plate", "tank", S1, "It hums against your ribs. You'll miss it when it's off.", None, None),
    ("thc_stormveined_warhelm", "blacksmithing", "Stormveined Warhelm", "head", A, "plate", "crusader", S2, "It's a good helm, in any weather, and it's usually brought some.", None, None),
    ("thc_stormveined_longblade", "blacksmithing", "Stormveined Longblade", "main_hand", W, "sword_1h", "strength_haste", S2, "There's a flash, and then there's the sword.", None, None),
    ("thc_behemoth_boots", "leatherworking", "Behemoth-Hide Boots", "feet", A, "leather", "agility", S1, "They've left some very deep footprints, and not by themselves.", None, None),
    ("thc_behemoth_coif", "leatherworking", "Behemoth-Hide Coif", "head", A, "mail", "hunter_crit", S1, "It's got an ear on. It isn't yours.", None, None),
    ("thc_behemoth_wraps", "leatherworking", "Behemoth-Hide Wraps", "wrist", A, "leather", "arcane_crit", S2, "The runes had to be put on with a chisel.", None, None),
    ("thc_behemoth_harness", "leatherworking", "Behemoth-Hide Harness", "chest", A, "leather", "bear", S2, "You could be sat on, in that, and you'd only be annoyed.", None, None),
    ("thc_stormweave_sash", "tailoring", "Stormweave Sash", "waist", A, "cloth", "haste_caster", S1, "It ties itself. You've got to hold still.", None, None),
    ("thc_stormweave_mitts", "tailoring", "Stormweave Mitts", "hands", A, "cloth", "healer", S1, "They tingle. Whoever you've got hold of says so as well.", None, None),
    ("thc_stormweave_cowl", "tailoring", "Stormweave Cowl", "head", A, "cloth", "caster_crit", S2, "It's always just about to rain in there.", None, None),
    ("thc_storm_strung_bow", "woodworking", "Storm-Strung Longbow", "ranged", W, "bow", "hunter_crit", S1, "The string's a bit of the vein, drawn out. Don't pluck it for fun.", None, None),
    ("thc_storm_shod_staff", "woodworking", "Storm-Shod Staff", "main_hand", W, "staff", "caster_crit", S2, "It's got an iron foot on, so you're always holding on to one end of it.", None, None),
    ("thc_stormglass_band", "jewelcrafting", "Stormglass Band", "ring", A, None, "strength_crit", S1, "The fork of lightning in it's pointing at somebody.", None, None),
    ("thc_stormglass_pendant", "jewelcrafting", "Stormglass Pendant", "neck", A, None, "high_healer", S2, "It gets warm a minute or so before you're needed.", None, None),
    ("thc_storm_coil_rifle", "engineering", "Storm-Coil Rifle", "ranged", W, "gun", "marksman", S2, "You don't pull the trigger. You let go of it.", None, None),
    # ---------------------------------------------------------------- and with something out of a raid in it
    ("thc_band_breaker_plate", "blacksmithing", "Breastplate of the Broken Bands", "chest", A, "plate", "strength_crit", S3, "There used to be four of them, and they'd gone round something. Now they go round you.", "Vargrind, the Iron Warden", IRON),
    ("thc_oath_iron_legguards", "blacksmithing", "Oath-Iron Legguards", "legs", A, "plate", "tank", S3, "They'd never let anybody by. They've promised.", "Vardulf Chainbearer", GOLD),
    ("thc_unforged_blade", "blacksmithing", "The Blade That Wasn't", "main_hand", W, "sword_2h", "strength_hit", S3, "Look at it from the one side, and you're only holding a handle.", "Haldan, the Forge King", LINK),
    ("thc_dawn_warden_helm", "blacksmithing", "Helm of the Open Window", "head", A, "plate", "plate_healer", S3, "Somebody's left a light on in it.", "Aurvald, Light of Lysby", GOLD),
    ("thc_drowned_jerkin", "leatherworking", "Four-Mile Jerkin", "chest", A, "leather", "rogue_crit", S3, "Nothing's as quiet as four miles down.", "Moragh the Lurker", DROWNED),
    ("thc_hart_king_leggings", "leatherworking", "Leggings of the Hart-King", "legs", A, "leather", "arcane_crit", S3, "There's a different month down each leg.", "Eirvind Hartsblood", GOLD),
    ("thc_heartsong_hauberk", "leatherworking", "Heartsong Hauberk", "chest", A, "mail", "tide_healer", S3, "It goes about once a minute, if you leave it be.", "Perlind, the Pearl Warden", IRON),
    ("thc_black_tide_leggings", "leatherworking", "Blacktide Mail Leggings", "legs", A, "mail", "hunter_crit", S3, "Four hundred voices, and they're all holding their breath.", "Velissa Blacktide", DROWNED),
    ("thc_three_nights_robe", "tailoring", "Robe of the Three Nights", "chest", A, "cloth", "haste_caster", S3, "It's gold, and it's violet, and it's red, and it depends on what you've been dreaming about.", "Morkvind, the Night Lord", LINK),
    ("thc_net_menders_raiment", "tailoring", "Net-Mender's Raiment", "chest", A, "cloth", "high_healer", S3, "\"If you fall,\" it says round the hem.", "Nobody's King", GOLD),
    ("thc_long_evening_cloak", "tailoring", "Cloak of the Long Evening", "back", A, "cloth", "caster_crit", S3, "It was a sail. It's been a good way up.", "Hrafnir Ironhook", IRON),
    ("thc_last_giant_shield", "woodworking", "The Last Giant's Door", "off_hand", W, "shield", "shield_tank", S3, "He'd held the bridge with it, until there wasn't a bridge.", "Vigmar, the Last Giant", LINK),
    ("thc_storm_crown_staff", "woodworking", "Staff of the Struck Oak", "main_hand", W, "staff", "caster", S3, "Nine times. It's still got its leaves on.", "Hrodgar Stormcrown", GOLD),
    ("thc_long_fall_bow", "woodworking", "The Long Fall", "ranged", W, "bow", "deadeye", S3, "You let go, and you count, and a good while later something lands.", "Uthgar, King of the Deep", DROWNED),
    ("thc_link_number_two", "jewelcrafting", "Link Number Two", "ring", A, None, "strength_haste", S3, "They never made another. You did.", "The Kings' Champions", LINK),
    ("thc_moonburn_choker", "jewelcrafting", "Moonburn Choker", "neck", A, None, "arcane_crit", S3, "She rolled a pearl out under the door for you, and you cut a stone to go with it.", "Sligra, the Lamprey Queen", IRON),
    ("thc_eighteen_signet", "jewelcrafting", "Signet of the Eighteen", "ring", A, None, "high_healer", S3, "There's a small crown cut in it, and it's got a dent.", "Thorkel, the Winter King", GOLD),
    ("thc_shell_cracker", "engineering", "Gholm's Tower Gun", "ranged", W, "gun", "sharpshooter", S3, "\"Something moved,\" it says on the stock, in somebody's best handwriting.", "Gholm Shellbreaker", DROWNED),
    ("thc_house_eaters_goggles", "engineering", "Goggles for Seeing Under the Bed", "head", A, "leather", "agility", S3, "There's nothing there. That's what they're for. You can go to sleep.", "Nidgrim, the House-Eater", LINK),
    # ================================================================ 30 Dec: more of it, out of the other nine
    ("thc_starforged_shoulders", "blacksmithing", "Starforged Shoulderguards", "shoulder", A, "plate", "bulwark", S1, "Leave them outside for a night before you wear them. They like it.", None, None),
    ("thc_starforged_gauntlets", "blacksmithing", "Starforged Gauntlets", "hands", A, "plate", "strength_crit", S1, "You could catch a falling star in them. Somebody did, and this is it.", None, None),
    ("thc_starforged_bracers", "blacksmithing", "Starforged Bracers", "wrist", A, "plate", "warblade", S2, "They were red hot for three days, and then all at once they weren't.", None, None),
    ("thc_starforged_maul", "blacksmithing", "Starforged Maul", "main_hand", W, "mace_2h", "strength_haste", S2, "It's already fallen out of the sky once. It knows how.", None, None),
    ("thc_starforged_dirk", "blacksmithing", "Starforged Dirk", "main_hand", W, "dagger", "rogue_crit", S1, "Nobody'll see it until the sparks.", None, None),
    ("thc_sunforged_breastplate", "blacksmithing", "Sunforged Breastplate", "chest", A, "plate", "plate_healer", S2, "It's like wearing a good breakfast.", None, None),
    ("thc_sunforged_gauntlets", "blacksmithing", "Sunforged Gauntlets", "hands", A, "plate", "plate_healer", S1, "Warm hands. Ask anybody who's ever been bandaged.", None, None),
    ("thc_sunforged_mace", "blacksmithing", "Sunforged Mace", "main_hand", W, "mace_1h", "high_healer", S2, "It's a door handle, really. It's opened a lot of doors.", None, None),
    ("thc_frostwyrm_hauberk", "leatherworking", "Frostwyrm Hauberk", "chest", A, "mail", "mail_caster", S2, "There's frost on the inside. You get used to it.", None, None),
    ("thc_frostwyrm_gloves", "leatherworking", "Frostwyrm Gloves", "hands", A, "mail", "tide_healer", S1, "They're very good on a fever.", None, None),
    ("thc_frostwyrm_leggings", "leatherworking", "Frostwyrm Leggings", "legs", A, "leather", "mender", S1, "They creak when you sit down, like a pond.", None, None),
    ("thc_frostwyrm_belt", "leatherworking", "Frostwyrm Belt", "waist", A, "leather", "caster_crit", S2, "Mind the buckle first thing in the morning.", None, None),
    ("thc_thunderlizard_tunic", "leatherworking", "Thunderlizard Tunic", "chest", A, "leather", "skirmisher", S2, "It's got yellow stripes, so nobody can say they weren't told.", None, None),
    ("thc_thunderlizard_grips", "leatherworking", "Thunderlizard Grips", "hands", A, "leather", "rogue_crit", S1, "Don't shake hands with anybody you like.", None, None),
    ("thc_thunderlizard_spaulders", "leatherworking", "Thunderlizard Spaulders", "shoulder", A, "mail", "marksman", S2, "Every hair on your neck's got an opinion.", None, None),
    ("thc_thunderlizard_girdle", "leatherworking", "Thunderlizard Girdle", "waist", A, "mail", "wildheart", S1, "It used to go round the lizard's ankle.", None, None),
    ("thc_titanweave_robe", "tailoring", "Titanweave Robe", "chest", A, "cloth", "battlemage", S2, "It was a handkerchief. There was enough left over for the sleeves.", None, None),
    ("thc_titanweave_mantle", "tailoring", "Titanweave Mantle", "shoulder", A, "cloth", "sturdy_caster", S1, "You could put a tray on each side.", None, None),
    ("thc_titanweave_cloak", "tailoring", "Titanweave Cloak", "back", A, "cloth", "tank_any", S2, "Arrows go in. They don't come out the other side.", None, None),
    ("thc_ghostgauze_leggings", "tailoring", "Ghostgauze Leggings", "legs", A, "cloth", "mender", S2, "There are three layers. Kongsfall's tailors insisted.", None, None),
    ("thc_ghostgauze_slippers", "tailoring", "Ghostgauze Slippers", "feet", A, "cloth", "spirit_healer", S1, "You don't leave any footprints, and you don't wake anybody.", None, None),
    ("thc_ghostgauze_shroud", "tailoring", "Ghostgauze Shawl", "back", A, "cloth", "healer", S1, "It weighs about as much as a good intention.", None, None),
    ("thc_sylvanheart_wand", "woodworking", "Sylvanheart Wand", "ranged", W, "wand", "caster", S1, "There's a leaf on the end. It's a different leaf every week.", None, None),
    ("thc_sylvanheart_crossbow", "woodworking", "Sylvanheart Crossbow", "ranged", W, "crossbow", "deadeye", S2, "It lets you know when it's ready. It creaks.", None, None),
    ("thc_sylvanheart_staff", "woodworking", "Sylvanheart Staff", "main_hand", W, "staff", "healer", S1, "Stand it in a bucket overnight and it'll put out a twig.", None, None),
    ("thc_sylvanheart_shield", "woodworking", "Sylvanheart Roundshield", "off_hand", W, "shield", "high_healer", S2, "Knock on it and something knocks back. It's a woodpecker.", None, None),
    ("thc_sunstone_ring", "jewelcrafting", "Sunstone Ring", "ring", A, None, "healer", S1, "It's got about an hour of daylight in it, if you're careful.", None, None),
    ("thc_starfall_choker", "jewelcrafting", "Starfall Choker", "neck", A, None, "skirmisher", S1, "Make a wish. No, before you put it on.", None, None),
    ("thc_starforged_band", "jewelcrafting", "Starforged Band", "ring", A, None, "tank_any", S2, "It's heavier than your hand, so you've always got one hand down.", None, None),
    ("thc_shooting_star_ring", "jewelcrafting", "Shooting Star Ring", "ring", A, None, "haste_caster", S2, "Blink, and it's on the other hand.", None, None),
    ("thc_cloudspotters_goggles", "engineering", "Cloud-Spotter's Goggles", "head", A, "cloth", "precise_caster", S1, "That one looks like a horse. That one is a horse.", None, None),
    ("thc_starforged_pistol", "engineering", "Starforged Hand Cannon", "ranged", W, "gun", "hunter_precise", S1, "It's called a hand cannon because you'll want both.", None, None),
    # ---- trinkets and relics, and every one of them does something
    ("thc_bottled_thunderclap", "engineering", "Bottled Thunderclap", "trinket", A, None, "strength_hit", S2, "There's a cork in it. Think about whether you want to.", None, None),
    ("thc_pocket_weathervane", "engineering", "Pocket Weathervane", "trinket", A, None, "marksman", S2, "It doesn't point at the wind. It points at trouble.", None, None),
    ("thc_lump_of_daylight", "jewelcrafting", "Lump of Daylight", "trinket", A, None, "high_healer", S2, "It fell off the edge of a morning.", None, None),
    ("thc_giants_marble", "jewelcrafting", "A Giant's Marble", "trinket", A, None, "caster_crit", S2, "Some giant's boy is missing his best one. It's got a whole storm in it.", None, None),
    ("thc_giants_thimble", "blacksmithing", "A Giant's Thimble", "trinket", A, None, "tank_any", S2, "You could wear it as a hat, and people have.", None, None),
    ("thc_libram_of_the_porch_lamp", "woodworking", "Libram of the Porch Lamp", "ranged", W, "libram", "high_healer", S2, "It only says one thing, and it's \"Come in.\"", None, None),
    ("thc_idol_of_the_first_acorn", "woodworking", "Idol of the First Acorn", "ranged", W, "idol", "mender", S2, "All of Barskog's supposed to have come out of it.", None, None),
    ("thc_totem_of_the_weathercock", "woodworking", "Totem of the Weathercock", "ranged", W, "totem", "mail_caster", S2, "It crows about a minute before the lightning.", None, None),
    # ---- the patterns off everybody who hadn't got one
    ("thc_harvest_axe", "blacksmithing", "The Harvestmaster's Spare", "main_hand", W, "axe_1h", "strength_crit", S3, "He had a rack of these, all the same length. He'd have noticed that one's gone.", "Harvestmaster Ulfgrim", IRON),
    ("thc_chain_pauldrons", "blacksmithing", "Pauldrons of One Long Chain", "shoulder", A, "plate", "warden", S3, "Count the links if you like. It's one, and it keeps going round.", "Jarnkett, the Chain Colossus", IRON),
    ("thc_quiet_song_leggings", "leatherworking", "Leggings of the Quiet Verse", "legs", A, "mail", "tide_healer", S3, "She'd sung it so softly that you thought it was you.", "Himmelhval, the Broken Chain", LINK),
    ("thc_statues_elbow", "blacksmithing", "The Statue's Elbow", "main_hand", W, "mace_2h", "strength_crit", S3, "He's got another. He'd like it if you didn't.", "Vemund, the Marble King", GOLD),
    ("thc_drowned_waders", "leatherworking", "Waders of the Low Hall", "feet", A, "leather", "assassin", S3, "They only leak on the inside.", "Sigvat, the Drowned King", GOLD),
    ("thc_weeping_gloves", "tailoring", "Gloves With a Clean Handkerchief", "hands", A, "cloth", "mender", S3, "It's tucked in the left one. It's always clean, and it's always the last.", "Sverker, the Weeping King", GOLD),
    ("thc_kind_light_grips", "leatherworking", "Grips of the Kind Light", "hands", A, "leather", "mender", S3, "Two of the lights wanted you to drown. That one only wanted you home.", "Arnbjorn, the Mire King", GOLD),
    ("thc_threshing_pole", "woodworking", "The Harvest King's Threshing Pole", "main_hand", W, "staff", "bear", S3, "It's got a swing to it. Everybody had better have eaten.", "Roald, the Harvest King", GOLD),
    ("thc_emberhand_tongs", "blacksmithing", "Emberhand's Hammer", "main_hand", W, "mace_1h", "tank", S3, "There's a hand burned into the handle. It fits yours.", "Haldan Emberhand", GOLD),
    ("thc_oath_on_a_string", "jewelcrafting", "The Oath, on a String", "neck", A, None, "tank_any", S3, "It's eighteen beads. If you hold it by one, you've got hold of them all.", "The Oath of Eighteen", GOLD),
    ("thc_mountain_treads", "blacksmithing", "Treads of the Walking Mountain", "feet", A, "plate", "vanguard", S3, "There's a small tree on the left one. Water it.", "Steingrund, the Walking Mountain", IRON),
    ("thc_thunderbird_mantle", "leatherworking", "Thunderbird Mantle", "shoulder", A, "mail", "mail_caster", S3, "The feathers all stand up a second before anybody else hears it.", "Valkra, the Thunderbird", LINK),
    ("thc_auctioneers_turban", "tailoring", "The Auctioneer's Turban", "head", A, "cloth", "caster", S3, "Going once. Going twice.", "Azhar of the Golden Mask", GOLD),
    ("thc_younger_sister", "blacksmithing", "Moonlight's Younger Sister", "main_hand", W, "sword_1h", "sharpshooter", S3, "He made two. He never talked about the other one, except to say she was quicker.", "Kagemori, the Moonlit Blade", LINK),
    ("thc_hive_shoulders", "leatherworking", "Shoulders of the Quiet Hive", "shoulder", A, "leather", "spirit_caster", S3, "They're asleep. Walk normally.", "Amberis, the Hive Queen", LINK),
    ("thc_comets_tail", "jewelcrafting", "The Comet's Tail", "ring", A, None, "precise_caster", S3, "It's hot at the front, and there's ice on the back.", "Cindrak, the Comet Drake", LINK),
    ("thc_brothers_breeches", "tailoring", "Breeches of the Two Brothers", "legs", A, "cloth", "battlemage", S3, "One leg's lava and one leg's ash, and they've had words.", "Brannok of the Lava", IRON),
    ("thc_mahouts_pike", "woodworking", "The Mahout's Pike", "main_hand", W, "polearm", "trailblazer", S3, "You can reach the ground with it from the top of an elephant.", "Mahagan the War Elephant", DROWNED),
    ("thc_eighth_arm", "engineering", "The Eighth Arm", "ranged", W, "crossbow", "hunter_crit", S3, "It'd had seven busy with the ship.", "Skagrath the Kraken", DROWNED),
]
#: which of the new ones a piece is made of, in place of the first ones: {id's start: {the old: the new}}. A raid's piece takes some of each
MADE_OF = {
    "thc_starforged": {BAR: STAR, GLASS: STARFALL}, "thc_starfall": {BAR: STAR, GLASS: STARFALL}, "thc_shooting_star": {BAR: STAR, GLASS: STARFALL}, "thc_sunforged": {BAR: SUN, GLASS: SUNSTONE}, "thc_sunstone": {BAR: SUN, GLASS: SUNSTONE}, "thc_lump_of": {BAR: SUN, GLASS: SUNSTONE},
    "thc_frostwyrm": {HIDE: WYRM}, "thc_thunderlizard": {HIDE: THUNDER}, "thc_titanweave": {BOLT: TITAN, HERB: LILY}, "thc_ghostgauze": {BOLT: GAUZE, HERB: FROST}, "thc_giants_thimble": {BAR: STAR, GLASS: STARFALL}, "thc_cloudspotters": {BAR: SUN},
    "thc_harvest_axe": {BAR: STAR}, "thc_chain_pauldrons": {BAR: STAR}, "thc_quiet_song": {HIDE: WYRM, GLASS: SUNSTONE}, "thc_statues_elbow": {BAR: STAR, GLASS: STARFALL}, "thc_drowned_waders": {HIDE: THUNDER}, "thc_weeping_gloves": {BOLT: GAUZE, HERB: FROST, GLASS: SUNSTONE},
    "thc_kind_light": {HIDE: WYRM, GLASS: SUNSTONE}, "thc_emberhand": {BAR: SUN, GLASS: SUNSTONE}, "thc_oath_on": {BAR: SUN, GLASS: SUNSTONE}, "thc_mountain_treads": {BAR: STAR}, "thc_thunderbird": {HIDE: THUNDER}, "thc_auctioneers": {BOLT: TITAN, HERB: LILY, GLASS: SUNSTONE},
    "thc_younger_sister": {BAR: STAR, GLASS: STARFALL}, "thc_hive": {HIDE: WYRM, GLASS: SUNSTONE}, "thc_comets": {BAR: STAR, GLASS: STARFALL}, "thc_brothers": {BOLT: TITAN, HERB: LILY}, "thc_mahouts": {BAR: STAR}, "thc_eighth": {BAR: STAR},
}


def made_of(rid, inputs):
    """The same list with the piece's own materials in it. (One that takes some of each splits its biggest pile six to four.)"""
    swap = next((v for k, v in MADE_OF.items() if rid.startswith(k)), {})
    both = bool(EXTRA.get(rid))
    out = {}
    for m, n in inputs.items():
        new = swap.get(m)
        if new and both and n >= 8:
            out[m] = out.get(m, 0) + n - round(n * .6)
            n = round(n * .6)
        out[new or m] = out.get(new or m, 0) + n
    return out


EXTRA = {g[0]: g[10] for g in GEAR if g[10]}
# ---- the second helping (tools/thunvald_crafting_more.py)
GEAR += MORE.GEAR
STUFF = {"HERB": HERB, "FROST": FROST, "LILY": LILY, "GLASS": GLASS, "SUNSTONE": SUNSTONE, "STARFALL": STARFALL, "BAR": BAR, "STAR": STAR, "SUN": SUN, "PLANK": PLANK}
_SWAPS = {"sun": {BAR: SUN, GLASS: SUNSTONE}, "star": {BAR: STAR, GLASS: STARFALL}, "titan": {BOLT: TITAN, HERB: LILY}, "wyrm": {HIDE: WYRM}}
MADE_OF.update({k: _SWAPS[v] for k, v in MORE.MADE.items()})


def _real(inputs):
    return {STUFF.get(k, k): n for k, n in inputs.items()}


def _proc(trig, ch, icd, eid, name, turns, mods, text, stacks=1):
    return {"trigger": trig, "chance": ch, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns, "potency": 0, "stat_mods": mods, "on_target": False, "max_stacks": stacks}}


#: what some of the raids' pieces do
PROCS = {
    "thc_band_breaker_plate": _proc("on_weapon_swing", 15, 4, "thc_a_band_goes", "A Band Goes", 4, {"crit_rating": 120}, "Your attacks have a 15% chance to break a band: 12% critical strike for 4 turns. Can't happen again for 4 turns."),
    "thc_unforged_blade": {"trigger": "on_weapon_swing", "chance": 12, "icd": 3, "extra_attack": True, "describe": "12% chance on each attack for the side that isn't there to land as well, and you attack again at once. Can't happen again for 3 turns."},
    "thc_oath_iron_legguards": _proc("on_damage_taken", 20, 5, "thc_promised", "I Promised", 4, {"damage_taken_pct": -0.08}, "When you're struck you have a 20% chance to keep your promise: 8% less damage taken for 4 turns. Can't happen again for 5 turns."),
    "thc_drowned_jerkin": _proc("on_weapon_swing", 25, 0, "thc_four_miles", "Four Miles Down", 8, {"attack_power": 30}, "Your attacks have a 25% chance to take you a bit further down: 30 Attack Power for 8 turns, stacking up to 6 times.", 6),
    "thc_hart_king_leggings": _proc("on_damage_cast", 25, 0, "thc_months", "Another Month", 8, {"spell_power": 12}, "Your damaging spells have a 25% chance to turn the month over: 12 Spell Power for 8 turns, stacking up to 6 times.", 6),
    "thc_three_nights_robe": _proc("on_damage_cast", 15, 5, "thc_third_night", "The Third Night", 4, {"haste_rating": 150}, "Your damaging spells have a 15% chance to bring on the Third Night: 150 Haste Rating for 4 turns. Can't happen again for 5 turns."),
    "thc_net_menders_raiment": {"trigger": "on_heal_cast", "chance": 20, "icd": 3, "smart_heal_pct": 35, "describe": "20% chance on each heal to catch somebody else: your most wounded ally is healed for 35% as much. Can't happen again for 3 turns."},
    "thc_heartsong_hauberk": _proc("on_heal_cast", 25, 0, "thc_heartbeat", "Once a Minute", 8, {"healing_power": 18}, "Your heals have a 25% chance to fall in with the heartbeat: 18 Healing Power for 8 turns, stacking up to 6 times.", 6),
    "thc_last_giant_shield": _proc("on_damage_taken", 15, 5, "thc_holds_the_bridge", "Holding the Bridge", 3, {"block_rating": 200, "armor_pct": 10}, "When you're struck you have a 15% chance to hold the bridge: 200 Block Rating and 10% more armor for 3 turns. Can't happen again for 5 turns."),
    "thc_storm_crown_staff": {"trigger": "on_damage_cast", "chance": 12, "icd": 4, "splash_damage": {"pct": 0.5, "school": "nature", "max_targets": 2}, "describe": "12% chance on each damaging spell for the oak to be struck again, hitting up to 2 other enemies for half as much nature damage. Can't happen again for 4 turns."},
    "thc_long_fall_bow": _proc("on_weapon_swing", 15, 4, "thc_still_falling", "Still Falling", 4, {"damage_dealt_pct": 6}, "Your attacks have a 15% chance to still be falling: 6% more damage for 4 turns. Can't happen again for 4 turns."),
    # ---- 30 Dec
    "thc_harvest_axe": _proc("on_weapon_swing", 12, 4, "thc_brought_in", "Bringing It In", 4, {"haste_rating": 130}, "Your attacks have a 12% chance to get you into the swing of it: 130 Haste Rating for 4 turns. Can't happen again for 4 turns."),
    "thc_chain_pauldrons": _proc("on_damage_taken", 25, 0, "thc_one_more_link", "One More Link", 8, {"armor_pct": 3}, "When you're struck you have a 25% chance to take another turn of the chain: 3% more armor for 8 turns, stacking up to 5 times.", 5),
    "thc_quiet_song_leggings": {"trigger": "on_heal_cast", "chance": 15, "icd": 4, "smart_heal_pct": 45, "describe": "15% chance on each heal for the verse to go round again: your most wounded ally is healed for 45% as much. Can't happen again for 4 turns."},
    "thc_statues_elbow": {"trigger": "on_weapon_swing", "chance": 15, "icd": 3, "splash_damage": {"pct": 0.6, "school": "physical", "max_targets": 3}, "describe": "15% chance on each attack for the rest of the statue to come down with it, hitting up to 3 other enemies for 60% as much. Can't happen again for 3 turns."},
    "thc_drowned_waders": _proc("on_damage_taken", 20, 5, "thc_up_to_the_knees", "Up to the Knees", 4, {"dodge_rating": 120}, "When you're struck you have a 20% chance to slip away under it: 120 Dodge Rating for 4 turns. Can't happen again for 5 turns."),
    "thc_weeping_gloves": _proc("on_heal_cast", 12, 5, "thc_there_there_now", "There, Now", 4, {"healing_power": 170}, "Your heals have a 12% chance to come with a clean handkerchief: 170 Healing Power for 4 turns. Can't happen again for 5 turns."),
    "thc_kind_light_grips": _proc("on_heal_cast", 15, 5, "thc_kind_light", "The Kind Light", 4, {"haste_rating": 140}, "Your heals have a 15% chance to follow the kind light: 140 Haste Rating for 4 turns. Can't happen again for 5 turns."),
    "thc_threshing_pole": _proc("on_damage_taken", 20, 4, "thc_second_helping", "Second Helping", 4, {"armor_pct": 14}, "When you're struck you have a 20% chance of a second helping: 14% more armor for 4 turns. Can't happen again for 4 turns."),
    "thc_emberhand_tongs": _proc("on_damage_taken", 15, 4, "thc_still_hot", "Still Hot", 4, {"damage_taken_pct": -0.07}, "When you're hit, there's a 15% chance the hammer heats up, and nobody wants to come near it: 7% less damage taken for 4 turns. Can't happen again for 4 turns."),
    "thc_oath_on_a_string": _proc("on_damage_taken", 12, 6, "thc_all_eighteen", "All Eighteen", 3, {"damage_taken_pct": -0.12}, "When you're struck you have a 12% chance for the other seventeen to take their share: 12% less damage taken for 3 turns. Can't happen again for 6 turns."),
    "thc_mountain_treads": _proc("on_weapon_swing", 20, 0, "thc_getting_going", "Getting Going", 8, {"attack_power": 26}, "Your attacks have a 20% chance to get the mountain moving: 26 Attack Power for 8 turns, stacking up to 7 times.", 7),
    "thc_thunderbird_mantle": {"trigger": "on_damage_cast", "chance": 12, "icd": 4, "splash_damage": {"pct": 0.45, "school": "nature", "max_targets": 3}, "describe": "12% chance on each damaging spell for the bird to go over, and up to 3 other enemies take 45% as much nature damage. Can't happen again for 4 turns."},
    "thc_auctioneers_turban": _proc("on_damage_cast", 20, 0, "thc_going_once", "Going Once", 6, {"spell_power": 24}, "Your damaging spells have a 20% chance to raise the bid: 24 Spell Power for 6 turns, stacking up to 3 times.", 3),
    "thc_younger_sister": {"trigger": "on_weapon_swing", "chance": 10, "icd": 2, "extra_attack": True, "describe": "10% chance on each attack to have already drawn her again, and you attack once more. Can't happen again for 2 turns."},
    "thc_hive_shoulders": _proc("on_damage_cast", 15, 4, "thc_woken_up", "Now They're Awake", 4, {"crit_rating": 110}, "Your damaging spells have a 15% chance to wake them up: 11% critical strike for 4 turns. Can't happen again for 4 turns."),
    "thc_comets_tail": _proc("on_damage_cast", 10, 6, "thc_passing_over", "Passing Over", 4, {"spell_power": 95}, "Your damaging spells have a 10% chance to catch the comet going over: 95 Spell Power for 4 turns. Can't happen again for 6 turns."),
    "thc_brothers_breeches": _proc("on_damage_cast", 15, 5, "thc_shaking_on_it", "Shaking on It", 4, {"damage_dealt_pct": 5, "damage_taken_pct": -0.05}, "Your damaging spells have a 15% chance to get the brothers to agree: 5% more damage dealt and 5% less taken for 4 turns. Can't happen again for 5 turns."),
    "thc_mahouts_pike": _proc("on_weapon_swing", 12, 5, "thc_at_a_run", "At a Run", 4, {"attack_power": 200}, "Your attacks have a 12% chance to set you off at a run: 200 Attack Power for 4 turns. Can't happen again for 5 turns."),
    "thc_eighth_arm": {"trigger": "on_weapon_swing", "chance": 12, "icd": 3, "splash_damage": {"pct": 0.5, "school": "physical", "max_targets": 2}, "describe": "12% chance on each attack for another arm to let go as well, hitting up to 2 other enemies for half as much. Can't happen again for 3 turns."},
    "thc_bottled_thunderclap": {"trigger": "on_weapon_swing", "chance": 10, "icd": 4, "splash_damage": {"pct": 0.7, "school": "nature", "max_targets": 1}, "describe": "10% chance on each attack for the cork to come out, and somebody else takes 70% as much nature damage. Can't happen again for 4 turns."},
    "thc_pocket_weathervane": _proc("on_weapon_swing", 12, 6, "thc_wind_behind", "Wind Behind You", 5, {"haste_rating": 110}, "Your attacks have a 12% chance to put the wind behind you: 110 Haste Rating for 5 turns. Can't happen again for 6 turns."),
    "thc_lump_of_daylight": _proc("on_heal_cast", 12, 6, "thc_broad_daylight", "Broad Daylight", 5, {"healing_power": 140}, "Your heals have a 12% chance to let some of the light out: 140 Healing Power for 5 turns. Can't happen again for 6 turns."),
    "thc_giants_marble": _proc("on_damage_cast", 12, 6, "thc_storm_in_glass", "Storm in the Glass", 5, {"crit_rating": 100}, "Your damaging spells have a 12% chance to shake up the storm: 10% critical strike for 5 turns. Can't happen again for 6 turns."),
    "thc_giants_thimble": _proc("on_damage_taken", 15, 6, "thc_under_the_thimble", "Under the Thimble", 4, {"armor_pct": 18}, "When you're struck you have a 15% chance to get in under the thimble: 18% more armor for 4 turns. Can't happen again for 6 turns."),
    "thc_libram_of_the_porch_lamp": _proc("on_heal_cast", 15, 5, "thc_come_in", "Come In", 4, {"healing_power": 90}, "Your heals have a 15% chance to turn the lamp up: 90 Healing Power for 4 turns. Can't happen again for 5 turns."),
    "thc_idol_of_the_first_acorn": _proc("on_heal_cast", 20, 0, "thc_putting_out_leaves", "Putting Out Leaves", 8, {"healing_power": 46}, "Your heals have a 20% chance to put out another leaf: 46 Healing Power for 8 turns, stacking up to 2 times.", 2),
    "thc_totem_of_the_weathercock": _proc("on_damage_cast", 15, 5, "thc_about_a_minute", "About a Minute", 4, {"spell_power": 60}, "Your damaging spells have a 15% chance to start the cock crowing: 60 Spell Power for 4 turns. Can't happen again for 5 turns."),
    "thc_link_number_two": _proc("on_weapon_swing", 12, 5, "thc_and_another", "And Another", 5, {"attack_power": 170}, "Your attacks have a 12% chance to add a link: 170 Attack Power for 5 turns. Can't happen again for 5 turns."),
}
PROCS.update(MORE.PROCS)
#: (id, trade, name, inputs, output, how many, skill)
PROCESS = [("thc_bolt_stormweave", "tailoring", "Bolt of Stormweave", {"cloth_stormweave": 3}, BOLT, 1, 325, None), ("thc_bolt_titanweave", "tailoring", "Bolt of Titanweave", {"cloth_titanweave": 3}, TITAN, 1, 330, None),
           ("thc_bolt_ghostgauze", "tailoring", "Bolt of Ghostgauze", {"cloth_ghostgauze": 3}, GAUZE, 1, 332, None)]


def _e(name, group, skill, stats, fam, inputs, proc=None, icon=None):
    rec = {"name": name, "title": name.split(": ")[1], "group": group, "family": fam, "tier": 7, "rank": 1, "level": 60, "skill": skill, "stats": stats, "hybrid": proc is None}
    if proc:
        rec["proc"] = proc
    return rec, icon, inputs


DUST = "eclipse_essence"
ENCHANTS = {
    "enchant_bracer_storm_grip": (_e("Enchant Bracer: Grip of the Storm", "bracer", 330, {"attack_power": 10, "crit_rating": 3}, "thc_storm_grip", {DUST: 8, HERB: 4}), None),
    "enchant_chest_giants_breath": (_e("Enchant Chest: Giant's Breath", "chest", 338, {"stamina": 11}, "thc_giants_breath", {DUST: 10, HERB: 6}), None),
    "enchant_ring_starpetal": (_e("Enchant Ring: Starpetal", "ring", 344, {"spell_power": 6, "haste_rating": 1}, "thc_starpetal", {DUST: 10, HERB: 8, GLASS: 1}, icon="enchant_scroll_gloves_agi_greater"), None),
    "enchant_weapon_held_breath": (_e("Enchant Weapon: The Space Before the Thunder", "weapon", 350, {}, "thc_before_the_thunder", {DUST: 16, GLASS: 3, LINK: 5},
                                      {"trigger": "on_weapon_swing", "chance": 8, "icd": 4, "splash_damage": {"pct": 0.5, "school": "nature", "max_targets": 2}, "describe": "8% chance on each attack for the thunder to catch up with it, striking up to 2 other enemies for half as much nature damage. Can't happen again for 4 turns."}), "High King Eystein"),
    "enchant_weapon_her_song": (_e("Enchant Weapon: What She Was Singing", "weapon", 350, {}, "thc_her_song", {DUST: 16, GLASS: 3, IRON: 5},
                                   {"trigger": "on_heal_cast", "chance": 12, "icd": 4, "smart_heal_pct": 30, "describe": "12% chance on each heal for somebody else to hear it: your most wounded ally is healed for 30% as much. Can't happen again for 4 turns."}), "Blodvarr, the Red Tide"),
    "enchant_weapon_every_window": (_e("Enchant Weapon: A Light in Every Window", "weapon", 350, {}, "thc_every_window", {DUST: 16, GLASS: 3, GOLD: 5},
                                       {"trigger": "on_damage_cast", "chance": 12, "icd": 5, "apply_effect": {"effect_id": "thc_window", "name": "A Light in Every Window", "effect_type": "buff", "duration": 3, "potency": 0, "stat_mods": {"damage_dealt_pct": 6}, "on_target": False},
                                        "describe": "12% chance on each damaging spell to light a window: 6% more damage for 3 turns. Can't happen again for 5 turns."}), "Aurvald, the Lantern King"),
    "enchant_gloves_long_reach": (_e("Enchant Gloves: Long Reach", "gloves", 328, {"attack_power": 11, "crit_rating": 3}, "thc_long_reach", {DUST: 8, LILY: 4}), None),
    "enchant_boots_cloudwalking": (_e("Enchant Boots: Cloudwalking", "boots", 332, {"stamina": 4, "dodge_rating": 3}, "thc_cloudwalking", {DUST: 8, FROST: 5}), None),
    "enchant_cloak_warm_lining": (_e("Enchant Cloak: Warm Lining", "cloak", 335, {"healing_power": 7, "stamina": 3}, "thc_warm_lining", {DUST: 9, LILY: 5}), None),
    "enchant_shield_giants_door": (_e("Enchant Shield: Barred Door", "shield", 340, {"block_value": 10, "stamina": 3}, "thc_barred_door", {DUST: 10, FROST: 6}), None),
    "enchant_2h_falling_star": (_e("Enchant 2H Weapon: Falling Star", "2h", 342, {"attack_power": 34, "crit_rating": 7}, "thc_falling_star", {DUST: 12, LILY: 6, STARFALL: 1}), None),
    "enchant_off_hand_night_light": (_e("Enchant Off-Hand: Night-Light", "off_hand", 346, {"spell_power": 7, "haste_rating": 2}, "thc_night_light", {DUST: 12, FROST: 8, SUNSTONE: 1}, icon="enchant_scroll_weapon_sp_greater"), None),
}


def _scroll(group, title, skill, weights, extra):
    """A trainer's scroll, sized by the same formula that tools/qa_enchanting.py holds the rest of the book to."""
    from world import jewelcrafting as J
    share, costs = SR.load("data/enchanting/enchants.json")["groups"][group]["share"], J.stat_costs()
    want = 60 * 0.36 * 1.3 * share
    each = want / sum(w * costs.get(k, 1.0) for k, w in weights.items())
    stats = {k: max(1, round(each * w)) for k, w in weights.items()}
    label = {"2h": "2H Weapon", "off_hand": "Off-Hand"}.get(group, group.title())
    slug = title.lower().replace(" ", "_")
    cost = {DUST: 8 + (skill - 326) // 5, STUFF[extra]: 2 if extra in ("GLASS", "SUNSTONE", "STARFALL") else 5}
    if extra in ("GLASS", "SUNSTONE", "STARFALL"):
        cost[HERB] = 4
    icon = {"ring": "enchant_scroll_gloves_agi_greater", "off_hand": "enchant_scroll_weapon_sp_greater"}.get(group)
    return f"enchant_{group}_{slug}", (_e(f"Enchant {label}: {title}", group, skill, stats, "thc_" + slug, cost, icon=icon), None)


ENCHANTS.update(_scroll(*row) for row in MORE.SCROLLS)
ENCHANTS.update({k: (_e(f"Enchant Weapon: {t}", "weapon", sk, {}, "thc_" + k.split("weapon_")[1], {DUST: 14, GLASS: 2, SUNSTONE: 1, HERB: 6}, pr), None) for k, (t, sk, pr) in MORE.BLADES.items()})
_c = SR._c
CONSUMABLES = [
    ("health_potions", _c("thc_potion_big_swig", "Giant's Swig", "health_potion", "It's one swallow, for a giant. You'll want both hands.", effect_value=2500, effect_duration=0, level_multiplier=2.6, sell_price=1100)),
    ("mana_potions", _c("thc_potion_clear_night", "Bottle of a Clear Night", "mana_potion", "There's nothing in it but dark, and it's very refreshing.", effect_value=2500, effect_duration=0, level_multiplier=2.4, sell_price=1100)),
    ("elixirs", _c("thc_elixir_long_arm", "Elixir of the Long Arm", "elixir", "+60 Attack Power and +25 Critical Strike Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=320, stat_bonuses={"attack_power": 60, "crit_rating": 25})),
    ("elixirs", _c("thc_elixir_starpetal", "Starpetal Elixir", "elixir", "+45 Spell Power and +20 Haste Rating for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=320, stat_bonuses={"spell_power": 45, "haste_rating": 20})),
    ("elixirs", _c("thc_flask_standing_ground", "Flask of the Standing Ground", "elixir", "+100 Stamina and +350 Armor for 1 hour. Flask: one at a time.", buff_category="flask", sell_price=2600, effect_duration=HOUR, stat_bonuses={"stamina": 100, "armor": 350})),
]
CONSUMABLES += [
    ("elixirs", _c("thc_elixir_warm_window", "Elixir of the Warm Window", "elixir", "+75 Healing and +16 Spirit for 30 minutes. Battle elixir: one at a time.", buff_category="battle", sell_price=320, stat_bonuses={"healing_power": 75, "spirit": 16})),
    ("elixirs", _c("thc_elixir_thick_ice", "Elixir of Thick Ice", "elixir", "+56 Stamina and +16 Defense Rating for 30 minutes. Guardian elixir: one at a time.", buff_category="guardian", sell_price=320, stat_bonuses={"stamina": 56, "defense_rating": 16})),
    ("elixirs", _c("thc_flask_giants_shoulders", "Flask of Giants' Shoulders", "elixir", "+34 Strength, +34 Agility and +60 Attack Power for 1 hour. Flask: one at a time.", buff_category="flask", sell_price=2600, effect_duration=HOUR, stat_bonuses={"strength": 34, "agility": 34, "attack_power": 60})),
    ("elixirs", _c("thc_flask_northern_lights", "Flask of Northern Lights", "elixir", "+136 Spell Power and +20 Intellect for 1 hour. Flask: one at a time.", buff_category="flask", sell_price=2600, effect_duration=HOUR, stat_bonuses={"spell_power": 136, "intellect": 20})),
    ("elixirs", _c("thc_flask_kept_lamp", "Flask of the Kept Lamp", "elixir", "+136 Healing and +14 Mana every 5 seconds for 1 hour. Flask: one at a time.", buff_category="flask", sell_price=2600, effect_duration=HOUR, stat_bonuses={"healing_power": 136, "mp5": 14})),
    ("weapon_oils", _c("thc_oil_starfall", "Starfall Oil", "elixir", "Rub it on your weapon: +50 Attack Power for 30 minutes. One weapon oil at a time.", buff_category="oil", sell_price=430, stat_bonuses={"attack_power": 50})),
    ("weapon_oils", _c("thc_oil_sunfire", "Sunfire Oil", "elixir", "Rub it on your weapon: +32 Spell Power for 30 minutes. One weapon oil at a time.", buff_category="oil", sell_price=430, stat_bonuses={"spell_power": 32})),
    ("weapon_oils", _c("thc_oil_lamplight", "Lamplight Oil", "elixir", "Rub it on your weapon: +40 Healing for 30 minutes. One weapon oil at a time.", buff_category="oil", sell_price=430, stat_bonuses={"healing_power": 40})),
]
#: off the beasts up there. There's a lot of meat on them
MEALS = {
    "thc_meal_behemoth_rib": ("A Rib, Between Six", {"strength": 31, "stamina": 31}, "You'd need a cart for a whole one."), "thc_meal_ladder_stew": ("Ladder Stew", {"agility": 31, "stamina": 31}, "You can't reach the pot without one."),
    "thc_meal_starpetal_roll": ("Starpetal Roll", {"spell_power": 47, "intellect": 17}, "It's as big as a cartwheel, and it glows. Start from the outside."), "thc_meal_grandmothers_porridge": ("Porridge With the Spoon Standing Up", {"healing_power": 57, "spirit": 17}, "If the spoon falls over, you've got to start again."),
    "thc_meal_skewers": ("Skewers, Four Feet Long", {"attack_power": 50, "hit_rating": 7}, "They're toothpicks, if you ask a giant."), "thc_meal_night_watch_pie": ("Night-Watch Pie", {"stamina": 38, "defense_rating": 8}, "It's got to last until morning, and so do you."),
    "thc_meal_long_table": ("The Long Table", {"strength": 25, "agility": 25, "intellect": 25, "spirit": 25, "stamina": 28}, "There's room for everybody. There's room for everybody's horse."),
}
for _i, (_n, _s, _d) in MEALS.items():
    CONSUMABLES.append(("cooked_meals", _c(_i, _n, "meal", f"{_d} Restores health over 30 seconds while you rest, and leaves you well fed ({SR._food(_s)}) for 1 hour.", effect_value=3000, effect_duration=30, cooldown_seconds=2,
                                           sell_price=170, buff_category="food", stat_bonuses=dict(_s), buff_duration=HOUR)))
RECIPES = [
    ("thc_brew_big_swig", "alchemy", "thc_potion_big_swig", 1, 328, {HERB: 2, "herb_golden_sansam": 1, "vial_crystal": 1}), ("thc_brew_clear_night", "alchemy", "thc_potion_clear_night", 1, 330, {HERB: 2, "herb_dreamfoil": 1, "vial_crystal": 1}),
    ("thc_brew_long_arm", "alchemy", "thc_elixir_long_arm", 1, 335, {HERB: 3, "herb_golden_sansam": 2, "vial_crystal": 1}), ("thc_brew_starpetal", "alchemy", "thc_elixir_starpetal", 1, 340, {HERB: 4, "herb_dreamfoil": 2, "vial_crystal": 1}),
    ("thc_brew_standing_ground", "alchemy", "thc_flask_standing_ground", 1, 350, {HERB: 10, GLASS: 1, DROWNED: 2, "vial_crystal": 1}),
    ("thc_brew_warm_window", "alchemy", "thc_elixir_warm_window", 1, 332, {LILY: 3, "herb_dreamfoil": 2, "vial_crystal": 1}), ("thc_brew_thick_ice", "alchemy", "thc_elixir_thick_ice", 1, 337, {FROST: 3, "herb_golden_sansam": 2, "vial_crystal": 1}),
    ("thc_brew_oil_starfall", "alchemy", "thc_oil_starfall", 1, 334, {FROST: 2, "ore_starforged_iron": 1, "vial_crystal": 1}), ("thc_brew_oil_sunfire", "alchemy", "thc_oil_sunfire", 1, 336, {LILY: 3, "vial_crystal": 1}),
    ("thc_brew_oil_lamplight", "alchemy", "thc_oil_lamplight", 1, 338, {LILY: 2, HERB: 1, "vial_crystal": 1}),
    ("thc_brew_giants_shoulders", "alchemy", "thc_flask_giants_shoulders", 1, 345, {FROST: 8, HERB: 4, STARFALL: 1, "vial_crystal": 1}), ("thc_brew_northern_lights", "alchemy", "thc_flask_northern_lights", 1, 347, {FROST: 6, LILY: 6, GLASS: 1, "vial_crystal": 1}),
    ("thc_brew_kept_lamp", "alchemy", "thc_flask_kept_lamp", 1, 349, {LILY: 8, HERB: 4, SUNSTONE: 1, "vial_crystal": 1}),
    ("thc_cook_skewers", "cooking", "thc_meal_skewers", 2, 331, {"meat_select": 3, "salt": 1}), ("thc_cook_night_watch_pie", "cooking", "thc_meal_night_watch_pie", 2, 336, {"meat_aged": 3, "cook_spice": 1, "salt": 1}),
    ("thc_cook_long_table", "cooking", "thc_meal_long_table", 5, 349, {"meat_marbled": 6, "meat_select": 6, HERB: 3, LILY: 2, "cook_spice": 2}),
    ("thc_cook_rib", "cooking", "thc_meal_behemoth_rib", 2, 328, {"meat_select": 3, "cook_spice": 1}), ("thc_cook_ladder_stew", "cooking", "thc_meal_ladder_stew", 2, 333, {"meat_aged": 3, "herb_golden_sansam": 1, "cook_water": 1}),
    ("thc_cook_starpetal_roll", "cooking", "thc_meal_starpetal_roll", 2, 339, {"egg_giant": 2, HERB: 1, "salt": 1}), ("thc_cook_porridge", "cooking", "thc_meal_grandmothers_porridge", 2, 344, {"meat_marbled": 2, HERB: 1, "cook_water": 1, "salt": 1}),
]
RECIPES += [("thc_make_" + cid[4:], trade, cid, n, skill, _real(inp)) for _k, cid, _n, _t, _d, _kw, _b, trade, n, skill, inp in MORE.GOODS]
CONSUMABLES += [(kind, _c(cid, nm, typ, words, **kw)) for kind, cid, nm, typ, words, kw, _b, _tr, _n, _sk, _inp in MORE.GOODS]
for _what, _kind, _typ, _rest, _of in ((MORE.MEALS, "cooked_meals", "meal", "Restores health over 30 seconds while you rest, and leaves you well fed ({}) for 1 hour.", "food"),
                                       (MORE.DRINKS, "cooked_drinks", "drink", "Restores mana over 36 seconds while you rest, and leaves you refreshed ({}) for 1 hour. A drink's buff stacks with a meal's.", "drink")):
    for _i, (_n, _s, _d, _b, _sk, _inp) in _what.items():
        CONSUMABLES.append((_kind, _c(_i, _n, _typ, f"{_d} " + _rest.format(SR._food(_s)), effect_value=3000, effect_duration=30 if _typ == "meal" else 36, cooldown_seconds=2, sell_price=170, buff_category=_of,
                                      stat_bonuses=dict(_s), buff_duration=HOUR)))
        RECIPES.append(("thc_cook_" + _i.split("_", 2)[2], "cooking", _i, 2, _sk, _real(_inp)))
#: four rune families that never had a fourth rank. It's the way the T1 raids' go (tools/build_raid_crafting.py): twice the good of it, and twice the cost. (family, skill, effects, procs, what it says)
RUNES = [
    ("focus", 328, {"all_damage": 0.14, "aoe_damage": -0.4}, [], "You deal 14% more damage. But your area attacks do 40% less."),
    ("serenity", 333, {"heal_cost_pct": 0.24, "healing_done": -0.11}, [], "Your heals cost 24% less. But your heals are 11% weaker."),
    ("bulwark", 338, {"physical_damage_taken_pct": -0.15, "magic_damage_taken_pct": 0.1}, [], "You take 15% less physical damage. But you take 10% more magic damage."),
    ("rupture", 344, {"all_ability_cost_pct": -0.12}, [{"trigger": "on_damage_cast", "chance": 15, "icd": 0, "describe": "Your attacks can tear the target for 220 more damage.", "damage_flat": 220, "school": "physical"}],
     "Your attacks have a chance to tear for 220 more damage. But abilities cost 12% more."),
    ("precision", 330, {"crit_chance": 7, "crit_damage_pct": -0.35}, [], "+7% critical strike chance. But your crits do 35% less."), ("martyr", 336, {"healing_done": 0.18, "damage_taken_pct": 0.08}, [], "Your heals are 18% stronger. But you take 8% more damage."), ("warding", 341, {"magic_damage_taken_pct": -0.15, "physical_damage_taken_pct": 0.08}, [], "You take 15% less magic damage. But you take 8% more physical damage."), ("second_wind", 347, {"healing_received_pct": -0.08}, [{"trigger": "on_damage_taken", "chance": 12, "icd": 4, "describe": "Being hit can give you a second wind, healing 900.", "heal_flat": 900}],
     "Being hit has a chance to heal you for 900. But heals on you are 8% weaker."),
]
RUNES += MORE.RUNES
RUNE_INPUTS = {"rune_ink_illusion": 2, "greater_eternal_essence": 5, "nexus_crystal": 1, GLASS: 1, HERB: 4}
#: consumable -> (the bottle it's made from, hue, color, brightness)
BOTTLES = {"thc_potion_big_swig": ("sea_potion_sunweed", .99, 1.2, 1.0), "thc_potion_clear_night": ("sea_potion_kelpheart", .68, 1.2, .8), "thc_elixir_long_arm": ("sea_elixir_tides", .05, 1.2, 1.0), "thc_elixir_starpetal": ("sea_elixir_deep_sight", .14, 1.0, 1.2),
           "thc_flask_standing_ground": ("sea_flask_deep", .33, .7, 1.0), "thc_elixir_warm_window": ("sea_elixir_deep_sight", .1, 1.2, 1.1), "thc_elixir_thick_ice": ("sea_elixir_tides", .55, .8, 1.15),
           "thc_flask_giants_shoulders": ("raid_flask_thunderhall", .04, 1.1, 1.0), "thc_flask_northern_lights": ("raid_flask_zero_light", .42, 1.2, 1.05), "thc_flask_kept_lamp": ("raid_flask_undertow", .13, 1.2, 1.1),
           "thc_oil_starfall": ("horn_oil_umbral", .6, .5, .8), "thc_oil_sunfire": ("horn_oil_umbral", .06, 1.3, 1.05), "thc_oil_lamplight": ("horn_oil_umbral", .14, 1.0, 1.2),
           "thc_meal_skewers": ("horn_meal_bloodthistle_ribs", .05, 1.0, 1.0), "thc_meal_night_watch_pie": ("raid_meal_saffron_bisque", .08, .8, .9), "thc_meal_long_table": ("raid_feast_forge_hall", .09, 1.0, 1.05),
           "thc_meal_behemoth_rib": ("raid_meal_tidewardens_steak", .02, 1.1, .95), "thc_meal_ladder_stew": ("sea_meal_lanternfish_chowder", .07, 1.1, .9), "thc_meal_starpetal_roll": ("meal_cooked_x16_pie_59", .14, 1.0, 1.1), "thc_meal_grandmothers_porridge": ("raid_meal_survey_camp_stew", .1, .5, 1.15)}
BOTTLES.update({g[1]: g[6] for g in MORE.GOODS})
BOTTLES.update({k: v[3] for d in (MORE.MEALS, MORE.DRINKS) for k, v in d.items()})
FLASK_FROM = "The Heart of Himmelhval"


def _save(p, d):
    raw = (ROOT / p).read_text(encoding="utf-8")
    (ROOT / p).write_text(json.dumps(d, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")


def nodes(zone, table):
    """What grows in a country, with Thunvald's own in it. tools/levelling_zone.py asks for this as well, so a zone that's built again keeps them."""
    # (sixteen of them had been asking for a Mountain Silversage, and there's no such thing in the game, so those spots came up empty)
    ours = {m for m, _w, _n in GROWS} | {"herb_mountain_silversage"}
    kept = {k: 1 if k == "ore_thorium" else min(v, 2) for k, v in table.items() if k not in ours}
    return {**kept, **{m: n for m, where, n in GROWS if where is None or zone in where}}


def _cuts():
    """Stormglass has four cuts, the Sunstone seven and the Starfall Diamond one, and nobody had ever been able to mine any of the three."""
    g, r = SR.load("data/jewelcrafting/gems.json"), SR.load("data/jewelcrafting/recipes.json")
    n = 0
    for raw, first, step in ((GLASS, 326, 5), (SUNSTONE, 327, 3), (STARFALL, 350, 0), *((g, sk, st) for g, _o, _c2, sk, st in MORE.STONES)):
        for i, cid in enumerate(k for k, c in g["cut_gems"].items() if c["raw"] == raw):
            s = first + step * i
            r["recipes"]["jc_" + cid] = {"name": g["cut_gems"][cid]["name"], "inputs": {raw: 1}, "skill_required": s, "output": {"kind": "material", "material_id": cid}, "tool": "jewelers_kit",
                                         "skill_range": [s, s + 5, s + 10, s + 15], "source": "drop" if "jc_" + cid in MORE.FOUND else "trainer", "needs_zone": "Skarhavn"}
            n += 1
    _save("data/jewelcrafting/recipes.json", r)
    return n


def _planks():
    w = SR.load("data/crafting/recipes.json")
    rec = w["professions"]["woodcutting"]["recipes"]["plank_sylvanheart"]
    rec.pop("staged_post_60", None)
    rec.update(skill_required=328, needs_zone="Skarhavn")
    _save("data/crafting/recipes.json", w)


def _wild(three):
    """The Wild Hide's fourth rank does what its third does, for more."""
    p = json.loads(json.dumps(three["procs"][0]))
    p["describe"] = "While shapeshifted, being hit can harden your hide for 850 armor, 2 turns."
    p["apply_effect"]["stat_mods"]["armor"] = 850
    return [p]


def _runes():
    from PIL import Image
    from slice_rune_sheets import tint
    rd, md, rc = SR.load("data/runecrafting/runes.json"), SR.load("data/gathering/materials.json"), SR.load("data/runecrafting/recipes.json")
    for fam, skill, eff, prs, text in RUNES:
        three, rid = rd["runes"][f"rune_{fam}_3"], f"rune_{fam}_4"
        name = "Storm-Cut " + three["name"].replace("Greater ", "")
        rd["runes"][rid] = {"name": name, "family": fam, "rank": 4, "capstone": False, "role": three["role"], "level": 60, "effects": dict(eff), "procs": _wild(three) if prs == "WILD" else [dict(p) for p in prs], "text": text}
        md["materials"][rid] = {"name": name, "material_type": "rune", "profession": "runecrafting", "tier": "endgame", "description": f"{text} Imprint it on a soul (level 60) from the Soul screen.", "stack_limit": 5, "sell_price": 2600,
                                "icon_id": rid, "needs_zone": "Skarhavn"}
        rc["recipes"]["rc_" + rid] = {"name": name, "inputs": dict(RUNE_INPUTS), "skill_required": skill, "output": {"kind": "material", "material_id": rid}, "count": 1, "skill_range": [skill, skill + 5, skill + 10, skill + 15],
                                      "source": "drop" if "rc_" + rid in MORE.FOUND else "trainer", "needs_zone": "Skarhavn"}
        out = ROOT / f"assets/gathering_nodes/runes/{rid}.png"
        if not out.exists():
            tint(Image.open(ROOT / f"assets/gathering_nodes/runes/rune_{fam}.png").convert("RGBA"), (120, 190, 255), 1.0).save(out)
    for p, d in (("data/runecrafting/runes.json", rd), ("data/gathering/materials.json", md), ("data/runecrafting/recipes.json", rc)):
        _save(p, d)


def main():
    import build_caverns_crafting as CV
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    bad, docs = [], {}
    CV.ICONS, CV.BOTTLES = {}, BOTTLES
    CV.paint()
    md = SR.load("data/gathering/materials.json")
    for k, v in MATERIALS.items():
        md["materials"][k] = {**md["materials"].get(k, {}), **v, "needs_zone": "Skarhavn"}
    _save("data/gathering/materials.json", md)
    sm = SR.load("data/gathering/smelting_recipes.json")
    for bar, ore, skill in ((BAR, "ore_stormveined", 325), (SUN, "ore_sunforged_gold", 328), (STAR, "ore_starforged_iron", 333)):
        sm["recipes"][bar].update(inputs={ore: 1}, skill_required=skill)
    _save("data/gathering/smelting_recipes.json", sm)
    nd = SR.load("data/gathering/node_pools.json")
    for z in COUNTRIES:
        nd["zones"][z]["table"] = nodes(z, nd["zones"][z]["table"])
        nd["zones"][z]["slots"] = max(40, nd["zones"][z]["slots"])          # (there's more to share them between)
    _save("data/gathering/node_pools.json", nd)
    gd = SR.load("data/gathering/gem_drops.json")
    gd["drops"].update({"ore_stormveined": [[GLASS, 0.10]], "ore_sunforged_gold": [[SUNSTONE, 0.10]], "ore_starforged_iron": [[STARFALL, 0.05]]})
    for stone, ore, often, _sk, _st in MORE.STONES:                    # Kyle's other stones, which nobody had ever been able to mine
        gd["drops"][ore].append([stone, often])
    _save("data/gathering/gem_drops.json", gd)
    pr = SR.load("data/professions/professions.json")
    pr["tiers"] = [t for t in pr["tiers"] if t["name"] != "Grandmaster"] + [{"name": "Grandmaster", "cap": 350, "required_level": 60, "cost": 3000000, "needs_zone": "Skarhavn"}]
    _save("data/professions/professions.json", pr)
    # ---- the gear
    picks = SR.load("data/items/crafted_icons.json")
    known = set(md["materials"])
    creatures = set(SR.load("data/creatures/creatures.json")["creatures"])
    found, names = {}, set()
    for (rid, trade, name, slot, kind, typ, ident, (skill, ilvl, rarity), flav, boss, extra) in GEAR:
        if name in names:
            bad.append(f"{name}: twice")
        names.add(name)
        if ident not in C.IDENTITIES:
            bad.append(f"{rid}: no identity {ident}")
            continue
        if boss and boss not in creatures:
            bad.append(f"{rid}: no creature {boss}")
        base = dict(INPUTS[trade][(S1, S2, S3).index((skill, ilvl, rarity))])
        inputs = {m: max(1, round(n * SP.SHARE.get(slot, 0.8))) for m, n in base.items()}
        inputs = made_of(rid, inputs)
        if extra:
            inputs[extra] = RAID_SHARE
        bad += [f"{rid}: unknown {m}" for m in inputs if m not in known]
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, ilvl, rarity, flav, inputs, skill, boss)
        if boss:
            found[boss] = rid
    # ---- and the rest of it, by the sea's writer
    SR.GEAR, SR.PROCESS, SR.ENCHANTS = [], PROCESS, {k: v[0] for k, v in ENCHANTS.items()}
    SR.SEA_ENCHANT_FOUND = {k: b for k, (_r, b) in ENCHANTS.items() if b}
    SR.CONSUMABLES, SR.CONSUMABLE_RECIPES = CONSUMABLES, RECIPES
    kept = dict(picks["icons"])
    _load = SR.load
    more, _p, en, mats, cd = SR.build(bad)
    for path, d in more.items():
        if path in docs:                                        # the gear's gone into the one copy, and these into another
            for a, b in ((docs[path], d),):
                rows = [(p, x) for p, x in b["professions"].items()] if "professions" in b else [(None, b)]
                for p, x in rows:
                    here = a["professions"][p]["recipes"] if p else a["recipes"]
                    here.update({k: v for k, v in x["recipes"].items() if (k.startswith("thc_") and k not in {g[0] for g in GEAR}) or k in {"sea_" + e for e in ENCHANTS}})
        else:
            docs[path] = d
    picks["icons"].update(kept)
    from tools.reward_icons import own_icon
    n = 0
    for d in docs.values():
        for book in ([p["recipes"] for p in d["professions"].values()] if "professions" in d else [d["recipes"]]):
            for rid, r in book.items():
                if rid.startswith("thc_") or rid in {"sea_" + e for e in ENCHANTS}:
                    r["needs_zone"] = "Skarhavn"
                    n += 1
                    if r["output"].get("consumable_id") == "thc_flask_standing_ground":
                        r.update(source="drop", found_on=FLASK_FROM)
                        found[FLASK_FROM] = rid
                    if "jewelcrafting" in str(rid) or rid in {g[0] for g in GEAR if g[1] == "jewelcrafting"}:
                        r["tool"] = "jewelers_kit"
                    if rid in EXTRA:                          # one of the raids': a picture that nothing else has got
                        it = r["output"]["item"]
                        picks["icons"][it["name"]] = own_icon(it, rid, HUES[EXTRA[rid]], 0.62, prefix="gear_epic_the_" if rid == "thc_storm_crown_staff" else "gear_epic_", start=FROM.get(rid))   # "gear_epic_staff..." would be anybody's
                    if rid in MORE.FOUND:
                        r["source"] = "drop"
                    if rid == "thc_make_waking_stone":
                        r["tool"] = "jewelers_kit"
                    if rid in {g[0] for g in MORE.GEAR}:
                        it = r["output"]["item"]
                        picks["icons"][it["name"]] = own_icon(it, rid, MORE.color(rid), 0.8, prefix="gear_craft_", start=MORE.STARTS.get(rid))
                    if rid in PICTURE:
                        r["output"]["item"]["icon_id"] = picks["icons"][r["output"]["item"]["name"]] = PICTURE[rid]
                    if rid in TINTED:
                        it = r["output"]["item"]
                        picks["icons"][it["name"]] = own_icon(it, rid, TINTED[rid][1], 0.7, prefix="gear_craft_", start=TINTED[rid][0])
                    if rid in PROCS:
                        r["output"]["item"]["proc"] = dict(PROCS[rid])
    for e, (_r, b) in ENCHANTS.items():
        if b:
            found[b] = "sea_" + e
    if bad:
        print("PROBLEMS:\n  " + "\n  ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in (("data/items/crafted_icons.json", picks), ("data/enchanting/enchants.json", en), ("data/gathering/materials.json", mats), ("data/consumables/consumable_types.json", cd)):
        _save(p, d)
    rf = SR.load("data/professions/recipe_finds.json")
    clash = [b for b, r in found.items() if rf["creatures"].get(b, r) != r]
    if clash:
        print("PROBLEMS: these have a pattern already:", clash)
        return 1
    rf["creatures"].update(found)
    rf["exclusive"] = sorted(set(rf["exclusive"]) | set(found.values()))
    _save("data/professions/recipe_finds.json", rf)
    _runes()
    _planks()
    n += _cuts() + 1
    print(f"Thunvald's crafting: 13 materials in {len(COUNTRIES)} countries, {n + len(RUNES)} recipes, {len(found)} of them on a raid's boss")
    return 0


if __name__ == "__main__":
    sys.exit(main())
