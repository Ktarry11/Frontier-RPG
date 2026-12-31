#!/usr/bin/env python3
"""The sets you find on the way up to 60: whole suits out of one dungeon, weapons that go together, and weapons that join.

    PYTHONPATH=.:tools python3 tools/build_road_sets.py --write     # the pieces go in their bosses' loot, the sets in data/items/small_sets.json

Kyle, 30 Dec 2026: "You know druid of the fang set in classic wow from WC? Why don't we splice in a lot of leveling sets throughout the world", then "Even the 3 piece combo from ZF with the swords..like our
sets don't have to be just armor!"

A suit has a piece on each boss of the place, so it's a reason to go back and finish it. The ones off rares are out in the open country. Two halves with a JOINS row can be put together with a right-click
(world/joined_weapons.py), and taken apart again. Every piece is new, with its own stats on the item curve, and a suit's icons are dyed the one color so that it looks like a suit.
It's safe to run again: it takes its own pieces out first. A dungeon's content builder rewrites its loot file, so run this after it.
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import build_crafted_gear as BCG
from build_dungeon_sets import (AGI, AP, AT_76, CP, CS, DE, DO, HA, HP, INT, MP, OUT, PA, SP, SPI, STR, T, _loot, again, buff, burn, expose, leech, mana, mend, shield, spill, splash, ward, weaken)
from entities.item_budget import budget_ratio, fit_to_curve

ROOT = Path(__file__).resolve().parent.parent
GEAR = ROOT / "assets/icons/gear"
JOINS_FILE = ROOT / "data/items/joined_weapons.json"

#: id: (name, loot file, armor type, what the pieces are for, the dye, ((how many, stat), ...), what all of it does, ((boss, piece, slot[, identity]), ...))
SUITS = {
    "rs_shrinekeeper": ("The Shrinekeeper's Vestments", "durotar_cave", "cloth", "starter_caster", (52, 120, 150), ((2, INT),), splash("spell", 14, 4, 30, "frost", 1),
                        (("Old Ironshell", "Shrinekeeper's Sandals", "feet"), ("Captain Silas Blackwake", "Shrinekeeper's Cord", "waist"), ("Ves'thalla the Shrinekeeper", "Shrinekeeper's Robe", "chest"))),
    "rs_galewing": ("Galewing's Plumage", "hanging_deep", "leather", "agi_starter", (120, 150, 176), ((2, AGI), (3, DO)), buff("Updraft", "crit", 16, 5, 3, haste=5),
                    (("Foreman Corvin Ash", "Galewing Grips", "hands"), ("Old Galewing", "Galewing Mantle", "shoulder"), ("The Anchor-Warden", "Galewing Treads", "feet"), ("Brood-Mother Skarn", "Galewing Cinch", "waist"), ("The Underjaw", "Galewing Jerkin", "chest"))),
    "rs_cinderlink": ("Cinderlink Battlegear", "ragefire_chasm", "mail", "melee_starter", (176, 74, 34), ((2, STR), (3, T)), burn("Cinderlink", "hurt", 14, 4, 3, "fire", 0.5, "attack"),
                      (("Oggleflint", "Cinderlink Boots", "feet"), ("Acolyte Zhurra Bloodhex", "Cinderlink Belt", "waist"), ("Jergosh the Invoker", "Cinderlink Gauntlets", "hands"), ("Bazzalan", "Cinderlink Leggings", "legs"), ("Taragaman the Hungerer", "Cinderlink Hauberk", "chest"))),
    "rs_greenmouth": ("Greenmouth Harness", "wailing_caverns", "leather", "feral", (72, 128, 62), ((2, AGI), (3, T)), burn("Green Venom", "hurt", 16, 4, 3, "nature", 0.6, "attack"),
                 (("Lady Anacondra", "Greenmouth Belt", "waist"), ("Lord Cobrahn", "Greenmouth Leggings", "legs"), ("Lord Pythas", "Greenmouth Jerkin", "chest"), ("Lord Serpentis", "Greenmouth Footpads", "feet"), ("Skum", "Greenmouth Gloves", "hands"))),
    "rs_broodshell": ("Carapace of the Broodspiral", "broodspiral", "plate", "tank", (136, 104, 52), ((2, T), (3, DE)), shield("Hardened Shell", "struck", 12, 6, 3, 7),
                      (("Larval Broodguard", "Broodshell Sabatons", "feet"), ("Carapace Warden", "Broodshell Legguards", "legs"), ("The Broodkeeper", "Broodshell Gauntlets", "hands"), ("Chitterlord Skrix", "Broodshell Girdle", "waist"), ("Broodspiral Queen", "Broodshell Breastplate", "chest"))),
    "rs_moonsworn": ("Moonsworn Regalia", "silverpine_dungeon", "cloth", "shadow", (92, 78, 140), ((2, SP), (3, INT)), weaken("Arugal's Whisper", "spell", 14, 4, 2, 8),
                     (("Rethilgore", "Moonsworn Slippers", "feet"), ("Razorclaw the Butcher", "Moonsworn Handwraps", "hands"), ("Baron Silverlaine", "Moonsworn Cord", "waist"), ("Fenrus the Devourer", "Moonsworn Mantle", "shoulder"), ("Archmage Arugal", "Moonsworn Robe", "chest"))),
    "rs_jailer": ("The Jailer's Harness", "hillsbrad", "plate", "strength", (96, 100, 108), ((2, STR), (3, AP)), expose("Under Lock and Key", "crit", 16, 5, 3, 4),
                  (("Warden Stillwater", "Jailer's Greaves", "feet"), ("Sergeant-at-Arms Varth", "Jailer's Vambraces", "wrist"), ("Houndmaster Sable", "Jailer's Grips", "hands"), ("The Turnkey", "Jailer's Keyring Belt", "waist"), ("Baron Aliden Perenolde", "Jailer's Breastplate", "chest"))),
    "rs_stormdusk": ("Stormdusk Chain", "groms_rest", "mail", "mail_caster", (70, 96, 150), ((2, SP), (3, CS)), splash("spell", 16, 4, 40, "nature"),
                     (("Satyr Warlord", "Stormdusk Boots", "feet"), ("Void Handmaiden", "Stormdusk Bracers", "wrist"), ("Corrupted Ancient", "Stormdusk Spaulders", "shoulder"), ("Felguard Overseer", "Stormdusk Kilt", "legs"), ("Lord Nightmare", "Stormdusk Hauberk", "chest"))),
    "rs_plaguewarden": ("Vigil of the Last Ward", "plague_depths", "plate", "plate_healer", (150, 160, 120), ((2, HP), (3, INT)), ward("Held the Ward", 14, 5, 3, 6),
                        (("Plagueweaver Vex", "Plaguewarden's Sabatons", "feet"), ("The Infected Noble", "Plaguewarden's Girdle", "waist"), ("Plague Keeper Voss", "Plaguewarden's Gauntlets", "hands"), ("Vile Plague Abomination", "Plaguewarden's Legplates", "legs"), ("Dark Sorcerer Zul'keth", "Plaguewarden's Breastplate", "chest"))),
    "rs_crownleaf": ("Crownleaf Raiment", "stonetalon_boss", "leather", "mender", (84, 132, 60), ((2, HP), (3, SPI)), spill(16, 4, 30),
                     (("Rigboss Gazzle", "Crownleaf Treads", "feet"), ("The Heartrot Queen", "Crownleaf Gloves", "hands"), ("Ambermaw", "Crownleaf Belt", "waist"), ("Old Talonwing", "Crownleaf Mantle", "shoulder"), ("The Eldest", "Crownleaf Tunic", "chest"))),
    "rs_upperhall": ("Watch of the Upper Hall", "vorgrun_upper", "plate", "shield_tank", (110, 140, 160), ((2, T), (3, PA)), weaken("Cold Shoulder", "struck", 14, 5, 3, 8),
                     (("Hallwarden Bjarnok", "Hallwarden's Sabatons", "feet"), ("The Tomb-Choir", "Hallwarden's Vambraces", "wrist"), ("Keeper Saldrun", "Hallwarden's Legguards", "legs"), ("Queen Asvra the Frostcrowned", "Hallwarden's Breastplate", "chest"))),
    "rs_bloodsand": ("Champion of the Blood Sand", "gurbashi", "mail", "hunter_crit", (170, 60, 48), ((2, AGI), (3, CP)), buff("Roar of the Crowd", "crit", 16, 6, 3, damage_dealt_pct=6),
                     (("Grateward Mok'tal", "Bloodsand Greaves", "feet"), ("Rakjan the Ribcracker", "Bloodsand Grips", "hands"), ("Zul'gar Hammerfall", "Bloodsand Spaulders", "shoulder"), ("Jen'shala, the House Favourite", "Bloodsand Legguards", "legs"), ("Vek'tar the Unbeaten", "Bloodsand Hauberk", "chest"))),
    "rs_unwritten": ("Regalia of the Unwritten", "underdark", "cloth", "arcane_crit", (120, 84, 190), ((2, SP), (3, CS)), buff("Wet Ink", "spell", 12, 5, 3, damage_dealt_pct=6),
                     (("The Index", "Unwritten Slippers", "feet"), ("The Second Copy", "Unwritten Cuffs", "wrist"), ("The Scriptor", "Unwritten Gloves", "hands"), ("Errata", "Unwritten Sash", "waist"), ("The Deep Bloom", "Unwritten Robe", "chest"))),
    "rs_blackflag": ("The Black Flag", "return_voyage", "leather", "rogue_crit", (54, 54, 66), ((2, AP), (3, CP)), again("crit", 14, 4),
                     (("Topman Yanni Sear", "Black Flag Boots", "feet"), ("Bosun Harl Greave", "Black Flag Gloves", "hands"), ("First Mate Oskar Vane", "Black Flag Breeches", "legs"), ("Captain Ruel Scuttler", "Black Flag Coat", "chest"))),
    "rs_stormrigged": ("Storm-Rigged Mail", "lashings", "mail", "strength_haste", (60, 110, 128), ((2, AP), (3, HA)), splash("crit", 18, 4, 40, "nature", 2),
                       (("Bosun Grell Tarpot", "Storm-Rigged Boots", "feet"), ("Sailmaker Oona Flay", "Storm-Rigged Girdle", "waist"), ("Powder-Master Juss Wick", "Storm-Rigged Gauntlets", "hands"), ("Quartermaster Nadd Kell", "Storm-Rigged Legguards", "legs"), ("Captain Ardessa Rake", "Storm-Rigged Hauberk", "chest"))),
    "rs_starcounter": ("The Star-Counter's Vestments", "low_sky", "cloth", "high_healer", (62, 72, 150), ((2, HP), (3, MP)), mend("Starlight", 18, 4, 3, 1.8),
                       (("The Night Porter", "Star-Counter's Slippers", "feet"), ("Miss Pinn", "Star-Counter's Cuffs", "wrist"), ("The Open Jar", "Star-Counter's Sash", "waist"), ("The Restless Specimen", "Star-Counter's Cowl", "head"), ("The Astronomer Royal", "Star-Counter's Robe", "chest"))),
    "rs_resonant": ("Resonant Regalia", "glittervein_dungeon", "cloth", "haste_caster", (150, 96, 170), ((2, SP), (3, HA)), mana("spell", 12, 4, 4),
                    (("Pitboss Grebble Vask", "Resonant Sandals", "feet"), ("The Sump", "Resonant Gloves", "hands"), ("Resonance", "Resonant Mantle", "shoulder"), ("The Siphon", "Resonant Leggings", "legs"), ("The Standing Wave", "Resonant Robe", "chest"))),
    "rs_stonehide": ("Stonehide Harness", "maraudon", "leather", "bear", (124, 112, 92), ((2, T), (3, DO)), shield("Stone Skin", "struck", 12, 6, 3, 8),
                     (("Glimmerback", "Stonehide Footguards", "feet"), ("Rotgrip", "Stonehide Grips", "hands"), ("Meliora, Daughter of the Falls", "Stonehide Belt", "waist"), ("Landslide", "Stonehide Shoulderguards", "shoulder"), ("Princess Theradras", "Stonehide Tunic", "chest"))),
    "rs_oathburnt": ("Oathburnt Regalia", "tempest_isle_boss", "cloth", "shadow_sturdy", (88, 136, 60), ((2, SP), (3, T)), leech("spell", 16, 3, 35),
                       (("Hold-Warden Gorvash", "Oathburnt Slippers", "feet"), ("Inquisitor Xel'thas", "Oathburnt Wraps", "hands"), ("Master Summoner Kaz'reth", "Oathburnt Sash", "waist"), ("Doomlord Kazrak", "Oathburnt Mantle", "shoulder"), ("Zar'gothrax the Unbound", "Oathburnt Robe", "chest"))),
    "rs_ashforged": ("Ashforged Warplate", "tempest_isle", "plate", "strength_crit", (150, 70, 40), ((2, STR), (3, CP)), splash("crit", 18, 4, 45, "fire", 3),
                     (("Gatewarden Hrun", "Ashforged Sabatons", "feet"), ("The Crusher", "Ashforged Gauntlets", "hands"), ("Powderkeg Nix", "Ashforged Girdle", "waist"), ("The Iron Mask", "Ashforged Helm", "head"), ("Thane Morrun the Unmade", "Ashforged Breastplate", "chest"))),
    # ---- out in the open country, off its rares
    "rs_thunderbeak": ("Thunderbeak's Quarry", "shattered_reaches_rare", "mail", "melee_starter", (150, 130, 80), ((2, STR),), buff("On the Wind", "hurt", 12, 5, 3, haste=4),
                       (("The Bridge-Breaker", "Quarry-Runner's Boots", "feet"), ("Mother Thunderbeak", "Quarry-Runner's Mantle", "shoulder"), ("Chainsnapper", "Quarry-Runner's Links", "waist"))),
    "rs_hedgecourt": ("The Hedge Court", "crownlands_rare", "cloth", "nature", (96, 146, 78), ((2, SP),), burn("Bramble", "spell", 14, 4, 3, "nature", 1.8),
                      (("The Emperor Stag", "Hedge Court Crown", "head"), ("The Hedge Wyrm", "Hedge Court Gloves", "hands"), ("The First Founder", "Hedge Court Gown", "chest"))),
    "rs_moonstalker": ("Moonstalker's Garb", "ashenvale_rare", "leather", "agility", (88, 70, 140), ((2, AGI),), buff("Moonstalker", "crit", 16, 5, 3, crit_chance_physical=5),
                       (("Felstalker", "Moonstalker's Boots", "feet"), ("Elder Timberling", "Moonstalker's Bracers", "wrist"), ("Ursal the Mauler", "Moonstalker's Tunic", "chest"))),
    "rs_craghunter": ("The Crag Hunter", "stonetalon_rare", "mail", "hunter", (120, 124, 116), ((2, AP),), expose("Crag Hunter's Mark", "crit", 16, 5, 3, 4),
                      (("Broadpaw", "Crag Hunter's Grips", "hands"), ("Gnawheart", "Crag Hunter's Belt", "waist"), ("Skyreach", "Crag Hunter's Shoulders", "shoulder"))),
    "rs_drownedthane": ("The Drowned Thane's Plate", "wetlands_rare", "plate", "tank", (74, 112, 110), ((2, T),), weaken("Bog Cold", "struck", 14, 5, 3, 8),
                        (("Razormaw", "Drowned Thane's Gauntlets", "hands"), ("Thane Grakkus the Squatter", "Drowned Thane's Helm", "head"), ("Rustcollar", "Drowned Thane's Legplates", "legs"))),
    "rs_threekhans": ("The Three Khans", "desolace_rare", "mail", "strength", (160, 116, 60), ((2, STR),), buff("Three Hooves", "hurt", 12, 5, 3, damage_dealt_pct=6),
                      (("Khan Hratha", "Hratha's War-Bracers", "wrist"), ("Khan Shaka", "Shaka's War-Belt", "waist"), ("Khan Jehn", "Jehn's War-Mantle", "shoulder"))),
    "rs_bellmourning": ("Mourning for the Drownbell", "tanaris_rare", "cloth", "healer", (110, 120, 140), ((2, HP),), ward("One Last Toll", 14, 5, 3, 6),
                        (("The Last Tenant", "Mourner's Cuffs", "wrist"), ("The Drowned Purser", "Mourner's Sash", "waist"), ("The Bellwarden", "Mourner's Veil", "head"))),
    "rs_hematos": ("Heart of Hematos", "badlands_rare", "cloth", "fire", (180, 80, 40), ((2, SP),), splash("spell", 16, 4, 45, "fire", 3),
                   (("Broken Tooth", "Hematite Gloves", "hands"), ("Anathemus", "Hematite Mantle", "shoulder"), ("Hematos", "Hematite Robe", "chest"))),
    "rs_wildcourt": ("The Wild Court", "feralas_rare", "leather", "feral", (132, 104, 54), ((2, AGI),), again("crit", 14, 4),
                     (("Grimfang", "Wild Court Pawguards", "hands"), ("The Dread Matriarch", "Wild Court Treads", "feet"), ("Antilus the Soarer", "Wild Court Hide", "chest"))),
}
#: id: (name, loot file, what both are worth, what both do, ((boss, weapon, slot, kind, identity, flavor), (…)))
PAIRS = {
    "rs_onetwo": ("The Old One-Two", "ragefire_chasm", STR, again("crit", 12, 5),
                  (("Grulgash the Pitbreaker", "Pitbreaker's Left Fist", "main_hand", "fist_weapon", "melee_starter", "The one you see coming."), ("Cinderfang", "Pitbreaker's Right Fist", "main_hand", "fist_weapon", "melee_starter", "The one you don't."))),
    "rs_spinners": ("The Two Spinners", "silverpine_dungeon", AGI, burn("Spinner's Venom", "hurt", 16, 4, 3, "nature", 0.6, "attack"),
                    (("Weaver Skitter", "Skitter's Needle", "main_hand", "dagger", "agility", "It still has a bit of thread through the eye."), ("Broodmother Silka", "Silka's Needle", "main_hand", "dagger", "agility", "There's a bit of thread hanging off it. It goes to the other one."))),
    "rs_overdue": ("Long Overdue", "meridian_athenaeum", SP, buff("Late Fee", "spell", 12, 5, 3, crit_chance_spell=5),
                   (("The Proctor", "Proctor's Pointer", "ranged", "wand", "caster", "It's tapped a great many desks."), ("The Keeper of the Index", "Overdue Library Book", "off_hand", "tome", "caster", "Due the ninth of spring, four hundred years ago."))),
    "rs_colors": ("Colors of the Crusade", "scarlet_monastery", T, shield("Hold the Line", "struck", 12, 6, 3, 8),
                  (("Smithmaster Corra Bellweather", "Crusade-Forged Blade", "main_hand", "sword_1h", "tank_weapon", "She made two hundred, and she signed this one."), ("Quartermaster Bram Ellison", "Standard of the Crusade", "off_hand", "shield", "shield_tank", "He'd written it down as lost."))),
    "rs_portstarboard": ("Port and Starboard", "return_voyage", AP, buff("Sea Legs", "crit", 16, 5, 3, haste=6),
                         (("Bosun Harl Greave", "Portside Cutlass", "main_hand", "sword_1h", "assassin", "It has a red tassel on the hilt."), ("First Mate Oskar Vane", "Starboard Cutlass", "main_hand", "sword_1h", "assassin", "It has a green tassel on the hilt."))),
    "rs_matins": ("Matins and Evensong", "scarlet_monastery", HP, mend("Office of the Day", 18, 4, 3, 1.6),
                  (("Brother Garrick Thorne", "Matins", "main_hand", "mace_1h", "high_healer", "It's rung a good many people awake."), ("Brother Corwin Ashe", "Evensong", "off_hand", "tome", "high_healer", "The last page is a lullaby."))),
    "rs_tilldeath": ("Till Death", "maraudon", AGI, expose("Thorn-Wed", "crit", 16, 5, 3, 5),
                     (("Lord Vyletongue", "Vyletongue's Bow", "ranged", "bow", "hunter_crit", "He asked her nine times. She kept the arrows."), ("Thessala the Thorn-Wed", "Thessala's Ring", "ring", None, "agility", "It's made of briar, and it doesn't come off easily."))),
    # ---- and these join
    "rs_palemoon": ("The Pale Moon's Halves", "silverpine_dungeon", SP, weaken("Moonstruck", "spell", 14, 4, 2, 6),
                    (("Baron Silverlaine", "Pale Moon Crescent", "main_hand", "dagger", "shadow", "There's a socket in the end of the hilt, and nothing in it."), ("Archmage Arugal", "Pale Moon Eye", "off_hand", "tome", "shadow", "It's round and it's cold, and it was made to sit on the end of something."))),
    "rs_tusks": ("The Tusks of Agamaggan", "razorfen_kraul", AGI, burn("Agamaggan's Anger", "hurt", 14, 4, 3, "nature", 0.6, "attack"),
                 (("Aggem Thorncurse", "Agamaggan's Left Tusk", "main_hand", "fist_weapon", "agility", "It's longer than your arm, and it's one of two."), ("Charlga Razorflank", "Agamaggan's Right Tusk", "main_hand", "fist_weapon", "agility", "She wore it round her neck. The other one's here somewhere."))),
    "rs_crowdhands": ("The Hands of the Crowd", "gurbashi", STR, buff("Encore", "crit", 16, 5, 3, damage_dealt_pct=5),
                      (("Rakjan the Ribcracker", "Left Hand of the Crowd", "main_hand", "axe_1h", "strength", "There's half of a hinge along the back of the blade."), ("Vek'tar the Unbeaten", "Right Hand of the Crowd", "main_hand", "axe_1h", "strength", "There's half of a hinge along the back of the blade."))),
    "rs_firstkeeper": ("The First Keeper's Key", "uldaman", HP, spill(16, 4, 25),
                       (("Revelosh", "Shaft of the First Keeper", "main_hand", "mace_1h", "high_healer", "It's a short staff with a slot cut in the top."), ("Ironaya", "Disc of the First Keeper", "off_hand", "tome", "high_healer", "It's stone, and it hums when it's near the shaft."))),
    "rs_brothers": ("The Two Brothers", "hinterlands", AP, leech("hurt", 14, 3, 25),
                 (("Old Gnasher", "Zuvali, the Elder Brother", "main_hand", "sword_1h", "warblade", "Their mother had two sons and only the one sword."), ("Vile Priestess Hexx", "Tamjuk, the Younger Brother", "main_hand", "sword_1h", "warblade", "He says that he got the good half."))),
    "rs_morrun": ("Morrun's Hammer and Anvil", "tempest_isle", T, shield("Tempered", "struck", 12, 6, 3, 8),
                  (("Smelter-Master Vaud", "Morrun's Hammer", "main_hand", "mace_1h", "tank_weapon", "There isn't a mark on the face of it."), ("Forge-Lord Darrok", "Morrun's Anvil Shield", "off_hand", "shield", "bulwark", "It's a shield, but somebody's been hitting it from the other side."))),
}
#: the pair: (what it becomes, slot, kind, identity, the dye, what it does, flavor)
JOINS = {
    "rs_palemoon": ("Palemoon, Staff of the Wolfcaller", "two_hand", "staff", "shadow", (140, 150, 214), weaken("Full Moon", "spell", 16, 4, 3, 10), "It's whole again, and something out in the pines has just sat up."),
    "rs_tusks": ("Agamaggan's Bite", "two_hand", "polearm", "agility", (176, 150, 96), burn("The Boar God's Bite", "crit", 40, 4, 3, "nature", 1.0, "attack"), "Every quillboar in the kraul can tell that you're holding it."),
    "rs_crowdhands": ("Applause", "two_hand", "axe_2h", "strength", (184, 60, 50), again("crit", 20, 4), "The hinge shuts with a clap."),
    "rs_firstkeeper": ("Staff of the First Keeper", "two_hand", "staff", "high_healer", (110, 170, 176), spill(20, 4, 40), "It's warm in the middle, right where the two halves meet."),
    "rs_brothers": ("The Brothers' Quarrel", "two_hand", "sword_2h", "warblade", (92, 150, 84), leech("crit", 40, 3, 45), "They've stopped arguing about it."),
    "rs_morrun": ("The Unmade Thane's Hammer", "two_hand", "mace_2h", "strength_crit", (196, 96, 44), splash("crit", 22, 4, 60, "fire", 3), "He never did put them down. He just got heavier."),
}


def _first(name):
    from entities.item import seed_name
    return seed_name(name)


def _slug(s):
    from entities.item import seed_name                  # filed under the name it had first (data/items/renamed.json)
    return re.sub(r"[^a-z0-9]+", "_", seed_name(s).lower().replace("'", "")).strip("_")


#: a base picture picked by hand, where the usual one doesn't look like the thing
BASES = {"The Unmade Thane's Hammer": "gear_epic_hx_reserve_mace_2h", "Staff of the First Keeper": "gear_epic_hx_reserve_staff", "Disc of the First Keeper": "gear_craft_sunstone_signet", "Pale Moon Eye": "gear_craft_moonstone_ring"}


def dye(base, color, name):
    """The icon `base` in one color, saved as gear_road_<name>: the metal and the shine stay, and the cloth, the leather and the enamel take the dye."""
    out = f"gear_road_{name}"
    a = np.asarray(Image.open(GEAR / f"{base}.png").convert("RGBA")).astype(float)
    rgb, lum = a[..., :3], (a[..., :3] @ np.array([.30, .59, .11]))[..., None] / 255.0
    c = np.array(color, float) / 255.0
    lit = np.where(lum < .5, 2 * lum * c, 1 - 2 * (1 - lum) * (1 - c)) * 255                         # overlay: dark stays dark and bright stays bright
    sat = (rgb.max(-1) - rgb.min(-1))[..., None] / np.maximum(rgb.max(-1)[..., None], 1)
    k = .42 + .34 * np.clip(sat * 1.6, 0, 1)
    a[..., :3] = np.clip(rgb * (1 - k) + lit * k, 0, 255)
    Image.fromarray(a.astype("uint8"), "RGBA").save(GEAR / f"{out}.png", optimize=True)
    return out


def item(name, slot, kind, identity, level, rarity="rare", flavor="", armor=None, required=None):
    weapon = kind is not None
    weights, template = BCG.IDENTITIES[identity]
    out = {"kind": "weapon" if weapon else "armor", "slot": slot, "armor_type": armor, "weapon_type": kind, "stat_template": template, "item_level": level, "rarity": rarity}
    ref = BCG.reference(_slug(name), out)
    prim, sec = BCG.split(weights, BCG.budget(out), level)
    d = {"name": name, "slot": slot, "item_level": level, "rarity": rarity, "required_level": required or max(1, level - 3), "primary_stats": prim, "secondary_stats": {k: v for k, v in sec.items() if k != "armor"}, "armor_value": int(getattr(ref, "armor_value", 0) or 0) + int(sec.get("armor", 0)),
         "stat_template": template, "identity": identity}
    if armor:
        d["armor_type"] = armor
    if weapon:
        d.update(weapon_type=kind, weapon_damage_min=ref.weapon_damage_min, weapon_damage_max=ref.weapon_damage_max, attack_speed=ref.attack_speed)
        if getattr(ref, "block_value", 0) and kind == "shield":
            d["block_value"] = ref.block_value
    if flavor:
        d["flavor_text"] = flavor
    r = budget_ratio(d)
    if r is not None and not .92 <= r <= 1.08:
        fit_to_curve(d)
    return d


def table(files, f):
    p = next(p for p in (ROOT / f"data/loot/{f}_boss_loot.json", ROOT / f"data/loot/{f}_loot.json", _loot(f)) if p.exists())
    if p not in files:
        raw = p.read_text(encoding="utf-8")
        d = json.loads(raw)
        for k, v in d.items():
            if isinstance(v, list):
                d[k] = [i for i in v if not (isinstance(i, dict) and str(i.get("set_id")).startswith("rs_"))]
        files[p] = (d, raw)
    return files[p][0]


def level_of(tab, boss):
    lv = sorted(i["item_level"] for i in tab[boss] if isinstance(i, dict) and i.get("item_level"))
    return lv[len(lv) // 2]


def worth(stat, level, share=1.0):
    return {stat: max(2, round(AT_76[stat] * share * (level / 76) ** 1.5))}


def build():
    from gear_icons import resolve_icon
    files, sets, joins, wrong = {}, {}, {}, []
    for sid, (name, f, armor, identity, color, stats, proc, pieces) in SUITS.items():
        tab, slots, top = table(files, f), {}, 0
        for boss, piece, slot, *own in pieces:
            if boss not in tab:
                wrong.append(f"{name}: nobody called {boss} in {f}")
                continue
            lv = level_of(tab, boss)
            d = item(piece, slot, None, (own or [identity])[0], lv, armor=armor, required=min((i.get("required_level") or 99) for i in tab[boss]))
            d.update(set_id=sid, icon_id=dye(resolve_icon(slot=slot, armor_type=armor, rarity="rare", seed=f"road:{sid}:{slot}"), color, _slug(piece)))
            tab[boss].append(d)
            slots[slot], top = piece, max(top, lv)
        bonus = {str(n): {"stats": worth(st, top)} for n, st in stats}
        bonus.setdefault(str(len(pieces)), {})["proc"] = proc
        sets[sid] = {"name": name, "road": True, "pieces": slots, "bonuses": dict(sorted(bonus.items()))}
    for sid, (name, f, stat, proc, halves) in PAIRS.items():
        tab, slots, top, need = table(files, f), {}, 0, 0
        for boss, piece, slot, kind, identity, flavor in halves:
            if boss not in tab:
                wrong.append(f"{name}: nobody called {boss} in {f}")
                continue
            lv = level_of(tab, boss)
            req = min((i.get("required_level") or 99) for i in tab[boss])
            d = item(piece, slot, kind, identity, lv, flavor=flavor, required=req, armor=None if kind else "accessory")
            d.update(set_id=sid, icon_id=dye(BASES.get(piece) or resolve_icon(slot=slot, armor_type=None, weapon_type=kind, rarity="rare", seed=f"road:{_first(piece)}"), JOINS[sid][4] if sid in JOINS else (128, 124, 116), _slug(piece)))
            tab[boss].append(d)
            where = "off_hand" if slot in slots else "ring1" if slot == "ring" else slot
            slots[where], top, need = piece, max(top, lv), max(need, req)
        sets[sid] = {"name": name, "road": True, "pieces": slots, "bonuses": {"2": {"stats": worth(stat, top), "proc": proc}}}
        if sid in JOINS:
            whole, slot, kind, identity, color, does, flavor = JOINS[sid]
            d = item(whole, slot, kind, identity, top + 3, "epic", flavor, required=need)
            d.update(proc=does, icon_id=dye(BASES.get(whole) or resolve_icon(slot=slot, weapon_type=kind, rarity="rare", seed=f"road:{_first(whole)}"), color, "epic_" + _slug(whole)))
            (GEAR / f"{d['icon_id']}.png").rename(GEAR / f"gear_epic_road_{_slug(whole)}.png")
            d["icon_id"] = f"gear_epic_road_{_slug(whole)}"
            joins[whole] = {"halves": [h[1] for h in halves], "item": d}
    names = [p for s in sets.values() for p in s["pieces"].values()] + list(joins)
    wrong += [f"two things called {n}" for n in {n for n in names if names.count(n) > 1}]
    others = {i["name"] for d, _r in files.values() for v in d.values() if isinstance(v, list) for i in v if isinstance(i, dict) and not str(i.get("set_id")).startswith("rs_")}
    wrong += [f"there's already a {n}" for n in names if n in others]
    return files, sets, joins, wrong


def main():
    files, sets, joins, wrong = build()
    for w in wrong:
        print("  -", w)
    if wrong:
        return 1
    if "--write" in sys.argv:
        for p, (d, raw) in files.items():
            ind = 1 if '\n "' in raw[:400] else 2
            p.write_text(json.dumps(d, indent=ind, ensure_ascii="\\u" in raw) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
        out = json.loads(OUT.read_text(encoding="utf-8"))
        out["sets"] = {k: v for k, v in out["sets"].items() if not k.startswith("rs_")} | sets
        OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        JOINS_FILE.write_text(json.dumps({"_about": "Two halves that make one weapon (tools/build_road_sets.py, world/joined_weapons.py).", "joins": joins}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(SUITS)} suits, {len(PAIRS)} pairs, {len(joins)} that join: {sum(len(s['pieces']) for s in sets.values())} pieces")
    for sid in ("rs_greenmouth", "rs_ashforged"):
        print(sid, json.dumps(sets[sid]["bonuses"])[:600])
    print({k: (v["item"]["item_level"], v["item"]["weapon_damage_min"], v["item"]["weapon_damage_max"], v["item"]["primary_stats"], v["item"]["secondary_stats"]) for k, v in joins.items()})
    return 0


if __name__ == "__main__":
    sys.exit(main())
