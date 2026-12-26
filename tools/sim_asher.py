#!/usr/bin/env python3
"""How Asher measures up beside an ordinary damage dealer of the player's level (world/asher.py, POWER).

    PYTHONPATH=.:tools python3 tools/sim_asher.py [--passes 3]

Kyle, 25 Dec 2026: "He gets a shit load stronger as the game progresses." WANTED, on one target: about 1.2 of a good damage dealer at 15, 1.5 at 25, 1.9 at
36, 2.4 at 48 and 3 at 57. He hits everything at once, so against three he's worth a lot more.
"""
import argparse
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
SPECS = ("warrior_arms", "rogue_combat", "mage_fire", "hunter_marksmanship", "warlock_destruction", "shaman_elemental")


def fights(a):
    import random
    import sim_viability as V
    import sim_dps_parity as D
    with D.quiet():
        from entities.loot_generator import LootGenerator
        from entities.party import Party
        from tools.build_asher_road import FIGHTS
        from world.asher import build
        from world.creature_manager import CreatureManager
        from world.quest_fights import QuestFightRunner, fights as table
        cm, gen = CreatureManager(), LootGenerator()
    team = (("tank", "warrior_protection"), ("healer", "priest_holy"), ("dps", "mage_fire"), ("dps", "rogue_combat"))
    for fid, f in FIGHTS.items():
        won, down, turns = 0, [], []
        for rep in range(a.passes * 2):
            random.seed(f"{fid}|{rep}")
            with D.quiet():
                chars = [V.make(s, r, f["level"], "geared", gen) for r, s in team]
                if not a.without:
                    him = build(f["level"])
                    him._sim_role, him._matrix_spec = "dps", "paladin_retribution"
                    chars.append(him)
                for i, c in enumerate(chars):
                    c.name = f"{c.name}#{i}"
                roles = {id(c): getattr(c, "_sim_role", "dps") for c in chars}
                p = Party(chars[0])
                for c in chars[1:]:
                    p.add_member(c)
                run, ok, each = QuestFightRunner(), True, []
                foes = run.start(fid, cm, p)
                while foes:
                    alive = [c for c in chars if c.is_alive()]
                    ok, _d, t, _hp = V.fight(alive, roles, foes)
                    each.append(round(t / max(1, len(alive))))
                    if not ok:
                        break
                    run.wave += 1
                    foes = run.enemies(cm) if run.wave < len(f["waves"]) else None
            won += ok
            down.append(sum(not c.is_alive() for c in chars))
            turns.append(each)
        n = a.passes * 2
        print(f"{fid:22} {f['level']:3}  won {won / n:4.0%}  down {statistics.mean(down):.1f}  rounds a wave {[round(statistics.mean(x)) for x in zip(*turns)]}", flush=True)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--passes", type=int, default=3)
    ap.add_argument("--fights", action="store_true", help="the five meetings' fights instead: a party of four and him, wave after wave with no rest")
    ap.add_argument("--without", action="store_true", help="with --fights: the same without him, to see how much of it is him")
    a = ap.parse_args()
    if a.fights:
        return fights(a)
    import sim_dps_parity as D
    import sim_matrix as M
    with D.quiet():
        from entities.loot_generator import LootGenerator
        from world.asher import build, level_beside
        from world.creature_manager import CreatureManager
        cm, gen = CreatureManager(), LootGenerator()
    plain = M.build
    for lv in (15, 25, 36, 48, 57):
        M.build = plain
        rest = {n: statistics.mean(D.damage_per_turn(s, lv, 16, gen, cm, fight_seed=k, gear_seed=k, targets=n) for s in SPECS for k in range(a.passes)) for n in (1, 3)}
        M.build = lambda *_a, **_k: build(lv)
        him = {n: statistics.mean(D.damage_per_turn("paladin_retribution", lv, 16, gen, cm, fight_seed=k, gear_seed=k, targets=n) for k in range(a.passes * 2)) for n in (1, 3)}
        c = build(lv)
        print(f"{lv}: he's {level_beside(lv)}, {c.health} health. One target: {him[1]:.0f} a turn against {rest[1]:.0f} (x{him[1] / rest[1]:.2f}). Three: x{him[3] / rest[3]:.2f}", flush=True)


if __name__ == "__main__":
    main()
