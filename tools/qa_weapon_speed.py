"""
QA: weapon speed is real (Kyle, 8 Dec 2026: "could we actually implement a speed in this game?" ... "lets start to
build these systems"; combat/weapon_damage.py WEAPON SPEED).

Through the real engine and the real Attack ability:
  1. every weapon type with damage has a speed, and a dagger is faster than a one-hander, a one-hander faster than a
     greataxe;
  2. a white swing spends the turn meter by its weapon: a dagger's swing comes back at about a short cast, a
     one-hander's at a medium, a greataxe's at about a long; a weapon special's cost moves with its weapon on the
     weapon's share of the strike, and lands harder or lighter to match;
  3. a slow weapon's swing lands harder in proportion, so damage per bar spent stays within 5% across weapon speeds;
  4. weapon cards (bags, quest rewards, vendors, recipes) show the speed and damage per second.
"""
import contextlib
import io
import os
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def _weapon(wt, lo, hi, slot="main_hand"):
    from entities.item import Item
    return Item(item_id=f"qa_{wt}", name=f"QA {wt}", slot=slot, item_level=40, rarity="rare", armor_type=None,
                weapon_type=wt, stat_template=None, primary_stats={}, secondary_stats={}, armor_value=0,
                weapon_damage_min=lo, weapon_damage_max=hi, attack_speed=0, block_value=0, required_level=1,
                sell_price=1, flavor_text="")


def findings():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        from combat import weapon_damage as W
        from combat.abilities import MEDIUM_SPEED
        from combat.combat_engine import CombatEngine
        from entities.character import Character
        from entities.monster import Monster
        from entities.party import Party
    sp = {wt: W.speed_of({"weapon_type": wt}) for wt in ("dagger", "sword_1h", "axe_2h", "bow")}
    if not (0 < sp["dagger"] < sp["sword_1h"] < sp["axe_2h"]):
        bad.append(f"weapon speeds out of order: {sp}")
    # 2 and 3: the same warrior, the same average weapon roll per bar, three weapons
    per_bar = {}
    for wt, base in (("dagger", 100), ("sword_1h", 100), ("axe_2h", 100)):
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character("QA", "Warrior", 40)
            c.equipment.slots["main_hand"] = _weapon(wt, int(base * 0.85), int(base * 1.15))
            if hasattr(c, "_recalculate_derived_stats"):
                c._recalculate_derived_stats()
        ab = c.ability_book.get_ability("warrior_attack")
        if ab is None:
            return bad + ["rig: a warrior has no warrior_attack"]
        ab.is_learned = True
        dmg, costs = [], []
        random.seed(7)
        for _ in range(160):
            with contextlib.redirect_stdout(io.StringIO()):
                m = Monster("Mottled Boar", "beast_basic", level=40)
                m.max_health = m.current_health = 10 ** 7
                m.armor = 0
                eng = CombatEngine(c, m, party=Party(c), enemies=[m])
                eng.current_actor = c
                before = m.current_health
                seen = {}
                eng._end_turn = lambda actor, *a, **k: seen.setdefault("speed", getattr(actor, "_cast_speed", None))
                eng.execute_ability(c, "warrior_attack", m)
            got = before - m.current_health
            if got > 0:
                dmg.append(got)
            costs.append(seen.get("speed") or 0.0)      # what the engine really charged the bar
        cost = statistics.mean(costs)
        want = MEDIUM_SPEED * W.speed_ratio(sp.get(wt) or W.speed_of({"weapon_type": wt}))
        if abs(cost - want) > 1e-6:
            bad.append(f"a {wt} swing costs {cost:.2f} of the bar, not {want:.2f}")
        if len(dmg) < 100:
            bad.append(f"rig: only {len(dmg)} of 160 {wt} swings landed")
        per_bar[wt] = statistics.mean(dmg) / cost if dmg and cost else 0
    if not W.speed_ratio(sp["dagger"]) * MEDIUM_SPEED < 0.6:
        bad.append("a dagger's swing doesn't come back near a short cast")
    if W.speed_ratio(sp["axe_2h"]) * MEDIUM_SPEED < 0.95:
        bad.append("a greataxe's swing doesn't come back near a long cast")
    if os.environ.get("QA_VERBOSE"):
        print(per_bar)
    ref = per_bar.get("sword_1h") or 1
    for wt, v in per_bar.items():
        if abs(v / ref - 1) > 0.05:
            bad.append(f"a {wt} deals {v / ref:.0%} of a one-hander's damage per bar spent")
    # 3b. a special feels the weapon too (Kyle: "a 2H swing with stormstrike that is a fast weapon vs a slow weapon
    # should be different"): Heroic Strike with a dagger lands lighter and comes back sooner than with a greataxe,
    # and its damage per bar spent holds
    spec = {}
    for wt in ("dagger", "axe_2h"):
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character("QA", "Warrior", 40)
            c.equipment.slots["main_hand"] = _weapon(wt, 85, 115)
        hs = c.ability_book.get_ability("warrior_heroic_strike")
        if hs is None:
            break
        hs.is_learned = True
        dmg, cost = [], []
        random.seed(11)
        for _ in range(160):
            with contextlib.redirect_stdout(io.StringIO()):
                m = Monster("Mottled Boar", "beast_basic", level=40)
                m.max_health = m.current_health = 10 ** 7
                m.armor = 0
                eng = CombatEngine(c, m, party=Party(c), enemies=[m])
                eng.current_actor = c
                c.current_rage = 100
                seen = {}
                eng._end_turn = lambda actor, *a, **k: seen.setdefault("speed", getattr(actor, "_cast_speed", None))
                before = m.current_health
                eng.execute_ability(c, "warrior_heroic_strike", m)
            if before - m.current_health > 0:
                dmg.append(before - m.current_health)
            cost.append(seen.get("speed") or 0)
        if len(dmg) < 100:
            bad.append(f"rig: only {len(dmg)} Heroic Strikes landed with a {wt}")
            continue
        spec[wt] = (statistics.mean(dmg), statistics.mean(cost))
    if len(spec) == 2:
        (dd, dc), (ad, ac) = spec["dagger"], spec["axe_2h"]
        if not (dd < ad and dc < ac):
            bad.append(f"Heroic Strike: a dagger's {dd:.0f} over {dc:.2f} of the bar, a greataxe's {ad:.0f} over "
                       f"{ac:.2f}: the slow weapon should hit harder and come back later")
        if abs((dd / dc) / (ad / ac) - 1) > 0.06:
            bad.append(f"Heroic Strike's damage per bar: dagger {dd / dc:.0f}, greataxe {ad / ac:.0f}")
        if os.environ.get("QA_VERBOSE"):
            print("heroic strike", spec)
    # 5. DUAL WIELDING (Kyle: "we deal with dual wielding properly"): a white swing with a slow main hand and a fast
    # off hand comes back in between the two, and its damage per bar matches two reference-speed hands
    dw = {}
    for name, mh_s, oh_s in (("even", 2.6, 2.6), ("slow+fast", 3.6, 1.6)):
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character("QA", "Rogue", 40)
            mh = _weapon("sword_1h", 85, 115)
            mh.attack_speed = mh_s
            oh = _weapon("dagger", 85, 115, slot="off_hand")
            oh.attack_speed = oh_s
            c.equipment.slots["main_hand"], c.equipment.slots["off_hand"] = mh, oh
        ab = c.ability_book.get_ability("rogue_attack")
        if ab is None:
            bad.append("rig: a rogue has no rogue_attack")
            break
        ab.is_learned = True
        dmg, cost = [], []
        random.seed(5)
        for _ in range(200):
            with contextlib.redirect_stdout(io.StringIO()):
                m = Monster("Mottled Boar", "beast_basic", level=40)
                m.max_health = m.current_health = 10 ** 7
                m.armor = 0
                eng = CombatEngine(c, m, party=Party(c), enemies=[m])
                eng.current_actor = c
                seen = {}
                eng._end_turn = lambda actor, *a, **k: seen.setdefault("speed", getattr(actor, "_cast_speed", None))
                before = m.current_health
                eng.execute_ability(c, "rogue_attack", m)
            dmg.append(max(0, before - m.current_health))
            cost.append(seen.get("speed") or 0)
        dw[name] = (statistics.mean(dmg), statistics.mean(cost))
    if len(dw) == 2:
        (ed, ec), (sd, sc) = dw["even"], dw["slow+fast"]
        mh_only = MEDIUM_SPEED * W.speed_ratio(3.6)
        oh_only = MEDIUM_SPEED * W.speed_ratio(1.6)
        if not (oh_only < sc < mh_only):
            bad.append(f"a 3.6 main hand with a 1.6 off hand spends {sc:.2f} of the bar, not between {oh_only:.2f} "
                       f"and {mh_only:.2f}")
        if abs((sd / sc) / (ed / ec) - 1) > 0.06:
            bad.append(f"dual wield damage per bar: slow+fast {sd / sc:.0f}, even {ed / ec:.0f}")
        if os.environ.get("QA_VERBOSE"):
            print("dual wield", dw)
    # 6. VARIETY: authored weapons swing across their type's band, and the generator rolls inside it
    import pass_weapon_speeds as PW
    by_type = {}

    def walk(o):
        if isinstance(o, dict):
            if o.get("weapon_type") in W.SPEED_BANDS and (o.get("weapon_damage_max") or 0) > 0:
                by_type.setdefault(o["weapon_type"], set()).add(float(o.get("attack_speed") or 0))
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    import json as _json
    for p in PW.files():
        walk(_json.loads(p.read_text(encoding="utf-8")))
    for wt in ("dagger", "sword_1h", "axe_2h", "mace_2h", "staff", "bow"):
        if len(by_type.get(wt, ())) < 4:
            bad.append(f"authored {wt}s come in only {sorted(by_type.get(wt, ()))}")
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.loot_generator import LootGenerator
        gen = LootGenerator()
    rolled = set()
    for _ in range(40):
        it = gen.generate_weapon(slot="main_hand", weapon_type="axe_2h", stat_template="str_physical",
                                 item_level=40, rarity="rare")
        lo, hi = W.SPEED_BANDS["axe_2h"]
        if not lo <= it.attack_speed <= hi:
            bad.append(f"a rolled greataxe swings at {it.attack_speed}, outside {lo}-{hi}")
            break
        rolled.add(it.attack_speed)
    if len(rolled) < 3:
        bad.append(f"rolled greataxes all swing at {sorted(rolled)}")
    # the card says what a swing lands for
    clo, chi = W.card_damage({"weapon_type": "axe_2h", "attack_speed": 3.6, "weapon_damage_min": 85,
                              "weapon_damage_max": 115})
    if (clo, chi) != (round(85 * 3.6 / W.REF_SPEED), round(115 * 3.6 / W.REF_SPEED)):
        bad.append(f"a 3.6 greataxe's card reads {clo}-{chi}")
    # 4. the cards
    lines = W.speed_lines({"weapon_type": "axe_2h", "weapon_damage_min": 85, "weapon_damage_max": 115})
    if len(lines) != 2 or "Speed 3.60" not in lines[0] or "damage per second" not in lines[1]:
        bad.append(f"a weapon card's speed lines read {lines}")
    for f in ("ui/screens/inventory_screen.py", "ui/screens/quest_dialog_screen.py", "ui/screens/vendor_screen.py",
              "ui/recipe_tooltip.py"):
        if "speed_lines" not in (ROOT / f).read_text(encoding="utf-8"):
            bad.append(f"{f} doesn't show a weapon's speed")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("weapon speed OK: swings spend the bar by weapon, slow weapons hit harder, damage per bar holds, cards show it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
