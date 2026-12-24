#!/usr/bin/env python3
"""Procs and on-use buttons for the hand-crafted trinkets and relics, level 30 and up. Writes data/items/item_effects.json.

    PYTHONPATH=. python3 tools/build_item_effects.py

Kyle, 30 Nov 2026: "we need to ensure we have a wide variety of trinkets, totems, librams, idols etc. Right now most of
them are just half-ass stat sticks with no proc or on use function." Then: "trinkets and relics generally wont have
anything special until post 30 as we can keep the hand crafted ones being special and the procedurally generated ones
as stat sticks." Classic WoW is the model for the shapes; the numbers are ours.

Why a table and not the item files: these items are written by two dozen content builders, and a rebuild of any of
them would wipe an effect written into its output. entities/item.py reads this file when an Item is made, and gives
the effect to any item of that name and slot that has no proc or on-use of its own. Saves pick it up on load too.

Every effect suits the player the item's stats are for (Kyle: a spell power trinket with a healing proc is
"interesting... we should be careful of these"); tools/qa_proc_fit.py checks it. Relics fire off their class's own
spells (ability_filter), across every class that can wear them: an idol for Druids, a libram for Paladins, Sun
Clerics and Templars, a totem for Shamans and Primalists. Nothing hands out a sliver of a stat: every buff is sized
off the item level (tools/qa_item_effects.py).

Flat heals and strikes are authored on the old line and grow with the wearer's level through combat/world_curve.py.
A description quotes the base number and says "a chance"; the tooltip (combat/proc_text.py) puts in the real number,
the percentage and the cooldown, for every item, so nothing written here can drift from what the proc does.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from combat.world_curve import world_scale  # noqa: E402

OUT = ROOT / "data/items/item_effects.json"
RARITY = {"uncommon": 0.85, "rare": 1.0, "epic": 1.15}

# ---- class spells the relics answer to
DRUID_NUKES = ["druid_wrath", "druid_starfire"]
DRUID_DOTS = ["druid_moonfire", "druid_insect_swarm"]
DRUID_HOTS = ["druid_rejuvenation", "druid_regrowth", "druid_wild_growth"]
DRUID_CAT = ["druid_shred", "druid_claw", "druid_rake", "druid_mangle", "druid_ferocious_bite"]
DRUID_BEAR = ["druid_maul", "druid_mangle"]
LIB_HEAL = ["paladin_holy_light", "paladin_flash_of_light", "paladin_holy_shock", "sun_cleric_illumination",
            "sun_cleric_shine", "sun_cleric_daybreak", "templar_benediction", "templar_testament_of_faith",
            "templar_mend_ward"]
LIB_STRIKE = ["paladin_crusader_strike", "paladin_divine_storm", "sun_cleric_justice", "sun_cleric_gavel_of_light",
              "templar_righteous_lunge", "templar_vindication", "templar_sacred_swing"]
LIB_TANK = ["paladin_avengers_shield", "paladin_consecration", "sun_cleric_gavel_of_light", "sun_cleric_sunslam",
            "templar_righteous_upheaval", "templar_holy_cleave"]
LIB_QUICK_HEALS = ["paladin_flash_of_light", "sun_cleric_shine", "templar_mend_ward"]
LIB_BIG_HEALS = ["paladin_holy_shock", "sun_cleric_daybreak", "templar_testament_of_faith"]
TOTEM_NUKE = ["shaman_lightning_bolt", "shaman_chain_lightning", "shaman_lava_burst", "primalist_quake",
              "primalist_magma_fissure", "primalist_rock_shower", "primalist_primal_rush"]
TOTEM_SHOCK = ["shaman_earth_shock", "shaman_flame_shock", "shaman_frost_shock", "primalist_primal_rush"]
TOTEM_HEAL = ["shaman_healing_wave", "shaman_lesser_healing_wave", "shaman_chain_heal", "shaman_riptide",
              "primalist_hand_of_the_earthmother", "primalist_primal_pulse", "primalist_grove_tender"]
TOTEM_STRIKE = ["shaman_stormstrike", "primalist_wildclaw", "primalist_seismic_crash", "primalist_totemic_smash",
                "primalist_raptor_talons", "primalist_wildaxe"]
SPELLS = {"DRUID_NUKES": "Wrath and Starfire", "DRUID_DOTS": "Moonfire and Insect Swarm",
          "DRUID_HOTS": "Rejuvenation, Regrowth and Wild Growth",
          "DRUID_CAT": "Shred, Claw, Rake, Mangle and Ferocious Bite", "DRUID_BEAR": "Maul and Mangle",
          "LIB_HEAL": "Holy Light, Flash of Light, Holy Shock, Illumination, Shine, Daybreak, Benediction, Testament of "
                      "Faith and Mend Ward",
          "LIB_STRIKE": "Crusader Strike, Divine Storm, Justice, Gavel of Light, Righteous Lunge, Vindication and "
                        "Sacred Swing",
          "LIB_TANK": "Avenger's Shield, Consecration, Gavel of Light, Sunslam, Righteous Upheaval and Holy Cleave",
          "TOTEM_NUKE": "Lightning Bolt, Chain Lightning, Lava Burst, Quake, Magma Fissure, Rock Shower and Primal Rush",
          "TOTEM_SHOCK": "Earth Shock, Flame Shock, Frost Shock and Primal Rush",
          "TOTEM_HEAL": "Healing Wave, Lesser Healing Wave, Chain Heal, Riptide, Hand of the Earthmother, Primal Pulse "
                        "and Grove Tender",
          "TOTEM_STRIKE": "Stormstrike, Wildclaw, Seismic Crash, Totemic Smash, Raptor Talons and Wildaxe"}
GROUPS = {k: v for k, v in globals().items() if k in SPELLS}


def buff(eid, name, stats, turns=3):
    return {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns, "stat_mods": stats,
            "on_target": False}


def slug(s):
    return "".join(c if c.isalnum() else "_" for c in s.lower()).strip("_")


def pretty(stat):
    return {"attack_power": "attack power", "spell_power": "spell power", "healing_power": "healing power"}.get(
        stat, stat.replace("_", " "))


def effect(kind, il, m, nm, arg=None):
    """One effect. kind picks the shape; il the item level; m the rarity scale; nm the buff's name."""
    eid = "item_" + slug(nm)
    n = lambda x: int(round(x * il * m))            # noqa: E731
    flat = lambda x: int(round(x * il * m))          # noqa: E731
    at = lambda v: v                                   # noqa: E731  base: the tooltip scales it
    P = lambda trig, ch, icd, **kw: {"trigger": trig, "chance": ch, "icd": icd, **kw}   # noqa: E731
    U = lambda cd, **kw: {"use": {"is_instant": True, "cooldown": cd, **kw}}            # noqa: E731
    if kind == "sp_proc":
        v = n(0.8)
        return {"proc": P("on_damage_cast", 10, 5, apply_effect=buff(eid, nm, {"spell_power": v}),
                          describe=f"Your damaging spells have a chance to grant {v} spell power for 3 turns.")}
    if kind == "sp_use":
        v = n(1.4)
        return U(10, effect_type="buff", duration=3, stat_mods={"spell_power": v}, name=nm,
                 describe=f"Use: gain {v} spell power for 3 turns. A free action, every 10 turns.")
    if kind == "hp_proc":
        v = n(1.1)
        return {"proc": P("on_heal_cast", 10, 5, apply_effect=buff(eid, nm, {"healing_power": v}),
                          describe=f"Your heals have a chance to grant {v} healing power for 3 turns.")}
    if kind == "hp_use":
        v = n(1.8)
        return U(10, effect_type="buff", duration=3, stat_mods={"healing_power": v}, name=nm,
                 describe=f"Use: gain {v} healing power for 3 turns. A free action, every 10 turns.")
    if kind == "mana_heal":
        return {"proc": P("on_heal_cast", 15, 3, grant_resource={"resource": "mana", "pct_max": 0.04},
                          describe="Your heals have a chance to give back 4% of your mana.")}
    if kind == "mana_crit":
        return {"proc": P("on_crit", 50, 3, grant_resource={"resource": "mana", "pct_max": 0.03},
                          describe="Your critical strikes and crits with spells have a chance to give back 3% of "
                                   "your mana.")}
    if kind == "mana_cast":
        return {"proc": P("on_cast", 8, 4, grant_resource={"resource": "mana", "pct_max": 0.04},
                          describe="Your spells have a chance to give back 4% of your mana.")}
    if kind == "mana_use":
        pct = int(round(12 * m))
        return U(12, effect_type="restore_resource", restore_resource_type="mana", name=nm,
                 ranks=[{"rank": 1, "level_req": 1, "cost": 0, "effect_value": 0, "mana_restore_pct": pct}],
                 describe=f"Use: restore {pct}% of your mana. A free action, every 12 turns.")
    if kind == "splash":
        return {"proc": P("on_heal_cast", 12, 5, splash_heal={"pct": 0.2, "max_targets": 3},
                          describe="Your heals have a chance to also heal up to three other allies for a fifth "
                                   "as much.")}
    if kind == "ap_crit":
        v = n(1.2)
        return {"proc": P("on_crit", 20, 4, apply_effect=buff(eid, nm, {"attack_power": v}),
                          describe=f"Your critical strikes have a chance to grant {v} attack power for 3 turns.")}
    if kind == "ap_use":
        v = n(2.0)
        return U(10, effect_type="buff", duration=3, stat_mods={"attack_power": v}, name=nm,
                 describe=f"Use: gain {v} attack power for 3 turns. A free action, every 10 turns.")
    if kind in ("agi_use", "str_use"):
        st = "agility" if kind == "agi_use" else "strength"
        v = n(0.9)
        return U(10, effect_type="buff", duration=3, stat_mods={st: v}, name=nm,
                 describe=f"Use: gain {v} {st} for 3 turns. A free action, every 10 turns.")
    if kind == "swing_dmg":
        v = flat(2.0)
        return {"proc": P("on_weapon_swing", 12, 3, damage_flat=v,
                          describe=f"Your weapon strikes have a chance to deal {at(v)} extra damage.")}
    if kind == "kill_heal":
        v = flat(4.0)
        return {"proc": P("on_kill", 100, 2, heal_flat=v,
                          describe=f"Killing an enemy heals you for {at(v)}.")}
    if kind == "kill_ap":
        v = n(1.5)
        return {"proc": P("on_kill", 100, 2, apply_effect=buff(eid, nm, {"attack_power": v}),
                          describe=f"Killing an enemy grants {v} attack power for 3 turns.")}
    if kind == "armor_hit":
        v = n(9)
        return {"proc": P("on_damage_taken", 12, 5, apply_effect=buff(eid, nm, {"armor": v}),
                          describe=f"When you are hit, you have a chance to gain {v} armour for 3 turns.")}
    if kind == "heal_hit":
        v = flat(3.0)
        return {"proc": P("on_damage_taken", 12, 4, heal_flat=v,
                          describe=f"When you are hit, you have a chance to heal for {at(v)}.")}
    if kind == "block_buff":
        v = n(10)
        return {"proc": P("on_block", 35, 4, apply_effect=buff(eid, nm, {"armor": v}),
                          describe=f"When you block, you have a chance to gain {v} armour for 3 turns.")}
    if kind == "tank_use":
        a, s = n(14), n(0.6)
        return U(12, effect_type="buff", duration=3, stat_mods={"armor": a, "stamina": s}, name=nm,
                 describe=f"Use: gain {a} armour and {s} stamina for 3 turns. A free action, every 12 turns.")
    # ---- 24 Dec 2026: the shapes the raids use, sized for a dungeon
    dot_on = lambda school, coef, who=None: {"effect_id": eid, "name": nm, "effect_type": "dot", "duration": 4, "potency": 0,  # noqa: E731
                                             "damage_school": school, "power_coef": coef, "on_target": True,
                                             **({"power": who} if who else {})}
    if kind == "sp_dot":
        return {"proc": P("on_damage_cast", 12, 5, apply_effect=dot_on(arg, 0.9),
                          describe=f"Your damaging spells have a chance to leave {nm}: {arg.capitalize()} damage over 4 turns equal to 90% of "
                                   f"your spell power.")}
    if kind == "ap_dot":
        return {"proc": P("on_crit", 16, 4, apply_effect=dot_on(arg, 0.6, "attack"),
                          describe=f"Your critical strikes have a chance to leave {nm}: {arg.capitalize()} damage over 4 turns equal to 60% of "
                                   f"your attack power.")}
    if kind == "sp_splash":
        return {"proc": P("on_damage_cast", 12, 5, splash_damage={"pct": 0.35, "school": arg, "max_targets": 3},
                          describe=f"Your damaging spells have a chance to splash: up to 3 other enemies take 35% as much {arg.capitalize()} damage.")}
    if kind == "ap_splash":
        return {"proc": P("on_crit", 14, 5, splash_damage={"pct": 0.35, "school": arg, "max_targets": 3},
                          describe=f"Your critical strikes have a chance to splash: up to 3 other enemies take 35% as much {arg.capitalize()} damage.")}
    if kind in ("sp_haste", "ap_haste", "heal_haste"):
        v = n(0.8)
        trig, who = {"sp_haste": ("on_damage_cast", "Your damaging spells have"), "ap_haste": ("on_crit", "Your critical strikes have"),
                     "heal_haste": ("on_heal_cast", "Your heals have")}[kind]
        return {"proc": P(trig, 12, 6, apply_effect=buff(eid, nm, {"haste": v}),
                          describe=f"{who} a chance to grant {v} Haste Rating for 3 turns.")}
    if kind == "heal_hot":
        return {"proc": P("on_heal_cast", 14, 5, apply_effect={"effect_id": eid, "name": nm, "effect_type": "hot", "duration": 4,
                                                                "heal_total": 0, "heal_power_coef": 1.2, "on_healed": True, "on_target": False},
                          describe=f"Your heals have a chance to leave {nm} on the ally: healing over 4 turns equal to 120% of your healing power.")}
    if kind in ("ward_hit", "ward_block"):
        trig, ch, when = ("on_damage_taken", 10, "When you're hit") if kind == "ward_hit" else ("on_block", 18, "When you block")
        return {"proc": P(trig, ch, 5, apply_effect={"effect_id": eid, "name": nm, "effect_type": "buff", "duration": 3, "stat_mods": {},
                                                      "absorb_pct_max_health": 0.06, "on_target": False},
                          describe=f"{when}, you have a chance to gain a ward that absorbs 6% of your maximum health for 3 turns.")}
    if kind == "dodge_hit":
        v = n(0.9)
        return {"proc": P("on_damage_taken", 10, 6, apply_effect=buff(eid, nm, {"dodge_rating": v}),
                          describe=f"When you're hit, you have a chance to gain {v} Dodge Rating for 3 turns.")}
    # ---- relics: they answer to the class's own spells
    ids, words = GROUPS[arg[0]], SPELLS[arg[0]]
    if kind == "relic_buff":
        st = arg[1]
        v = n(0.7 if st != "armor" else 8)
        return {"proc": P("on_cast", 25, 4, ability_filter=ids, apply_effect=buff(eid, nm, {st: v}),
                          describe=f"{words[0].upper() + words[1:]} have a chance to grant {v} {pretty(st)} for 3 turns.")}
    if kind == "relic_mana":
        return {"proc": P("on_cast", 25, 3, ability_filter=ids, grant_resource={"resource": "mana", "pct_max": 0.03},
                          describe=f"{words[0].upper() + words[1:]} have a chance to give back 3% of your mana.")}
    if kind == "relic_splash":
        return {"proc": P("on_heal_cast", 25, 4, ability_filter=ids, splash_heal={"pct": 0.25, "max_targets": 3},
                          describe=f"{words[0].upper() + words[1:]} have a chance to also heal up to three other allies for a "
                                   f"quarter as much.")}
    if kind == "relic_reset":
        target, label = arg[1], arg[2]
        return {"proc": P("on_cast", 20, 5, ability_filter=ids, reset_cooldown={"abilities": target},
                          describe=f"{words[0].upper() + words[1:]} have a chance to finish the cooldown on {label}.")}
    if kind == "relic_dmg":
        v = flat(2.2)
        return {"proc": P("on_cast", 25, 3, ability_filter=ids, damage_flat=v,
                          describe=f"{words[0].upper() + words[1:]} have a chance to deal {at(v)} extra damage.")}
    if kind == "relic_heal_self":
        v = flat(3.0)
        return {"proc": P("on_cast", 30, 4, ability_filter=ids, heal_flat=v,
                          describe=f"{words[0].upper() + words[1:]} have a chance to heal you for {at(v)}.")}
    raise ValueError(kind)


# name -> (kind, buff name, arg). Item level, rarity and slot come from the item itself.
TABLE = {
    # ---- 30s
    "Ancient's Heartwood Charm": ("mana_use", "Heartwood Calm", None),
    "Jade Owl": ("mana_cast", "Owl's Patience", None),
    "Libram of the Standing Oath": ("relic_buff", "Standing Oath", ("LIB_STRIKE", "attack_power")),
    "Marksman's Eye Glass": ("ap_crit", "Steady Eye", None),
    "Millstone Shard Charm": ("heal_hit", "Millstone", None),
    "Rifleman's Powder Horn": ("ap_use", "Dry Powder", None),
    "Sergeant's Whistle": ("str_use", "Fall In", None),
    "Rim-Watch Charm": ("sp_proc", "Rim-Watch Focus", None),
    "Sable's Houndhorn": ("swing_dmg", "Houndcall", None),
    "Tear of the Weeping Ice": ("sp_use", "Weeping Ice", None),
    "Yvaine's Ledger Clasp": ("mana_heal", "Balanced Ledger", None),
    "Bloodhorn Totem": ("relic_buff", "Bloodhorn Thunder", ("TOTEM_NUKE", "spell_power")),
    "Freewind Gambler's Charm": ("mana_crit", "Gambler's Luck", None),
    "Pumice-Stone Charm": ("armor_hit", "Pumice Skin", None),
    "Thawstone": ("sp_use", "Thaw", None),
    "Carnelian Fox": ("agi_use", "Fox's Quickness", None),
    "Goblin-in-Amber Trinket": ("hp_proc", "Amber Glow", None),
    "Goldenleaf Grove Idol": ("relic_mana", "Goldenleaf Bloom", ("DRUID_HOTS",)),
    "Goldenleaf Tide Totem": ("relic_mana", "Goldenleaf Tide", ("TOTEM_HEAL",)),
    "Libram of Thin Dawn": ("relic_buff", "Thin Dawn", ("LIB_HEAL", "healing_power")),
    "Magmacore Heart": ("sp_proc", "Magmacore Surge", None),
    "Mistwalker Charm": ("splash", "Mistwalk", None),
    "Totem of the Smouldering Vent": ("relic_buff", "Warm Spring", ("TOTEM_HEAL", "healing_power")),
    "Feather of the Storm": ("relic_splash", "Storm-Feather", ("TOTEM_HEAL",)),
    "Goldenleaf Libram of Mercy": ("relic_mana", "Goldenleaf Mercy", ("LIB_HEAL",)),
    "Idol of the Eldest": ("relic_buff", "Eldest's Light", ("DRUID_NUKES", "spell_power")),
    "Libram of the Standing Giants": ("relic_reset", "Standing Giants",
                                      ("LIB_HEAL", LIB_BIG_HEALS, "Holy Shock, Daybreak and Testament of Faith")),
    "Living Bark Idol": ("relic_heal_self", "Living Bark", ("DRUID_BEAR",)),
    "Nightshade Moon Idol": ("relic_mana", "Nightshade", ("DRUID_DOTS",)),
    "Sapglow Storm Totem": ("relic_buff", "Sapglow Charge", ("TOTEM_SHOCK", "spell_power")),
    "Seal of the Pale Flame Initiate": ("ap_crit", "Pale Flame", None),
    "Idol of the Long Winter": ("relic_buff", "Long Winter Hunger", ("DRUID_CAT", "attack_power")),
    "Keyring of the Outer Ward": ("tank_use", "Bar the Gate", None),
    "Trophy of the Standing Count": ("kill_ap", "Counted", None),
    "Witherbark Harbinger's Totem": ("relic_mana", "Harbinger's Due", ("TOTEM_HEAL",)),
    "Censer of Grey Smoke": ("mana_use", "Grey Smoke", None),
    "Floodmark Pendant": ("mana_crit", "Floodmark", None),
    "Libram of the Kept Vigil": ("relic_splash", "Vigil Light", ("LIB_HEAL",)),
    "Redbark Earthshaker Totem": ("relic_buff", "Earthshake", ("TOTEM_STRIKE", "attack_power")),
    "Redbark Libram of Zeal": ("relic_buff", "Zeal", ("LIB_STRIKE", "attack_power")),
    "Thornveil Claw Idol": ("relic_dmg", "Thornveil Rend", ("DRUID_CAT",)),
    "Idol of the Thornmother": ("relic_reset", "Thornmother's Haste", ("DRUID_HOTS", ["druid_swiftmend"], "Swiftmend")),
    "Lens of the Saltspur Surveyor": ("sp_use", "Surveyor's Focus", None),
    "Pan-Glass Charm": ("mana_use", "Pan-Glass Gleam", None),
    "Ysmil's Clutch-Brooch": ("mana_crit", "Clutch", None),
    # ---- 40s
    "Bloodroot Barkguard Idol": ("relic_buff", "Barkguard", ("DRUID_BEAR", "armor")),
    "Bloodroot Libram of the Bulwark": ("relic_buff", "Bulwark", ("LIB_TANK", "armor")),
    "Charm Against the Dark": ("heal_hit", "Against the Dark", None),
    "Fisherman's Lucky Knot": ("ap_use", "Lucky Catch", None),
    "Libram of the Last Rite": ("relic_mana", "Last Rite", ("LIB_HEAL",)),
    "Pearl of the Drowned Mere": ("hp_use", "Drowned Pearl", None),
    "Silt-Mother's Spawning Idol": ("relic_splash", "Spawning", ("DRUID_HOTS",)),
    "Warden's Splitting Lens": ("sp_proc", "Split Light", None),
    "Betting Token of the Last Pit": ("mana_heal", "Last Pit Odds", None),
    "Catalogue-Totem of the Stacks": ("relic_mana", "Catalogued", ("TOTEM_NUKE",)),
    "The Last Open Space": ("swing_dmg", "Open Space", None),
    "Libram of the Steadfast Oath": ("relic_heal_self", "Steadfast", ("LIB_STRIKE",)),
    "Whistle of the Lower Shift": ("block_buff", "Shift Change", None),
    "Grinding-Stone Fragment": ("str_use", "Grindstone Edge", None),
    "Keenest Eye": ("ap_crit", "Keenest Sight", None),
    "Lure of the Pearl Floor": ("sp_use", "Pearl Lure", None),
    "Nursery Candle-Stub": ("hp_proc", "Candlelight", None),
    "The Whole Network Answers": ("splash", "Network Answers", None),
    "What the Deep Floor Gave Up": ("sp_proc", "Deep Floor Echo", None),
    "Medallion of the Tanaris Watch": ("tank_use", "Watch Stand", None),
    "Totem of the Rolling Thunder": ("relic_reset", "Rolling Thunder",
                                     ("TOTEM_NUKE", ["shaman_lava_burst", "primalist_magma_fissure"],
                                      "Lava Burst and Magma Fissure")),
    "Drowned Purser's Signet": ("mana_use", "Purser's Purse", None),
    "Tapmaster's Spyglass": ("ap_use", "Spotted", None),
    "Feather of the Sunward Crown": ("hp_use", "Sunward Grace", None),
    "Talisman of the Restless Dead": ("sp_proc", "Restless Dead", None),
    # ---- 50s
    "Moonpetal Grove Idol": ("relic_buff", "Moonpetal Bloom", ("DRUID_HOTS", "healing_power")),
    "Old Riser's Tooth": ("kill_heal", "Old Riser's Hunger", None),
    "Velvet Antler Charm": ("mana_crit", "Velvet Antler", None),
    "Fallen-Ground Charm": ("mana_heal", "Fallen Ground", None),
    "Moonpetal Libram of Mercy": ("relic_buff", "Moonpetal Mercy", ("LIB_HEAL", "healing_power")),
    "Eye of the Hollow Storm": ("sp_use", "Hollow Storm", None),
    "Old Walker's Granite Heart": ("armor_hit", "Granite Heart", None),
    "Frostheart Claw Idol": ("relic_buff", "Frostheart Fury", ("DRUID_CAT", "attack_power")),
    "Shard of the Unbound Core": ("sp_proc", "Unbound", None),
    "Frostheart Tide Totem": ("relic_buff", "Frostheart Tide", ("TOTEM_HEAL", "healing_power")),
    "Ebonthorn Barkguard Idol": ("relic_heal_self", "Ebonthorn Bark", ("DRUID_BEAR",)),
    "Ebonthorn Earthshaker Totem": ("relic_dmg", "Ebonthorn Quake", ("TOTEM_STRIKE",)),
    "Ebonthorn Libram of the Bulwark": ("relic_heal_self", "Ebonthorn Ward", ("LIB_TANK",)),
    "Engine Seven's Governor": ("agi_use", "Overdrive", None),
    "Keel-Heart Crystal": ("mana_crit", "Keel-Heart", None),
    "Shard of Starfall": ("sp_proc", "Starfall", None),
    "Starleaf Moon Idol": ("relic_buff", "Starleaf", ("DRUID_NUKES", "spell_power")),
    "Chieftain's Grave Totem": ("relic_splash", "Chieftain's Blessing", ("TOTEM_HEAL",)),
    "Stormoak Libram of Zeal": ("relic_dmg", "Stormoak Zeal", ("LIB_STRIKE",)),
    "Idol of the Glade": ("relic_buff", "Glade's Gift", ("DRUID_HOTS", "healing_power")),
    "Stormoak Storm Totem": ("relic_buff", "Stormoak Charge", ("TOTEM_NUKE", "spell_power")),
    # Dire Maul (21 Dec 2026)
    "Pane of the Whole Glasshouse": ("sp_proc", "Unbroken Light", None),
    "Seed of the Warpwood": ("splash", "Overgrown", None),
    "Wildshaper's Knotted Totem": ("relic_reset", "Another Shape",
                                   ("TOTEM_SHOCK", ["shaman_lava_burst", "primalist_magma_fissure"],
                                    "Lava Burst and Magma Fissure")),
    "Ferra's Harness-Buckle": ("str_use", "Bear and Huntress", None),
    "Eyestalk of Immol'thar": ("mana_crit", "Ten Thousand Years Hungry", None),
    "Palace Doorknob": ("tank_use", "Shut the Door", None),
    "Kreeg's Mug": ("ap_use", "One for the Road", None),
    "Captain's Lucky Shrunken Head": ("ap_crit", "Lucky Head", None),
    "Gate-Lamp Lens": ("mana_heal", "Lamplight", None),
    "Ilthalas's Pocket Orrery": ("sp_use", "Aligned Stars", None),
    "The Stopped Clock, Restarted": ("sp_use", "Catching Up", None),
    "Idol of the Last Shape": ("relic_buff", "Every Shape at Once", ("DRUID_CAT", "attack_power")),
    # Moonglade's three dungeons (23 Dec 2026)
    "Carpenter's Thumb-Guard": ("ap_use", "Measured Twice", None),
    "Dose at Bedtime": ("mana_heal", "One Spoonful", None),
    "Idol of the Long Lie-In": ("relic_buff", "Five More Minutes", ("DRUID_NUKES", "spell_power")),
    "Seed Nobody Planted": ("hp_proc", "Up Overnight", None),
    "Totem of the Upside-Down Lake": ("relic_splash", "Falls Both Ways", ("TOTEM_HEAL",)),
    "Alarm That Didn't Go Off": ("agi_use", "Overslept", None),
    "Moon in a Hand Mirror": ("sp_use", "Look at Me", None),
    "Libram of the Lock": ("relic_dmg", "Turned Twice", ("LIB_STRIKE",)),
    "Lens Ground From the Moon": ("sp_proc", "Burning Glass", None),
    "Governor Weight": ("tank_use", "Held Level", None),
    "Sliver of the Other Moon": ("mana_crit", "Second Moonrise", None),
    # the Caverns of Time (23 Dec 2026)
    "Patience of Small Things": ("hp_proc", "All of Them at Once", None),
    "The Better Idea": ("sp_use", "Start Again", None),
    "Smelling Salts": ("hp_use", "Sat Bolt Upright", None),
    "Chip of the Ninth Stone": ("tank_use", "Set in the Road", None),
    "Unused Holiday": ("sp_proc", "An Afternoon Off", None),
    "Boomstick's One Last Shell": ("ap_crit", "One Last Shell", None),
    "Eleven Minutes": ("ap_use", "Terribly Sorry", None),
    # Silithus (22 Dec 2026)
    "Tooth From the Third Row": ("ap_use", "Halfway Down", None),
    "Badge With No Name": ("tank_use", "Nobody Moves", None),
    "The Merchant's Thumb": ("agi_use", "Pressed on the Scale", None),
    "Face It Was Practising": ("sp_proc", "Nearly You", None),
    "Heart of Amber": ("mana_crit", "Five Minutes' Peace", None),
    "The Throat's First Word": ("ap_use", "Hello", None),
    "Speech-Giver's Totem": ("relic_buff", "Friends, Neighbours", ("TOTEM_SHOCK", "spell_power")),
    "Idol of the Planted Ear": ("relic_buff", "Heard You Coming", ("DRUID_CAT", "attack_power")),
    "Hello Box": ("sp_use", "Says It Again", None),
    # Un'Goro (21 Dec 2026)
    "Lock of the Forty-First Cell": ("tank_use", "Locked In", None),
    "Scale-Pan of the Arbiter": ("mana_crit", "Balanced", None),
    "Blazerunner's Heel": ("agi_use", "One More Lap", None),
    "Lap-Marker Totem": ("relic_buff", "Running Fire", ("TOTEM_SHOCK", "spell_power")),
    "Idol of the Broken Wall": ("relic_buff", "Through the Wall", ("DRUID_CAT", "attack_power")),
    "Ember of the Open Roof": ("sp_proc", "Up and Out", None),
    "Tooth of King Mosh": ("ap_use", "Bigger Than You", None),
    "Eye of the Duchess": ("sp_proc", "She's Seen You", None),
    "Pylon Regulator": ("sp_use", "All Four Lit", None),
    "Libram of the Last Column": ("relic_dmg", "Entered in the List", ("LIB_STRIKE",)),
    # Maraudon (20 Dec 2026)
    "Khan's Spirit Totem": ("relic_mana", "Spirit of the Khans", ("TOTEM_NUKE",)),
    "Ashkesh's Fungal Totem": ("relic_buff", "Spore Shock", ("TOTEM_SHOCK", "spell_power")),
    "Totem of the Rotting Bloom": ("relic_buff", "Bloom of the Heart", ("TOTEM_NUKE", "spell_power")),
    # the Hollow Below (20 Dec 2026)
    "High Shaman's Spring Totem": ("relic_splash", "Water of the Old Spring", ("TOTEM_HEAL",)),
    # ---- 60s
    "Every Gun Loaded": ("sp_use", "Every Gun", None),
    "Black Lattice Shard": ("sp_proc", "Lattice Light", None),
    "Couto's Charm": ("ap_crit", "Couto's Nerve", None),
    "The Unsung's Song": ("hp_proc", "Unsung Verse", None),
    "One Last Step Charm": ("sp_use", "One Last Step", None),
    "Heart of the Wound": ("relic_reset", "The Wound Closes", ("DRUID_HOTS", ["druid_swiftmend"], "Swiftmend")),
    "Every Ship at Once": ("swing_dmg", "Broadside", None),
    "Totem of the Lost Spires": ("relic_mana", "Lost Spires", ("TOTEM_NUKE",)),
    "Voidwood Idol": ("relic_mana", "Voidwood Bloom", ("DRUID_HOTS",)),
    "Voidwood Libram": ("relic_buff", "Voidwood Zeal", ("LIB_STRIKE", "attack_power")),
    "Voidwood Totem": ("relic_buff", "Voidwood Storm", ("TOTEM_NUKE", "spell_power")),
    "Totem of the Four Spires": ("relic_splash", "Four Spires", ("TOTEM_HEAL",)),
    # 24 Dec 2026: thirty-nine from the last week's zones that came in as stat sticks (tools/qa_trinket_procs.py)
    # Dire Maul
    "Pane of the Whole Glasshouse": ("sp_splash", "Whole Glasshouse", "arcane"),
    "Seed of the Warpwood": ("heal_hot", "Warproot", None),
    "Ferra's Harness-Buckle": ("ap_use", "Pull", None),
    "Eyestalk of Immol'thar": ("sp_dot", "Immol'thar's Stare", "shadow"),
    "Palace Doorknob": ("ward_hit", "Door Shut", None),
    "Kreeg's Mug": ("ap_haste", "One for the Road", None),
    "Captain's Lucky Shrunken Head": ("ap_dot", "Unlucky", "shadow"),
    "Gate-Lamp Lens": ("splash", "Gate-Lamp", None),
    "Ilthalas's Pocket Orrery": ("sp_haste", "Orbit", None),
    # Un'Goro
    "Tooth of King Mosh": ("ap_dot", "King's Bite", "physical"),
    "Eye of the Duchess": ("sp_haste", "Cold Stare", None),
    "Lock of the Forty-First Cell": ("ward_hit", "Locked In", None),
    "Scale-Pan of the Arbiter": ("mana_cast", "Fair Measure", None),
    "Blazerunner's Heel": ("ap_dot", "Hot Footprint", "fire"),
    "Ember of the Open Roof": ("sp_dot", "Open Roof", "fire"),
    "Pylon Regulator": ("sp_haste", "All Four Lit", None),
    # Silithus
    "Tooth From the Third Row": ("ap_crit", "Third Row", None),
    "Badge With No Name": ("ward_block", "Unnamed Watch", None),
    "The Merchant's Thumb": ("ap_haste", "Thumb on the Scale", None),
    "Face It Was Practising": ("sp_proc", "Nearly a Face", None),
    "Heart of Amber": ("mana_cast", "Amber Pulse", None),
    "The Throat's First Word": ("ap_splash", "First Word", "nature"),
    "Hello Box": ("sp_splash", "Hello", "nature"),
    # Moonglade's deeps
    "Carpenter's Thumb-Guard": ("swing_dmg", "Mind Your Thumb", None),
    "Dose at Bedtime": ("heal_hot", "Two Spoonfuls", None),
    "Seed Nobody Planted": ("mana_heal", "Came Up Anyway", None),
    "Alarm That Didn't Go Off": ("agi_use", "Slept In", None),
    "Moon in a Hand Mirror": ("sp_use", "Mirror Moon", None),
    "Lens Ground From the Moon": ("sp_splash", "Moonbeam", "arcane"),
    "Governor Weight": ("dodge_hit", "Balance", None),
    "Sliver of the Other Moon": ("sp_dot", "Other Moonlight", "arcane"),
    # the Caverns of Time, whose theme's a turn given back
    "Patience of Small Things": ("heal_hot", "Patience", None),
    "The Better Idea": ("sp_haste", "Better Idea", None),
    "Smelling Salts": ("heal_haste", "Wide Awake", None),
    "Chip of the Ninth Stone": ("ward_hit", "Ninth Stone", None),
    "Unused Holiday": ("mana_use", "Day Off", None),
    "Boomstick's One Last Shell": ("ap_splash", "One Last Shell", "fire"),
    "Eleven Minutes": ("ap_haste", "Making Up Time", None),
    "The Stopped Clock, Restarted": ("sp_haste", "Catching Up", None),
}

SKIP_FILES = ("secret_uniques", "unnamed_rewards", "hidden")


def hand_crafted():
    """{name: item dict} every hand-authored trinket and relic at level 30+ in data/, hidden ones left out."""
    out = {}
    for f in sorted((ROOT / "data").rglob("*.json")):
        if "saves" in f.parts or any(s in f.name for s in SKIP_FILES) or f.name == OUT.name:
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue

        def walk(o):
            if isinstance(o, dict):
                if (o.get("name") and (o.get("item_level") or 0) >= 30
                        and (o.get("slot") in ("trinket", "relic") or o.get("weapon_type") in ("idol", "libram", "totem"))):
                    out.setdefault(o["name"], o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
    return out


def main():
    items = hand_crafted()
    effects, missing = {}, []
    for name, (kind, nm, arg) in TABLE.items():
        it = items.get(name)
        if it is None:
            missing.append(name)
            continue
        e = effect(kind, int(it["item_level"]), RARITY.get(it.get("rarity"), 1.0), nm, arg)
        e["slot"] = it.get("slot")
        e["kind"] = kind
        effects[name] = e
    OUT.write_text(json.dumps({"_notes": "Written by tools/build_item_effects.py; read by entities/item.py. "
                                         "An item of this name and slot with no proc or on-use of its own gets this.",
                               "effects": effects}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    left = [n for n, it in items.items() if not it.get("proc") and not it.get("use") and n not in effects]
    print(f"wrote {len(effects)} effects to {OUT.relative_to(ROOT)}")
    if missing:
        print("not found:", missing)
    if left:
        print("still bare:", left)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
