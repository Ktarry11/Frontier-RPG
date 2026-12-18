#!/usr/bin/env python3
"""Any dungeon's bosses alone, careless against smart, normal and heroic. The general form of tools/sim_lapidary.py.

    PYTHONPATH=. python3 tools/sim_dungeon_bosses.py "The Thunderwell" ["Vorgrun Hall: The Upper Hall" ...]
        [--fights 6] [--only "Boss;Boss"] [--skip-heroic] [--skip-normal] [--heroic-config h66_full] [--json out]

The bosses come from each dungeon's encounter table (data/creatures/encounters.json), each at the top of its level
range. NORMAL: the standard five at the boss's level in level-appropriate gear. HEROIC: level 60, spawned as a heroic
run spawns it, in heroic boss gear with consumables. CARELESS ignores mechanics; SMART answers them with class tools.

Kyle, 17 Dec 2026: "audit old Dungeons + heroics". This is the measuring half of that audit: one table a dungeon,
so a boss whose answer doesn't change the outcome (careless and smart come out the same) stands out.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import sim_endgame as SE  # noqa: E402
import sim_lapidary as L  # noqa: E402
import sim_viability as V  # noqa: E402


def bosses_of(dungeons):
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    out, want = [], set(dungeons)

    def walk(node, key=None):
        if isinstance(node, dict):
            nm = node.get("name") or key
            if nm in want and isinstance(node.get("creatures"), dict):
                for c in node["creatures"]:
                    d = cre.get(c) or {}
                    if d.get("is_boss") and d.get("level_range"):
                        out.append((nm, c, int(d["level_range"][1])))
            for k, v in node.items():
                walk(v, k)
    walk(enc)
    return out


def tank_specs(arg):
    """The tank specs to rotate through: every spec in the game that can tank, or the old warrior, or a list."""
    if arg == "warrior":
        return [SE.PARTY[0][1]]
    if arg == "all":
        import sim_role_balance as R
        return [s for s in sorted(R.SPEC_ROLES) if "tank" in R.roles_of(s)]
    return [x.strip() for x in arg.split(",") if x.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dungeons", nargs="+")
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--only")
    ap.add_argument("--heroic-config", default="h66_full")
    ap.add_argument("--skip-heroic", action="store_true")
    ap.add_argument("--skip-normal", action="store_true")
    ap.add_argument("--json")
    ap.add_argument("--policies", default="careless,smart",
                    help="which parties to run, e.g. careless for a smoketest after the careless party changes")
    ap.add_argument("--tanks", default="all",
                    help="all: each fight is tanked by the next of the game's tank specs in turn (17 Dec 2026, Kyle: "
                         "\"since we dont have just ONE tank in the game...\"); warrior: the old protection warrior "
                         "every fight; or a comma list of specs")
    a = ap.parse_args()
    with SE.quiet():
        from world.creature_manager import CreatureManager
        from entities.loot_generator import LootGenerator
        cm, gen = CreatureManager(), LootGenerator()
    only = set(a.only.split(";")) if a.only else None
    base_party = list(SE.PARTY)
    tanks = tank_specs(a.tanks)
    rows = []
    for (dungeon, boss, level) in bosses_of(a.dungeons):
        if only and boss not in only:
            continue
        L.ZONE = dungeon
        for pol in a.policies.split(","):
            V.POLICY = pol
            for mode in ("normal", "heroic"):
                if (mode == "normal" and a.skip_normal) or (mode == "heroic" and a.skip_heroic):
                    continue
                res = []
                for r in range(a.fights):
                    SE.PARTY = [("tank", tanks[r % len(tanks)])] + base_party[1:]
                    if mode == "normal":
                        res.append(L.normal_fight(cm, gen, boss, level, r))
                    else:
                        res.append(SE.one(cm, gen, boss, 60, True, a.heroic_config, rep=r, zone=dungeon))
                SE.PARTY = base_party
                w = sum(1 for x in res if x[0])
                d = sum(x[1] for x in res) / len(res)
                t = sum(x[2] for x in res) / len(res)
                rows.append(dict(dungeon=dungeon, boss=boss, mode=mode, policy=pol, won=w, fights=len(res),
                                 deaths=round(d, 2), turns=round(t)))
                print(f"{boss[:30]:30s} {mode:6s} {pol:8s} {w}/{len(res)} won, {d:.1f} deaths, {t:.0f} turns",
                      flush=True)
    if a.json:
        Path(a.json).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
