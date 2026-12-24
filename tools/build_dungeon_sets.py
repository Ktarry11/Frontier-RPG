#!/usr/bin/env python3
"""Small sets out of what a dungeon already drops: two or three pieces from its bosses that belong together. Idempotent.

    PYTHONPATH=. python3 tools/build_dungeon_sets.py            # write data/items/small_sets.json and mark the pieces
    PYTHONPATH=. python3 tools/build_dungeon_sets.py --check    # every set's pieces are still marked (tools/qa_small_sets.py)

Kyle, 23 Dec 2026: "if you want to make some more armor or item sets go for it. So smaller 2 or 3 piece set bonuses", and "a
healthy mix of gear for each class, hand crafted". No piece is new and no piece got stronger by itself: the bosses' own
drops, picked by hand so the names tell one story, now do something together. Every armour type and every role has sets the
whole way from Wailing Caverns to sixty. No set is for one class.

The words are written from the numbers here, so they can't disagree. A dungeon's own content builder rewrites its loot file and
takes the marks off: run this after it.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/items/small_sets.json"
AP, SP, HP, T, STR, AGI, INT, SPI = ("attack_power", "spell_power", "healing_power", "stamina", "strength", "agility", "intellect", "spirit")
CP, CS, HA, DE, DO, PA, MP = ("crit_chance_physical", "crit_chance_spell", "haste", "defense_rating", "dodge_rating", "parry_rating", "mp5")
#: what two pieces are worth at item level 76 (the sea's Exalted sets); a dungeon's are sized down to its level
AT_76 = {AP: 48, SP: 38, HP: 60, T: 20, STR: 24, AGI: 24, INT: 24, SPI: 26, CP: 22, CS: 22, HA: 20, DE: 24, DO: 20, PA: 20, MP: 8}
WHEN = {"crit": ("on_crit", "Your critical strikes have"), "hurt": ("on_damage_cast", "Your damaging abilities have"),
        "spell": ("on_damage_cast", "Your damaging spells have"), "heal": ("on_heal_cast", "Your heals have"),
        "struck": ("on_damage_taken", "When you're struck you have"), "avoid": ("on_avoid", "When you avoid an attack you have"),
        "kill": ("on_kill", "A killing blow has")}
MODS = {"haste": "haste", "damage_dealt_pct": "damage", "healing_done_pct": "healing", CP: "critical strike chance", CS: "spell critical strike chance",
        "armor_pct": "armor", "dodge_rating": "dodge"}


def _open(when, chance):
    return f"{WHEN[when][1]} {'an' if chance in (8, 11, 18) else 'a'} {chance}% chance to "


def _p(when, chance, icd, body, **keys):
    return {"trigger": WHEN[when][0], "chance": chance, "icd": icd,
            "describe": f"{_open(when, chance)}{body}. Can't happen again for {icd} turns.", **keys}


def _fx(name, kind, turns, **keys):
    return {"effect_id": "set_" + "".join(c if c.isalnum() else "_" for c in name.lower()), "name": name, "effect_type": kind, "duration": turns, **keys}


def buff(name, when, chance, icd, turns, **mods):
    said = " and ".join(f"{v}% more {MODS[k]}" for k, v in mods.items())
    rated = {k: v * 10 if k in ("haste", CP, CS, "dodge_rating") else v for k, v in mods.items()}          # ratings, as gear is written
    gain = "gain" if when in ("struck", "avoid", "kill") else "give you"
    return _p(when, chance, icd, f"{gain} {said} for {turns} turns", apply_effect=_fx(name, "buff", turns, stat_mods=rated, on_target=False))


def weaken(name, when, chance, icd, turns, pct):
    return _p(when, chance, icd, f"make the enemy deal {pct}% less damage for {turns} turns",
              apply_effect=_fx(name, "debuff", turns, stat_mods={"damage_dealt_pct": -pct}, on_target=True))


def expose(name, when, chance, icd, turns, pct):
    return _p(when, chance, icd, f"make the enemy take {pct}% more damage for {turns} turns",
              apply_effect=_fx(name, "debuff", turns, stat_mods={"damage_taken_pct": pct / 100}, on_target=True))


def burn(name, when, chance, icd, turns, school, coef, power="spell"):
    what = {"spell": "spell power", "attack": "attack power"}[power]
    return _p(when, chance, icd, f"deal {school.title()} damage equal to {round(coef * 100)}% of your {what} over {turns} turns",
              apply_effect=_fx(name, "dot", turns, potency=0, damage_school=school, power=power, power_coef=coef, on_target=True))


def mend(name, chance, icd, turns, coef):
    return _p("heal", chance, icd, f"heal the ally again for {round(coef * 100)}% of your healing power over {turns} turns",
              apply_effect=_fx(name, "hot", turns, heal_total=0, heal_power_coef=coef, on_healed=True, on_target=False))


def shield(name, when, chance, icd, turns, pct):
    return _p(when, chance, icd, f"absorb damage equal to {pct}% of your maximum health for {turns} turns",
              apply_effect=_fx(name, "buff", turns, stat_mods={}, absorb_pct_max_health=pct / 100, on_target=False))


def ward(name, chance, icd, turns, pct):
    return _p("heal", chance, icd, f"shield the ally, absorbing {pct}% of their maximum health for {turns} turns",
              apply_effect=_fx(name, "buff", turns, stat_mods={}, absorb_pct_max_health=pct / 100, on_healed=True, on_target=False))


def splash(when, chance, icd, pct, school, n=2):
    return _p(when, chance, icd, f"strike up to {n} other enemies for {pct}% as much {school.title()} damage",
              splash_damage={"pct": pct / 100, "school": school, "max_targets": n})


def spill(chance, icd, pct, n=2):
    return _p("heal", chance, icd, f"heal up to {n} other allies for {pct}% as much", splash_heal={"pct": pct / 100, "max_targets": n})


def leech(when, chance, icd, pct):
    return _p(when, chance, icd, f"heal you for {pct}% of the damage", leech_pct=pct / 100)


def mana(when, chance, icd, pct):
    return _p(when, chance, icd, f"restore {pct}% of your maximum mana", grant_resource={"resource": "mana", "pct_max": pct / 100})


def again(when, chance, icd):
    return _p(when, chance, icd, "strike again at once with a free attack", extra_attack=True)


#: id: (name, the loot file, the pieces, what two are worth, what all of it does). A pair does both at two.
SETS = {
    # ---- 20s
    "ds_wc_slumber": ("Naralex's Slumber", "wailing_caverns", ("Lady's Coiled Signet", "Drowsyroot Mantle", "Naralex's Dreamshroud"), INT,
                      weaken("Drowsy", "spell", 14, 4, 2, 8)),
    "ds_wc_static": ("The Storm in the Cavern", "wailing_caverns", ("Tidebound Band", "Thunderhide Vest", "Static-Charged Gauntlets"), STR,
                     splash("hurt", 14, 4, 40, "nature")),
    "ds_wc_shed": ("Shed Skins", "wailing_caverns", ("Shedskin Gloves", "Sporeback's Mushroom Cap", "Venomtouched Waistband"), T,
                   buff("New Skin", "struck", 12, 6, 3, dodge_rating=4)),
    "ds_lap_seal": ("The Sealed Hall", "lapidary", ("Polished Plate Sabatons", "Anchor-Stone Harness", "Sealed Hall Pauldrons"), T,
                    shield("Sealed", "struck", 12, 6, 3, 6)),
    "ds_lap_crew": ("Splitstone Crew", "lapidary", ("Runoff Leathers", "Splitstone Boss's Boots", "Refracting Wraps"), AGI,
                    buff("Double Shift", "crit", 16, 5, 3, haste=5)),
    "ds_ath_faculty": ("Faculty of the Meridian", "meridian_athenaeum", ("Observatory Cowl", "Spark-Wound Gloves", "Dean's Gown"), INT,
                       splash("spell", 14, 4, 35, "arcane")),
    "ds_ath_wing": ("The Sealed Wing", "meridian_athenaeum", ("Invigilator's Mantle", "Plumb-Line Sabatons", "Robes of the Sealed Wing"), SPI,
                    spill(16, 4, 25)),
    "ds_fd_march": ("The Long Procession", "founders_deep", ("Trench Coat of the Dig", "Vigil-Keeper's Wraps", "Procession Boots"), AGI,
                    buff("In Step", "hurt", 12, 5, 3, damage_dealt_pct=5)),
    "ds_fd_guard": ("The Founder's Honour Guard", "founders_deep", ("Gallery Herald's Greaves", "Grief-Bound Pauldrons", "Grave-Dirt Breastplate"), T,
                    weaken("Grief-Struck", "struck", 14, 5, 3, 8)),
    "ds_bfd_twilight": ("The Twilight Congregation", "blackfathom_deeps", ("Sea-Witch's Circlet", "Gaze-Dreamer's Robes", "Leech-Silk Trousers"), INT,
                        leech("spell", 16, 3, 30)),
    "ds_bfd_storm": ("Stormcaller's Vestments", "blackfathom_deeps", ("Coilscale Hauberk", "Stormcaller's Mantle"), SPI,
                     mend("Quiet Water", 18, 4, 3, 1.5)),
    # ---- 30s
    "ds_ms_brood": ("The Broodmother's Kin", "marrow_shaft", ("Krrik's Grinding Band", "Crystal-Dust Cloak", "Ssiv's Hatching Grips"), AGI,
                    burn("Hatchling Venom", "hurt", 14, 4, 3, "nature", 0.7, "attack")),
    "ds_rfk_thorns": ("The Thorns of Agamaggan", "razorfen_kraul", ("Beastpit Hide Jerkin", "Listener's Leather Gloves", "Thornjaw's Gorge-Cap"), T,
                      burn("Agamaggan's Thorns", "struck", 14, 3, 3, "nature", 0.7, "attack")),
    "ds_rfk_rite": ("The Death Speaker's Rite", "razorfen_kraul", ("Thorncursed Mantle", "Death Speaker's Cowl", "Hunter's Bone Signet"), SP,
                    burn("Last Rite", "spell", 14, 4, 3, "shadow", 2.0)),
    "ds_sm_vigil": ("The Last Vigil", "scarlet_monastery", ("Bonelinked Belt", "Last Vigil Bracers", "Hall of Champions Mantle"), HP,
                    ward("Kept Vigil", 14, 5, 3, 5)),
    "ds_sm_chain": ("The Armoury Chain", "scarlet_monastery", ("Armoury Chain Coif", "Nave-Walker's Hauberk", "Scarlet Chain Girdle"), AP,
                    expose("Marked for Judgement", "crit", 16, 5, 3, 4)),
    "ds_sm_stacks": ("The Closed Stacks", "scarlet_monastery", ("Hood of the Closed Stacks", "Robe of the Athenaeum", "Grave-Grasp Handwraps"), SP,
                     mana("spell", 12, 4, 4)),
    "ds_sm_oath": ("The Crimson Oath", "scarlet_monastery", ("Judgement-Bound Bracers", "Captain's Plate Greaves", "Ring of the Crimson Oath"), STR,
                   buff("Oathsworn", "hurt", 12, 5, 3, damage_dealt_pct=5)),
    "ds_tw_bottled": ("The Bottled Storm", "thunderwell", ("Bottled-Storm Breastplate", "Thunderhead Greathelm", "Quist's Charged Signet"), STR,
                      splash("crit", 18, 4, 40, "nature", 3)),
    "ds_ta_shadow": ("The Blademaster's Shadow", "thunder_axe_fortress", ("Drowned Sentinel's Greaves", "Library-Dust Jerkin", "Fel Pit Grips"), AGI,
                     again("crit", 14, 4)),
    "ds_ta_well": ("The Fouled Well", "thunder_axe_fortress", ("Ash-Singed Cord", "Mana-Gnawed Mantle", "Archivist's Silver Circlet"), SP,
                   burn("Fouled", "spell", 14, 4, 4, "fire", 2.5)),
    # ---- 40s
    "ds_vh_thrall": ("The Broken Chain", "vorgrun_deep", ("Chain-Wound Bracers", "Cracked Manacle Gauntlets", "Snapped-Chain Girdle"), STR,
                     buff("Unbound", "crit", 16, 5, 3, haste=6)),
    "ds_vh_hunt": ("The Winter Hunt", "vorgrun_deep", ("Skaldi's Link Belt", "Blizzard-Pelt Mantle", "Shiver-Scale Hauberk"), AP,
                   weaken("Numbed", "hurt", 14, 4, 2, 8)),
    "ds_sb_works": ("The Engineer-Commander's Works", "sundered_bastion", ("Overflow Treads", "Engineer-Commander's Greathelm", "Crack-Wind Greaves"), DE,
                    shield("Shored Up", "struck", 12, 6, 3, 7)),
    "ds_sb_infirmary": ("The Bastion Infirmary", "sundered_bastion", ("Still-Water Band", "Keystone Dust Mantle", "Hospitaler's Robe of Restoration"), HP,
                        spill(16, 4, 30)),
    "ds_sb_sappers": ("Night Sappers", "sundered_bastion", ("Drill-Yard Leggings", "Castellan's Riding Boots", "Fuse-Burnt Gloves"), AP,
                      splash("crit", 18, 4, 40, "fire")),
    "ds_ul_maker": ("The Maker's Work", "uldaman", ("Splinter-Woven Cloak", "Maker-Keeper's Vestments"), SP,
                    buff("Maker's Hand", "spell", 12, 6, 3, crit_chance_spell=5)),
    "ds_ul_sentry": ("The Obsidian Sentry", "uldaman", ("Deep Gallery Boots", "Reforged Obsidian Helm", "Tablet-Bearer's Gloves"), STR,
                     expose("Chipped", "crit", 16, 5, 3, 4)),
    "ds_ay_battery": ("The Battery Crew", "admiralty_yards", ("Foundry Commodore's Helm", "Battery-Smoke Gauntlets", "Engine-Cage Breastplate"), AP,
                      splash("hurt", 14, 4, 45, "fire", 3)),
    "ds_ay_chart": ("The Chart Room", "admiralty_yards", ("Engine-Wire Cord", "Port Battery Mantle", "Chart Room Spectacles"), CS,
                    buff("Plotted Course", "spell", 12, 5, 3, haste=6)),
    # ---- 50s
    "ds_ma_spore": ("The Sporewalker's Skins", "maraudon", ("Rotted Petal Gloves", "Fungal Hide Jerkin", "Toadskin Boots"), AGI,
                    burn("Creeping Mold", "hurt", 14, 4, 4, "nature", 0.9, "attack")),
    "ds_ma_khan": ("The First Khan's Shamans", "maraudon", ("Coven-Touched Circlet", "Ancestral Hoofguards", "Rot-Shaman's Mantle"), HP,
                   mend("Ancestor's Hand", 18, 4, 4, 2.0)),
    "ds_ma_stone": ("The Stone of Theradras", "maraudon", ("Grotto Lord's Girdle", "Stone-Chained Bracers", "Bramble-Guard Pauldrons"), T,
                    buff("Stone Skin", "struck", 12, 6, 3, armor_pct=12)),
    "ds_ug_steam": ("Steam and Fog", "ungoro", ("Tunnel-Dark Cowl", "Scorched Track Leggings", "Fogbound Robe"), SP,
                    weaken("Lost in the Fog", "spell", 14, 4, 2, 8)),
    "ds_ug_tar": ("Tar and Slag", "ungoro", ("Queue-Worn Boots", "Slag-Studded Jerkin", "Smotherpitch's Sticky Grips"), AP,
                  burn("Burning Tar", "crit", 18, 4, 3, "fire", 0.9, "attack")),
    "ds_ug_iron": ("Older Than Iron", "ungoro", ("Older-Than-Iron Girdle", "Breachplate Legguards", "Soot-Black Greaves"), T,
                   shield("Older Than Iron", "struck", 12, 6, 3, 7)),
    "ds_er_herd": ("The Ringgoat Herd", "eighth_ring", ("Ringgoat Wool Mantle", "Court-Robed Leggings", "Sorrowgill Skin Boots"), AGI,
                   buff("Sure-Footed", "crit", 16, 5, 3, haste=5, damage_dealt_pct=3)),
    "ds_ou_council": ("The Quiet Council", "oubliette", ("Sere's Laboratory Gloves", "Thrane's Council Robes"), HP,
                      buff("Silence in the Chamber", "heal", 12, 6, 3, healing_done_pct=7)),
    "ds_kv_choir": ("The Emberdeep Choir", "tempest_isle", ("Stone-Dust Mantle", "Flamespeaker's Cowl", "Sootveil Gloves"), SP,
                    burn("Ember Hymn", "spell", 14, 4, 4, "fire", 2.8)),
    "ds_kv_caldera": ("The Caldera's Keepers", "tempest_isle", ("Powder-Monkey's Boots", "Magma-Scale Gauntlets", "Crater-Forged Hauberk"), HP,
                      ward("Cooled Stone", 14, 5, 3, 6)),
    "ds_kv_slag": ("The Slag Line", "tempest_isle", ("Slagplate Sabatons", "Taskmaster's Pauldrons"), T,
                   burn("Slag Spatter", "struck", 14, 3, 3, "fire", 0.9, "attack")),
    # ---- 60
    "ds_bo_bow": ("The Black Bow", "black_ordu", ("Brand-Scarred Coif", "Archer's Saddle Leggings", "Eagle-Mews Boots"), CP,
                  again("crit", 14, 4)),
    "ds_bo_seers": ("Seers of the Tenth Banner", "black_ordu", ("Fletcher's Black Cowl", "Falconer's Glove", "Robe of the Black Ordu"), SP,
                    buff("The Drum Answers", "spell", 12, 5, 3, crit_chance_spell=6)),
    "ds_rr_heart": ("Heartwood", "rotroot_deeps", ("Mossjaw's Burial Mantle", "Conqueror's Greaves of the Warlord", "Heartwood Breastplate"), STR,
                    leech("crit", 18, 4, 25)),
    "ds_hg_protect": ("The Protectors of Hearthglen", "plaguelands_dungeons",
                      ("Hall of High Command Greaves", "Tarsen's Gate-Warden Bracers", "Protector's Crimson Cloak"), HP, spill(18, 4, 30, 3)),
    "ds_hg_hounds": ("The Hounds of Hearthglen", "plaguelands_dungeons",
                     ("Kennel-Master's Jerkin", "Bloodied Orderly's Gloves", "Grand Crusader's Shoulderguards"), T,
                     buff("Run to Ground", "avoid", 20, 5, 3, damage_dealt_pct=8)),
    "ds_sc_barov": ("The Barov Inheritance", "plaguelands_dungeons", ("Barov Velvet Gloves", "Barov Family Signet", "Lady Illucia's Fan"), INT,
                    mana("spell", 12, 4, 5)),
    "ds_ws_thousand": ("A Thousand Voices", "winterspring_dungeons", ("Hood of a Thousand Voices", "Felscorched Sash", "Rift-Woven Mantle"), SP,
                       splash("spell", 14, 4, 45, "shadow", 3)),
    "ds_ws_azure": ("The Azure Clutch", "winterspring_dungeons", ("Shard-Studded Jerkin", "Azure Wing Leggings", "Seal-Breaker Boots"), AP,
                    weaken("Frostbitten", "hurt", 14, 4, 2, 9)),
    "ds_si_classroom": ("The Second Lesson", "silithus", ("Chalk-Lined Mantle", "Gloves With Six Fingers", "Loft-Dust Cuffs"), CS,
                        expose("Corrected", "spell", 14, 5, 3, 5)),
    "ds_si_throat": ("The Throat's Voice", "silithus", ("Seed-Bed Gauntlets", "Hum-Proof Helm", "Swallow-Ridge Breastplate"), AP,
                     buff("Hum in the Bones", "crit", 16, 5, 3, haste=7)),
    "ds_dm_seat": ("A Seat at the Prince's Table", "dire_maul", ("Spotless White Gloves", "Napkin of the Unfinished Supper", "Hourglass-Sand Slippers"), SP,
                   buff("The Evening Holds", "spell", 12, 5, 3, haste=7)),
    "ds_dm_yard": ("The Gordok Yard", "dire_maul", ("Yard-Dog Boots", "Taproom Bouncer's Belt", "Rampart Lookout's Leggings"), HP,
                   mend("Second Round", 18, 4, 4, 2.2)),
    "ds_dm_watch": ("The Eventide Watch", "dire_maul", ("Eventide Watch Pauldrons", "The General's Dress Bracers", "Greenhouse Keeper's Gauntlets"), DE,
                    shield("Still Standing Watch", "struck", 12, 6, 3, 8)),
    "ds_md_wellshod": ("Somebody Else's Things", "moonglade_deeps", ("Somebody Else's Boots", "Slipwater Gloves", "Mantle of the Sleeping Son"), AGI,
                       buff("Borrowed Time", "crit", 16, 5, 3, haste=5, damage_dealt_pct=4)),
    "ds_md_priestess": ("What the Priestess Wore", "moonglade_deeps", ("Vestment She Drowned In", "Water-Worn Cord"), HP,
                        spill(16, 4, 30)),
    "ds_md_nobody": ("Nobody's Armour", "moonglade_deeps", ("Warden of Nobody's Bracers", "Backwards Breastplate", "Stair-Keeper's Kneeplates"), T,
                     weaken("Heavy Eyelids", "struck", 14, 5, 3, 9)),
    "ds_ca_wright": ("The Gravity-Wright", "citadel_dungeons", ("Iselle's Weightless Robes", "Satchel-Strap Belt", "Drone-Linked Wristwraps"), SP,
                     splash("spell", 14, 4, 45, "arcane", 3)),
    "ds_ca_parade": ("The Parade Ground", "citadel_dungeons", ("Parade-Ground Greaves", "Warmarshal's Crested Helm", "Quench-Hardened Pauldrons"), STR,
                     buff("Forward March", "hurt", 12, 5, 3, damage_dealt_pct=6)),
    "ds_dp_tide": ("The Drowned Livery", "drowned_palace", ("Four-Armed Bracers", "Waterlogged Livery", "Tidewoven Leggings"), AP,
                   again("crit", 14, 4)),
    "ds_sr_vault": ("Keepers of the Oldest Vault", "spires_root", ("Oldest Vault's Mantle", "Palm-Worn Wraps", "Grand Artificer's Robes"), HP,
                    ward("Vaulted", 14, 5, 3, 7)),
    # ---- the Caverns of Time's five (24 Dec 2026)
    "ds_cv_rejects": ("The Reject Shelf", "caverns_deeps", ("Thrown-Clay Breastplate", "Hands It Practised On", "Left Boot of Eleven"), STR,
                      buff("Nearly Right", "crit", 16, 5, 3, damage_dealt_pct=6)),
    "ds_cv_scraps": ("Swept Into the Corner", "caverns_deeps", ("Mane With Scales In It", "Bag of Bits", "Thumb-Smoothed Cuirass"), AGI,
                     again("crit", 14, 4)),
    "ds_cv_wren": ("Wren's First Night", "caverns_deeps", ("Wren's First-Night Oilskin", "New Boots, Too Big", "Window-Lead Vest"), AP,
                   buff("Round Again", "crit", 16, 5, 3, haste=7)),
    "ds_cv_supper": ("Supper's on the Table", "caverns_deeps", ("Steam-Pressed Cowl", "Sash Wrung Out Twice", "Glass-Flecked Cuffs"), SP,
                     burn("Just Boiling", "spell", 14, 4, 3, "fire", 0.9)),
    "ds_cv_cards": ("All the Red Cards", "caverns_deeps", ("Sleeve With a Card In It", "Dancing Slippers of the Ninth", "Winner's Signet"), CS,
                    expose("Marked Card", "spell", 14, 5, 3, 5)),
    "ds_cv_nurse": ("Clean Hands", "caverns_deeps", ("White Gloves, Unmarked", "Tasting Ring"), HP,
                    mend("A Little of This", 18, 4, 4, 2.0)),
    "ds_cv_hood": ("The Doctor's Rounds", "caverns_deeps", ("Beaked Physician's Hood", "Apron With a Taste of Everything"), MP,
                   spill(16, 4, 30)),
    "ds_cv_detention": ("Detention", "caverns_deeps", ("Parade-Ground Sabatons", "Labelled Ribcage", "Perfect Attendance Medal"), T,
                        weaken("Very Disappointed In You", "struck", 14, 5, 3, 9)),
    "ds_cv_reading": ("Extra Reading", "caverns_deeps", ("Graduation Robes of the Ninth", "Gown With Ink on the Hem", "Dictionary of a Dead Tongue"), SP,
                      splash("spell", 14, 4, 45, "shadow", 2)),
    "ds_cv_fetch": ("Fetched Back", "caverns_deeps", ("Drill-Yard Chain Coif", "Wired-Together Bracers"), CP,
                    buff("Good Dog", "crit", 14, 5, 3, damage_dealt_pct=5)),
    "ds_cv_arena": ("The Empty Stands", "caverns_deeps", ("Sand-Scoured Spaulders", "Vault-Hinge Legplates", "Coal-Black Smith's Gloves"), DE,
                    shield("One for the Back Row", "struck", 12, 6, 3, 8)),
    "ds_cv_street": ("Everybody's Gone Home", "caverns_deeps", ("Laurel of the Empty Stands", "Hide Older Than the Street", "Bidder's Raised Hand"), AGI,
                     buff("Going Twice", "crit", 16, 5, 3, haste=5, damage_dealt_pct=4)),
    "ds_cv_grave": ("Come and Sit Down", "caverns_deeps", ("Shroud of the First", "Leaf-Drift Hood", "Wraps That Were in the Dark"), SPI,
                    ward("Kept Company", 14, 5, 3, 7)),
}


def _loot(name):
    return ROOT / f"data/loot/{name}_boss_loot.json"


def _pieces(data):
    return {i["name"]: i for v in data.values() if isinstance(v, list) for i in v if isinstance(i, dict)}


def build():
    """The sets' own entries, and {loot file: its data with the pieces marked}."""
    sets, files, wrong = {}, {}, []
    for sid, (name, f, pieces, stat, proc) in SETS.items():
        data = files.setdefault(f, json.loads(_loot(f).read_text(encoding="utf-8")))
        got = _pieces(data)
        slots, level = {}, 0
        for p in pieces:
            if p not in got:
                wrong.append(f"{name}: {p} doesn't drop in {f}")
                continue
            i = got[p]
            slot = "ring1" if i["slot"] == "ring" else i["slot"]
            if slot in slots:
                wrong.append(f"{name}: two pieces for {slot}")
            if i.get("set_id") not in (None, sid):
                wrong.append(f"{p} is in {i['set_id']} already")
            slots[slot] = p
            i["set_id"] = sid
            level = max(level, i["item_level"])
        worth = max(2, round(AT_76[stat] * (level / 76) ** 1.5))
        two = {"stats": {stat: worth}}
        sets[sid] = {"name": name, "pieces": slots, "bonuses": {"2": dict(two, proc=proc)} if len(pieces) == 2 else {"2": two, "3": {"proc": proc}}}
    return sets, files, wrong


def main():
    if "--write" not in sys.argv and "--check" not in sys.argv:
        sys.argv.append("--write")
    if "--check" in sys.argv:
        missing = [p for _s, (_n, f, ps, _st, _p) in SETS.items() for p in ps
                   if not (_pieces(json.loads(_loot(f).read_text(encoding="utf-8"))).get(p) or {}).get("set_id")]
        for p in missing:
            print(f"  - FAIL {p} lost its set (run tools/build_dungeon_sets.py)")
        return 1 if missing else 0
    sets, files, wrong = build()
    for w in wrong:
        print("  - " + w)
    if wrong:
        return 1
    out = json.loads(OUT.read_text(encoding="utf-8"))
    out["_doc"] = "Sets of two or three pieces anybody can wear. Each builder writes its own (tools/build_sea_exalted.py, tools/build_dungeon_sets.py)."
    out["sets"] = {k: v for k, v in out["sets"].items() if not k.startswith("ds_")} | sets
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for f, data in files.items():
        raw = _loot(f).read_text(encoding="utf-8")
        ind = 1 if '\n "' in raw[:400] else 2
        _loot(f).write_text(json.dumps(data, indent=ind, ensure_ascii="\\u" in raw) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
    print(f"{len(sets)} dungeon sets, {sum(len(s['pieces']) for s in sets.values())} pieces")
    return 0


if __name__ == "__main__":
    sys.exit(main())
