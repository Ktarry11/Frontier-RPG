#!/usr/bin/env python3
"""Calibrate the hidden per-spec damage (or healing) aura so every spec sits near its peers.

    PYTHONPATH=. python3 tools/calibrate_spec_auras.py [--levels 10,20,30,40,50,60] [--passes 7] [--write]

Kyle, 15 Nov 2026: "I don't want classes to be wildly different. Like a balance druid spamming wrath or starfire
shouldn't absolutely blow past an elemental shaman spamming lightning bolt or a stormbringer spamming shock." He
picked: damage specs within ~10%; uniqueness from utility, procs, AoE, DoTs and cooldowns.

Measures every damage spec with the auras OFF through tools/sim_dps_parity.damage_per_turn (geared, talented,
30 turns of its own rotation into the same creature, new gear and dice each pass), then writes, per spec and
level, median / spec - clamped to combat/ability_scaling.AURA_RANGE. A spec clamped at either end is printed:
it is a broken kit to fix by hand (no combo points, a resource that never comes back...), and the aura only
narrows the gap until it is.
"""
import argparse
import contextlib
import io
import json
import os
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
OUT = ROOT / "data/balance/spec_auras.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--levels", default="10,20,30,40,50,60")
    ap.add_argument("--passes", type=int, default=7)
    ap.add_argument("--turns", type=int, default=30)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--method", default="throughput", choices=("throughput", "scenarios"),
                    help="healing only: 'scenarios' scores each healer keeping a party of five alive under tank, "
                         "AoE, mixed and spike damage (tools/sim_heal_scenarios.py) - Kyle, 15 Nov 2026: judge "
                         "healers on their roles (shields, HoTs, chain and party heals, Earth Shield)")
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--iterate", action="store_true",
                    help="measure WITH the current auras and nudge each toward the median (damped) - for measures "
                         "that are not linear in the aura, like party survival")
    ap.add_argument("--damp", type=float, default=0.7)
    ap.add_argument("--hold", default="",
                    help="aim at these damages a turn instead of today's median, e.g. 20:597,60:4659 - so fixing a "
                         "bug that lowered everyone doesn't quietly make every fight in the game longer")
    ap.add_argument("--kind", default="damage", choices=("damage", "healing"),
                    help="damage specs (sim_dps_parity) or healer specs (sim_heal_parity)")
    args = ap.parse_args()
    hold = {int(k): float(v) for k, v in (x.split(":") for x in args.hold.split(",") if x)}
    from combat import ability_scaling as S
    S.USE_SPEC_AURAS = bool(args.iterate)
    current = {}
    if args.iterate:
        _old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
        current = _old.get(args.kind) or {}
    import sim_matrix as M
    import sim_dps_parity as P
    import sim_heal_parity as H
    from entities.loot_generator import LootGenerator
    from world.creature_manager import CreatureManager
    with contextlib.redirect_stdout(io.StringIO()):
        cm = CreatureManager()
    levels = [int(x) for x in args.levels.split(",")]
    specs = ([s for s, _ in M.specs_for(["dps"])] if args.kind == "damage" else H.healer_specs())
    # healing: a damage dealer that heals is held to its share of a dedicated healer (Kyle, 15 Nov: Grovekeeper and
    # Cryotherapist at 75%), and is left out of the median it's judged against
    share = H.HYBRID_HEALERS if args.kind == "healing" else {}
    measure = P.damage_per_turn if args.kind == "damage" else H.healing_per_turn
    dpt = {}
    if args.kind == "healing" and args.method == "scenarios":
        # each healer's score is its geometric-mean ratio to the median healer across the four party patterns; the
        # hybrids that heal by FIGHTING (Cryotherapist) are not in this test and keep their throughput aura
        import math
        import sim_heal_scenarios as HS
        specs = [s for s, _ in M.specs_for(["healer"])]
        gen = LootGenerator()
        caps = {}
        for lv in levels:
            for spec in specs:
                for pat in HS.PATTERNS:
                    try:
                        caps[(spec, lv, pat)] = HS.capacity(spec, lv, pat, args.seeds, gen, cm)
                    except Exception as e:                      # noqa: BLE001
                        print(f"  {spec} L{lv} {pat}: {type(e).__name__}: {e}", flush=True)
            print(f"  level {lv} measured", flush=True)
        for lv in levels:
            meds = {pat: statistics.median([v for (s, l, p), v in caps.items() if l == lv and p == pat
                                            and s not in share] or [1]) for pat in HS.PATTERNS}
            for spec in specs:
                rs = [max(0.02, caps[(spec, lv, pat)] / meds[pat]) for pat in HS.PATTERNS
                      if (spec, lv, pat) in caps and meds[pat]]
                if rs:
                    # stored as "healing per turn" relative to 1.0 so the shared median/raw maths below applies
                    dpt[(spec, lv)] = math.exp(statistics.mean(math.log(r) for r in rs))
        keep_old = True
    else:
        keep_old = False
    for lv in (levels if not dpt else []):
        for spec in specs:
            vals = []
            for p in range(args.passes):
                try:
                    vals.append(measure(spec, lv, args.turns, LootGenerator(), cm,
                                                  fight_seed=hash(("aura", "fight", spec, lv, p)) & 0xFFFFFFFF,
                                                  gear_seed=hash(("aura", "gear", spec, lv, p)) & 0xFFFFFFFF))
                except Exception as e:                          # noqa: BLE001
                    print(f"  {spec} L{lv}: {type(e).__name__}: {e}", flush=True)
                    break
            if vals:
                dpt[(spec, lv)] = statistics.mean(vals)
        print(f"  level {lv} measured", flush=True)
    lo, hi = S.HEAL_AURA_RANGE if args.kind == "healing" else S.AURA_RANGE
    table, clamped = {}, []
    for lv in levels:
        med = statistics.median([v for (s, l), v in dpt.items() if l == lv and s not in share])
        med = hold.get(lv, med)
        for spec in specs:
            v = dpt.get((spec, lv))
            if not v:
                continue
            raw = med * share.get(spec, 1.0) / v
            if args.iterate:
                # the measure already includes the aura: move it toward the median, damped
                pts = current.get(spec) or []
                cur = next((a for l2, a in pts if l2 == lv), None)
                if cur is None and pts:
                    cur = S._interp(pts, lv) if hasattr(S, "_interp") else 1.0
                raw = (cur or 1.0) * (raw ** args.damp)
            f = max(lo, min(hi, raw))
            if f != raw:
                clamped.append((spec, lv, round(raw, 2)))
            table.setdefault(spec, []).append([lv, round(f, 3)])
    print(f"\n{'spec':<30}" + "".join(f"{'L' + str(lv):>7}" for lv in levels))
    for spec, pts in sorted(table.items()):
        d = dict(pts)
        print(f"{spec:<30}" + "".join(f"{d.get(lv, ''):>7}" for lv in levels))
    print(f"\nclamped (a kit to fix by hand): {len(clamped)}")
    for c in clamped:
        print("  ", c)
    if args.write:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
        old["_about"] = ("Hidden per-spec multipliers by level, written by tools/calibrate_spec_auras.py so damage "
                         "specs sit within ~10% of each other. Read by combat/ability_scaling.spec_aura.")
        if keep_old:
            # specs this method does not measure keep what they had (the fighting hybrids)
            merged = dict(old.get(args.kind) or {})
            merged.update(table)
            table = merged
        # the Legionnaire's are measured by tools/sim_legionnaire.py --auras, which knows how he's played (spend, draw, and what's on the ground)
        table.update({k: v for k, v in (old.get(args.kind) or {}).items() if k.startswith("legionnaire_")})
        old[args.kind] = table
        OUT.write_text(json.dumps(old, indent=1), encoding="utf-8")
        print(f"\nwrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
