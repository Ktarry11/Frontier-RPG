#!/usr/bin/env python3
"""The Prestige constellation: every star, where it is, what it's joined to, and what it does (docs/prestige_constellation.md).

    python3 tools/build_constellation.py            check it and count it
    python3 tools/build_constellation.py --write    data/prestige/constellation.json

The content is written by hand in tools/stars/ (specs_a, specs_b, classes, deep). This lays it out and turns the little language into effects
that the game reads and a sentence that says exactly the same thing, so the words can't disagree with the numbers.

THE LITTLE LANGUAGE, atoms joined by ";":
  d:<ability>:12     deals 12% more            h: heals 12% more         c: 12% more likely to crit     x: 12% harder crits
  k:<ability>:1      cooldown 1 turn shorter   l: lasts 1 turn longer    p: 12% stronger                $: costs 12% less   t: hits 1 more enemy
  g:<key>:<n>        a key of the talent pool, in whole percent or points (GLOBAL below has the units and the words)
  law:<name>:<n>     a rule of combat/laws.py (LAWS below has the words)
  @<when> <chance> <turns between> [ability+ability] > <what>      a thing that happens (WHEN and _what below)

THE GATES (Kyle, 25 Dec 2026: "heroic, mythic, T1, T1.5, T2....etc"; "a bit slower, but that's the idea"): 1 a heroic, 2 a mythic, 3 a raid,
4 the Fallen Bluffs, 5 and 6 raids that aren't in the game yet.
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
OUT = ROOT / "data" / "prestige" / "constellation.json"

from stars import classes, deep, specs_a, specs_b          # noqa: E402

F, P = 0.01, 1           # a fraction in the pool, or percent and points as they are
GLOBAL = {
    "strength_pct": (P, "your Strength by {n}%"), "agility_pct": (P, "your Agility by {n}%"), "intellect_pct": (P, "your Intellect by {n}%"),
    "spirit_pct": (P, "your Spirit by {n}%"), "stamina_pct": (P, "your Stamina by {n}%"), "all_stats_pct": (P, "all your stats by {n}%"),
    "max_health_pct": (F, "your maximum health by {n}%"), "max_mana_pct": (F, "your maximum mana by {n}%"),
    "physical_damage": (F, "your physical damage by {n}%"), "spell_damage": (F, "your spell damage by {n}%"), "all_damage": (F, "all damage you deal by {n}%"),
    "dot_damage": (F, "your damage over time by {n}%"), "aoe_damage": (F, "the damage of your area attacks by {n}%"),
    "crit_chance": (P, "your critical strike chance by {n}%"), "crit_damage_pct": (F, "the damage of all your critical strikes by {n}%"),
    "crit_damage_physical": (F, "the damage of your physical critical strikes by {n}%"), "crit_damage_spell": (F, "the damage of your spell critical strikes by {n}%"),
    "haste": (P, "your haste by {n}%"), "hit_rating": (P, "your chance to hit by {n}%"), "dodge": (P, "your chance to dodge by {n}%"),
    "parry": (P, "your chance to parry by {n}%"), "block": (P, "your chance to block by {n}%"), "block_value_pct": (F, "the amount you block by {n}%"),
    "armor_pct": (P, "your armor by {n}%"), "armor_penetration_pct": (P, "your armor penetration by {n}%"), "spell_penetration": (P, "your spell penetration by {n}"),
    "offhand_damage_pct": (F, "the damage of your off hand by {n}%"), "threat_generation_pct": (F, "the threat you make by {n}%"),
    "low_health_damage_pct": (F, "your damage to enemies below 35% health by {n}%"), "low_health_healing_pct": (F, "your healing on allies below 35% health by {n}%"),
    "pet_damage": (F, "the damage of your pets and summons by {n}%"), "pet_health": (F, "the health of your pets and summons by {n}%"),
    "pet_armor": (F, "the armor of your pets and summons by {n}%"), "healing_power_pct": (P, "your healing power by {n}%"),
    "stun_duration_reduction_pct": (F, None), "all_ability_cost_pct": (F, None), "heal_cost_pct": (F, None),
    "damage_taken_pct": (F, "the damage you take by {n}%"), "physical_damage_taken_pct": (F, "the physical damage you take by {n}%"),
    "magic_damage_taken_pct": (F, "the magic damage you take by {n}%"), "healing_received_pct": (F, "the healing you receive by {n}%"),
    "star_healing": (F, "your healing by {n}%"), "star_hot": (F, "your healing over time by {n}%"),
}
for _s in ("fire", "frost", "nature", "shadow", "holy", "arcane"):
    GLOBAL[f"{_s}_damage_pct"] = (F, f"your {_s.capitalize()} damage by {{n}}%")
ALIAS = {"healing_done_star": "star_healing", "hot_star": "star_hot", "healing_taken_pct": "healing_received_pct"}
LAWS = {
    "wounded_fury": "You deal up to {n}% more damage as your health falls.",
    "same_target": "Each hit in a row on the same enemy deals {n}% more, up to {n5}%. Hitting somebody else starts it again.",
    "first_strike": "Your first hit on each enemy deals {n}% more damage.",
    "hardening": "Each hit you take lowers the damage you take by {n}% until you've had your next turn, up to {n5}%.",
    "every_third": "Every third damaging or healing ability you use is {n}% stronger.",
    "every_fourth": "Every fourth damaging or healing ability you use is {n}% stronger.",
    "fourth_free": "Every fourth ability you use costs nothing.",
    "death_save": "Once a fight, a blow that would kill you leaves you alive and heals you for {n}% of your maximum health.",
    "rested": "You deal {n}% more damage while you're above 70% health.",
    "overheal_shield": "{n}% of your healing past full health becomes a shield on whoever you healed for 4 turns, up to 30% of their maximum health.",
    "afflicted": "You deal {n}% more damage to enemies that are suffering from one of your damage over time effects.",
    "blood_price": "Your abilities cost {n}% less, and each one that costs anything takes 2% of your maximum health.",
    "reaping": "Each enemy that dies in a fight raises your damage by {n}% until the fight ends, up to {n4}%.",
    "alone": "You deal {n}% more damage while you have no pets or summons out.",
    "relentless": "Each turn in a row that you use a damaging ability raises your damage by {n}%, up to {n5}%. A turn without one starts it again.",
    "fresh": "You take {n}% less damage while you're above 80% health.",
    "no_crit": "Your damage can't critically strike. You deal {n}% more damage.",
    "heal_no_crit": "Your heals can't critically heal. You heal for {n}% more.",
    "first_cc": "The first stun, fear, silence or root in each fight does nothing to you.",
    "single_worse": "Your attacks on a single enemy deal {n}% less damage.",
    "single_better": "Your attacks on a single enemy deal {n}% more damage.",
    "triage": "You heal allies below 35% health for {n}% more.",
    "healthy_less": "You heal allies above 75% health for {n}% less.",
    "kill_heal": "Killing an enemy heals you for {n}% of your maximum health.",
}
WHEN = {"hit": ("on_damage_cast", "Your damaging abilities"), "crit": ("on_crit", "Your critical strikes"), "heal": ("on_heal_cast", "Your heals"),
        "healcrit": ("on_heal_cast", "Your critical heals"), "swing": ("on_weapon_swing", "Your weapon swings"), "hurt": ("on_damage_taken", "Hits that you take"),
        "block": ("on_block", "Your blocks"), "avoid": ("on_avoid", "Your dodges and parries"), "kill": ("on_kill", "Your kills")}
BUFFS = {"dmg": ("damage_dealt_pct", "your damage"), "haste": ("haste", "your haste"), "crit": ("crit_chance", "your critical strike chance"),
         "dodge": ("dodge", "your chance to dodge"), "taken": ("damage_taken_pct", "the damage you take")}
FOES = {"taken": ("damage_taken_pct", "the damage they take"), "dealt": ("damage_dealt_pct", "the damage they deal"), "haste": ("haste", "their haste")}
SMALL_COST, COST = 1, {"small": 1, "notable": 3, "road": 3, "choice": 5, "great": 8, "belt": 1, "corridor": 3, "crossing": 6, "comet": 5,
                       "keystone": 8, "deep": 2, "herald": 6, "legend": 12, "centre": 20}


def slug(c):
    return c.lower().replace(" ", "_")


def _abilities():
    out = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("ability_id"):
                out[o["ability_id"]] = o
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    for f in (ROOT / "data" / "abilities").glob("*.json"):
        walk(json.loads(f.read_text(encoding="utf-8")))
    return out


AB, PROBLEMS = _abilities(), []


def bad(what):
    PROBLEMS.append(what)


def _and(names):
    names = list(names)
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _turns(n):
    return f"{n} turn" + ("" if n == 1 else "s")


def _num(s):
    return float(s) if "." in s else int(s)


def parse(payload, prefix, name, where):
    """(effects, procs, text) of one star's payload. `prefix`: the class, for its abilities' ids."""
    eff, procs, said, order = {}, [], [], {}

    def ab(short):
        for i in (f"{prefix}_{short}", short):
            if i in AB:
                return i
        bad(f"{where} '{name}': no ability called {prefix}_{short}")
        return f"{prefix}_{short}"
    lines = []                                                  # (kind, n) -> the abilities it's for, so two of a kind share a sentence
    for atom in [a.strip() for a in payload.split(";") if a.strip()]:
        if atom[0] == "@":
            head, what = [x.strip() for x in atom[1:].split(">", 1)]
            bits = head.split()
            when, chance, icd = bits[0], int(bits[1]), int(bits[2])
            only = [ab(x) for x in bits[3].split("+")] if len(bits) > 3 else []
            procs.append(_proc(when, chance, icd, only, what, name, ab, where))
            lines.append(("proc", procs[-1]["describe"]))
            continue
        kind, key, n = atom.split(":")
        n = _num(n)
        if kind == "g":
            key = ALIAS.get(key, key)
            if key not in GLOBAL:
                bad(f"{where} '{name}': no key {key}")
                continue
            unit, words = GLOBAL[key]
            eff[key] = round(eff.get(key, 0) + n * unit, 4)
            if key == "all_ability_cost_pct":
                lines.append(("say", f"Your abilities cost {abs(n)}% {'less' if n > 0 else 'more'}."))
            elif key == "heal_cost_pct":
                lines.append(("say", f"Your healing spells cost {n}% less."))
            elif key == "stun_duration_reduction_pct":
                lines.append(("say", f"Stuns on you are {n}% shorter."))
            else:
                lines.append(("up" if n > 0 else "down", words.format(n=abs(n))))
        elif kind == "law":
            if key not in LAWS:
                bad(f"{where} '{name}': no law {key}")
                continue
            eff[f"law_{key}"] = n
            lines.append(("say", LAWS[key].format(n=n, n4=n * 4, n5=n * 5)))
        else:
            i = ab(key)
            a = AB.get(i, {})
            suffix, val = {"d": ("damage", n * F), "h": ("healing", n * F), "c": ("crit", n), "x": ("crit_damage", n * F), "k": ("cooldown", n), "l": ("duration", n),
                           "p": ("potency", n * F), "$": ("cost_pct", n * F), "t": ("extra_targets", n)}[kind]
            _sane(kind, n, i, a, name, where)
            k = f"ability_{i}_{suffix}"
            eff[k] = round(eff.get(k, 0) + val, 4)
            lines.append((kind + str(n), a.get("name", i)))
    # say it: same kind together
    for kind, what in lines:
        order.setdefault(kind, []).append(what)
    for kind, whats in order.items():
        if kind in ("say", "proc"):
            said += whats
        elif kind in ("up", "down"):
            said.append(("Increases " if kind == "up" else "Reduces ") + _and(whats) + ".")
        else:
            k, n, them = kind[0], kind[1:], _and(whats)
            many = len(whats) > 1
            said.append({"d": f"{them} {'deal' if many else 'deals'} {n}% more damage.", "h": f"{them} {'heal' if many else 'heals'} for {n}% more.",
                         "c": f"{them} {'have' if many else 'has'} a {n}% higher critical strike chance.", "x": f"Critical strikes with {them} deal {n}% more damage.",
                         "k": f"{them} {'have' if many else 'has'} a cooldown {_turns(int(n)) if k == 'k' else n} shorter.",
                         "l": f"{them} {'last' if many else 'lasts'} {_turns(int(n)) if k == 'l' else n} longer.", "p": f"{them} {'are' if many else 'is'} {n}% stronger.",
                         "$": f"{them} {'cost' if many else 'costs'} {n}% less.", "t": f"{them} {'hit' if many else 'hits'} {n} more enemy."}[k])
    return eff, procs, " ".join(said)


HURTS = ("damage", "spell_damage", "ranged_damage", "dot", "spell_dot", "damage_and_heal", "damage_and_restore_mana")
MENDS = ("heal", "hot", "damage_and_heal")


def _sane(kind, n, i, a, name, where):
    """The kinds of thing that would do nothing: a cooldown that isn't there, a heal that doesn't heal."""
    t, cd = a.get("effect_type"), a.get("cooldown") or 0
    if kind == "k" and cd - n < 1:
        bad(f"{where} '{name}': {i}'s cooldown is {cd}, so {n} off it leaves nothing")
    if kind == "d" and t not in HURTS:
        bad(f"{where} '{name}': {i} is a {t}, and it doesn't deal damage")
    if kind == "h" and t not in MENDS:
        bad(f"{where} '{name}': {i} is a {t}, and it doesn't heal")
    if kind in ("c", "x") and t not in HURTS + MENDS:
        bad(f"{where} '{name}': {i} is a {t}, and it can't crit")
    if kind in ("c",) and t in ("dot", "spell_dot", "hot"):
        bad(f"{where} '{name}': {i} is a {t}, and those don't crit")
    if kind == "p" and t not in ("buff", "debuff"):
        bad(f"{where} '{name}': {i} is a {t}, and potency's for buffs")
    if kind == "l" and t not in ("buff", "debuff", "dot", "spell_dot", "hot", "shapeshift"):
        bad(f"{where} '{name}': {i} is a {t}, and it doesn't last")
    if kind == "t" and a.get("target_type") != "enemy_aoe":
        bad(f"{where} '{name}': {i} hits one enemy")


def _proc(when, chance, icd, only, what, name, ab, where):
    trig, who = WHEN[when]
    p = {"trigger": trig, "chance": chance, "icd": icd, "power": "none"}
    if when == "healcrit":
        p["crit_only"] = True
    if only:
        p["ability_filter"] = only
        verb = {"crit": "Critical strikes with ", "heal": "Healing with "}.get(when, "")
        who = verb + _and(AB.get(i, {}).get("name", i) for i in only)
    b = what.split()
    k = b[0]
    of = {"heal": "the healing", "healcrit": "the healing", "hurt": "the damage"}.get(when, "the damage dealt")
    eid = "star_" + re.sub(r"\W+", "_", name.lower()).strip("_")
    if k == "buff":
        key, words = BUFFS[b[1]]
        n, t = int(b[2]), int(b[3])
        p["apply_effect"] = {"effect_id": eid, "name": name, "effect_type": "buff", "duration": t, "on_target": False,
                             "stat_mods": {"crit_chance_physical": n, "crit_chance_spell": n} if b[1] == "crit" else {key: n / 100 if key == "damage_taken_pct" else n}}
        does = f"{'raise' if n > 0 else 'lower'} {words} by {abs(n)}% for {_turns(t)}"
    elif k == "foe":
        key, words = FOES[b[1]]
        n, t = int(b[2]), int(b[3])
        p["apply_effect"] = {"effect_id": eid, "name": name, "effect_type": "debuff", "duration": t, "on_target": True, "stat_mods": {key: n / 100 if key == "damage_taken_pct" else n}}   # (that one's read as a fraction)
        does = f"{'raise' if n > 0 else 'lower'} {words} by {abs(n)}% for {_turns(t)}"
    elif k == "res":
        if b[2].endswith("%"):
            p["grant_resource"] = {"resource": b[1], "pct_max": int(b[2][:-1]) / 100}
            does = f"give you {b[2]} of your {b[1]}"
        else:
            p["grant_resource"] = {"resource": b[1], "amount": int(b[2])}
            does = f"give you {b[2]} {b[1].replace('_', ' ').title()}"
    elif k == "reset":
        ids = [ab(x) for x in b[1].split("+")]
        p["reset_cooldown"] = ids
        does = f"make {_and(AB.get(i, {}).get('name', i) for i in ids)} ready again"
    elif k == "turn":
        n = int(b[2])
        if b[1] == "all":
            p["reset_cooldown"] = {"all": True, "turns": n}
            does = f"take {_turns(n)} off all your cooldowns"
        else:
            ids = [ab(x) for x in b[1].split("+")]
            p["reset_cooldown"] = {"abilities": ids, "turns": n}
            does = f"take {_turns(n)} off the cooldown of {_and(AB.get(i, {}).get('name', i) for i in ids)}"
    elif k == "leech":
        p["leech_pct"] = int(b[1]) / 100
        does = f"heal you for {b[1]}% of {of}"
    elif k == "smart":
        p["leech_pct"] = {"pct": int(b[1]) / 100, "smart": True}
        does = f"heal the most hurt person in your party for {b[1]}% of {of}"
    elif k == "splash":
        p["splash_damage"] = {"pct": int(b[1]) / 100, "max_targets": 3, "school": "same"}
        does = f"deal {b[1]}% of the damage to up to 3 other enemies"
    elif k == "spread":
        p["splash_heal"] = {"pct": int(b[1]) / 100, "max_targets": 3, "lowest": True}
        does = f"heal up to 3 other allies for {b[1]}% of the healing"
    elif k == "shield":
        p["shield_pct"] = {"pct": int(b[1]) / 100, "duration": 3, "effect_id": eid, "name": name}
        does = f"shield you for {b[1]}% of {of}"
    elif k == "ward":
        p["apply_effect"] = {"effect_id": eid, "name": name, "effect_type": "buff", "duration": 3, "on_target": False, "stat_mods": {}, "absorb_pct_max_health": int(b[1]) / 100}
        does = f"shield you for {b[1]}% of your maximum health for 3 turns"
    elif k == "bonus":
        p["bonus_pct"] = int(b[1]) / 100
        does = f"hit again for {b[1]}% of the damage"
    elif k.startswith("bonus"):
        p["damage_flat"], p["school"] = int(b[1]), k[5:]
        does = f"burn whoever hit you for {b[1]} {k[5:].capitalize()} damage" if p["school"] == "fire" else f"strike back for {b[1]} {k[5:].capitalize()} damage"
    elif k == "extra":
        p["extra_attack"] = True
        does = "give you an extra attack"
    else:
        bad(f"{where} '{name}': what's '{what}'?")
        does = "?"
    p["describe"] = f"{who} {'have a ' + str(chance) + '% chance to ' if chance < 100 else ''}{does}." + (f" (Once every {'turn' if icd == 1 else f'{icd} turns'}.)" if icd else "")
    return p


# ------------------------------------------------------------------------------------------------ the sky
NODES, LINKS = {}, set()
RC = 5300.0                    # where the pictures' centres are
UNIT, STEP = 27.0, 72.0
RJ, RROAD, RBELT, RWHEEL, RCROSS, RKEY = 4290.0, 4160.0, 3650.0, 3060.0, 2700.0, 2100.0


def polar(r, a):
    return r * math.sin(a), -r * math.cos(a)


def frame(a, v, u):
    """A point `u` out from the picture's centre and `v` round, for the class at angle a."""
    cx, cy = polar(RC, a)
    return cx + v * math.cos(a) + u * math.sin(a), cy + v * math.sin(a) - u * math.cos(a)


def star(sid, xy, kind, gate, region, **kw):
    if sid in NODES:
        bad(f"two stars called {sid}")
    NODES[sid] = {"id": sid, "x": round(xy[0]), "y": round(xy[1]), "kind": kind, "gate": gate, "region": region, "cost": COST[kind], **kw}
    return sid


def link(a, b, **kw):
    if a != b:
        LINKS.add((min(a, b), max(a, b)))


def give(sid, name, payload, prefix, where):
    e, p, t = parse(payload, prefix, name, where)
    NODES[sid].update(name=name, text=t, **({"effects": e} if e else {}), **({"procs": p} if p else {}))


def options(sid, opts, prefix, where, name=None):
    out = []
    for n, pay in opts:
        e, p, t = parse(pay, prefix, n, where)
        out.append({"name": n, "text": t, **({"effects": e} if e else {}), **({"procs": p} if p else {})})
    NODES[sid].update(name=name or " or ".join(n for n, _ in opts), text="Pick one.", options=out)


class Pool:
    """Small stars, handed out so that no two in a row are the same and every spec gets an even mix."""

    def __init__(self, atoms):
        self.atoms, self.i = list(dict.fromkeys(atoms)), 0

    def next(self):
        self.i += 1
        return self.atoms[(self.i * 5 + self.i // len(self.atoms)) % len(self.atoms)] if len(self.atoms) % 5 else self.atoms[(self.i * 3) % len(self.atoms)]


def small(sid, xy, gate, region, pool, kind="small"):
    star(sid, xy, kind, gate, region)
    pay = pool.next()
    give(sid, deep.SMALL_NAMES[pay.split(":")[1]], pay, "", sid)
    return sid


def road(tag, a, b, gate, region, pool, step=STEP, kind="small", via=None, join=None):
    """Small stars from star a to star b. `via`: a function 0..1 -> (x, y) when it isn't straight. Returns them in order."""
    ax, ay, bx, by = NODES[a]["x"], NODES[a]["y"], NODES[b]["x"], NODES[b]["y"]
    via = via or (lambda t: (ax + (bx - ax) * t, ay + (by - ay) * t))
    pts = [via(i / 40) for i in range(41)]
    n = max(1, round(sum(math.dist(p, q) for p, q in zip(pts, pts[1:])) / step))
    last, out = a, []
    for i in range(1, n):
        here = near(via(i / n), join) if join else None         # where two lines of a picture cross, they share a star
        s = here if here and math.dist(via(i / n), (NODES[here]["x"], NODES[here]["y"])) < 40 else small(f"{tag}{i}", via(i / n), gate, region, pool, kind)
        link(last, s)
        out.append(s)
        last = s
    link(last, b)
    return out


def arc(r, a0, a1):
    return lambda t: polar(r, a0 + (a1 - a0) * t)


def wheel(tag, at, gate, region, pool, n=8, r=76, turn=0.0, kind="small"):
    """n small stars in a ring round a middle (made by the caller as tag + 'c')."""
    ring = []
    for i in range(n):
        a = turn + 2 * math.pi * i / n
        ring.append(small(f"{tag}{i}", (at[0] + r * math.sin(a), at[1] - r * math.cos(a)), gate, region, pool, kind))
    for i in range(n):
        link(ring[i], ring[(i + 1) % n])
    return ring


def near(xy, ids):
    return min(ids, key=lambda i: math.dist(xy, (NODES[i]["x"], NODES[i]["y"])))


def spec_pool(spec):
    from world.spec_gear_needs import SPEC_GEAR
    _a, template, role = SPEC_GEAR[spec][:3]
    if role == "tank":
        extra = [x for x in deep.SMALL[template][:2]]
        return deep.SMALL["tank"] + extra
    if role == "healer":
        return deep.SMALL["healer"]
    if "tank" in role or "healer" in role:                       # does both jobs
        return deep.SMALL[template] + deep.SMALL["tank" if "tank" in role else "healer"][:3]
    return deep.SMALL[template]


def _points(line):
    return [tuple(float(v) for v in p.split(",")) for p in line.split()]


def build_class(k, c, specs):
    n = len(classes.RING)
    a, cls, pre = 2 * math.pi * k / n, c["cls"], slug(c["cls"])
    mine = [s for s in specs if s.startswith(pre + "_") and s[len(pre) + 1:].count("_") <= 1 and _owner(s) == pre]
    pool = Pool([x for s in mine for x in spec_pool(s)[:4]])
    place = {}

    def at(p):
        return frame(a, p[0] * UNIT, p[1] * UNIT)
    key = {tuple(_points(c["start"])[0]): "start", tuple(_points(c["star"])[0]): "star", tuple(_points(c["key"])[0]): "great"}
    count = [0]

    def corner(p):
        if p in place:
            return place[p]
        what = key.get(p)
        if what == "start":
            sid = star(f"{pre}.start", at(p), "small", 1, cls, name=cls, text=f"Where a {cls} begins. It costs nothing.", start=True)
            NODES[sid]["cost"] = 0
        elif what == "star":
            sid = star(f"{pre}.star", at(p), "notable", 1, cls)
            give(sid, c["notable"][0], c["notable"][1], pre, cls)
        elif what == "great":
            sid = star(f"{pre}.great", at(p), "great", 3, cls)
            options(sid, c["great"], pre, cls)
        else:
            count[0] += 1
            sid = small(f"{pre}.p{count[0]}", at(p), 1, cls, pool)
        place[p] = sid
        return sid
    lines = [_points(x) for x in c["shape"] + c.get("extra", [])]
    corners = {p for ln in lines for p in ln} | set(key)
    seg = 0
    for ln in lines:
        for p, q in zip(ln, ln[1:]):
            # a line that runs through another line's corner meets it there
            mid = sorted((r for r in corners if r not in (p, q) and _on(p, q, r)), key=lambda r: math.dist(p, r))
            for u, v in zip([p, *mid], [*mid, q]):
                A, B = corner(u), corner(v)
                if (min(A, B), max(A, B)) in LINKS or any(f"{pre}.l{i}_1" in NODES and _same(pre, i, A, B) for i in range(1, seg + 1)):
                    continue
                seg += 1
                made = road(f"{pre}.l{seg}_", A, B, 1, cls, pool, join=[i for i in NODES if i.startswith(pre + ".")])
                SEGS[(pre, seg)] = {A, B}
                del made
    for want in key:
        if want not in place:
            bad(f"{cls}: {key[want]} at {want} isn't on the picture")
    # the specs, in a fan below where you begin
    m = len(mine)
    wide = {3: 300, 4: 262}[m]
    start = f"{pre}.start"
    J = star(f"{pre}.gate", frame(a, 0, RJ - RC), "small", 2, cls)
    give(J, "The Way Out", "g:max_health_pct:2", pre, cls)
    for i, s in enumerate(mine):
        v = (i - (m - 1) / 2) * wide
        n1, n2, oa, ob = SPECS[s]
        sp, tag = Pool(spec_pool(s)), f"{pre}.{s[len(pre) + 1:]}"
        ca, cb = frame(a, v, -500), frame(a, v, -800)
        A = wheel(tag + ".a", ca, 1, cls, sp, turn=a)
        mid = star(tag + ".n1", ca, "notable", 1, cls, spec=s)
        give(mid, *n1, pre, s)
        link(mid, A[0]), link(mid, A[4])
        road(tag + ".r", start, A[0], 1, cls, sp)
        two = star(tag + ".n2", frame(a, v, -650), "notable", 1, cls, spec=s)
        give(two, *n2, pre, s)
        link(A[4], two)
        B = wheel(tag + ".b", cb, 2, cls, sp, turn=a)
        link(two, B[0])
        ch = star(tag + ".c", cb, "choice", 2, cls, spec=s)
        options(ch, [oa, ob], pre, s)
        link(ch, B[2]), link(ch, B[6])
        road(tag + ".o", B[4], J, 2, cls, sp)
    return a


SEGS, SPECS = {}, {}


def _same(pre, i, A, B):
    return SEGS.get((pre, i)) == {A, B}


def _on(p, q, r):
    d = math.dist(p, q)
    return d > 0 and abs(math.dist(p, r) + math.dist(r, q) - d) < 0.02


def _owner(spec):
    best = ""
    for c in classes.RING:
        s = slug(c["cls"])
        if spec.startswith(s + "_") and len(s) > len(best):
            best = s
    return best


def build():
    SPECS.update(specs_a.S), SPECS.update(specs_b.S)
    from world.spec_gear_needs import SPEC_GEAR
    order = [s for s in SPEC_GEAR if s in SPECS or s != "_unassigned"]
    for s in order:
        if s != "_unassigned" and s not in SPECS:
            bad(f"nothing written for {s}")
    for s in SPECS:
        if s not in SPEC_GEAR:
            bad(f"no spec called {s}")
    n = len(classes.RING)
    ang = {}
    for k, c in enumerate(classes.RING):
        ang[c["cls"]] = build_class(k, c, [s for s in order if s in SPECS])
    # the roads between neighbours, with a star in the middle that belongs to both
    for k, c in enumerate(classes.RING):
        d = classes.RING[(k + 1) % n]
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        A, B = f"{slug(c['cls'])}.gate", f"{slug(d['cls'])}.gate"
        mid = star(f"road.{slug(c['cls'])}", polar(RROAD, (a0 + a1) / 2), "road", 2, f"{c['cls']} and {d['cls']}")
        give(mid, *c["road"], slug(c["cls"]), "road")
        pool = Pool(["g:max_health_pct:1", "g:stamina_pct:1", "g:haste:1", "g:all_stats_pct:1", "g:healing_taken_pct:1", "g:threat_generation_pct:3"])
        for tag, x, y, t0, t1 in (("a", A, mid, a0, (a0 + a1) / 2), ("b", mid, B, (a0 + a1) / 2, a1)):
            rr = (lambda t, t0=t0, t1=t1, tag=tag: polar(RJ + (RROAD - RJ) * (t if tag == "a" else 1 - t), t0 + (t1 - t0) * t))
            road(f"road.{slug(c['cls'])}.{tag}", x, y, 2, NODES[mid]["region"], pool, via=rr)
    # the belt: one ring of small stars, a stretch for each corridor
    owner = {}
    for cor in deep.CORRIDORS:
        for m in cor["members"]:
            owner.setdefault(m, []).append(cor["id"])
    COR = {c["id"]: c for c in deep.CORRIDORS}
    home = {}
    for c in classes.RING:
        if c["cls"] not in owner:
            bad(f"{c['cls']} is in no corridor")
        home[c["cls"]] = owner[c["cls"]][0]
    pools = {c["id"]: Pool(c["pool"]) for c in deep.CORRIDORS}
    total = n * 10
    belt = []
    for i in range(total):
        cls = classes.RING[((i + 5) // 10) % n]["cls"]
        cor = home[cls]
        belt.append(small(f"belt.{i}", polar(RBELT, 2 * math.pi * i / total), 3, COR[cor]["name"], pools[cor], "belt"))
    for i in range(total):
        link(belt[i], belt[(i + 1) % total])
    for k, c in enumerate(classes.RING):
        road(f"{slug(c['cls'])}.down", f"{slug(c['cls'])}.gate", belt[k * 10], 3, COR[home[c["cls"]]]["name"], pools[home[c["cls"]]])
    # the corridors' own wheels, and the crossing where you pick
    keys = []
    for i, (name, pay) in enumerate(deep.KEYSTONES):
        sid = star(f"key.{i}", polar(RKEY, 2 * math.pi * i / len(deep.KEYSTONES)), "keystone", 4, "The Keystone Ring")
        give(sid, name, pay, "", "keystone")
        keys.append(sid)
    ring_pool = Pool(["g:all_stats_pct:1", "g:max_health_pct:1", "g:all_damage:1", "g:healing_done_star:1", "g:haste:1", "g:damage_taken_pct:-1", "g:crit_damage_pct:2"])
    for i, sid in enumerate(keys):
        a0, a1 = (2 * math.pi * j / len(keys) for j in (i, i + 1))
        road(f"ring.{i}_", sid, keys[(i + 1) % len(keys)], 4, "The Keystone Ring", ring_pool, via=arc(RKEY, a0, a1), step=78)
    for cor in deep.CORRIDORS:
        mem = [m for m in cor["members"] if home[m] == cor["id"]] or cor["members"]
        idx = [next(k for k, c in enumerate(classes.RING) if c["cls"] == m) for m in mem]
        idx = [i if i - idx[0] >= -1 else i + n for i in idx]
        lo, hi = 2 * math.pi * min(idx) / n, 2 * math.pi * max(idx) / n
        if min(idx) == 0 and any(c == "Tinker" for c in mem):            # the stretch that goes over the top of the ring
            lo = -2 * math.pi / n
            hi = 2 * math.pi * max(i for i in idx if i < n - 1) / n
        centre, span = (lo + hi) / 2, min(hi - lo, 0.95)
        pool, wheels = pools[cor["id"]], []
        for j, (name, pay) in enumerate(cor["wheels"]):
            aa = centre + (j - 1.5) / 3 * span * 0.92
            at, tag = polar(RWHEEL, aa), f"{cor['id']}.w{j}"
            ring = wheel(tag + "_", at, 3, cor["name"], pool, n=9, r=88, turn=aa, kind="belt")
            mid = star(tag, at, "corridor", 3, cor["name"])
            give(mid, name, pay, "", cor["name"])
            link(mid, ring[0]), link(mid, ring[4])
            b = near(polar(RBELT, aa), belt)
            road(tag + "up", b, near((NODES[b]["x"], NODES[b]["y"]), ring), 3, cor["name"], pool, kind="belt")
            wheels.append((aa, ring))
        cross = star(f"{cor['id']}.cross", polar(RCROSS, centre), "crossing", 3, cor["name"])
        options(cross, cor["choice"], "", cor["name"])
        for j, (aa, ring) in enumerate(wheels):
            here = near(polar(RCROSS, aa), ring)
            road(f"{cor['id']}.in{j}_", here, cross, 3, cor["name"], pool, kind="belt")
        road(f"{cor['id']}.deep", cross, near(polar(RKEY, centre), keys), 4, "The Keystone Ring", ring_pool)
        for j in (0, 3):
            aa, ring = wheels[j]
            road(f"{cor['id']}.deep{j}_", near(polar(RKEY, aa), ring), near(polar(RKEY, aa), keys), 4, "The Keystone Ring", ring_pool)
    # the comets
    for i, (x, y, name, pay) in enumerate(deep.COMETS):
        ends = []
        for cls in (x, y):
            pre = slug(cls)
            at = frame(ang[cls], 118, RJ - RC - 96)
            sid = star(f"comet.{i}.{pre}", at, "comet", 4, "The Comets", comet=True)
            give(sid, name, pay, "", "comet")
            link(f"{pre}.gate", sid)
            ends.append(sid)
        link(*ends)
        NODES[ends[0]]["to"], NODES[ends[1]]["to"] = ends[1], ends[0]
    # the heart
    legends = []
    for i, d in enumerate(deep.HEART):
        aa = 2 * math.pi * (i + 0.5) / 6
        pool = Pool(d["pool"])
        rings = []
        for j, (name, pay) in enumerate(d["wheels"]):
            at, tag = polar(1290, aa + (j - 0.5) * 0.36), f"{d['id']}.w{j}"
            ring = wheel(tag + "_", at, 5, d["name"], pool, n=10, r=100, turn=aa, kind="deep")
            mid = star(tag, at, "herald", 5, d["name"])
            give(mid, name, pay, "", d["name"])
            link(mid, ring[0]), link(mid, ring[5])
            k = near(polar(RKEY, aa + (j - 0.5) * 0.5), keys)
            road(tag + "in", k, near((NODES[k]["x"], NODES[k]["y"]), ring), 5, d["name"], pool, kind="deep")
            rings.append(ring)
        L = star(f"{d['id']}.legend", polar(900, aa), "legend", 5, d["name"])
        options(L, d["legends"], "", d["name"])
        for j, ring in enumerate(rings):
            road(f"{d['id']}.to{j}_", near((NODES[L]["x"], NODES[L]["y"]), ring), L, 5, d["name"], pool, kind="deep")
        legends.append((aa, L, pool, d))
    inner = []
    cp = Pool(["g:all_stats_pct:2", "g:max_health_pct:2", "g:all_damage:2", "g:healing_done_star:2", "g:damage_taken_pct:-2"])
    for i in range(18):
        inner.append(small(f"heart.{i}", polar(360, 2 * math.pi * i / 18), 6, "The Heart", cp, "deep"))
    for i in range(18):
        link(inner[i], inner[(i + 1) % 18])
    for aa, L, pool, d in legends:
        road(f"{d['id']}.last", L, near(polar(360, aa), inner), 6, "The Heart", cp, kind="deep")
    c = star("heart.first", (0, 0), "centre", 6, "The Heart")
    give(c, *deep.CENTRE, "", "centre")
    for i in range(0, 18, 3):
        s = small(f"heart.s{i}", polar(180, 2 * math.pi * i / 18), 6, "The Heart", cp, "deep")
        link(inner[i], s), link(s, c)


def check():
    names = {}
    for s in NODES.values():
        for nm in [o["name"] for o in s.get("options", [])] or ([s["name"]] if s["kind"] not in ("small", "belt", "deep") and not s.get("comet") else []):
            names.setdefault(nm.lower(), []).append(s["id"])
        for t in [s.get("text", "")] + [o["text"] for o in s.get("options", [])]:
            if "\u2014" in t or "  " in t or "{" in t or not t:
                bad(f"{s['id']}: '{t}'")
    for nm, ids in names.items():
        if len(ids) > 1 and not all(i.endswith(".great") for i in ids):
            bad(f"{ids} are all called {nm}")
    # one piece, and nothing on top of anything else
    near_ = {}
    for a, b in LINKS:
        near_.setdefault(a, []).append(b)
        near_.setdefault(b, []).append(a)
    seen, todo = {"warrior.start"}, ["warrior.start"]
    while todo:
        for b in near_[todo.pop()]:
            if b not in seen:
                seen.add(b)
                todo.append(b)
    if len(seen) != len(NODES):
        bad(f"{len(NODES) - len(seen)} stars can't be reached: {sorted(set(NODES) - seen)[:6]}")
    grid = {}
    for s in NODES.values():
        grid.setdefault((s["x"] // 60, s["y"] // 60), []).append(s)
    close = 0
    for (gx, gy), here in grid.items():
        for s in here:
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for o in grid.get((gx + dx, gy + dy), ()):
                        if o["id"] > s["id"] and math.dist((s["x"], s["y"]), (o["x"], o["y"])) < 27:
                            close += 1
                            if close < 9:
                                bad(f"{s['id']} and {o['id']} are on top of each other")
    if close >= 9:
        bad(f"{close} pairs of stars on top of each other")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    build()
    check()
    for p in PROBLEMS[:60]:
        print("  -", p)
    kinds = {}
    for s in NODES.values():
        kinds[s["kind"]] = kinds.get(s["kind"], 0) + 1
    print(f"{len(NODES)} stars, {len(LINKS)} lines, {kinds}")
    print("by gate:", {g: sum(s["gate"] == g for s in NODES.values()) for g in range(1, 7)}, " points for all of it:", sum(s["cost"] for s in NODES.values()))
    if PROBLEMS:
        print(f"FAILED ({len(PROBLEMS)})")
        return 1
    if args.write:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        out = {"_notes": "Written by tools/build_constellation.py from tools/stars/. Read by world/constellation.py.",
               "corridors": [{k: c[k] for k in ("id", "name", "about", "members")} for c in deep.CORRIDORS], "districts": [{k: d[k] for k in ("id", "name", "about")} for d in deep.HEART],
               "ring": [c["cls"] for c in classes.RING], "stars": list(NODES.values()), "lines": sorted(LINKS)}
        OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        print("written", OUT.stat().st_size // 1024, "KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
