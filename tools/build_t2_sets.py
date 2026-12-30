#!/usr/bin/env python3
"""The thirty-two Tier 2 class sets, and the tokens for them. Adds t2_* to data/items/gear_sets.json and to data/items/set_tokens.json, and leaves T0 and T1 alone. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=.:tools python3 tools/build_t2_sets.py [--dry-run]

Kyle, 29 Dec 2026: "get our T2 set", and "This is why the entire development of frontier I always pushed for EACH class AND spec to get gear representation". So it's T1's shape: one set for each class, six pieces, and a version of it for each way that the
class plays, swapped free at an Artifact Keeper. Every version has a 4-piece and a 6-piece of its own, and no version has the same ones as its T1.

THE NUMBERS come off the T1 set that's in the game now (it's been tuned by hand since it was built): each piece is T1's, brought from item level 75 to 86 the way that a harder raid's copy is (world/raid_tiers.raise_item does the same sum).
THE WORDS for a bonus are written from what the bonus does, with the ability's own name out of data/abilities, so they can't disagree.
THE TOKENS come off seven T2 bosses, one each, and the rest of the raid's loot is what it was.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT, TOKENS = ROOT / "data/items/gear_sets.json", ROOT / "data/items/set_tokens.json"
ITEM_LEVEL, SLOTS = 86, ["head", "shoulder", "chest", "hands", "legs", "feet"]

#: class -> (the set, the word that its pieces start with, the hue its pictures are turned to, how strong the color is)
SETS = {
    "Warrior": ("Battlegear of the Last King", "Last King's", 44, 1.1), "Paladin": ("Dawnsworn Judgment", "Dawnsworn", 172, .9), "Knight of Xoroth": ("Hellmarch Warplate", "Hellmarch", 330, 1.0),
    "Guardian": ("Aegis of the Unbroken Line", "Unbroken Line", 140, 1.0), "Cultist": ("Regalia of the Sleeping God", "Sleeping God's", 165, 1.0), "Starcaller": ("Starbound Vigil", "Starbound", 330, .9),
    "Sun Cleric": ("Crown of Endless Noon", "Endless Noon", 335, 1.1), "Primalist": ("Heart of the Old Mountain", "Old Mountain", 95, .9), "Shaman": ("Stormtongue Regalia", "Stormtongue", 172, .95), "Hunter": ("Deathmark Battlegear", "Deathmark", 262, 1.0),
    "Witch Hunter": ("Blackthorn Inquest", "Blackthorn", 290, .8), "Tinker": ("Prototype Omega", "Omega", 185, 1.1), "Venomancer": ("Embrace of the Widow Queen", "Widow Queen's", 320, 1.1), "Reaper": ("Harness of the Pale Rider", "Pale Rider's", 170, .7),
    "Rogue": ("Nightfang Leathers", "Nightfang", 128, 1.0), "Druid": ("Worldroot Raiment", "Worldroot", 45, 1.0), "Barbarian": ("Bloodhowl Warhide", "Bloodhowl", 200, .85), "Witch Doctor": ("Regalia of Nine Spirits", "Nine Spirits", 180, 1.1),
    "Felsworn": ("Chaosforged Harness", "Chaosforged", 300, 1.1), "Templar": ("Vowkeeper's Raiment", "Vowkeeper's", 215, .9), "Bloodmage": ("Raiment of the Crimson Eclipse", "Crimson Eclipse", 30, 1.0), "Ranger": ("Galewind Pursuit", "Galewind", 190, .9),
    "Runemaster": ("Runelord's Battlegarb", "Runelord's", 28, 1.1), "Priest": ("Vestments of the First Light", "First Light", 50, .9), "Mage": ("Regalia of the Shattered Star", "Shattered Star", 292, 1.1), "Warlock": ("Soulflayer's Attire", "Soulflayer's", 110, 1.1),
    "Necromancer": ("Shroud of the Grave King", "Grave King's", 205, 1.0), "Pyromancer": ("Dragonfire Regalia", "Dragonfire", 195, 1.1), "Chronomancer": ("Raiment of Broken Time", "Broken Time", 210, 1.0), "Stormbringer": ("Stormheart Raiment", "Stormheart", 48, 1.1),
    "Legionnaire": ("Ironwrath Warplate", "Ironwrath", 185, .7), "Tideweaver": ("Raiment of the Drowned Star", "Drowned Star", 270, 1.0),
}

# ------------------------------------------------------------------------------------------------- what a bonus can be. An ability's written without its class: "mortal_strike"
_NAMES = None


def _known():
    global _NAMES
    if _NAMES is None:
        from build_t1_sets import _ability_ids
        _NAMES = _ability_ids()
    return _NAMES


CLS = [""]


def _id(a):
    full = f"{CLS[0]}_{a}"
    if full not in _known():
        raise SystemExit(f"no ability {full}")
    return full


def _and(ids, last="and"):
    n = [_known()[i]["name"] for i in ids]
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + f" {last} {n[-1]}"


def _waits(i):
    if int(_known()[i].get("cooldown") or 0) < 2:
        raise SystemExit(f"{i} has nothing to reset")
    return i


def _eff(text, effects):
    return {"text": text, "effects": effects}


def dmg(*a, pct=20):
    ids = [_id(x) for x in a]
    return _eff(f"{_and(ids)} deal{'s' if len(ids) == 1 else ''} {pct}% more.", {f"ability_{i}_damage": pct / 100 for i in ids})


def heals(*a, pct=20):
    ids = [_id(x) for x in a]
    return _eff(f"{_and(ids)} heal{'s' if len(ids) == 1 else ''} {pct}% more.", {f"ability_{i}_healing": pct / 100 for i in ids})


def absorbs(a, pct=20):
    return _eff(f"{_and([_id(a)])} absorbs {pct}% more.", {f"ability_{_id(a)}_potency": pct / 100})


def sharp(*a, pct=12):
    ids = [_id(x) for x in a]
    return _eff(f"{_and(ids)} crit{'s' if len(ids) == 1 else ''} {pct}% more often.", {f"ability_{i}_crit": pct for i in ids})


def cheap(*a, pct=30):
    ids = [_id(x) for x in a]
    return _eff(f"{_and(ids)} cost{'s' if len(ids) == 1 else ''} {pct}% less.", {f"ability_{i}_cost_pct": pct / 100 for i in ids})


def longer(*a, n=1):
    ids = [_id(x) for x in a]
    return _eff(f"{_and(ids)} last{'s' if len(ids) == 1 else ''} {n} turn{'s' if n > 1 else ''} longer.", {f"ability_{i}_duration": n for i in ids})


def sooner(a, n=1):
    i = _waits(_id(a))
    return _eff(f"{_and([i])}'s cooldown is {n} turn{'s' if n > 1 else ''} shorter.", {f"ability_{i}_cooldown": n})


def both(x, y):
    return {"text": x["text"][:-1] + ", and " + (y["text"] if y["text"].split()[0] in {n["name"].split()[0] for n in _known().values()} else y["text"][0].lower() + y["text"][1:]), "effects": {**x["effects"], **y["effects"]}}


def _proc(text, trigger, chance, icd, more, **kw):
    return {"text": text, "proc": {"trigger": trigger, "chance": int(chance), "icd": icd, **more, **kw}}


def _src(src, heal=False):
    ids = [_id(s) for s in ([src] if isinstance(src, str) else src)]
    return ids, dict(ability_filter=ids)


def _how(ch, verb):
    return f"{verb}" if ch >= 100 else f"have a {ch}% chance to {verb}"


def reset(src, tgt, ch=100):
    ids, f = _src(src)
    t = _waits(_id(tgt))
    return _proc(f"{_and(ids)} crits {_how(ch, 'reset')} {_and([t])}.", "on_damage_cast", ch, 1, f, crit_only=True, reset_cooldown=t)


def tick_reset(src, tgt, ch=15):
    ids, f = _src(src)
    t = _waits(_id(tgt))
    return _proc(f"{_and(ids)} ticks have a {ch}% chance to reset {_and([t])}.", "on_damage_cast", ch, 1, f, ticks_only=True, reset_cooldown=t)


def tick_free(src, tgt, ch=20, more=40):
    ids, f = _src(src)
    t = _id(tgt)
    return _proc(f"{_and(ids)} ticks have a {ch}% chance to make your next {_and([t])} free and {more}% stronger.", "on_damage_cast", ch, 1, f, ticks_only=True, empower={"abilities": [t], "label": _known()[t]["name"], "cost_pct": 1.0, "damage_pct": more / 100})


def free(src, tgt, ch=100, more=40):
    ids, f = _src(src)
    t = _id(tgt)
    return _proc(f"{_and(ids)} crits {_how(ch, 'make')} your next {_and([t])} free and {more}% stronger.", "on_damage_cast", ch, 1, f, crit_only=True, empower={"abilities": [t], "label": _known()[t]["name"], "cost_pct": 1.0, "damage_pct": more / 100})


def sure(src, tgt, ch=100):
    ids, f = _src(src)
    t = _id(tgt)
    return _proc(f"{_and(ids)} {_how(ch, 'make') if ch < 100 or len(ids) > 1 else 'makes'} your next {_and([t])} a sure crit.".replace(" have a ", " has a " if len(ids) == 1 else " have a "), "on_damage_cast", ch, 1, f, empower={"abilities": [t], "label": _known()[t]["name"], "crit": True})


def also(src, tgt, ch=100):
    ids, f = _src(src)
    t = _id(tgt)
    return _proc(f"{_and(ids)} crits {_how(ch, 'cast')} a free {_and([t])}.", "on_damage_cast", ch, 2, f, crit_only=True, cast_ability=t)


def gives(src, res, n, word, ch=100):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} crits {_how(ch, 'give')} {word}.", "on_damage_cast", ch, 0, f, crit_only=True, grant_resource={"resource": res, **n})


def tick_gives(src, res, n, word, ch=20):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} ticks have a {ch}% chance to give {word}.", "on_damage_cast", ch, 0, f, ticks_only=True, grant_resource={"resource": res, **n})


def mends(src, pct):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} crits heal your lowest ally for {pct}% of the damage.", "on_damage_cast", 100, 0, f, crit_only=True, smart_heal_pct=pct)


def drinks(src, pct):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} crits heal you for {pct}% of the damage.", "on_damage_cast", 100, 0, f, crit_only=True, leech_pct=pct / 100)


def spreads(src, pct, n, school):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} crits strike up to {n} other enemies for {pct}% of the damage.", "on_damage_cast", 100, 1, f, crit_only=True, splash_damage={"pct": pct / 100, "max_targets": n, "school": school})


# ---- a healer's
def h_splash(src, pct, n=1, crit=True):
    ids, f = _src(src)
    who = "the lowest other ally" if n == 1 else f"{n} more allies"
    return _proc(f"{_and(ids)}{' crits' if crit else ''} splash{'' if crit or len(ids) > 1 else 'es'} {pct}% of the heal onto {who}.", "on_heal_cast", 100, 0 if crit else 1, f, splash_heal={"pct": pct / 100, "max_targets": n, "lowest": True}, **({"crit_only": True} if crit else {}))


def h_reset(src, tgt, ch):
    ids, f = _src(src)
    t = _waits(_id(tgt))
    return _proc(f"{_and(ids)} {'has' if len(ids) == 1 else 'have'} a {ch}% chance to reset {_and([t])}.", "on_heal_cast", ch, 1, f, reset_cooldown=t)


def h_free(src, tgt, ch):
    ids, f = _src(src)
    t = _id(tgt)
    return _proc(f"{_and(ids)} {'has' if len(ids) == 1 else 'have'} a {ch}% chance to make your next {_and([t])} free.", "on_heal_cast", ch, 1, f, empower={"abilities": [t], "label": _known()[t]["name"], "cost_pct": 1.0})


def h_ward(src, name, pct):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} crits leave a ward on the target worth {pct}% of their maximum health for 3 turns.", "on_heal_cast", 100, 0, f, crit_only=True,
                 apply_effect={"effect_id": f"t2_{CLS[0]}_ward", "name": name, "effect_type": "buff", "duration": 3, "absorb_pct_max_health": pct / 100, "on_healed": True})


# ---- a tank's
_WHEN = {"on_block": "Each block", "on_avoid": "Each dodge or parry", "on_dodge": "Each dodge", "on_parry": "Each parry", "on_damage_taken": "Each time you're hit, there's"}


def t_reset(when, tgt, ch):
    t = _waits(_id(tgt))
    return _proc(f"{_WHEN[when]} has a {ch}% chance to reset {_and([t])}.".replace("there's has a", "there's a"), when, ch, 1, {}, reset_cooldown=t)


def t_free(when, tgt, ch, more=0):
    t = _id(tgt)
    return _proc(f"{_WHEN[when]} has a {ch}% chance to make your next {_and([t])} free{f' and {more}% stronger' if more else ''}.".replace("there's has a", "there's a"), when, ch, 1, {},
                 empower={"abilities": [t], "label": _known()[t]["name"], "cost_pct": 1.0, **({"damage_pct": more / 100} if more else {})})


def t_cast(when, tgt, ch):
    t = _id(tgt)
    return _proc(f"{_WHEN[when]} has a {ch}% chance to cast a free {_and([t])}.".replace("there's has a", "there's a"), when, ch, 2, {}, cast_ability=t)


def t_ward(src, name, pct):
    ids, f = _src(src)
    return _proc(f"{_and(ids)} crits put a ward on you worth {pct}% of your maximum health for 2 turns.", "on_damage_cast", 100, 1, f, crit_only=True,
                 apply_effect={"effect_id": f"t2_{CLS[0]}_ward", "name": name, "effect_type": "buff", "duration": 2, "absorb_pct_max_health": pct / 100, "on_target": False})


#: the 2-piece, by role
ROLE_TWO = {
    "damage": {"text": "Your critical strikes leave an enemy Opened Up for 3 turns. It takes 2% more damage from everybody, stacking to 6%.",
               "proc": {"trigger": "on_damage_cast", "chance": 100, "icd": 0, "crit_only": True, "apply_effect": {"effect_id": "t2_opened_up", "name": "Opened Up", "effect_type": "debuff", "duration": 3, "stat_mods": {"damage_taken_pct": 0.02}, "max_stacks": 3, "on_target": True}}},
    "tank": {"text": "Each time you block, dodge or parry, you get a ward worth 4% of your maximum health for 2 turns.",
             "procs": [{"trigger": t, "chance": 100, "icd": 1, "apply_effect": {"effect_id": "t2_stand", "name": "Stood Your Ground", "effect_type": "buff", "duration": 2, "absorb_pct_max_health": 0.04, "on_target": False}} for t in ("on_block", "on_avoid")]},
    "healer": {"text": "Your critical heals have a 35% chance to give back 3% of your mana.", "proc": {"trigger": "on_heal_cast", "chance": 35, "icd": 1, "crit_only": True, "grant_resource": {"resource": "mana", "pct_max": 0.03}}},
    "damage_healer": {"text": "Your damage also heals your lowest ally for 7% of the damage dealt.", "proc": {"trigger": "on_damage_cast", "chance": 100, "icd": 0, "smart_heal_pct": 7}},
}
RAGE, MANA = (lambda n: ("rage", {"amount": n}, f"{n} Rage")), (lambda n: ("mana", {"pct_max": n / 100}, f"back {n}% of your mana"))


# ------------------------------------------------------------------------------------------------- the versions: class -> version -> its 4-piece and its 6-piece
def bonuses():
    c, out = CLS, {}

    def of(cls, **v):
        out[cls] = {k: (f(), s()) for k, (f, s) in v.items()}

    def go(cls, **v):
        c[0] = cls.lower().replace(" ", "_")
        of(cls, **v)

    go("Warrior", arms_fury=(lambda: dmg("overpower", "whirlwind"), lambda: free(["mortal_strike", "bloodthirst"], "execute", 40)), protection=(lambda: dmg("devastate", "shockwave"), lambda: t_reset("on_block", "shield_wall", 10)))
    go("Paladin", holy=(lambda: heals("holy_light", "flash_of_light", pct=15), lambda: h_free("holy_light", "flash_of_light", 35)), protection=(lambda: dmg("hammer_of_the_righteous"), lambda: t_free("on_block", "consecration", 30, 40)),
       retribution=(lambda: dmg("divine_storm", "exorcism"), lambda: reset("crusader_strike", "divine_storm", 35)))
    go("Knight of Xoroth", hellfire_war=(lambda: dmg("infernal_strike", "sever"), lambda: free("skulltaker", "meatsaw", 40)), defiance=(lambda: sooner("black_shield"), lambda: t_free("on_block", "shieldgore", 30, 30)))
    go("Guardian", gladiator=(lambda: dmg("reprisal", "ram"), lambda: reset("centurion_strike", "press_the_attack", 40)), inspiration=(lambda: longer("song_of_battle", "song_of_steel"), lambda: free("sound_of_war", "ballad_of_steel", 40)),
       vanguard=(lambda: sooner("brace"), lambda: t_cast("on_block", "pulverize", 25)))
    go("Cultist", corruption=(lambda: dmg("obliteration_beam", "eldritch_devastation"), lambda: free("horrorbolt", "eldritch_devastation", 30)), dreadnought=(lambda: dmg("dreadfall_tank", "twilight_shieldtoss"), lambda: t_reset("on_block", "dreadnought_shield", 15)),
       godblade=(lambda: dmg("blade_of_the_empire", "entropic_strike"), lambda: free("netherstrike", "entropic_strike", 50)), heretic=(lambda: dmg("eldritch_shock"), lambda: mends("malevolence", 40)))
    go("Starcaller", moon_guard=(lambda: sooner("moonlit_bulwark", 2), lambda: t_cast("on_dodge", "celestial_strike", 25)), moon_priest=(lambda: heals("moonwell_splash", "moonflow"), lambda: h_splash("hand_of_elune", 35)),
       sentinel=(lambda: dmg("starfire_shot", "trueshot"), lambda: reset("moon_arrow", "trueshot", 30)), warden=(lambda: dmg("astral_blade", "wardens_blade"), lambda: free("umbral_blade", "starsunder", 100, 50)))
    go("Sun Cleric", blessings=(lambda: heals("shine", "daybreak"), lambda: h_reset("shine", "daybreak", 25)), piety=(lambda: dmg("radiant_flame", "rapture"), lambda: reset("radiant_flame", "dawnsear", 50)),
       valkyrie=(lambda: dmg("glorious_execution", "hammer_of_kings"), lambda: free("justice", "glorious_execution", 50)), seraphim=(lambda: dmg("gavel_of_light"), lambda: t_reset("on_block", "gavel_of_light", 20)))
    go("Primalist", geomancy=(lambda: dmg("seismic_crash", "quake"), lambda: free("stoneshard", "quake", 35)), wildwalker=(lambda: dmg("raptor_talons", "primal_shred"), lambda: reset("rylaks_bite", "raptor_talons", 40)),
       grovekeeper=(lambda: longer("sacred_grove", "grove_tender"), lambda: mends("rylaks_bite", 40)), mountain_king=(lambda: sooner("rock_barrier"), lambda: t_free("on_dodge", "totemic_smash", 30, 30)))
    go("Shaman", elemental=(lambda: dmg("lightning_bolt", "chain_lightning"), lambda: free("lava_burst", "chain_lightning", 60)), enhancement=(lambda: dmg("lava_lash", "earth_shock"), lambda: reset("lava_lash", "stormstrike", 50)),
       restoration=(lambda: heals("chain_heal", "healing_wave", pct=15), lambda: h_reset("chain_heal", "riptide", 30)), enhancement_tank=(lambda: dmg("stormstrike", "earth_shock"), lambda: t_reset("on_avoid", "stormstrike", 20)))
    go("Hunter", hunter=(lambda: dmg("steady_shot", "chimera_shot"), lambda: also("aimed_shot", "arcane_shot", 50)))
    go("Witch Hunter", black_knight=(lambda: dmg("dawn_blade", "guard_strike"), lambda: t_cast("on_parry", "pommel_smash", 35)), ranged=(lambda: dmg("darkslayer", "damnation"), lambda: free("shadowblast", "damnation", 35)),
       inquisition=(lambda: dmg("fiery_judgement", "torchlight"), lambda: free("fiery_judgement", "purifiers_edge", 60)))
    go("Tinker", demolition=(lambda: dmg("rocket_launcher", "blasting_charge"), lambda: free("sticky_bomb", "blasting_charge", 60, 50)), invention=(lambda: heals("repair_shot", "my_greatest_invention"), lambda: h_reset("emergency_heal", "my_greatest_invention", 25)),
       mechanics=(lambda: dmg("mechsuit_combustion", "curb_stomp"), lambda: reset("mechsuit_laser_beam", "curb_stomp", 50)))
    go("Venomancer", fortitude=(lambda: sooner("harden"), lambda: t_reset("on_damage_taken", "carapace_crash", 12)), stalking=(lambda: dmg("venom_fang", "nerubian_sting"), lambda: free("widowmaker", "nerubian_sting", 50)),
       venom=(lambda: dmg("spore", "mycosis"), lambda: tick_free("mycosis", "facemelter", 20, 50)), vizier=(lambda: heals("alkahest", "mending_mist"), lambda: h_reset("green_salve", "alkahest", 20)))
    go("Reaper", harvest_soul=(lambda: dmg("wraithblade", "slaughter"), lambda: free("wraithblade", "slaughter", 100, 40)), domination=(lambda: dmg("soulslam", "dreadwake"), lambda: t_reset("on_parry", "soulslam", 30)))
    go("Rogue", rogue=(lambda: dmg("sinister_strike", "backstab", "mutilate", pct=12), lambda: sure(["sinister_strike", "backstab", "mutilate"], "eviscerate", 20)))
    go("Druid", balance=(lambda: dmg("wrath", "starfall"), lambda: free("starfire", "wrath", 60, 50)), cat=(lambda: dmg("ferocious_bite", "rake"), lambda: also("shred", "claw", 30)), tank=(lambda: sooner("barkskin", 2), lambda: t_free("on_dodge", "maul", 35, 30)),
       restoration=(lambda: heals("regrowth", "swiftmend"), lambda: h_reset("rejuvenation", "swiftmend", 25)))
    go("Barbarian", ancestry_brutality=(lambda: dmg("killing_spree", "crush"), lambda: free("smash", "barbaric_whirl", 30)), headhunting=(lambda: dmg("headhunters_spear", "impaling_spear"), lambda: reset("javelin_toss", "headhunters_spear", 60)))
    go("Witch Doctor", brewing=(lambda: heals("splash_potion", "loas_brew"), lambda: h_reset("loas_brew", "potion_toss", 25)), voodoo=(lambda: dmg("shadowflare", "bad_juju"), lambda: free("hexfire", "malefic_wrath", 70, 50)),
       shadowhunting=(lambda: dmg("spirit_glaive", "spirit_eclipse"), lambda: reset("malefic_arrow", "spirit_glaive", 40)))
    go("Felsworn", infernal=(lambda: dmg("ruin", "felwrath"), lambda: free("fel_fireball", "ruin", 35)), slayer=(lambda: dmg("annihilan_strike", "azzinoths_assault"), lambda: free("chaos_rush", "annihilan_strike", 40)),
       tyrant=(lambda: dmg("carve", "tyrants_gaze"), lambda: t_reset("on_avoid", "demonic_will", 12)))
    go("Templar", crusader_zealot=(lambda: dmg("holy_cleave", "sacred_swing"), lambda: reset("vindication", "righteous_lunge", 60)), oathkeeper=(lambda: dmg("sacred_swing", "titanstrike"), lambda: t_reset("on_dodge", "titanstrike", 25)))
    go("Bloodmage", accursed=(lambda: dmg("ravenous_strike", "crimson_maw"), lambda: free("veinburst", "crimson_maw", 40)), eternal=(lambda: dmg("claw_sweep", "rotclaw"), lambda: t_free("on_avoid", "claw_sweep", 35, 40)),
       sanguine=(lambda: dmg("keleseths_calamity", "scarlet_delirium"), lambda: reset("bloodbolt", "keleseths_calamity", 35)), fleshweaver=(lambda: heals("dark_liturgy", "sanguine_mend"), lambda: mends("heartbreak", 40)))
    go("Ranger", archery=(lambda: dmg("deadshot", "quick_shot"), lambda: free("skullpiercer", "deadshot", 60)), farstrider=(lambda: dmg("woodland_arrow", "emerald_arrow"), lambda: also("emerald_arrow", "quick_shot", 60)),
       brigand=(lambda: dmg("flank", "assault"), lambda: free("ravage", "assault", 60)))
    go("Runemaster", melee=(lambda: dmg("fist_of_the_ancients", "fire_blade", "frost_blade", pct=15), lambda: reset("runeblade", "fist_of_the_ancients", 40)), glyphic=(lambda: dmg("glyphic_ruin", "runic_obliteration"), lambda: free("glyphic_ruin", "runic_obliteration", 70)))
    go("Priest", holy_disc=(lambda: heals("greater_heal", "flash_heal", pct=15), lambda: h_reset("flash_heal", "power_word_shield", 25)), shadow=(lambda: dmg("mind_flay", "shadow_word_pain"), lambda: free("mind_blast", "mind_flay", 70, 50)))
    go("Mage", damage=(lambda: sharp("arcane_missiles", "fireball", "frostbolt", pct=8), lambda: also(["arcane_missiles", "fireball", "frostbolt"], "fire_blast", 20)), cryotherapist=(lambda: dmg("frostbolt", "ice_lance", pct=15), lambda: mends("ice_lance", 45)))
    go("Warlock", warlock=(lambda: dmg("shadow_bolt", "searing_pain"), lambda: tick_free(["corruption", "immolate"], "shadow_bolt", 12, 50)))
    go("Necromancer", necromancer=(lambda: dmg("crypt_swarm", "lichfrost"), lambda: free(["crypt_swarm", "lichfrost"], "ice_barrage", 30, 50)))
    go("Pyromancer", damage=(lambda: dmg("explode", "destroyers_maw"), lambda: free("lava_shard", "destroyers_maw", 50)), flameweaving=(lambda: longer("phoenix_egg"), lambda: h_splash("kindle", 35)))
    go("Chronomancer", damage=(lambda: dmg("discordance", "decomposition"), lambda: reset(["wand_of_time", "anomaly_spike"], "discordance", 40)), time=(lambda: heals("epoch", "correct_the_mistake"), lambda: h_reset("epoch", "correct_the_mistake", 35)))
    go("Stormbringer", stormbringer=(lambda: dmg("electrocute", "torrential_wrath"), lambda: free("electrocute", "torrential_wrath", 50)))
    go("Legionnaire", requital=(lambda: dmg("shield_rap", "edge_of_the_shield"), lambda: t_free("on_block", "borrowed_blow", 35, 40)), ravager=(lambda: dmg("executioners_fall", "break_their_guard"), lambda: reset("stave_in", "break_their_guard", 40)),
       cataclysm=(lambda: dmg("cinderfall", "chain_discharge"), lambda: reset("force_bolt", "drop_the_sky", 15)))
    go("Tideweaver", abyss=(lambda: dmg("hadal_collapse", "fathom_spike"), lambda: reset("fathom_pressure", "hadal_collapse", 30)), tempest=(lambda: dmg("rogue_wave", "crosscurrent"), lambda: free("salt_spray", "rogue_wave", 30)),
       wellspring=(lambda: heals("mending_current", "still_pool"), lambda: h_reset("still_pool", "spring_tide", 25)), leviathan=(lambda: dmg("fluke_sweep", "brine_tremor"), lambda: t_reset("on_avoid", "barnacle_skin", 20)))
    return out


#: each T2 raid's bosses who carry a token: boss -> the slot. The large raid has four of them, as the Fallen Bluff has three
CARRY = {"The Heart of Himmelhval": "hands", "Himmelhval, the Broken Chain": "shoulder", "Uthgar, King of the Deep": "feet", "Thorkel, the Winter King": "legs", "Vardulf Chainbearer": "chest", "The Oath of Eighteen": "head"}
_SLOT = {"head": "Helm", "shoulder": "Shoulder", "chest": "Chest", "hands": "Hand", "legs": "Leg", "feet": "Boot"}
_SAY = {"head": "helm", "shoulder": "shoulders", "chest": "chestpiece", "hands": "gloves", "legs": "leggings", "feet": "boots"}


def _role(t1, key):
    v = t1["variants"][key]
    if v.get("role"):
        return v["role"]
    p = v["profile"]
    return "tank" if p.startswith("tank") else "healer" if p.startswith("healer") else "damage"


def main():
    doc = json.loads(OUT.read_text(encoding="utf-8"))
    sets, mine = doc["sets"], bonuses()
    from entities.item_budget import gear_level
    ratio = lambda a, b: gear_level(b, "epic") / gear_level(a, "epic")          # noqa: E731  (world/raid_tiers.grow)
    made, versions = {}, 0
    for cls, (name, word, _hue, _sat) in SETS.items():
        slug = cls.lower().replace(" ", "_")
        t1 = sets[f"t1_{slug}"]
        if set(mine[cls]) != set(t1["variants"]):
            raise SystemExit(f"{cls}: T1 has {sorted(t1['variants'])} and this has {sorted(mine[cls])}")
        first = next(iter(t1["variants"].values()))["pieces"]["head"]["name"]
        old = next(w for n in range(len(first.split()), 0, -1) for w in [" ".join(first.split()[:n])] if all(p["name"].startswith(w + " ") for v in t1["variants"].values() for p in v["pieces"].values()))
        out = {"name": name, "class": cls, "tier": "T2", "rarity": "epic", "armor_type": t1["armor_type"], "slots": {}, "variants": {}}
        for s in SLOTS:
            out["slots"][s] = {**t1["slots"][s], "item_level": ITEM_LEVEL, "armor": round(t1["slots"][s]["armor"] * ratio(t1["slots"][s]["item_level"], ITEM_LEVEL))}
        for key, v in t1["variants"].items():
            four, six = mine[cls][key]
            had = {v["bonuses"]["4"]["text"], v["bonuses"]["6"]["text"]}
            if four["text"] in had or six["text"] in had:
                raise SystemExit(f"{cls} {key}: that's what its T1 does")
            pieces = copy.deepcopy(v["pieces"])
            for s, p in pieces.items():
                k = ratio(t1["slots"][s]["item_level"], ITEM_LEVEL)
                p["name"] = word + p["name"][len(old):]
                whole = round(sum(p["primary_stats"].values()) * k)                    # every version's worth the same (tools/qa_gear_sets.py)
                p["primary_stats"] = {a: max(1, round(n * k)) for a, n in p["primary_stats"].items()}
                top = max(p["primary_stats"], key=p["primary_stats"].get)
                p["primary_stats"][top] += whole - sum(p["primary_stats"].values())
                p["secondary_stats"] = {a: max(1, round(n * k)) for a, n in p["secondary_stats"].items()}
            role = _role(t1, key)
            out["variants"][key] = {"label": v["label"], "profile": v["profile"], "role": role, "pieces": pieces, "bonuses": {"2": copy.deepcopy(ROLE_TWO[role]), "4": four, "6": six}}
            versions += 1
        made[f"t2_{slug}"] = out
    print(f"T2: {len(made)} sets, {versions} versions, {versions * len(SLOTS)} pieces")
    if "--dry-run" in sys.argv:
        for k, v in made.items():
            for kk, w in v["variants"].items():
                print(k, kk, w["role"], "|", w["bonuses"]["4"]["text"], "|", w["bonuses"]["6"]["text"])
        return 0
    doc["sets"] = {**{k: v for k, v in sets.items() if not k.startswith("t2_")}, **made}
    OUT.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    raw = TOKENS.read_text(encoding="utf-8")
    tk = json.loads(raw)
    types = ["plate", "mail", "leather", "cloth"]
    for s in SLOTS:
        for a in types:
            t = tk["tokens"][f"t1_token_{s}_{a}"]
            tk["tokens"][f"t2_token_{s}_{a}"] = {**t, "name": f"T2 {_SLOT[s]} Token ({a.capitalize()})", "tier": "T2", "icon_id": t["icon_id"].replace("t0_", "t2_"),
                                                 "description": f"A token. Any Artifact Keeper will trade it for the T2 set {_SAY[s]} of a class that wears {a}."}
    for b, s in CARRY.items():
        tk["bosses"][b] = {"tier": "T2", "slots": [s], "guaranteed": True, "types": types}
    TOKENS.write_text(json.dumps(tk, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
