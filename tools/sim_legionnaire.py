#!/usr/bin/env python3
"""The Legionnaire's three specs, played the way they're meant to be, against the dummy that tools/sim_dps_parity.py uses for everybody.

    PYTHONPATH=. python3 tools/sim_legionnaire.py [--levels 20,40,60] [--turns 30] [--passes 6] [--targets 1,3] [--no-others]

It says each way of playing him as a share of the middle of a handful of other specs, and for Requital how much of his damage is the hitting back (Kyle: "It should be most of the dps but not all").
"""
import argparse
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
import sim_dps_parity as D  # noqa: E402
import sim_matrix as M  # noqa: E402

P = "legionnaire_"
DPS = ["warrior_arms", "warrior_fury", "rogue_combat", "hunter_marksmanship", "mage_fire", "guardian_gladiator", "shaman_elemental", "warlock_destruction"]
TANKS = ["warrior_protection", "paladin_protection", "guardian_vanguard", "knight_of_xoroth_defiance"]


def ravager(c, F, e):
    if F._has(c, P + "follow_through") or F._has(c, P + "nothing_held_back"):
        yield from ("one_after_the_other", "break_their_guard", "stave_in")
    yield from ("nothing_held_back", "red_mist", "headfirst") if F.level(c) < 60 else ("nothing_held_back", "red_mist")
    if F.level(c) >= (85 if c.level >= 16 else 999):
        yield "bring_it_down" if len(e) > 2 else "executioners_fall"
    if len(e) > 2 and F.level(c) > 40 and c.level < 20:
        yield "swing_through"
    yield from ("one_after_the_other", "break_their_guard", "stave_in", "shield_rap")


def cataclysm(n):
    def play(c, F, e):
        yield "eye_of_it"
        if sum(1 for g in F.GROUND if F._has(c, g)) and F.level(c) >= 90:
            yield "drop_the_sky"
        if F.draws(c) < n:
            yield from ("second_draw", "draw_back") if n == 2 else ("draw_back",)
        nxt = ["faultline", "cinderfall", "chain_discharge"]
        if F._has(c, P + "broken_ground"):
            nxt = ["cinderfall", "faultline"]
        elif F._has(c, P + "scorched_ground"):
            nxt = ["chain_discharge", "faultline"]
        yield from nxt
        yield from ("the_long_throw", "force_bolt", "shield_rap")
    return play


def requital(temper, spend=70):
    def play(c, F, e):
        if not F.in_payback(c):
            yield "payback_stance"
        if not F._has(c, P + temper) and not F._has(c, P + "four_tempers"):
            yield temper
        yield "four_tempers"
        if any(F._has(x, s) for x in e for s in F.STATUS.values()) and c.level >= 22:
            yield "settle_up"
        if F.level(c) >= spend:
            yield "everything_you_gave_me"
        if len(e) > 1:
            yield from ("wide_of_the_shield",)
        yield from ("borrowed_blow", "edge_of_the_shield", "drum_the_shield", "shield_rap")
    return play


WAYS = {"legionnaire_ravager": {"finisher at 85": ravager}, "legionnaire_cataclysm": {"no draw": cataclysm(0), "one draw": cataclysm(1), "two draws": cataclysm(2)},
        "legionnaire_requital": {t: requital(t) for t in ("fire_temper", "frost_temper", "storm_temper", "stone_temper")}}


def run(spec, play, level, turns, gen, cm, seed, targets):
    from combat import force as F
    from combat.combat_engine import CombatEngine
    from entities.party import Party
    random.seed(seed)
    c = M.build(spec, "tank" if spec.endswith("requital") else "dps", level, "geared", gen)
    with D.quiet():
        foes = [cm.spawn_creature(D.target_name(cm, level), level=level) for _ in range(targets)]
    for f in foes:
        f.max_health = f.current_health = 10 ** 8
        D.neutralize(cm, level, f)
        f.max_health = f.current_health = 10 ** 8
    with D.quiet():
        en = CombatEngine(c, foes[0], party=Party(c), enemies=foes)
    t, start, answered, used = 0.0, sum(f.current_health for f in foes), 0, {}
    c.current_rage = 0
    for _ in range(60000):
        with D.quiet():
            en.update(0.25)
        a = en.current_actor
        if not en.is_active:
            break
        if a is None:
            continue
        if a in foes:
            was = sum(f.current_health for f in foes)
            with D.quiet():
                en.execute_monster_action()
            answered += was - sum(f.current_health for f in foes)
            c.current_health = c.health
            continue
        if t >= turns:
            break
        for sid in play(c, F, foes):
            ab = c.ability_book.get_ability(P + sid)
            if ab is None or ab not in c.get_learned_abilities():
                continue
            free = ab.is_instant and (ab.cooldown or 0) >= 2
            with D.quiet():
                ok, _ = en.execute_ability(c, P + sid, foes if ab.target_type in ("enemy_aoe", "all_enemies") else (c if ab.target_type == "self" else foes[0]))
            if ok:
                used[sid] = used.get(sid, 0) + 1
                t += 0 if free else (getattr(ab, "cast_speed", 1.0) or 1.0)
                break
        else:
            with D.quiet():
                en.execute_ability(c, P + "attack", foes[0])
            t += 1.0
    total = start - sum(f.current_health for f in foes)
    errs = [l for l in en.combat_log if "error" in str(l)]
    if errs:
        print("   ", errs[0])
    return total / max(t, 1e-9), answered / max(1, total), used


def auras(a, gen, cm):
    """One enemy, a short fight and a long one. Ravager and Cataclysm (drawing once or twice, whichever's better) against the damage dealers, Requital (all four tempers together) against the tanks."""
    import json
    out = ROOT / "data/balance/spec_auras.json"
    doc = json.loads(out.read_text(encoding="utf-8"))
    table = doc["damage"]
    got = {s: dict((lv, x) for lv, x in table.get(s, [])) for s in WAYS}
    for lv in map(int, a.levels.split(",")):
        ratio = {s: [] for s in WAYS}
        for turns in (10, 24):
            mid = {kind: statistics.median(statistics.mean(D.damage_per_turn(s, lv, turns, gen, cm, fight_seed=i, gear_seed=i, targets=1) for i in range(a.passes)) for s in specs)
                   for kind, specs in (("dps", DPS), ("tank", TANKS))}
            for spec, ways in WAYS.items():
                per = [statistics.mean(run(spec, play, lv, turns, gen, cm, i, 1)[0] for i in range(a.passes)) for play in ways.values()]
                mine = statistics.mean(per) if spec.endswith("requital") else max(per)
                ratio[spec].append(mine / mid["tank" if spec.endswith("requital") else "dps"])
        for spec, r in ratio.items():
            r = statistics.mean(r)
            was = got[spec].get(lv, 1.0)
            got[spec][lv] = round(max(0.6, min(1.5, was / r ** 0.85)), 3)
            print(f"L{lv:<3} {spec[12:]:10} {r:.2f} of the middle with {was}, now {got[spec][lv]}", flush=True)
    table.update({s: [[lv, x] for lv, x in sorted(v.items())] for s, v in got.items()})
    out.write_text(json.dumps(doc, indent=1), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", default="20,40,60")
    ap.add_argument("--turns", type=int, default=30)
    ap.add_argument("--passes", type=int, default=6)
    ap.add_argument("--targets", default="1,3")
    ap.add_argument("--no-others", action="store_true")
    ap.add_argument("--auras", action="store_true", help="measure him with the hidden evening-out he has now, move it toward the middle, and write it (data/balance/spec_auras.json)")
    a = ap.parse_args()
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    with D.quiet():
        gen, cm = LootGenerator(), CreatureManager()
    if a.auras:
        return auras(a, gen, cm)
    for lv in map(int, a.levels.split(",")):
        for n in map(int, a.targets.split(",")):
            mid = {}
            for kind, specs in (("dps", DPS), ("tank", TANKS)):
                if a.no_others:
                    mid[kind] = 1.0
                    continue
                got = {}
                for s in specs:
                    try:
                        got[s] = statistics.mean(D.damage_per_turn(s, lv, a.turns, gen, cm, fight_seed=i, gear_seed=i, targets=n) for i in range(max(2, a.passes // 2)))
                    except Exception as e:                      # noqa: BLE001
                        print("   ", s, type(e).__name__, e)
                mid[kind] = statistics.median(got.values())
                print(f"L{lv} x{n} {kind}: middle {mid[kind]:.0f}   " + "  ".join(f"{k.split('_', 1)[1]} {v / mid[kind]:.2f}" for k, v in got.items()))
            for spec, ways in WAYS.items():
                for way, play in ways.items():
                    r = [run(spec, play, lv, a.turns, gen, cm, i, n) for i in range(a.passes)]
                    d, back = statistics.mean(x[0] for x in r), statistics.mean(x[1] for x in r)
                    print(f"   {spec[12:]:10} {way:15} {d:8.0f}  {d / mid['tank' if 'requital' in spec else 'dps']:.2f}" + (f"  hitting back {back:.0%}" if "requital" in spec else "") + f"   {dict(sorted(r[0][2].items(), key=lambda k: -k[1]))}")


if __name__ == "__main__":
    main()
