"""What a trinket, a relic or a Storied thing does, sized by its item level. tools/build_item_effects.py writes these into the trinkets'
file, and world/storied.py makes them again at every chapter, so a thing's effect grows with it.

    effect("swing_dmg", 20, 0.85, "Hayfork")  ->  {"proc": {...}} or {"use": {...}}
"""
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
    if ":" in kind:
        return more(kind, il, m, nm, arg)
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
    return more(kind, il, m, nm, arg)


#: the target's own weakness, for the kinds that leave something on an enemy
def on_foe(eid, name, stats, turns=3):
    return {"effect_id": eid, "name": name, "effect_type": "debuff", "duration": turns, "stat_mods": stats, "on_target": True}


WHEN = {"swing": ("on_weapon_swing", "Your weapon strikes have"), "crit": ("on_crit", "Your critical strikes have"),
        "spell": ("on_damage_cast", "Your damaging spells have"), "heal": ("on_heal_cast", "Your heals have"),
        "hit": ("on_damage_taken", "When you're hit, you have"), "block": ("on_block", "When you block, you have"),
        "dodge": ("on_dodge", "When you dodge, you have"), "parry": ("on_parry", "When you parry, you have"),
        "kill": ("on_kill", "Killing an enemy gives you"), "cast": ("on_cast", "Your spells and skills have")}


def more(kind, il, m, nm, arg=None):
    """24 Dec 2026, for the Storied: a when and a what, in any pairing. kind is "when:what", arg whatever the what needs."""
    when, _, what = kind.partition(":")
    trig, lead = WHEN[when]
    eid = "item_" + slug(nm)
    n = lambda x: max(1, int(round(x * il * m)))      # noqa: E731
    odds = {"swing": 10, "crit": 18, "spell": 12, "heal": 14, "hit": 12, "block": 30, "dodge": 40, "parry": 45, "kill": 100, "cast": 9}[when]
    icd = {"kill": 1, "dodge": 2, "parry": 2, "block": 3}.get(when, 4)
    kill = when == "kill"
    P = lambda say, wait=icd, chance=odds, **kw: {"proc": {"trigger": trig, "chance": chance, "icd": wait, **kw, "describe":  # noqa: E731
                                                  (f"Killing an enemy {KILLS(say)}." if kill else f"{lead} a chance to {say}.")}}
    B = lambda stat, v, turns=3: buff(eid, nm, {stat: v}, turns)                       # noqa: E731
    if what == "stat":                                       # arg: the stat
        v = n({"armor": 9, "stamina": .8, "haste": .8, "strength": .7, "agility": .7, "intellect": .7, "spirit": .9, "spell_power": .8,
               "healing_power": 1.1, "attack_power": 1.3, "dodge_rating": .9, "parry_rating": .9, "crit_chance_physical": .8,
               "crit_chance_spell": .8, "block_value": 1.2, "mp5": .25}[arg])
        return P(f"gain {v} {PRETTY.get(arg, pretty(arg))} for 3 turns", max(icd, 3) if not kill else 2, apply_effect=B(arg, v))
    if what == "strike":                                     # arg: a school
        v = n(2.2)
        return P(f"deal {v} {arg.capitalize()} damage", 3 if not kill else 1, damage_flat=v, school=arg)
    if what == "burn":
        who = {"power": "attack"} if when in ("swing", "crit", "dodge", "parry", "block") else {}
        words = "attack power" if who else "spell power"
        return P(f"leave {nm} on the enemy: {arg.capitalize()} damage over 4 turns equal to {60 if who else 90}% of your {words}", 4, apply_effect={
            "effect_id": eid, "name": nm, "effect_type": "dot", "duration": 4, "potency": 0, "damage_school": arg,
            "power_coef": .6 if who else .9, "on_target": True, **who})
    if what == "splash":
        return P(f"hit up to 3 other enemies for 35% as much {arg.capitalize()} damage", 4, splash_damage={"pct": .35, "school": arg, "max_targets": 3})
    if what == "weaken":
        return P("make the enemy deal 8% less damage for 2 turns", 5, apply_effect=on_foe(eid, nm, {"damage_dealt_pct": -8}, 2))
    if what == "sunder":
        v = n(6)
        return P(f"take {v} armour off the enemy for 4 turns", 3, apply_effect=on_foe(eid, nm, {"armor": -v}, 4))
    if what == "mark":
        return P("make the enemy take 4% more damage for 3 turns", 6, apply_effect=on_foe(eid, nm, {"damage_taken_pct": .04}, 3))
    if what == "slow":
        return P("slow the enemy, taking 20 of its Haste Rating for 2 turns", 5, apply_effect=on_foe(eid, nm, {"haste": -20}, 2))
    if what == "again":
        return P("attack again at once", 5, max(4, odds // 2) if when == "swing" else min(odds, 20), extra_attack=True)
    if what == "mend":
        v = n(3.0)
        return P(f"heal you for {v}" if not kill else f"heal for {v}", 3 if not kill else 1, heal_flat=v)
    if what == "ward":
        return P("gain a ward that absorbs 6% of your maximum health for 3 turns", 5, apply_effect={
            "effect_id": eid, "name": nm, "effect_type": "buff", "duration": 3, "stat_mods": {}, "absorb_pct_max_health": .06, "on_target": False})
    if what == "mana":
        pct = 3 if not kill else 4
        return P(f"give back {pct}% of your mana", 3 if not kill else 1, grant_resource={"resource": "mana", "pct_max": pct / 100})
    if what in ("rage", "energy"):
        v = 8 if what == "rage" else 12
        return P(f"give you {v} {what.capitalize()}", 3 if not kill else 1, grant_resource={"resource": what, "amount": v})
    if what == "drain":
        return P("drain 40% of the damage back to you as health", 3, leech_pct=.4)
    if what == "cheap":
        return P("cost half as much", 3, refund_cost_pct=.5)
    if what == "share":
        return P("also heal up to 3 other allies for 20% as much", 4, splash_heal={"pct": .2, "max_targets": 3})
    if what == "linger":
        return P(f"leave {nm} on the ally: healing over 4 turns equal to 110% of your healing power", 4, apply_effect={
            "effect_id": eid, "name": nm, "effect_type": "hot", "duration": 4, "heal_total": 0, "heal_power_coef": 1.1, "on_healed": True, "on_target": False})
    raise ValueError(kind)


PRETTY = {"armor": "armour", "haste": "Haste Rating", "dodge_rating": "Dodge Rating", "parry_rating": "Parry Rating",
          "crit_chance_physical": "Critical Strike Rating", "crit_chance_spell": "Spell Critical Strike Rating", "block_value": "Block Value",
          "mp5": "mana per 5 seconds", "strength": "Strength", "agility": "Agility", "intellect": "Intellect", "spirit": "Spirit",
          "stamina": "Stamina"}


def KILLS(say):
    """"gain 20 armour" -> "gives you 20 armour", for the kinds that happen every time."""
    first, _, rest = say.partition(" ")
    return {"gain": "gives you ", "deal": "deals ", "heal": "heals you ", "give": "gives ", "attack": "lets you attack "}.get(first, first + "s ") + rest
