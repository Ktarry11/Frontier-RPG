#!/usr/bin/env python3
"""How often each recruit ends up on their main arc or their alternate one, over many simulated campaigns.

    SDL_VIDEODRIVER=dummy python3 tools/sim_arcs.py [--runs 200] [--outings 160] [--pace]

A campaign is a roster of eight recruits, four in the party at a time, a member swapped now and then. Each
outing has the ordinary run of wins, saves, close calls and the odd wipe, and the player answers every talk
with an approach picked at random, so the player's say is in the mix but favours neither road.

Kyle (28 Nov 2026): either outcome should be about a 50/50 chance for most arcs. --pace prints the PACE
multipliers that would even out each shape's passive gain, for world/group_dynamics.PACE.
"""
import argparse
import contextlib
import io
import os
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--outings", type=int, default=160)
    ap.add_argument("--pace", action="store_true")
    ap.add_argument("--seed", type=int, default=3)
    ap.add_argument("--steer", choices=("primary", "alt"), help="the player always encourages this road")
    ap.add_argument("--lately", action="store_true",
                    help="how the Relationships tab's 'Lately:' hint reads while the cracks show, "
                         "and how often it calls the road right")
    args = ap.parse_args(argv)

    from world import bond_manager as BM
    from world import conversations as CV
    from world import group_dynamics as GD

    random.seed(args.seed)
    end = defaultdict(lambda: {"primary": 0, "alt": 0, "unturned": 0})
    gain = defaultdict(float)
    seen_outings = defaultdict(int)
    real_push = GD.GroupDynamics.push

    def counting_push(self, rid, event, amount=None):
        arc = self.arcs.get(rid) or {}
        for shape in (arc.get("shape"), arc.get("alt")):
            g = GD.DRIVERS.get(shape or "", {}).get(event)
            if g and not event.startswith("steer_"):
                gain[shape] += amount if amount is not None else g
        return real_push(self, rid, event, amount)

    GD.GroupDynamics.push = counting_push
    with contextlib.redirect_stdout(io.StringIO()):
        BM.reset_bond_manager()
        bm = BM.get_bond_manager()
    rm = bm.rel
    g = rm.groups
    two_way = sorted(r for r, a in g.arcs.items() if a and a.get("alt") and not a.get("anchor"))
    hint = {"unclear": 0, "shown": 0, "right": 0, "wrong": 0}
    for run in range(args.runs):
        last_hint = {}
        g.arc_state.clear()
        CV.reset_conversations()
        cv = CV.get_conversations()
        roster = random.sample(two_way, 8)
        together = defaultdict(int)
        for rid in roster:
            if rid in bm.bonds:
                bm.bonds[rid].stage = 0
        party = roster[:4]
        bench = roster[4:]
        for n in range(args.outings):
            if n and n % 9 == 0:
                out = random.choice(party)
                inn = random.choice(bench)
                party = [x for x in party if x != out] + [inn]
                bench = [x for x in bench if x != inn] + [out]
                rm.on_left(out, party)
            for rid in party:
                # the bond grows with time together (arcs wait on it: group_dynamics.ARC_BOND_GATE)
                together[rid] += 1
                if rid in bm.bonds:
                    bm.bonds[rid].stage = max(bm.bonds[rid].stage, min(4, together[rid] // 15))
                seen_outings[(g.arcs[rid]["shape"])] += 1
                seen_outings[(g.arcs[rid]["alt"])] += 1
            with contextlib.redirect_stdout(io.StringIO()):
                try:
                    rm.on_outing(party)
                except Exception:
                    g.on_outing(party)
                cv.on_outing(party)
                if random.random() < 0.6:
                    saves = []
                    if random.random() < 0.15:
                        saves = [tuple(random.sample(party, 2))]
                    g.on_fight_won(party, saves=saves)
                if random.random() < 0.25:
                    g.on_close_call(party, [random.choice(party)])
                if random.random() < 0.08:
                    g.on_wipe(party)
                for rid in list(cv.wants):
                    w = cv.wants.get(rid)
                    if not w:
                        continue
                    if w["kind"] in ("history", "milestone"):
                        cv.choose(rid, 0)
                    elif args.steer and w["kind"] == "development":
                        arc = g.arcs[rid]
                        want = GD.ROAD_PULL[arc["shape" if args.steer == "primary" else "alt"]]
                        avoid = GD.ROAD_PULL[arc["alt" if args.steer == "primary" else "shape"]]
                        pick = sorted(want - avoid) or sorted(want)
                        cv.choose(rid, pick[0])
                    else:
                        cv.choose(rid, random.choice(CV.APPROACHES))
                rm.queue.clear()
            for rid in roster:
                st = g.arc_state.get(rid) or {}
                if st.get("stage") == 1 and not st.get("failed"):
                    total = st.get("lean", 0.0) + st.get("company", 0.0)
                    if abs(total) < GD.LATELY_CLEAR:
                        hint["unclear"] += 1
                    else:
                        hint["shown"] += 1
                        last_hint[rid] = "primary" if total > 0 else "alt"
        for rid, said in last_hint.items():
            st = g.arc_state.get(rid) or {}
            if st.get("stage", 0) >= 2:
                hint["right" if said == st["path"] else "wrong"] += 1
        for rid in roster:
            st = g.arc_state.get(rid) or {}
            pair = f"{g.arcs[rid]['shape']}/{g.arcs[rid]['alt']}"
            if st.get("stage", 0) < 2:
                end[rid]["unturned"] += 1
                end[pair]["unturned"] += 1
            else:
                end[rid][st["path"]] += 1
                end[pair][st["path"]] += 1
    GD.GroupDynamics.push = real_push

    def share(d):
        n = d["primary"] + d["alt"]
        return (100.0 * d["alt"] / n) if n else float("nan"), n, d["unturned"]

    print("by shape pair (alt % of arcs that turned):")
    for k in sorted(x for x in end if "/" in x):
        s, n, u = share(end[k])
        print(f"  {k:22s} alt {s:5.1f}%  turned {n:4d}  never turned {u}")
    rows = sorted((share(end[r])[0], r) for r in two_way if share(end[r])[1] >= 5)
    inside = sum(1 for s, _ in rows if 35 <= s <= 65)
    print(f"\nrecruits with alt between 35% and 65%: {inside} of {len(rows)}")
    for s, r in rows:
        print(f"  {r:24s} alt {s:5.1f}%")
    if args.lately:
        seen = hint["unclear"] + hint["shown"]
        called = hint["right"] + hint["wrong"]
        print(f"\n'Lately:' while the cracks show: hard to tell {100.0 * hint['unclear'] / max(1, seen):.0f}% of "
              f"outings; the last hint before the turn named the road it took {100.0 * hint['right'] / max(1, called):.0f}%"
              f" of the time ({called} turns)")
    if args.pace:
        rate = {s: gain[s] / max(1, seen_outings[s]) for s in gain}
        mean = sum(rate.values()) / len(rate)
        print("\nPACE = {")
        for s in sorted(rate):
            print(f'    "{s}": {mean / rate[s]:.2f},  # {rate[s]:.3f} per outing')
        print("}")


if __name__ == "__main__":
    main(sys.argv[1:])
