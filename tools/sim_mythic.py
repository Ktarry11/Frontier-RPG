#!/usr/bin/env python3
"""Mythic 1 against a party in item level 69 with everything on (docs/mythic_design.md), under the affixes of a different day each fight.

    PYTHONPATH=. python3 tools/sim_mythic.py --wings [--part 0/2] [--report] [--only NAME]      fit the sixteen wing bosses -> data/balance/mythic_wings.json
    PYTHONPATH=. python3 tools/sim_mythic.py --old   [--part 0/2] [--report] [--only NAME]      fit the 67 ordinary ones -> data/balance/mythic_bosses.json
    PYTHONPATH=. python3 tools/sim_mythic.py --trash [--part 0/2]                                the packs in the wings: wins and deaths

A careful party should win WIN of its fights with an ordinary boss, WIN_LAST with a wing's last. An ordinary boss has one dial, how hard it hits on mythic
(its heroic numbers are fitted already); a wing's has the two that combat/encounters/mythic_wings.py reads.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import sim_dungeon_bosses as SDB  # noqa: E402
import sim_endgame as SE  # noqa: E402
import sim_viability as V  # noqa: E402
from fit_raids import curve  # noqa: E402
from combat.encounters import mythic_wings as MW  # noqa: E402
from world import mythic as MY  # noqa: E402

WINGS, OLD = ROOT / "data/balance/mythic_wings.json", ROOT / "data/balance/mythic_bosses.json"
WIN, WIN_LAST, HITS_CAP = 0.72, 0.55, 1.25
ABOUT = {WINGS: "How hard each boss of the mythic wings hits: read by combat/encounters/mythic_wings.py.", OLD: "What each ordinary boss's damage is multiplied by on a mythic run: read by world/mythic.factor."}
SE.M.GEAR.setdefault("h69", ("rare", 9))
SE.CONFIGS["h69_full"] = ("h69", True, True)
PLUS = "--plus" in sys.argv       # a dungeon whose mythic is a +1 is fitted as a plain one, like all the others; --plus reports it as it is, in item level 73
AFFIXES = [()]


def load(p):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"_about": ABOUT[p] + " Fitted by tools/sim_mythic.py.", "bosses": {}}


def keep(p, boss, row):
    out = load(p)                                 # read again: the other half may be running beside this one
    out["bosses"][boss] = row
    p.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def as_mythic():
    """Every foe the sim spawns is a mythic one, and every fight is run under AFFIXES[0]."""
    from world.difficulty import apply_health
    plain = SE.spawn

    def spawn(cm, boss, level, heroic):
        m = plain(cm, boss, level, heroic)
        m._mythic = tuple(AFFIXES[0])
        apply_health(m)
        return m
    SE.spawn = spawn
    MY.active = lambda zone_name=None: True
    MY.running = lambda: list(AFFIXES[0])
    if not PLUS:
        MY.key_level = lambda zone_name: 0


def main():
    ap = argparse.ArgumentParser()
    for k in ("--wings", "--old", "--trash", "--report", "--new", "--plus"):          # --new: only the ones with no row yet
        ap.add_argument(k, action="store_true")
    ap.add_argument("--part", default="0/1")
    ap.add_argument("--only")
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--steps", type=int, default=5)
    a = ap.parse_args()
    i, n = map(int, a.part.split("/"))
    with SE.quiet():
        from entities.loot_generator import LootGenerator
        from world import atlas
        from world.creature_manager import CreatureManager
        cm, gen = CreatureManager(), LootGenerator()
        runs = [r for r in atlas.catalogue() if r["run"] in MY.WINGS]
    as_mythic()
    party, tanks = list(SE.PARTY), SDB.tank_specs("all")
    MW.scale("x")
    MW._SCALE.update(load(WINGS)["bosses"])
    MY.norm("x")
    MY._NORM.update(load(OLD)["bosses"])

    def fights(boss, policy, start, pack=None, zone=None):
        V.POLICY, res = policy, []
        for r in range(start, start + a.fights):
            SE.PARTY = [("tank", tanks[r % len(tanks)])] + party[1:]
            AFFIXES[0] = MY.affixes_of(r)
            res.append(SE.one(cm, gen, boss, 60, True, "h73_full" if PLUS else "h69_full", pack=pack, rep=r, zone=zone))
        SE.PARTY = party
        return sum(1 for x in res if x[0]) / len(res), sum(x[1] for x in res) / len(res), sum(x[2] for x in res) / len(res) / 5

    if a.trash:
        from tools import handbuilt_mythic_wings as D
        rows = [(f, t[2]) for f in D.FLOORS for t in D.TRASH[f]]
        for f, who in rows[i::n]:
            w, d, t = fights(who[0], "smart", 50, pack=list(who), zone=f)
            print(f"{f[:38]:39s} {w:4.0%} {d:.1f} dead {t:3.0f}  {', '.join(who)}", flush=True)
        return 0
    if a.wings:
        rows = [(MY.WINGS[r["run"]]["zone"], b, b == r["mythic"][-1]) for r in runs for b in r["mythic"]]
    else:
        rows = [(r["run"], b, False) for r in runs for b in r["bosses"]]
    if a.new:
        done = load(WINGS if a.wings else OLD)["bosses"]
        rows = [r for r in rows if r[1] not in done]
    for zone, b, last in rows[i::n]:
        if a.only and a.only.lower() not in b.lower():
            continue
        if a.report:
            print(f"{b[:40]:41s}" + "  |  ".join("%s %3.0f%% %.1f dead %2.0f" % (p, w * 100, d, t) for p in ("careless", "smart") for w, d, t in [fights(b, p, 50, zone=zone)]), flush=True)
            continue
        want = WIN_LAST if last else WIN
        lo, hi, seen = (0.2, 1.6, []) if a.wings else (0.35, 2.2, [])
        for _ in range(a.steps):
            x = (lo * hi) ** 0.5
            if a.wings:
                MW._SCALE[b] = {"kit": x, "hits": min(x * 1.5, HITS_CAP)}
            else:
                MY._NORM[b] = x
            w, d, t = fights(b, "smart", 10, zone=zone)
            seen.append((x, w))
            print(f"   {b}: x{x:.2f}: wins {w:.0%}, {d:.1f} dead, {t:.0f} actions", flush=True)
            lo, hi = (x, hi) if w > want else (lo, x)
        x = min(hi if a.wings else 1.6, max(0.2, curve(seen, want)))
        row = {"kit": round(x, 3), "hits": round(min(x * 1.5, HITS_CAP), 3)} if a.wings else round(x, 3)
        (MW._SCALE if a.wings else MY._NORM)[b] = row
        keep(WINGS if a.wings else OLD, b, row)
        print(f"{b}: {row}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
