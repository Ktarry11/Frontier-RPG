#!/usr/bin/env python3
"""Build data/abilities/legionnaire.json: the Legionnaire's skills (class 32, Kyle and a friend of his, 28 Dec 2026), and their icons.

    PYTHONPATH=. python3 tools/build_legionnaire.py [--icons]

The design is claude/legionnaire_design.md. As the Tideweaver's (tools/build_tideweaver.py), every skill is cloned from a skill another class already has that does the same job, so its
ranks, values, cooldown and speed start out where the game's own are, and only what makes it his is changed. What Force does is all in combat/force.py. The strikes are all "damage": they run on Attack
Power and the weapon in his hand, whatever they turn into (Kyle: "They'll still be 'physical' in the core").

The icons are other skills' pictures in his own colors until there's art for him (Kyle: "Don't worry about art right away ... keep prompts for later"; claude/legionnaire_art_prompts.md).
"""
import argparse
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT = ROOT / "data/abilities/legionnaire.json"
REQ, RAV, CAT = "legionnaire_requital", "legionnaire_ravager", "legionnaire_cataclysm"
FIRE, ICE, STORM, STONE, STEEL, BLOOD, GOLD, DUST = "fire", "ice", "storm", "stone", "steel", "blood", "gold", "dust"

#: id, name, the skill it's cloned from, the level it's learned at, (whose picture, color), what's changed
SKILLS = [
    ("attack", "Attack", "warrior_attack", 1, ("ability_attack", None), dict(icon_id="ability_attack", description="Attacks an enemy with your weapon. Generates 8 Force.")),
    # ---------------------------------------------------------------- all three
    ("shield_rap", "Shield Rap", "guardian_heavy_blow", 1, ("guardian_heavy_blow", GOLD), dict(cost=0, threat_mult=1.3, description="Deals Physical damage and generates 14 Force. A Ravager generates 26 Force with a two-handed weapon, or 20 with one-handed weapons.")),
    ("grit_your_teeth", "Grit Your Teeth", "guardian_raise_shield", 2, ("warrior_shield_wall", GOLD), dict(cooldown=6, duration=2, stat_mods={"damage_taken_pct": -0.2}, description="Reduces the damage you take by 20% for 2 turns.")),
    ("borrowed_blow", "Borrowed Blow", "warrior_overpower", 4, ("guardian_reprisal", BLOOD), dict(cost=5, description="Deals Physical damage. The last hit you took in this fight increases it by up to 50%.")),
    ("share_the_weight", "Share the Weight", "warrior_commanding_shout", 6, ("warrior_commanding_shout", GOLD), dict(ranks=[(6, 0, 100)], stat_mods={"damage_taken_pct": -0.03}, description="Reduces the damage your whole party takes by 3%.")),
    ("stop_that", "Stop That", "warrior_pummel", 8, ("warrior_pummel", STEEL), dict(cost=10, description="Interrupts an enemy caster and stops them casting for 1 turn.")),
    ("knock_the_wind_out", "Knock the Wind Out", "paladin_hammer_of_justice", 12, ("paladin_hammer_of_justice", STEEL), dict(cost=20, duration=1, cooldown=5, description="Stuns an enemy for 1 turn.")),
    ("walk_it_off", "Walk It Off", "guardian_lionheart", 14, ("warrior_last_stand", GOLD), dict(cost=30, cooldown=7, requires_talent=None, description="Heals you.")),
    ("let_it_settle", "Let It Settle", "knight_of_xoroth_black_shield", 16, ("guardian_brace", STONE), dict(cost=0, cooldown=4, duration=3, absorb_pct_max_health=0.16, is_instant=True, description="Uses all your Force, at least 20. Shields you from damage. The more Force you use, the stronger the shield.")),
    ("bad_footing", "Bad Footing", "warrior_demoralizing_shout", 18, ("warrior_demoralizing_shout", DUST), dict(cost=10, target_type="enemy", ranks=[(18, 10, 100)], stat_mods={"damage_dealt_pct": -4}, duration=4, cooldown=0, description="Reduces the damage an enemy deals by 4% for 4 turns.")),
    ("up_you_come", "Up You Come", "druid_barkskin", 20, ("paladin_cleanse", GOLD), dict(cost=10, cooldown=6, duration=1, stat_mods={"cc_immune": 1}, is_instant=True, description="Removes a stun from an ally and makes them immune to stuns for 1 turn.")),
    ("get_behind_me", "Get Behind Me", "druid_barkskin", 24, ("warrior_vigilance", STEEL), dict(cost=10, cooldown=6, duration=2, stat_mods={}, damage_share={"pct": 100, "uses": 1}, description="For 2 turns, you take the next hit aimed at an ally instead of them.")),
    # ---------------------------------------------------------------- Requital, the tank
    ("payback_stance", "Payback Stance", "guardian_bulwark_stance", 10, ("guardian_bulwark_stance", BLOOD), dict(specs=[REQ], cost=0, description="Enemies that hit you take Retaliation damage, even if you block. If you dodge or parry, they take half. Retaliation deals up to 30% more damage at 100 Force, and less to each enemy when you're fighting several.")),
    ("over_here", "Over Here", "warrior_taunt", 10, ("warrior_taunt", GOLD), dict(specs=[REQ], cost=0, description="Taunts an enemy, forcing it to attack you.")),
    ("drum_the_shield", "Drum the Shield", "druid_swipe_bear", 10, ("warrior_thunder_clap", GOLD), dict(specs=[REQ], cost=0, requires_form=None, threat_mult=2.0, description="Deals Physical damage to every enemy in a row, causes twice the usual threat, and generates 20 Force. If you haven't been hit since your last turn, it deals 50% more damage and generates 40 Force.")),
    ("edge_of_the_shield", "Edge of the Shield", "druid_maul", 10, ("guardian_bastion_slam", STEEL), dict(specs=[REQ], cost=20, requires_form=None, threat_mult=2.0, description="Deals Physical damage and causes twice the usual threat.")),
    ("fire_temper", "Fire Temper", "paladin_seal_of_righteousness", 10, ("paladin_seal_of_command", FIRE), dict(specs=[REQ], temper=True, description="Half of your Retaliation damage becomes Fire damage and applies Scorched, which burns the enemy for 3 turns.")),
    ("stone_temper", "Stone Temper", "paladin_seal_of_righteousness", 11, ("paladin_seal_of_command", STONE), dict(specs=[REQ], temper=True, description="Your Retaliation applies Crushed, which reduces the enemy's armor by 10% for 4 turns.")),
    ("wide_of_the_shield", "Wide of the Shield", "warrior_thunder_clap", 13, ("warrior_cleave", STEEL), dict(specs=[REQ], cost=15, threat_mult=1.6, description="Deals Physical damage to every enemy in a row and causes extra threat.")),
    ("frost_temper", "Frost Temper", "paladin_seal_of_righteousness", 15, ("paladin_seal_of_command", ICE), dict(specs=[REQ], temper=True, description="Half of your Retaliation damage becomes Frost damage and applies Frostbitten, which reduces the enemy's damage by 8% for 2 turns and delays its next turn.")),
    ("everything_you_gave_me", "Everything You Gave Me", "knight_of_xoroth_warbringer", 16, ("warrior_shockwave", FIRE), dict(specs=[REQ], cost=0, cooldown=2, max_targets=None, target_type="all_enemies", threat_mult=1.5, description="Uses all your Force, at least 40. Deals Physical damage to every enemy and applies your temper's effect. The more Force you use, the more damage it deals.")),
    ("storm_temper", "Storm Temper", "paladin_seal_of_righteousness", 18, ("paladin_seal_of_command", STORM), dict(specs=[REQ], temper=True, description="Half of your Retaliation damage becomes Nature damage and applies Conductive, which increases the Nature damage the enemy takes by 5%. It also hits 2 other enemies.")),
    ("lean_into_it", "Lean Into It", "knight_of_xoroth_black_shield", 20, ("paladin_holy_shield", STEEL), dict(specs=[REQ], cost=40, cooldown=5, duration=3, absorb_pct_max_health=0.13, description="Shields you from damage for 3 turns.")),
    ("settle_up", "Settle Up", "knight_of_xoroth_searing_blade", 22, ("warrior_execute", GOLD), dict(specs=[REQ], cost=20, damage_school=None, threat_mult=1.5, description="Deals Physical damage and consumes your temper's effect on the enemy. Scorched deals its damage at once, Conductive hits 4 other enemies, Frostbitten delays its next turn, and Crushed stuns it for 1 turn. Bosses can't be stunned and are delayed less.")),
    ("come_and_try_it", "Come and Try It", "starcaller_chosen_of_the_moon", 24, ("guardian_challenging_cry", BLOOD), dict(specs=[REQ], cost=0, stat_mods={"taunt": 1}, self_note=True, description="Taunts every enemy in a row, forcing them to attack you. Your Retaliation deals 25% more damage for 2 turns.")),
    ("take_it_all", "Take It All", "warrior_shield_wall", 28, ("mage_mana_shield", FIRE), dict(specs=[REQ], cost=0, cooldown=8, duration=2, requires_form=None, stat_mods={"damage_taken_pct": -0.10}, description="For 2 turns, you take 10% less damage and store half of the damage you do take. Your next Everything You Gave Me deals the stored damage.")),
    ("unmoved", "Unmoved", "warrior_shield_wall", 32, ("warrior_shield_wall", STONE), dict(specs=[REQ], cost=0, cooldown=12, duration=2, requires_form=None, stat_mods={"damage_taken_pct": -0.5}, description="Reduces the damage you take by 50% for 2 turns.")),
    ("four_tempers", "Four Tempers", "warrior_death_wish", 40, ("warrior_recklessness", GOLD), dict(specs=[REQ], cost=0, cooldown=12, duration=3, requires_talent=None, stat_mods={"armor_pct": 10}, description="For 3 turns, all four of your tempers are active and your armor is increased by 10%.")),
    # ---------------------------------------------------------------- Ravager, melee
    ("stave_in", "Stave In", "warrior_heroic_strike", 10, ("warrior_mortal_strike", BLOOD), dict(specs=[RAV], cost=0, description="Deals Physical damage. Generates 26 Force with a two-handed weapon, or 20 with one-handed weapons.")),
    ("swing_through", "Swing Through", "barbarian_brutal_swing", 12, ("warrior_cleave", BLOOD), dict(specs=[RAV], cost=25, requires_talent=None, max_targets=None, description="Deals Physical damage to every enemy in a row.")),
    ("headfirst", "Headfirst", "warrior_charge", 11, ("warrior_charge", BLOOD), dict(specs=[RAV], cost=0, cooldown=6, requires_form=None, generates=None, description="Deals Physical damage and generates 40 Force.")),
    ("break_their_guard", "Break Their Guard", "warrior_devastate", 14, ("warrior_sunder_armor", BLOOD), dict(specs=[RAV], cost=0, cooldown=3, requires_talent=None, stat_mods={"armor": -60}, duration=4, description="Deals Physical damage and reduces the enemy's armor for 4 turns. Generates 26 Force with a two-handed weapon, or 20 with one-handed weapons.")),
    ("executioners_fall", "Executioner's Fall", "warrior_mortal_strike", 16, ("warrior_execute", BLOOD), dict(specs=[RAV], cost=0, cooldown=0, requires_talent=None, stat_mods={}, description="Finisher. Uses all your Force, at least 40. Deals Physical damage, and 30% more to enemies below 20% health. The more Force you use, the more damage it deals. Gives you Follow-Through for 2 turns: your attacks also hit a second enemy, and your skills cost no Force.")),
    ("counterstroke", "Counterstroke", "warrior_shield_wall", 18, ("warrior_retaliation", STEEL), dict(specs=[RAV], cost=0, cooldown=4, duration=1, requires_form=None, stat_mods={"damage_taken_pct": -0.5}, description="Reduces the damage you take by 50% until your next turn. If an enemy hits you, you counterattack and gain 25 Force. If you aren't hit, you gain 20 Force.")),
    ("bring_it_down", "Bring It Down", "knight_of_xoroth_warbringer", 20, ("warrior_bladestorm", BLOOD), dict(specs=[RAV], cost=0, cooldown=0, max_targets=None, description="Finisher. Uses all your Force, at least 40. Deals Physical damage to every enemy in a row. The more Force you use, the more damage it deals. Gives you Follow-Through.")),
    ("one_after_the_other", "One After the Other", "warrior_bloodthirst", 22, ("barbarian_axe_twirling", BLOOD), dict(specs=[RAV], cost=0, cooldown=4, requires_talent=None, description="Attacks an enemy three times for Physical damage. Generates 26 Force with a two-handed weapon, or 20 with one-handed weapons.")),
    ("overrun", "Overrun", "warrior_intercept", 24, ("warrior_intercept", BLOOD), dict(specs=[RAV], cost=15, cooldown=5, duration=2, requires_form=None, stat_mods={"forced_back": 1}, description="Deals Physical damage and pushes the enemy into the back row for 2 turns.")),
    ("still_swinging", "Still Swinging", "warrior_death_wish", 28, ("warrior_bloodthirst", BLOOD), dict(specs=[RAV], cost=10, cooldown=8, duration=3, requires_talent=None, stat_mods={"damage_taken_pct": -0.05}, proc={"trigger": "on_damage_cast", "chance": 100, "icd": 0, "leech_pct": 0.15}, description="For 3 turns, you take 5% less damage and heal for 15% of the damage you deal.")),
    ("nothing_held_back", "Nothing Held Back", "warrior_death_wish", 40, ("warrior_recklessness", BLOOD), dict(specs=[RAV], cost=0, cooldown=12, duration=3, requires_talent=None, stat_mods={"damage_dealt_pct": 10}, description="For 3 turns, you deal 10% more damage and have Follow-Through.")),
    # ---------------------------------------------------------------- Cataclysm, ranged
    ("force_bolt", "Force Bolt", "warrior_heroic_strike", 10, ("mage_arcane_missiles", GOLD), dict(specs=[CAT], cost=0, reach="ranged", description="Deals Physical damage and generates 12 Force.")),
    ("draw_back", "Draw Back", "guardian_raise_shield", 10, ("guardian_cavalry_charge", GOLD), dict(specs=[CAT], cost=0, cooldown=0, duration=1, cast_speed="medium", stat_mods={}, description="Generates 35 Force and increases the damage of your next throw by 50%. Can be used twice. After one use, the throw hits a whole row. After two, it hits every enemy. You take 10% less damage per use until you throw. Being hit costs you 10 Force.")),
    ("faultline", "Faultline", "warrior_mortal_strike", 11, ("shaman_earth_shock", STONE), dict(specs=[CAT], cost=30, cooldown=0, reach="ranged", requires_talent=None, cast_speed="medium", scale=0.80, description="Throw. Deals Physical damage. After Draw Back, it leaves Broken Ground, which makes your next Cinderfall spread.")),
    ("cinderfall", "Cinderfall", "warrior_mortal_strike", 14, ("mage_fireball", FIRE), dict(specs=[CAT], cost=30, cooldown=0, reach="ranged", requires_talent=None, damage_school="fire", cast_speed="medium", scale=0.80, description="Throw. Deals Fire damage. After Draw Back, it leaves Scorched Ground, which makes your next Chain Discharge a critical strike.")),
    ("hurl_the_shield", "Hurl the Shield", "hunter_silencing_shot", 16, ("paladin_avengers_shield", STEEL), dict(specs=[CAT], cost=10, requires_talent=None, cooldown=4, description="Deals Physical damage and stops the enemy from casting for 1 turn. You can't use Draw Back on your next turn.")),
    ("chain_discharge", "Chain Discharge", "warrior_mortal_strike", 18, ("shaman_chain_lightning", STORM), dict(specs=[CAT], cost=30, cooldown=0, reach="ranged", requires_talent=None, damage_school="nature", cast_speed="medium", scale=0.80, description="Throw. Deals Nature damage. After Draw Back, it leaves Live Air, which makes your next Faultline hit twice.")),
    ("behind_the_rim", "Behind the Rim", "knight_of_xoroth_black_shield", 20, ("paladin_holy_shield", GOLD), dict(specs=[CAT], cost=10, cooldown=7, duration=2, absorb_pct_max_health=0.14, description="Shields you from damage for 2 turns. Being hit doesn't cost you Force while it's active.")),
    ("the_long_throw", "The Long Throw", "hunter_aimed_shot", 22, ("hunter_aimed_shot", GOLD), dict(specs=[CAT], cost=25, cooldown=3, requires_talent=None, description="Deals Physical damage to one enemy in any row. Draw Back increases its damage, but it still only hits one enemy.")),
    ("second_draw", "Second Draw", "warrior_bloodrage", 26, ("warrior_bloodrage", GOLD), dict(specs=[CAT], cost=0, cooldown=8, generates=None, is_instant=True, description="Generates 35 Force and gives you both uses of Draw Back at once.")),
    ("drop_the_sky", "Drop the Sky", "knight_of_xoroth_warbringer", 40, ("mage_pyroblast", GOLD), dict(specs=[CAT], cost=0, cooldown=8, max_targets=None, target_type="all_enemies", reach="ranged", ranks=[(40, 0, 210), (46, 0, 235), (52, 0, 262), (58, 0, 290)], description="Uses all your Force, at least 40. Deals Physical damage to every enemy. The more Force you use, the more damage it deals. Deals 20% more damage for each of your ground effects, and removes them.")),
    # ---------------------------------------------------------------- taught by talents
    ("send_it_round", "Send It Round", "warrior_thunder_clap", 30, ("warrior_whirlwind", STORM), dict(specs=[REQ], talent=True, cost=20, cooldown=4, target_type="all_enemies", threat_mult=1.6, stat_mods={"damage_dealt_pct": -5}, duration=2, description="Deals Physical damage to every enemy and causes extra threat. They deal 5% less damage for 2 turns.")),
    ("last_word", "The Last Word", "warrior_last_stand", 50, ("warrior_last_stand", BLOOD), dict(specs=[REQ], talent=True, cost=0, cooldown=12, duration=3, stat_mods={"max_health_pct": 0.3}, description="Increases your maximum health by 30% for 3 turns.")),
    ("both_boots", "Both Boots", "warrior_concussion_blow", 30, ("warrior_concussion_blow", BLOOD), dict(specs=[RAV], talent=True, cost=15, description="Deals Physical damage and stuns the enemy for 1 turn.")),
    ("red_mist", "Red Mist", "warrior_death_wish", 50, ("warrior_berserker_rage", BLOOD), dict(specs=[RAV], talent=True, cost=0, cooldown=10, duration=3, stat_mods={"crit_chance_physical": 20}, description="Increases your chance to strike critically by 20% for 3 turns.")),
    ("glass_the_field", "Glass the Field", "warrior_thunder_clap", 30, ("mage_dragons_breath", FIRE), dict(specs=[CAT], talent=True, cost=20, cooldown=4, reach="ranged", damage_school="fire", description="Deals Fire damage to every enemy in a row and leaves Scorched Ground.")),
    ("eye_of_it", "The Eye of It", "warrior_death_wish", 50, ("shaman_thunderstorm", STORM), dict(specs=[CAT], talent=True, cost=0, cooldown=10, duration=3, stat_mods={"all_ability_cost_pct": 0.2}, description="For 3 turns, your throws cost 20% less Force and count as if you'd used Draw Back once.")),
]
DROP = ("_source", "_tuning", "_spec_source", "_design_note", "_over_time_lifted", "_implementation_note", "_resized", "_level_note", "_trim", "_spell_fix", "_rank_note", "_fix", "_balance", "_balance_2",
        "_feral_rework", "_design", "_source2", "specs", "requires_talent", "exclusive_group", "icon_id", "formula_identity", "generates", "proc", "is_stun_note")
#: which ribbon of the spellbook a shared skill goes under
SHARED_TABS = {"shield_rap": RAV, "borrowed_blow": RAV, "bad_footing": RAV, "grit_your_teeth": REQ, "share_the_weight": REQ, "get_behind_me": REQ, "let_it_settle": REQ, "walk_it_off": REQ, "stop_that": CAT, "knock_the_wind_out": RAV, "up_you_come": CAT}


def index():
    out = {}
    for p in sorted((ROOT / "data/abilities").glob("*.json")):
        if p.name in ("legionnaire.json", "asher_unique.json"):
            continue
        ab = json.loads(p.read_text(encoding="utf-8")).get("abilities", [])
        for a in (ab.values() if isinstance(ab, dict) else ab):
            out[a["ability_id"]] = a
    return out


def moved(ranks, first):
    """The model's ranks, from `first` up to where the model's last one was."""
    ranks = copy.deepcopy(ranks)
    lo, hi = ranks[0]["level_req"], ranks[-1]["level_req"]
    if len(ranks) == 1 or first >= hi:
        r = ranks[-1]
        r["rank"], r["level_req"] = 1, first
        return [r]
    for r in ranks:
        r["level_req"] = int(round(first + (r["level_req"] - lo) * (hi - first) / max(1, hi - lo)))
    return ranks


def value_at(ranks, lv):
    """What the model does at a level, between its ranks, so a skill learned later starts where it would have been."""
    pts = [(r["level_req"], r["effect_value"]) for r in ranks]
    if lv <= pts[0][0]:
        return pts[0][1]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if a <= lv <= b:
            return x + (y - x) * (lv - a) / max(1, b - a)
    return pts[-1][1]


def build():
    idx, out = index(), []
    for sid, name, model, first, _icon, ov in SKILLS:
        src = idx[model]
        a = copy.deepcopy(src)
        for k in DROP:
            a.pop(k, None)
        ov = dict(ov)
        cost, scale, talent, temper = ov.pop("cost", None), ov.pop("scale", 1.0), ov.pop("talent", None), ov.pop("temper", False)
        ov.pop("self_note", None)
        a["ability_id"], a["name"], a["icon_id"], a["resource_type"] = f"legionnaire_{sid}", name, f"legionnaire_{sid}", "force"
        if isinstance(ov.get("ranks"), list) and isinstance(ov["ranks"][0], tuple):
            a["ranks"] = [{"rank": i + 1, "level_req": l, "cost": c, "effect_value": v} for i, (l, c, v) in enumerate(ov.pop("ranks"))]
        else:
            a["ranks"] = moved(a["ranks"], first)
            if len(src["ranks"]) > 1:
                for r in a["ranks"]:
                    r["effect_value"] = int(round(value_at(src["ranks"], r["level_req"]) * scale))
        if temper:
            a["ranks"], a["stat_mods"] = [{"rank": 1, "level_req": first, "cost": 0, "effect_value": 100}], {}
            a.update(duration=0, cooldown=2, is_instant=True, buff_scope="raid")      # it stays on between fights, and changing it doesn't use his turn
            cost = None
        if cost is not None:
            for r in a["ranks"]:
                r["cost"] = cost
        for k, v in ov.items():
            if v is None:
                a.pop(k, None)
            else:
                a[k] = v
        if talent:
            a["requires_talent"] = True
        if a.get("effect_type") in ("damage", "ranged_damage") and not a.get("target_type"):
            a["target_type"] = "enemy"
        a["_source"] = f"The Legionnaire (claude/legionnaire_design.md), cloned from {model} (tools/build_legionnaire.py). What Force does to it is in combat/force.py"
        out.append(a)
    OUT.write_text(json.dumps({"class": "Legionnaire", "_source_note": "Class 32 (28 Dec 2026). Built by tools/build_legionnaire.py from claude/legionnaire_design.md; combat/force.py is what Force does.", "abilities": out}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tp = ROOT / "data/spellbook_tabs_coa.json"
    tabs = json.loads(tp.read_text(encoding="utf-8"))
    tabs["Legionnaire"] = {a["ability_id"]: "core" if a["ability_id"].endswith("_attack") else (a["specs"][0] if a.get("specs") else SHARED_TABS[a["ability_id"][12:]]) for a in out}
    tp.write_text(json.dumps(tabs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(len(out), "skills")


#: shadow, middle, light
TINT = {FIRE: ((40, 8, 4), (226, 96, 26), (255, 238, 170)), ICE: ((8, 24, 54), (88, 164, 226), (240, 252, 255)), STORM: ((18, 14, 56), (112, 110, 236), (236, 244, 255)), STONE: ((26, 22, 18), (142, 122, 92), (246, 232, 204)),
        STEEL: ((18, 22, 30), (122, 136, 156), (244, 250, 255)), BLOOD: ((34, 4, 6), (176, 38, 34), (255, 214, 180)), GOLD: ((38, 22, 6), (204, 144, 54), (255, 246, 204)), DUST: ((30, 24, 20), (150, 116, 84), (250, 232, 206))}


def icons():
    from PIL import Image
    from tools.petrified_art import turn
    d = ROOT / "assets/icons/abilities"
    missing = []
    for sid, _n, model, _f, (src, tint), _o in SKILLS:
        if tint is None:
            continue
        p = d / f"{src}.png"
        if not p.exists():
            p = d / f"{model}.png"
            missing.append(src)
        im = turn(Image.open(p).convert("RGBA"), TINT[tint], .22, 1.05)
        if not (d / f"legionnaire_{sid}.png").exists():          # Kyle's own are in (tools/slice_legionnaire_art.py)
            (im if isinstance(im, Image.Image) else Image.fromarray(im)).save(d / f"legionnaire_{sid}.png")
    print("icons; no picture for", missing)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--icons", action="store_true")
    a = ap.parse_args()
    build()
    if a.icons:
        icons()
