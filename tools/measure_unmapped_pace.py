"""How fast the Unmapped levels you, against questing in the open world and running dungeons (Kyle, 13 Dec 2026: "I want
this to be a viable leveling path BUT SLIGHT SLOWER SPEED TO OPEN WORLD QUESTS... Open world + dungeons should still be
faster").

Everything is measured in exp per FIGHT, because fights are the time a player spends. A fight is one pull, whatever
its size, plus the walking around it, which costs about the same in every activity.

  open world   every quest in the level band: its exp (party at its level) plus the kills its objectives ask for,
               over the fights it takes. A kill objective is count / OPEN_PACK fights; anything else (explore, collect
               from the ground, talk) counts as OTHER_STEP of a fight for the walking. Kills between quests are left
               out, which flatters the Unmapped a little.
  dungeons     a dungeon run at the band: its trash pulls and bosses with the cave bonus, plus its dungeon quests
  the Unmapped a depth: its pulls and boss exactly as run.py builds them, plus the depth's own exp (DEPTH_EXP), over
               its fights plus WALK_FIGHTS for the longer walk to the gate.

    PYTHONPATH=. python3 tools/measure_unmapped_pace.py
"""
import glob
import json
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

OPEN_PACK = 1.6         # monsters per open-world fight
OTHER_STEP = 0.75       # fights' worth of walking for an objective that isn't a kill
TARGET = 0.85           # Kyle: a viable path, slightly slower than questing       # the Unmapped's walk to the gate and through the doors
BANDS = [(25, 29), (30, 34), (35, 39), (40, 44), (45, 49), (50, 54), (55, 59)]
SKIP = {"azshara.json", "secret_uniques.json"}


def quests():
    out = []
    for f in glob.glob("data/quests/*.json"):
        if os.path.basename(f) in SKIP or "dungeon" in os.path.basename(f):
            continue
        try:
            d = json.load(open(f, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for q in (d.get("quests") if isinstance(d, dict) else d) or []:
            if isinstance(q, dict) and q.get("reward_exp"):
                out.append(q)
    return out


def kill_exp(cm, level, names):
    """The exp one same-level kill pays, the median over these creatures (KILL_EXP_MULTIPLIER on)."""
    from config import KILL_EXP_MULTIPLIER
    vals = []
    for n in names[:40]:
        m = cm.spawn_creature(n, level)
        if m is not None:
            vals.append(m.get_exp_reward() * KILL_EXP_MULTIPLIER)
    return statistics.median(vals) if vals else 0


def main():
    from config import QUEST_EXP_MULTIPLIER
    from world.creature_manager import CreatureManager
    from world.unmapped import clips as C, run as R
    cm = CreatureManager()
    qs = quests()
    clips = C.clips()
    print(f"{'band':>7} {'open world':>11} {'dungeon':>9} {'unmapped':>9} {'unmapped/open':>14}")
    rows = []
    for lo, hi in BANDS:
        L = (lo + hi) // 2
        band = [q for q in qs if lo <= int(q.get("level_min", 0) or 0) <= hi]
        names = sorted({n for c in clips for n in c["trash"]})[:200]
        k = kill_exp(cm, L, names)
        # TIME is counted in enemies killed: a pull of three takes about three times one, a boss about three, an
        # elite about one and a half, and walking between things is OTHER_STEP of an enemy per step
        exp, cost = 0.0, 0.0
        for q in band:
            exp += q["reward_exp"] * QUEST_EXP_MULTIPLIER
            for o in q.get("objectives", []) or []:
                if o.get("type") == "kill":
                    n = int(o.get("count", 1) or 1)
                    exp += n * k
                    cost += n
                else:
                    cost += OTHER_STEP
            cost += OTHER_STEP                      # walking to the giver and back
        open_rate = exp / max(1.0, cost)
        # a dungeon: four pulls of three and a boss, the cave bonus on all of it, about one quest a boss
        boss_q = statistics.median([q["reward_exp"] for q in band]) * QUEST_EXP_MULTIPLIER if band else 0
        dungeon_rate = (12 * k * 1.5 + 1.75 * k * 1.5 + boss_q) / (12 + 3 + 2 * OTHER_STEP)
        # the Unmapped: 3.5 pulls of 3.33 (some elite), a boss, the walk, and the depth's own exp
        from world.unmapped import run as R
        loc = 1.5 * getattr(R, "KILL_EXP", 1.0)
        elite = R.elite_chance(L - 24 if L < 60 else 1)
        mobs = 3.5 * 3.33
        depth_kills = mobs * k * loc + 1.75 * k * loc
        depth = R.depth_exp(L, k) if hasattr(R, "depth_exp") else 0
        unmapped_rate = (depth_kills + depth) / (mobs * (1 + 0.5 * elite) + 3 + 3 * OTHER_STEP)
        cost_u = mobs * (1 + 0.5 * elite) + 3 + 3 * OTHER_STEP
        need = max(0.0, (TARGET * open_rate - unmapped_rate) * cost_u) / max(1e-9, k)
        rows.append((lo, hi, open_rate, dungeon_rate, unmapped_rate, need))
        print(f"{lo:>3}-{hi:<3} {open_rate:>11.0f} {dungeon_rate:>9.0f} {unmapped_rate:>9.0f} "
              f"{unmapped_rate / max(1, open_rate):>13.0%}   (a depth needs {need:.1f} kills' worth more for "
              f"{TARGET:.0%})")
    return rows


if __name__ == "__main__":
    import pygame
    pygame.init()
    main()
