"""What a star's worth to somebody, and "Spend for Me" (ui/screens/constellation_screen.py): the best thing they can reach for its price, again and
again until the points run out. The numbers are in hundredths of what that person's there to do (damage, healing or staying up), roughly."""
import heapq

from world import constellation as C

SCHOOLS = ("fire", "frost", "nature", "shadow", "arcane", "holy")
#: law -> (damage, healing, staying up)
LAWS = {"wounded_fury": (.35, 0, .1), "same_target": (3.6, 0, 1.2), "first_strike": (.05, 0, .01), "afflicted": (.6, 0, .2), "every_third": (.28, .25, .1), "every_fourth": (.13, .12, .04),
        "fourth_free": (9, 14, 3), "blood_price": (.12, .2, 0), "overheal_shield": (0, .25, .05), "reaping": (.8, 0, .2), "rested": (.85, 0, .3), "relentless": (3.5, 0, 1.2),
        "hardening": (0, 0, 2.6), "death_save": (.05, .05, .25), "alone": (.9, 0, .2), "no_crit": (.35, 0, .1), "heal_no_crit": (0, .4, 0), "single_better": (.6, 0, .2),
        "single_worse": (-.6, 0, -.2), "triage": (0, .3, 0), "healthy_less": (0, -.4, 0), "kill_heal": (.1, .1, .5), "first_cc": (1, 1, 2), "fresh": (.03, .03, .12)}


def _them(c):
    """Who they are, once: (job, physical?, {main stats}, {school: share}, ability ids)."""
    from world.spec_gear_needs import SPEC_GEAR
    spec = C.spec_of(c)
    row = SPEC_GEAR.get(spec) or ("", "str_int_hybrid", "melee_dps", "")
    job = {"tank": 2, "healer": 1}.get(getattr(c, "locked_role", None) or row[2].split("/")[0], 0)
    kind = row[1]
    stats = {s for s, k in (("strength", "str"), ("agility", "agi"), ("intellect", "int")) if k in kind.split("_")} or {"intellect"}
    ids, share = set(), dict.fromkeys(SCHOOLS, 0)
    for a in c.ability_book.get_all_abilities():
        ids.add(a.ability_id)
        s = str(getattr(a, "damage_school", "") or "").lower()
        if s in share and "heal" not in str(a.effect_type) and a.effect_type != "hot":
            share[s] += 1
    n = max(1, sum(share.values()))
    phys = 1.0 if "physical" in kind else 0.5 if "hybrid" in kind else 0.0
    return job, phys, stats, {k: v / n * (1 - phys * .8) for k, v in share.items()}, ids


def worth(them, thing, own=1.0):
    """`own`: how much to make of what it does for one ability (little, on another spec's stars)."""
    job, phys, stats, school, ids = them
    d, h, t = [(1, 0, 0), (.08, 1, 0), (.35, 0, 1)][job]
    up = t or .12                                      # everybody likes staying up a bit
    x = 0.0
    for k, v in (thing.get("effects") or {}).items():
        if k.startswith("law_"):
            w = LAWS.get(k[4:], (.1, .1, .1))
            x += v * (w[0] * d + w[1] * h + w[2] * t)
        elif k.startswith("ability_"):
            body, _, what = k[8:].rpartition("_")
            if what in ("damage", "pct", "targets") and body not in ids:
                body, _, what2 = body.rpartition("_")
                what = f"{what2}_{what}"
            if body not in ids:
                continue
            x += own * {"damage": 22 * v * d, "crit_damage": 7 * v * d, "healing": 25 * v * h, "potency": 12 * v * max(h, t), "crit": .22 * v * max(d, h)}.get(what, 1.1 * max(d, h, t) if v > 0 else 0)
        elif k in ("all_damage", "all_damage_pct"):
            x += 100 * v * d
        elif k == "physical_damage":
            x += 100 * v * d * phys
        elif k == "spell_damage":
            x += 100 * v * d * (1 - phys * .9)
        elif k[:-11] in school and k.endswith("_damage_pct"):
            x += 100 * v * d * school[k[:-11]]
        elif k[:-4] in stats and k.endswith("_pct"):
            x += .75 * v * max(d, h)
        elif k == "all_stats_pct":
            x += 1.0 * v
        elif k == "haste":
            x += .9 * v * max(d, h)
        elif k in ("crit_damage_pct", "crit_damage_physical", "crit_damage_spell"):
            x += 25 * v * d * (1 if k.endswith("pct") else phys if k.endswith("physical") else 1 - phys)
        elif k == "crit_chance":
            x += .9 * v * max(d, h)
        elif k == "dot_damage":
            x += 28 * v * d
        elif k == "aoe_damage":
            x += 15 * v * d
        elif k == "low_health_damage_pct":
            x += 30 * v * d
        elif k == "armor_penetration_pct":
            x += .3 * v * d * phys
        elif k == "pet_damage":
            x += 12 * v * d
        elif k in ("star_healing", "healing_done_pct"):
            x += 100 * v * h
        elif k == "star_hot":
            x += 45 * v * h
        elif k == "max_mana_pct":
            x += (8 * d * (1 - phys) + 40 * h) * v
        elif k == "heal_cost_pct":
            x += 70 * v * h
        elif k == "all_ability_cost_pct":
            x += 40 * v
        elif k == "spirit_pct":
            x += .5 * v * h
        elif k == "max_health_pct":
            x += 90 * v * up
        elif k == "stamina_pct":
            x += .6 * v * up
        elif k == "armor_pct":
            x += .4 * v * t
        elif k == "damage_taken_pct":
            x += -100 * v * up
        elif k in ("physical_damage_taken_pct", "magic_damage_taken_pct"):
            x += -50 * v * up
        elif k in ("dodge", "parry", "block"):
            x += .9 * v * t
        elif k == "block_value_pct":
            x += 25 * v * t
        elif k == "healing_received_pct":
            x += 25 * v * up
        elif k == "threat_generation_pct":
            x += 12 * v * t
    for p in thing.get("procs") or ():
        said = p.get("describe", "")
        if "heal" in said.split("chance")[0]:
            x += 3 * h
        elif any(w in said for w in ("raise your damage", "haste", "extra attack", "damage they take", "deal ", "hit again", "critical strike chance")):
            x += 3 * max(d, h)
        elif any(w in said for w in ("damage you take", "damage they deal", "shield", "heal you", "dodge")):
            x += 3 * t + .4
        else:
            x += 1
    return x


def best_half(them, star, spec=None):
    """(which option, what it's worth) of a star. Their own spec's stars come first, and another spec's are only for passing through."""
    own = 1.0 if star.get("spec") in (None, spec) else 0.25
    lift = 1.5 if spec and star.get("spec") == spec else 1.0
    o = star.get("options")
    if not o:
        return None, worth(them, star, own) * lift
    got = [worth(them, i, own) * lift for i in o]
    k = max(range(len(o)), key=got.__getitem__)
    return k, got[k]


def suggest(c):
    """Spend what they've got. -> how many stars."""
    st, near, deep = C.sky()["stars"], C.sky()["near"], C.depth()
    if not C.is_open(c):
        return 0
    them, spec, value, pick = _them(c), C.spec_of(c), {}, {}
    n0, left = len(C.owned(c)), C.left(c)
    have = set(C.owned(c)) | {C.home(c)}

    def of(i):
        if i not in value:
            pick[i], value[i] = best_half(them, st[i], spec)
        return value[i]
    while left > 0:
        dist, sofar, back, heap = {h: 0 for h in have}, {h: 0.0 for h in have}, {}, [(0, 0.0, h) for h in sorted(have)]
        heapq.heapify(heap)
        best, goal, done = 0.0, None, set()
        while heap:
            dd, neg, at = heapq.heappop(heap)
            if at in done:
                continue
            done.add(at)
            if dd and -neg / dd > best:
                best, goal = -neg / dd, at
            for b in near.get(at, ()):
                if b in done or b in have or st[b]["gate"] > deep:
                    continue
                nd, nv = dd + st[b]["cost"], -neg + of(b)
                if nd <= left and (nd, -nv) < (dist.get(b, 1 << 30), -sofar.get(b, 0)):
                    dist[b], sofar[b], back[b] = nd, nv, at
                    heapq.heappush(heap, (nd, -nv, b))
        if goal is None:
            break
        way = [goal]
        while back[way[-1]] not in have:
            way.append(back[way[-1]])
        for i in reversed(way):
            C.owned(c).append(i)
            have.add(i)
            left -= st[i]["cost"]
            if pick[i] is not None:
                C.picks(c)[i] = pick[i]
    if len(C.owned(c)) > n0:
        C.refresh(c)
    return len(C.owned(c)) - n0
