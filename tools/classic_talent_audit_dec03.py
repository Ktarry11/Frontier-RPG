#!/usr/bin/env python3
"""The classic talent audit (Kyle, 3 Dec 2026).

    PYTHONPATH=. python3 tools/classic_talent_audit_dec03.py          # apply (idempotent)

Kyle: "a quick classic talent audit since I saw silly stuff with like totem of wrath, or even Feral spirits. We should
ensure talents that should unlock things are proper. I'm seeing a lot of placeholders." Asked how far: "All three" -
  1. talents that taught a FAKE spell (Feral Spirit was an Attack Power buff) now teach the real one;
  2. WoW talent spells that had been flattened into passives (Power Infusion as 5% self-haste, Living Bomb as +40%
     Living Flame) are castable spells again, and "Replace it": the talent teaches the spell and nothing else;
  3. talent spells that were missing (Bestial Wrath, Water Elemental, Force of Nature...) are added on new nodes,
     and Trueshot Aura and Aimed Shot are taught by a talent instead of handed out by level.

Patches data/abilities/<class>.json and data/talents/<tree>.json in place (the tools/build_<class>_<tree>.py builders
are stale and are NOT run). A taught spell starts at the level its tier opens (10 + 5 x tier).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOTE = "3 Dec 2026 classic talent audit (Kyle: 'ensure talents that should unlock things are proper')."


def load(path):
    raw = path.read_text(encoding="utf-8")
    line = raw.split("\n")[1]
    return json.loads(raw), len(line) - len(line.lstrip()), raw.endswith("\n")


def save(path, data, ind, nl):
    path.write_text(json.dumps(data, indent=ind, ensure_ascii=False) + ("\n" if nl else ""), encoding="utf-8")


ABIL, TREES = {}, {}


def abil(cls):
    if cls not in ABIL:
        p = ROOT / f"data/abilities/{cls}.json"
        d, ind, nl = load(p)
        ABIL[cls] = (p, d, ind, nl)
    d = ABIL[cls][1]
    return d if isinstance(d, list) else d["abilities"]


def tree(tid):
    if tid not in TREES:
        p = ROOT / f"data/talents/{tid}.json"
        d, ind, nl = load(p)
        TREES[tid] = (p, d, ind, nl)
    return TREES[tid][1]


def nodes(tid):
    n = tree(tid)["nodes"]
    return list(n.values()) if isinstance(n, dict) else n


def find_ability(cls, aid):
    return next((a for a in abil(cls) if a["ability_id"] == aid), None)


def ranks_from(cls, ref, start_lv, mult=1.0, cost_mult=1.0):
    """The reference ability's ranks from start_lv on, its effect_value times mult (the first kept rank starts at
    start_lv, so a talent spell is never castable before its tier opens)."""
    rs = [dict(r) for r in find_ability(cls, ref)["ranks"]]
    kept = [r for r in rs if r["level_req"] >= start_lv] or rs[-1:]
    if kept[0]["level_req"] > start_lv:
        prev = [r for r in rs if r["level_req"] < start_lv]
        if prev:
            kept.insert(0, dict(prev[-1]))
    kept[0]["level_req"] = start_lv
    out = []
    for i, r in enumerate(kept, 1):
        out.append({"rank": i, "level_req": r["level_req"], "cost": int(round(r["cost"] * cost_mult)),
                    "effect_value": int(round(r["effect_value"] * mult))})
    return out


def one_rank(lv, cost, ev=100, **extra):
    r = {"rank": 1, "level_req": lv, "cost": cost, "effect_value": ev}
    r.update(extra)
    return [r]


def put_ability(cls, a):
    a.setdefault("stat_mods", {})
    a.setdefault("icon_id", None)
    a["requires_talent"] = True
    a.setdefault("is_instant", True)
    a["_design_note"] = NOTE + " " + a.pop("_why", "")
    L = abil(cls)
    old = find_ability(cls, a["ability_id"])
    if old is not None:
        keep = {k: old[k] for k in ("specs", "_spec_source") if k in old}
        old.clear()
        old.update(a)
        old.update(keep)
    else:
        L.append(a)


def fix_ability(cls, aid, drop=(), **changes):
    a = find_ability(cls, aid)
    assert a is not None, aid
    for k in drop:
        a.pop(k, None)
    a.update(changes)
    a["_design_note"] = NOTE + " " + changes.get("_why", "Now the real mechanic.")
    a.pop("_why", None)


def teach(tid, node_name, aid, blurb, new_name=None):
    """Turn a node into one that teaches `aid` and nothing else ("Replace it")."""
    n = next((x for x in nodes(tid) if x["name"] == node_name), None)
    assert n is not None, (tid, node_name)
    name = new_name or node_name
    n["name"] = name
    n["node_type"] = "active"
    n["max_points"] = 1
    n["effects"] = {"unlock_ability": aid}
    n.pop("proc", None)
    n["description"] = f"Teaches {name}: {blurb}"
    n.setdefault("_tuning", []).append(NOTE + f" Was a passive standing in for the spell; now teaches {aid}.")
    return n


def add_node(tid, tier, name, aid, blurb):
    """A new node for a talent spell the tree never had, at a free hex in its tier's row."""
    ns = nodes(tid)
    slug = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    talent_id = f"{tid}_{slug}"
    if any(x["talent_id"] == talent_id for x in ns):
        return
    same = [x for x in ns if x.get("tier") == tier] or [x for x in ns if abs(x.get("tier", 0) - tier) <= 1]
    rows = {}
    for x in same:
        rows[x.get("hex_y")] = rows.get(x.get("hex_y"), 0) + 1
    y = max(rows, key=rows.get) if rows else tier
    used = {(x.get("hex_x"), x.get("hex_y")) for x in ns}
    for hx in (0, 1, -1, 2, -2, 3, -3, 4, -4):
        if (hx, y) not in used:
            break
    node = {"talent_id": talent_id, "name": name, "description": f"Teaches {name}: {blurb}", "node_type": "active",
            "tier": tier, "max_points": 1, "cost_per_point": 1, "hex_x": hx, "hex_y": y,
            "effects": {"unlock_ability": aid}, "connected_to": [],
            "_source": NOTE + " A WoW talent spell this tree never had."}
    if isinstance(tree(tid)["nodes"], dict):
        tree(tid)["nodes"][talent_id] = node
    else:
        ns.append(node)


def lv(tier):
    return 10 + 5 * tier


# ====================================================================================================================
# WARRIOR
# ====================================================================================================================
fix_ability("warrior", "warrior_shockwave", is_stun=True, duration=1,
            description="A wave of force deals damage to all enemies in front of you and stuns them for a turn.",
            _why="Stuns now; is_stun on a damage spell is live.")
fix_ability("warrior", "warrior_devastate", stat_mods={"armor": -60}, hit_debuff=True, duration=4,
            description="Strikes the target and sunders its armor, lowering it for 4 turns.",
            _why="Devastate applies the sunder as a rider now.")
put_ability("warrior", {"ability_id": "warrior_sweeping_strikes", "name": "Sweeping Strikes", "resource_type": "rage",
    "cooldown": 6, "effect_type": "buff", "duration": 3, "target_type": "self", "buff_scope": "combat",
    "description": "For 3 turns, each of your melee hits also strikes a second nearby enemy.",
    "proc": {"trigger": "on_damage_cast", "chance": 100, "icd": 0, "splash_damage": {"pct": 1.0, "max_targets": 1}},
    "ranks": one_rank(lv(2), 20), "cast_speed": "instant"})
teach("warrior_arms", "Sweeping Strikes", "warrior_sweeping_strikes", "your next hits also strike a second enemy.")
put_ability("warrior", {"ability_id": "warrior_death_wish", "name": "Death Wish", "resource_type": "rage",
    "cooldown": 10, "effect_type": "buff", "duration": 3, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"damage_dealt_pct": 20, "damage_taken_pct": 0.05},
    "description": "Enrage: you deal 20% more damage and take 5% more for 3 turns.",
    "ranks": one_rank(lv(2), 10), "cast_speed": "instant"})
teach("warrior_fury", "Death Wish", "warrior_death_wish", "deal 20% more damage, and take 5% more, for 3 turns.")
put_ability("warrior", {"ability_id": "warrior_last_stand", "name": "Last Stand", "resource_type": "rage",
    "cooldown": 10, "effect_type": "buff", "duration": 3, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"max_health_pct": 0.3}, "description": "Raises your maximum health by 30% for 3 turns.",
    "ranks": one_rank(lv(1), 0), "cast_speed": "instant"})
teach("warrior_protection", "Last Stand", "warrior_last_stand", "your maximum health rises by 30% for 3 turns.")
put_ability("warrior", {"ability_id": "warrior_vigilance", "name": "Vigilance", "resource_type": "rage",
    "cooldown": 0, "effect_type": "buff", "duration": 30, "target_type": "ally", "buff_scope": "raid",
    "unique_target": True, "stat_mods": {"damage_taken_pct": -0.03},
    "description": "Watch over one ally: they take 3% less damage. One ally at a time.",
    "ranks": one_rank(lv(4), 0), "cast_speed": "instant"})
teach("warrior_protection", "Vigilance", "warrior_vigilance", "one ally you watch over takes 3% less damage.")

# ====================================================================================================================
# PALADIN
# ====================================================================================================================
fix_ability("paladin", "paladin_avengers_shield", target_type="enemy_aoe", max_targets=3, stat_mods={"haste": -30},
            duration=2, damage_school="holy",
            description="Hurls a holy shield that strikes up to 3 enemies, dealing Holy damage and dazing them.",
            _why="Bounces to 3 targets (max_targets) and dazes.")
fix_ability("paladin", "paladin_divine_storm", heals_party_pct_of_damage=0.25,
            description="Strikes all nearby enemies, and heals your party for a quarter of the damage dealt.",
            _why="The party heal is heals_party_pct_of_damage.")
fix_ability("paladin", "paladin_blessing_of_kings", stat_mods={"all_stats_pct": 10},
            description="Blesses one ally with the might of kings, increasing all their primary stats by 10%. "
                        "Each Paladin can keep one blessing on a person; a new one replaces it.",
            _why="Was +3 to each stat; Kings is 10%.")
put_ability("paladin", {"ability_id": "paladin_divine_favor", "name": "Divine Favor", "resource_type": "mana",
    "cooldown": 8, "effect_type": "buff", "duration": 1, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"crit_chance_spell": 100}, "description": "Your next heal is a guaranteed critical strike.",
    "ranks": one_rank(lv(2), 30), "cast_speed": "instant"})
teach("paladin_holy", "Divine Favor", "paladin_divine_favor", "your next heal is a critical strike.")
put_ability("paladin", {"ability_id": "paladin_divine_illumination", "name": "Divine Illumination",
    "resource_type": "mana", "cooldown": 10, "effect_type": "buff", "duration": 3, "target_type": "self",
    "buff_scope": "combat", "stat_mods": {"all_ability_cost_pct": 0.5},
    "description": "Your spells cost half as much mana for 3 turns.", "ranks": one_rank(lv(5), 0),
    "cast_speed": "instant"})
teach("paladin_holy", "Divine Illumination", "paladin_divine_illumination", "your spells cost half for 3 turns.")
put_ability("paladin", {"ability_id": "paladin_aura_mastery", "name": "Aura Mastery", "resource_type": "mana",
    "cooldown": 10, "effect_type": "buff", "duration": 2, "target_type": "party", "buff_scope": "combat",
    "stat_mods": {"magic_damage_taken_pct": -20},
    "description": "Your aura swells: the party takes 20% less magic damage for 2 turns.",
    "ranks": one_rank(lv(1), 0), "cast_speed": "instant"})
teach("paladin_holy", "Aura Mastery", "paladin_aura_mastery", "the party takes 20% less magic damage for 2 turns.")
put_ability("paladin", {"ability_id": "paladin_beacon_of_light", "name": "Beacon of Light", "resource_type": "mana",
    "cooldown": 0, "effect_type": "buff", "duration": 10, "target_type": "ally", "buff_scope": "combat",
    "unique_target": True, "description": "Marks one ally with a Beacon: every heal you land on anyone else also heals "
    "them for the same amount, for 10 turns. One Beacon at a time.", "ranks": one_rank(lv(6), 60),
    "cast_speed": "instant"})
teach("paladin_holy", "Beacon of Light", "paladin_beacon_of_light",
      "every heal you land on another ally also heals your Beacon.")
put_ability("paladin", {"ability_id": "paladin_holy_shield", "name": "Holy Shield", "resource_type": "mana",
    "cooldown": 4, "effect_type": "buff", "duration": 4, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"block": 30}, "proc": {"trigger": "on_block", "chance": 100, "icd": 0, "damage_flat": 35,
                                          "school": "holy"},
    "description": "Raises your block chance by 30% for 4 turns, and each block sears the attacker with Holy light.",
    "ranks": one_rank(lv(4), 40), "cast_speed": "instant"})
teach("paladin_protection", "Holy Shield", "paladin_holy_shield", "+30% block for 4 turns; blocks burn the attacker.")
cs = find_ability("paladin", "paladin_crusader_strike")
put_ability("paladin", {"ability_id": "paladin_hammer_of_the_righteous", "name": "Hammer of the Righteous",
    "resource_type": "mana", "cooldown": 2, "effect_type": "damage", "duration": 0, "target_type": "enemy_aoe",
    "max_targets": 3, "damage_school": "holy", "cast_speed": cs.get("cast_speed", "medium"),
    "description": "Strikes your target and up to two enemies beside it with Holy power.",
    "ranks": ranks_from("paladin", "paladin_crusader_strike", lv(6), 0.9)})
teach("paladin_protection", "Hammer of the Righteous", "paladin_hammer_of_the_righteous",
      "a Holy strike on up to 3 enemies.")
kings = find_ability("paladin", "paladin_blessing_of_kings")
put_ability("paladin", {"ability_id": "paladin_blessing_of_sanctuary", "name": "Blessing of Sanctuary",
    "resource_type": "mana", "cooldown": 0, "effect_type": "buff", "duration": kings.get("duration", 5),
    "target_type": "ally", "buff_scope": "raid", "exclusive_group": "paladin_blessing", "exclusive_per_caster": True,
    "stat_mods": {"strength_pct": 10, "stamina_pct": 10, "damage_taken_pct": -0.03},
    "description": "Blesses one ally: 10% more Strength and Stamina, and 3% less damage taken. Each Paladin can keep "
                   "one blessing on a person; a new one replaces it.",
    "ranks": [dict(kings["ranks"][0], level_req=lv(2))], "cast_speed": "instant"})
teach("paladin_protection", "Blessing of Sanctuary", "paladin_blessing_of_sanctuary",
      "10% Strength and Stamina and 3% less damage taken on one ally.")
put_ability("paladin", {"ability_id": "paladin_divine_sacrifice", "name": "Divine Sacrifice", "resource_type": "mana",
    "cooldown": 10, "effect_type": "buff", "duration": 2, "target_type": "party", "buff_scope": "combat",
    "stat_mods": {"damage_taken_pct": -0.15},
    "description": "You shoulder part of every blow: the party takes 15% less damage for 2 turns.",
    "ranks": one_rank(lv(1), 0), "cast_speed": "instant"})
teach("paladin_protection", "Divine Sacrifice", "paladin_divine_sacrifice",
      "the party takes 15% less damage for 2 turns.")

# ====================================================================================================================
# HUNTER
# ====================================================================================================================
fix_ability("hunter", "hunter_chimera_shot", refresh_dot={"ids": ["hunter_serpent_sting"], "burst_pct": 0.4},
            description="A powerful instant shot. If your Serpent Sting is on the target, it is renewed and bites "
                        "for 40% of its total damage at once.",
            _why="Refreshes Serpent Sting and bursts it (refresh_dot).")
put_ability("hunter", {"ability_id": "hunter_readiness", "name": "Readiness", "resource_type": "mana",
    "cooldown": 15, "effect_type": "reset_cooldowns", "duration": 0, "target_type": "self",
    "description": "Resets the cooldowns of all your other abilities.", "ranks": one_rank(lv(2), 0, 0),
    "cast_speed": "instant"})
teach("hunter_marksmanship", "Readiness", "hunter_readiness", "reset all your other cooldowns.")
teach("hunter_marksmanship", "Trueshot Aura", "hunter_trueshot_aura", "raises your party's Attack Power.")
find_ability("hunter", "hunter_trueshot_aura")["requires_talent"] = True
add_node("hunter_marksmanship", 0, "Aimed Shot", "hunter_aimed_shot", "a slow, heavy shot.")
find_ability("hunter", "hunter_aimed_shot")["requires_talent"] = True
arc = find_ability("hunter", "hunter_arcane_shot")
put_ability("hunter", {"ability_id": "hunter_silencing_shot", "name": "Silencing Shot", "resource_type": "mana",
    "cooldown": 4, "effect_type": "damage", "duration": 1, "is_stun": True, "reach": "ranged",
    "description": "A quick shot that silences the target for a turn, breaking any spell it is gathering.",
    "ranks": ranks_from("hunter", "hunter_arcane_shot", lv(5), 0.6), "cast_speed": "instant"})
add_node("hunter_marksmanship", 5, "Silencing Shot", "hunter_silencing_shot", "silence the target for a turn.")
put_ability("hunter", {"ability_id": "hunter_bestial_wrath", "name": "Bestial Wrath", "resource_type": "mana",
    "cooldown": 8, "effect_type": "buff", "duration": 3, "target_type": "self", "buff_scope": "combat",
    "pet_mods": {"damage_dealt_pct": 50, "haste": 20},
    "description": "Sends your pet into a rage: it deals 50% more damage and moves 20% faster for 3 turns.",
    "ranks": one_rank(lv(6), 40), "cast_speed": "instant"})
add_node("hunter_beast_mastery", 6, "Bestial Wrath", "hunter_bestial_wrath", "your pet deals 50% more for 3 turns.")
put_ability("hunter", {"ability_id": "hunter_intimidation", "name": "Intimidation", "resource_type": "mana",
    "cooldown": 6, "effect_type": "debuff", "duration": 1, "is_stun": True, "buff_scope": "combat",
    "description": "Your pet terrifies the target, stunning it for a turn.", "ranks": one_rank(lv(2), 30),
    "cast_speed": "instant"})
add_node("hunter_beast_mastery", 2, "Intimidation", "hunter_intimidation", "your pet stuns the target for a turn.")
put_ability("hunter", {"ability_id": "hunter_counterattack", "name": "Counterattack", "resource_type": "mana",
    "cooldown": 5, "effect_type": "damage", "duration": 1, "is_stun": True, "reach": "melee",
    "description": "A sharp counterstrike that pins the enemy in place for a turn.",
    "ranks": ranks_from("hunter", "hunter_arcane_shot", lv(3), 0.8), "cast_speed": "instant"})
add_node("hunter_survival", 3, "Counterattack", "hunter_counterattack", "strike back and pin the enemy for a turn.")
put_ability("hunter", {"ability_id": "hunter_scatter_shot", "name": "Scatter Shot", "resource_type": "mana",
    "cooldown": 6, "effect_type": "debuff", "duration": 1, "is_stun": True, "buff_scope": "combat",
    "description": "A short-range shot that disorients the target for a turn.", "ranks": one_rank(lv(3), 30),
    "cast_speed": "instant"})
add_node("hunter_marksmanship", 3, "Scatter Shot", "hunter_scatter_shot", "disorient the target for a turn.")

# ====================================================================================================================
# ROGUE
# ====================================================================================================================
fix_ability("rogue", "rogue_blade_flurry", stat_mods={"haste": 20},
            proc={"trigger": "on_damage_cast", "chance": 100, "icd": 0,
                  "splash_damage": {"pct": 1.0, "max_targets": 1}},
            description="For 3 turns your attacks are 20% faster and each hit also strikes a second enemy.",
            _why="Hits a second target (splash_damage) as well as the haste.")
OPENERS = ["rogue_ambush", "rogue_cheap_shot", "rogue_garrote"]
fix_ability("rogue", "rogue_shadow_dance", stat_mods={},
            proc={"trigger": "on_cast", "chance": 100, "icd": 0, "ability_filter": OPENERS,
                  "reset_cooldown": {"abilities": OPENERS}},
            description="For 3 turns your openers (Ambush, Cheap Shot, Garrote) come straight back off cooldown, so "
                        "you can open again and again.",
            _why="Openers reset while it lasts (reset_cooldown); there is no stealth to step out of.")
put_ability("rogue", {"ability_id": "rogue_hunger_for_blood", "name": "Hunger for Blood", "resource_type": "energy",
    "cooldown": 6, "effect_type": "buff", "duration": 3, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"damage_dealt_pct": 15}, "description": "Enrage at the smell of blood: 15% more damage for 3 turns.",
    "ranks": one_rank(lv(6), 15), "cast_speed": "instant"})
teach("rogue_assassination", "Hunger For Blood", "rogue_hunger_for_blood", "15% more damage for 3 turns.")
put_ability("rogue", {"ability_id": "rogue_riposte", "name": "Riposte", "resource_type": "energy", "cooldown": 4,
    "effect_type": "damage", "duration": 2, "stat_mods": {"damage_dealt_pct": -20}, "hit_debuff": False,
    "description": "A counterstrike that disarms the target's rhythm: it deals 20% less damage for 2 turns.",
    "ranks": ranks_from("rogue", "rogue_sinister_strike", lv(1), 1.5, cost_mult=0.4), "cast_speed": "instant"})
teach("rogue_combat", "Riposte", "rogue_riposte", "strike back; the target deals 20% less for 2 turns.")
put_ability("rogue", {"ability_id": "rogue_ghostly_strike", "name": "Ghostly Strike", "resource_type": "energy",
    "cooldown": 3, "effect_type": "damage", "duration": 0,
    "self_buff": {"turns": 2, "mods": {"dodge": 15}},
    "description": "A strike that leaves you harder to hit: 15% more dodge for 2 turns.",
    "ranks": ranks_from("rogue", "rogue_sinister_strike", lv(1), 1.25, cost_mult=1.3), "cast_speed": "short"})
teach("rogue_subtlety", "Ghostly Strike", "rogue_ghostly_strike", "a strike that raises your dodge by 15%.")
put_ability("rogue", {"ability_id": "rogue_premeditation", "name": "Premeditation", "resource_type": "energy",
    "cooldown": 6, "effect_type": "buff", "duration": 1, "target_type": "self", "buff_scope": "combat",
    "generates": {"resource": "combo", "amount": 40},
    "description": "Plan the kill: gain 2 combo points.", "ranks": one_rank(lv(4), 0), "cast_speed": "instant"})
teach("rogue_subtlety", "Premeditation", "rogue_premeditation", "gain 2 combo points.")
put_ability("rogue", {"ability_id": "rogue_shadowstep", "name": "Shadowstep", "resource_type": "energy",
    "cooldown": 8, "effect_type": "buff", "duration": 1, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"damage_dealt_pct": 20}, "self_turn": True,
    "description": "Step through the shadows: you act again at once, and your next strike deals 20% more.",
    "ranks": one_rank(lv(5), 10), "cast_speed": "instant"})
teach("rogue_subtlety", "Shadowstep", "rogue_shadowstep", "act again at once with 20% more damage.")

# ====================================================================================================================
# PRIEST
# ====================================================================================================================
fix_ability("priest", "priest_silence",
            description="Silences the target's mind for a turn: it breaks any spell it is gathering and its own "
                        "spells rarely land.",
            _why="A silence interrupts a wind-up (combat/windup.py), so this is the real job now.")
put_ability("priest", {"ability_id": "priest_inner_focus", "name": "Inner Focus", "resource_type": "mana",
    "cooldown": 6, "effect_type": "buff", "duration": 1, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"all_ability_cost_pct": 1.0, "crit_chance_spell": 25},
    "description": "Your next spell costs almost nothing and has 25% more critical strike chance.",
    "ranks": one_rank(lv(1), 0), "cast_speed": "instant"})
teach("priest_discipline", "Inner Focus", "priest_inner_focus", "your next spell is nearly free and more likely to crit.")
put_ability("priest", {"ability_id": "priest_power_infusion", "name": "Power Infusion", "resource_type": "mana",
    "cooldown": 10, "effect_type": "buff", "duration": 3, "target_type": "ally", "buff_scope": "combat",
    "stat_mods": {"haste": 20, "all_ability_cost_pct": 0.2},
    "description": "Infuses an ally with power: 20% haste and 20% cheaper spells for 3 turns.",
    "ranks": one_rank(lv(4), 50), "cast_speed": "instant"})
teach("priest_discipline", "Power Infusion", "priest_power_infusion", "an ally gets 20% haste and cheaper spells.")
put_ability("priest", {"ability_id": "priest_pain_suppression", "name": "Pain Suppression", "resource_type": "mana",
    "cooldown": 10, "effect_type": "buff", "duration": 2, "target_type": "ally", "buff_scope": "combat",
    "stat_mods": {"damage_taken_pct": -0.4}, "description": "An ally takes 40% less damage for 2 turns.",
    "ranks": one_rank(lv(5), 40), "cast_speed": "instant"})
teach("priest_discipline", "Pain Suppression", "priest_pain_suppression", "an ally takes 40% less damage for 2 turns.")
put_ability("priest", {"ability_id": "priest_desperate_prayer", "name": "Desperate Prayer", "resource_type": "mana",
    "cooldown": 8, "effect_type": "heal", "duration": 0, "target_type": "self",
    "description": "A desperate plea that instantly heals you.",
    "ranks": ranks_from("priest", "priest_flash_heal", lv(1), 1.6, cost_mult=0.0), "cast_speed": "instant"})
teach("priest_holy", "Desperate Prayer", "priest_desperate_prayer", "an instant heal on yourself.")
put_ability("priest", {"ability_id": "priest_guardian_spirit", "name": "Guardian Spirit", "resource_type": "mana",
    "cooldown": 12, "effect_type": "buff", "duration": 3, "target_type": "ally", "buff_scope": "combat",
    "stat_mods": {"healing_taken_pct": 40, "damage_taken_pct": -0.1},
    "description": "A guardian watches over an ally: 40% more healing received and 10% less damage taken for 3 turns.",
    "ranks": one_rank(lv(6), 50), "cast_speed": "instant"})
teach("priest_holy", "Guardian Spirit", "priest_guardian_spirit", "an ally receives 40% more healing for 3 turns.")
ve = next(x for x in nodes("priest_shadow") if x["name"] == "Vampiric Embrace")
ve_proc = dict(ve.get("proc") or {"trigger": "on_damage_cast", "chance": 100, "icd": 0, "leech_pct": 0.2,
                                   "school_filter": "shadow"})
ve_proc["leech_pct"] = {"pct": 0.15, "smart": True}
put_ability("priest", {"ability_id": "priest_vampiric_embrace", "name": "Vampiric Embrace", "resource_type": "mana",
    "cooldown": 0, "effect_type": "buff", "duration": 30, "target_type": "self", "buff_scope": "raid",
    "proc": ve_proc, "description": "For 30 minutes, 15% of your Shadow damage heals your most wounded ally.",
    "ranks": one_rank(lv(2), 30), "cast_speed": "instant"})
teach("priest_shadow", "Vampiric Embrace", "priest_vampiric_embrace", "your Shadow damage heals the neediest ally.")
put_ability("priest", {"ability_id": "priest_dispersion", "name": "Dispersion", "resource_type": "mana",
    "cooldown": 12, "effect_type": "restore_resource", "duration": 0, "target_type": "self",
    "self_buff": {"turns": 2, "mods": {"damage_taken_pct": -0.9}},
    "description": "Disperse into shadow: restore 18% of your mana and take 90% less damage for 2 turns.",
    "ranks": one_rank(lv(6), 0, 0, mana_restore_pct=18), "cast_speed": "instant"})
teach("priest_shadow", "Dispersion", "priest_dispersion", "restore mana and take 90% less damage for 2 turns.")

# ====================================================================================================================
# SHAMAN
# ====================================================================================================================
fix_ability("shaman", "shaman_feral_spirit", effect_type="summon_pet", target_type="self", duration=0, stat_mods={},
            summon_pet_template="spirit_wolf", extra_summons=["spirit_wolf_twin"], pet_lifespan=4,
            drop=("buff_scope",),
            description="Summons two spirit wolves to fight beside you for 4 turns.",
            _why="Summons two spirit wolves (temporary pets).")
put_ability("shaman", {"ability_id": "shaman_tidal_force", "name": "Tidal Force", "resource_type": "mana",
    "cooldown": 10, "effect_type": "buff", "duration": 2, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"crit_chance_spell": 40}, "description": "Your heals are 40% more likely to crit for 2 turns.",
    "ranks": one_rank(lv(1), 0), "cast_speed": "instant"})
teach("shaman_restoration", "Tidal Force", "shaman_tidal_force", "40% more heal crit for 2 turns.")
put_ability("shaman", {"ability_id": "shaman_lava_lash", "name": "Lava Lash", "resource_type": "mana",
    "cooldown": 2, "effect_type": "damage", "duration": 0, "damage_school": "fire",
    "description": "Charges your off-hand weapon with lava and strikes, dealing Fire damage.",
    "ranks": ranks_from("shaman", "shaman_stormstrike", lv(4), 0.7), "cast_speed": "instant"})
add_node("shaman_enhancement", 4, "Lava Lash", "shaman_lava_lash", "an off-hand strike for Fire damage.")

# ====================================================================================================================
# MAGE
# ====================================================================================================================
put_ability("mage", {"ability_id": "mage_focus_magic", "name": "Focus Magic", "resource_type": "mana",
    "cooldown": 0, "effect_type": "buff", "duration": 30, "target_type": "ally", "buff_scope": "raid",
    "unique_target": True, "stat_mods": {"crit_chance_spell": 3},
    "description": "Focus one ally's magic: 3% more spell critical strike chance for 30 minutes. One ally at a time.",
    "ranks": one_rank(lv(1), 30), "cast_speed": "instant"})
teach("mage_arcane", "Focus Magic", "mage_focus_magic", "an ally gets 3% spell crit.")
put_ability("mage", {"ability_id": "mage_living_bomb", "name": "Living Bomb", "resource_type": "mana",
    "cooldown": 2, "effect_type": "spell_dot", "duration": 4, "damage_school": "fire",
    "description": "The target becomes a Living Bomb, burning for Fire damage over 4 turns.",
    "ranks": ranks_from("mage", "mage_living_flame", lv(6), 1.2), "cast_speed": "instant"})
teach("mage_fire", "Living Bomb", "mage_living_bomb", "a strong Fire burn over 4 turns.")
put_ability("mage", {"ability_id": "mage_deep_freeze", "name": "Deep Freeze", "resource_type": "mana",
    "cooldown": 6, "effect_type": "spell_damage", "duration": 1, "is_stun": True, "damage_school": "frost",
    "description": "Freezes the target solid: Frost damage and a 1 turn stun.",
    "ranks": ranks_from("mage", "mage_frostbolt", lv(5), 1.5), "cast_speed": "instant"})
teach("mage_frost", "Deep Freeze", "mage_deep_freeze", "Frost damage and a stun.")
put_ability("mage", {"ability_id": "mage_arcane_power", "name": "Arcane Power", "resource_type": "mana",
    "cooldown": 10, "effect_type": "buff", "duration": 3, "target_type": "self", "buff_scope": "combat",
    "stat_mods": {"damage_dealt_pct": 20, "all_ability_cost_pct": -0.3},
    "description": "Your spells deal 20% more damage and cost 30% more mana for 3 turns.",
    "ranks": one_rank(lv(5), 0), "cast_speed": "instant"})
add_node("mage_arcane", 5, "Arcane Power", "mage_arcane_power", "20% more spell damage for 3 turns, at a mana price.")
put_ability("mage", {"ability_id": "mage_slow", "name": "Slow", "resource_type": "mana", "cooldown": 3,
    "effect_type": "debuff", "duration": 3, "buff_scope": "combat", "stat_mods": {"haste": -40},
    "description": "Slows the target's actions by 40% for 3 turns.", "ranks": one_rank(lv(3), 40),
    "cast_speed": "instant"})
add_node("mage_arcane", 3, "Slow", "mage_slow", "the target acts 40% slower for 3 turns.")
put_ability("mage", {"ability_id": "mage_dragons_breath", "name": "Dragon's Breath", "resource_type": "mana",
    "cooldown": 5, "effect_type": "spell_damage", "duration": 1, "target_type": "enemy_aoe", "is_stun": True,
    "damage_school": "fire",
    "description": "Breathes fire on the enemies in front of you, dealing Fire damage and disorienting them for a turn.",
    "ranks": ranks_from("mage", "mage_cone_of_cold", lv(5), 1.0), "cast_speed": "instant"})
add_node("mage_fire", 5, "Dragon's Breath", "mage_dragons_breath", "a cone of fire that disorients.")
put_ability("mage", {"ability_id": "mage_summon_water_elemental", "name": "Summon Water Elemental",
    "resource_type": "mana", "cooldown": 10, "effect_type": "summon_pet", "duration": 0, "target_type": "self",
    "summon_pet_template": "water_elemental", "pet_lifespan": 6,
    "description": "Summons a Water Elemental to fight for you for 6 turns.", "ranks": one_rank(lv(6), 80),
    "cast_speed": "medium"})
add_node("mage_frost", 6, "Summon Water Elemental", "mage_summon_water_elemental", "a Water Elemental for 6 turns.")

# ====================================================================================================================
# WARLOCK
# ====================================================================================================================
fix_ability("warlock", "warlock_metamorphosis", stat_mods={"damage_dealt_pct": 20, "damage_taken_pct": -0.3},
            duration=4, cooldown=10,
            description="Become a demon for 4 turns: 20% more damage and 30% less damage taken.",
            _why="The real damage-and-armor transformation, as a timed buff.")
fix_ability("warlock", "warlock_conflagrate", consumes_dot={"ids": ["warlock_immolate"], "pct": 0.6},
            description="Ignites the target. If your Immolate is burning on it, Conflagrate consumes it for 60% of "
                        "the damage it had left.",
            _why="Consumes Immolate (consumes_dot).")
put_ability("warlock", {"ability_id": "warlock_haunt", "name": "Haunt", "resource_type": "mana", "cooldown": 3,
    "effect_type": "spell_damage", "duration": 3, "damage_school": "shadow",
    "target_mods": {"damage_taken_pct": 0.1},
    "description": "A ghostly soul strikes the target for Shadow damage; it takes 10% more damage for 3 turns.",
    "ranks": ranks_from("warlock", "warlock_shadow_bolt", lv(6), 1.0), "cast_speed": "medium"})
teach("warlock_affliction", "Haunt", "warlock_haunt", "Shadow damage, and the target takes 10% more for 3 turns.")
put_ability("warlock", {"ability_id": "warlock_soul_link", "name": "Soul Link", "resource_type": "mana",
    "cooldown": 0, "effect_type": "buff", "duration": 30, "target_type": "self", "buff_scope": "raid",
    "stat_mods": {"damage_taken_pct": -0.15},
    "description": "Bind your soul to your demon's: you take 15% less damage for 30 minutes.",
    "ranks": one_rank(lv(1), 30), "cast_speed": "instant"})
teach("warlock_demonology", "Soul Link", "warlock_soul_link", "you take 15% less damage.")
put_ability("warlock", {"ability_id": "warlock_fel_domination", "name": "Fel Domination", "resource_type": "mana",
    "cooldown": 10, "effect_type": "enable_instant_cast", "duration": 0, "target_type": "self",
    "description": "Your next summon is instant.", "ranks": one_rank(lv(1), 0, 0), "cast_speed": "instant"})
teach("warlock_demonology", "Fel Domination", "warlock_fel_domination", "your next summon is instant.")
put_ability("warlock", {"ability_id": "warlock_demonic_empowerment", "name": "Demonic Empowerment",
    "resource_type": "mana", "cooldown": 6, "effect_type": "buff", "duration": 3, "target_type": "self",
    "buff_scope": "combat", "pet_mods": {"damage_dealt_pct": 30, "haste": 20},
    "description": "Empowers your demon: 30% more damage and 20% haste for 3 turns.", "ranks": one_rank(lv(4), 30),
    "cast_speed": "instant"})
teach("warlock_demonology", "Demonic Empowerment", "warlock_demonic_empowerment", "your demon hits harder and faster.")
vw = find_ability("warlock", "warlock_summon_voidwalker")
put_ability("warlock", {"ability_id": "warlock_summon_felguard", "name": "Summon Felguard", "resource_type": "mana",
    "cooldown": 0, "effect_type": "summon_pet", "duration": 0, "target_type": "self",
    "summon_pet_template": "felguard", "description": "Summons a Felguard, an axe-wielding demon.",
    "ranks": one_rank(lv(5) if lv(5) >= 50 else 50, vw["ranks"][0]["cost"]), "cast_speed": "long"})
add_node("warlock_demonology", 5, "Summon Felguard", "warlock_summon_felguard", "an axe-wielding demon.")
put_ability("warlock", {"ability_id": "warlock_curse_of_exhaustion", "name": "Curse of Exhaustion",
    "resource_type": "mana", "cooldown": 3, "effect_type": "debuff", "duration": 4, "buff_scope": "combat",
    "stat_mods": {"haste": -30}, "description": "Curses the target, slowing its actions by 30% for 4 turns.",
    "ranks": one_rank(lv(3), 40), "cast_speed": "instant"})
add_node("warlock_affliction", 3, "Curse of Exhaustion", "warlock_curse_of_exhaustion",
         "the target acts 30% slower for 4 turns.")

# ====================================================================================================================
# DRUID
# ====================================================================================================================
fix_ability("druid", "druid_berserk", stat_mods={"all_ability_cost_pct": 0.5},
            proc={"trigger": "on_damage_cast", "chance": 100, "icd": 0, "ability_filter": ["druid_mangle"],
                  "reset_cooldown": {"abilities": ["druid_mangle"]},
                  "splash_damage": {"pct": 1.0, "max_targets": 2}},
            duration=3,
            description="For 3 turns your abilities cost half, and Mangle has no cooldown and hits two more enemies.",
            _why="Half cost, Mangle uncapped and cleaving.")
put_ability("druid", {"ability_id": "druid_survival_instincts", "name": "Survival Instincts",
    "resource_type": "mana", "cooldown": 10, "effect_type": "buff", "duration": 3, "target_type": "self",
    "buff_scope": "combat", "stat_mods": {"max_health_pct": 0.3},
    "description": "Your maximum health rises by 30% for 3 turns.", "ranks": one_rank(lv(1), 0),
    "cast_speed": "instant"})
teach("druid_feral", "Survival Instincts", "druid_survival_instincts", "30% more maximum health for 3 turns.")
put_ability("druid", {"ability_id": "druid_force_of_nature", "name": "Force of Nature", "resource_type": "mana",
    "cooldown": 10, "effect_type": "summon_pet", "duration": 0, "target_type": "self",
    "summon_pet_template": "treant", "extra_summons": ["treant_two", "treant_three"], "pet_lifespan": 4,
    "description": "Summons three treants to fight for you for 4 turns.", "ranks": one_rank(lv(6), 70),
    "cast_speed": "medium"})
add_node("druid_balance", 5, "Force of Nature", "druid_force_of_nature", "three treants fight for you for 4 turns.")
put_ability("druid", {"ability_id": "druid_feral_charge", "name": "Feral Charge", "resource_type": "mana",
    "cooldown": 5, "effect_type": "debuff", "duration": 1, "is_stun": True, "buff_scope": "combat",
    "description": "Charge an enemy, immobilising it for a turn.", "ranks": one_rank(lv(2), 0),
    "cast_speed": "instant"})
add_node("druid_feral", 2, "Feral Charge", "druid_feral_charge", "charge and pin an enemy for a turn.")

for cls, (p, d, ind, nl) in ABIL.items():
    save(p, d, ind, nl)
for tid, (p, d, ind, nl) in TREES.items():
    save(p, d, ind, nl)
print(f"patched {len(ABIL)} ability files and {len(TREES)} talent trees")
