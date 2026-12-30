#!/usr/bin/env python3
"""Fit the raids' harder difficulties (world/raid_tiers.py) -> data/raids/tiers.json.

    PYTHONPATH=.:tools python3 tools/fit_raid_tiers.py [--tier uncharted,untamed,unbound] [--raid ...] [--only NAME] [--trash] [--fights 6]
    PYTHONPATH=.:tools python3 tools/fit_raid_tiers.py --report [--raid ...]

Run tools/fit_raids.py first: every number here is on top of Normal's. Kyle, 26 Dec 2026: "balance higher raid with the assumption of prestige. Players will grind out prestige before raiding", so
each difficulty is fitted to a party with the stars of the prestiges that it expects, spent, and in the best gear from the difficulty below it:

    uncharted   Normal's 75s,       prestige 1 to 2,  25 points
    untamed     Uncharted's 78s,    prestige 3 to 5,  44 points
    unbound     Untamed's 81s,      prestige 7 to 10, 66 points

The bar is Normal's own, boss for boss: a careful party wins most of its fights on a raid's first boss and about one in three on its last, in 15 to 20 actions a member.
"""
import argparse
import contextlib
import io
import json
import os
import random
import statistics as st
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
import fit_raids as F  # noqa: E402

OUT = ROOT / "data/raids/tiers.json"
#: difficulty -> (the gear its party comes in, the points in stars that they've spent)
PARTY = {"normal": (69, 0), "uncharted": (75, 25), "untamed": (78, 44), "unbound": (81, 66)}
#: tier 2 (docs/himmelhval_raid.md): each difficulty's met in what the one below it drops, and the stars are only creeping up by then
PARTY2 = {"normal": (85, 66), "uncharted": (86, 72), "untamed": (89, 78), "unbound": (92, 84)}


def party(tier, name=None, raid=None):
    """(gear, points in the stars) of the group that a boss, or a raid, is fitted to on this difficulty."""
    two = raid in F.STARS or F.GOALS.get(name, (0,))[0] >= 85
    return (PARTY2 if two else PARTY)[tier]


def gear(name, tier):
    """The gear they've got by the time they stand in front of this one: a raid's last bosses are met in some of what the raid drops, as Normal's are."""
    cap = party(tier, name)[0]
    if [name] in F.RAIDS["eighteen_thrones"][1]:                       # the large one comes after the other three on every difficulty
        return cap + 3
    return cap + 3 if 75 <= F.GOALS.get(name, (69,))[0] < 85 else cap


class Rig(F.Rig):
    def __init__(self):
        super().__init__()
        import sim_prestige
        with F.quiet():
            self.C = sim_prestige.open_sky()
        self.stars = 0
        self.C.points = lambda _c: self.stars

    def one(self, zone, names, cap, rep, policy, tier="normal"):
        from world import raid_tiers as T
        from world.difficulty import apply_health
        SE, V = self.SE, self.V
        random.seed(zlib.crc32(f"{names[0]}|{tier}|{cap}|{rep}".encode()))
        V.BUFFS, V.CONSUMABLES, V.POLICY = True, policy == "smart", policy
        T.FORCE = tier
        try:
            with F.quiet():
                chars = [self.RG.make(s, r, cap, self.gen) for r, s in SE.PARTY]
                for c, (r, _s) in zip(chars, SE.PARTY):
                    SE.enchant_all(c, r)
                    if self.stars:
                        c.prestige_level = 1
                        self.C.suggest(c)
                    c.current_health = c.health
                    c.current_mana = c.mana
                roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
                foes = []
                for n in names:
                    m = self.cm.spawn_creature(n, level=60)
                    m.location_type = "cave" if zone else "open"
                    m.spawn_zone = zone or "The Sunlit Canopy"
                    m._raid_tier = tier
                    apply_health(m)
                    foes.append(m)
            for i, c in enumerate(chars):
                c.name = f"{c.name}#{i}"
            won, deaths, turns, _hp = V.fight(chars, roles, foes)
        finally:
            T.FORCE = None
        return bool(won), deaths, turns / len(chars)

    def many(self, zone, names, cap, n, policy="smart", start=0, tier="normal"):
        rows = [self.one(zone, names, cap, start + r, policy, tier) for r in range(n)]
        return (sum(w for w, _d, _t in rows) / n, st.mean(d for _w, d, _t in rows), st.mean(t for _w, _d, t in rows))


def table():
    """The live numbers that the game reads, so that a try can be made without writing it down."""
    from world import raid_tiers as T
    T.factor("unbound", "health")
    return T._FACTORS


def save(tier, kind, name, row):
    data = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {"_about": "What each difficulty multiplies Normal by (tools/fit_raid_tiers.py, world/raid_tiers.factor)."}
    row = {k: round(v, 3) for k, v in row.items()}
    if kind == "bosses":
        data.setdefault(tier, {}).setdefault("bosses", {})[name] = row
    else:
        data.setdefault(tier, {}).setdefault("trash", {})[name] = row
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def goal_of(raid, bosses, i, names, tier):
    """(share of wins wanted, actions a member) as tools/fit_raids.py has it for Normal."""
    name = names[0]
    place = min(1.0, i / max(1, sum(b[0] not in F.MINI for b in bosses) - 1)) if raid not in ("leviathans", "t2_hunts") else 0.4
    want = F.WIN_FIRST + (F.WIN_LAST - F.WIN_FIRST) * place
    goal, want = F.MINI.get(name, (F.ACTIONS, want))
    if name in F.GOALS:
        _cap, want, goal, _top = F.GOALS[name]
    from combat.encounters.raid_tiers import LAST
    if tier == "unbound" and name in LAST:
        goal *= 1.15                                     # it gets up again
    return want, goal


def fit(rig, zone, names, want, goal, tier, fights, guess):
    cap, rig.stars = gear(names[0], tier), party(tier, names[0])[1]
    row = table().setdefault(tier, {}).setdefault("bosses", {})[names[0]] = dict(guess)
    keep = row["hits"]
    row["hits"] = row["kit"] = max(0.6, keep * 0.6)
    for i in range(5):                                   # only a fight that was won says how long the boss lasts
        won = [t for w, _d, t in (rig.one(zone, names, cap, r, "smart", tier) for r in range(3)) if w]
        if not won:
            row["hits"] = row["kit"] = row["hits"] * 0.65
            if i > 1:
                row["health"] *= 0.75
            continue
        k = goal / max(1.0, st.mean(won))
        row["health"] = max(0.6, min(16.0, row["health"] * min(1.8, max(0.55, k))))
        if i > 1 and 0.88 < k < 1.14:
            break
    lo, hi, seen = max(0.5, keep * 0.4), keep * 2.6, []
    for _ in range(5):
        x = (lo * hi) ** 0.5
        row["hits"] = row["kit"] = x
        w, d, acts = rig.many(zone, names, cap, fights, start=10, tier=tier)
        seen.append((x, w))
        print(f"   {tier} {names[0]}: health x{row['health']:.2f} damage x{x:.2f}: wins {w:.0%}, {d:.1f} dead, {acts:.0f} actions", flush=True)
        if w > want:
            lo = x
            hi = max(hi, x * 1.1)
        else:
            hi = x
    row["hits"] = row["kit"] = min(12.0, F.curve(seen, want))
    return row


def fit_trash(rig, raid, zone, tier, per):
    cap, rig.stars = party(tier, raid=raid)
    groups = F.packs(raid)
    random.Random(7).shuffle(groups)
    groups = groups[:9]
    row = table().setdefault(tier, {}).setdefault("trash", {})[raid] = {"health": 1.8, "damage": 1.5, "hits": 1.5}

    def run(policy="smart", start=0, n=per):
        rows = [rig.many(zone, list(g), cap, n, policy, start, tier) for g in groups]
        return [st.mean(r[i] for r in rows) for i in range(3)]
    for _ in range(3):
        _w, _d, acts = run(n=1)
        row["health"] *= min(2.5, max(0.4, F.TRASH_ACTIONS / max(0.5, acts)))
    lo, hi, seen = 0.6, 6.0, []
    for _ in range(5):
        x = (lo * hi) ** 0.5
        row["damage"] = row["hits"] = x
        w, d, acts = run(start=10)
        seen.append((x, w))
        print(f"   {tier} {raid} trash: health x{row['health']:.2f} damage x{x:.2f}: wins {w:.0%}, {d:.1f} dead, {acts:.1f} actions", flush=True)
        lo, hi = (x, hi) if w >= F.TRASH_WIN else (lo, x)
    row["damage"] = row["hits"] = F.curve(seen, F.TRASH_WIN)
    return row


def settle():
    """Each difficulty has at least a tenth more health and hits at least a tenth harder than the one before it, whatever the dice said."""
    data, n = json.loads(OUT.read_text(encoding="utf-8")), 0
    for kind in ("bosses", "trash"):
        names = {x for t in PARTY for x in (data.get(t) or {}).get(kind, {})}
        for name in names:
            was = {}
            for t in ("uncharted", "untamed", "unbound"):
                row = (data.get(t) or {}).get(kind, {}).get(name)
                for k, v in (row or {}).items():
                    least = round(was.get(k, 1.0) * 1.1, 3)
                    if v < least:
                        row[k], n = least, n + 1
                was = row or was
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{n} numbers raised to stay above the difficulty before")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", default="uncharted,untamed,unbound")
    ap.add_argument("--raid", default=",".join(F.RAIDS))
    ap.add_argument("--only")
    ap.add_argument("--fights", type=int, default=6)
    ap.add_argument("--trash", action="store_true")
    ap.add_argument("--bosses", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--new", action="store_true", help="only what has no numbers yet (a fit that was stopped)")
    ap.add_argument("--settle", action="store_true", help="no fights: see that every difficulty is harder than the one before it")
    a = ap.parse_args()
    if a.settle:
        return settle()
    rig = Rig()
    for raid in a.raid.split(","):
        zone, bosses = F.RAIDS[raid]
        guess = {}
        for tier in a.tier.split(","):
            done = (json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}).get(tier, {})
            if zone and not (a.only or a.bosses or a.report) and not (a.new and raid in done.get("trash", {})):
                row = fit_trash(rig, raid, zone, tier, 2)
                save(tier, "trash", raid, row)
                print(f"{tier} {raid} trash: {row}", flush=True)
            if a.trash:
                continue
            for i, names in enumerate(bosses):
                if a.only and not any(o.lower() in names[0].lower() for o in a.only.split(",")):
                    continue
                if a.report:
                    cells = []
                    cap, stars = gear(names[0], tier), party(tier, names[0])[1]
                    for policy, c, s in (("careless", cap, stars), ("smart", cap, stars), ("smart", cap + 3, stars), ("smart", cap, 0)):
                        rig.stars = s
                        w, d, t = rig.many(zone, names, c, a.fights, policy, 50, tier)
                        cells.append(f"{policy} {c}, {s} points: {w:4.0%} {d:.1f} dead {t:3.0f}")
                    print(f"{tier:10s}{names[0][:28]:29s}" + "  |  ".join(cells), flush=True)
                    continue
                if a.new and names[0] in done.get("bosses", {}):
                    guess[names[0]] = done["bosses"][names[0]]
                    continue
                want, goal = goal_of(raid, bosses, i, names, tier)
                was = guess.get(names[0])
                g = {k: v * 1.5 for k, v in was.items()} if was else {"health": 1.7, "hits": 1.45, "kit": 1.45}
                row = guess[names[0]] = dict(fit(rig, zone, names, want, goal, tier, a.fights, g))
                save(tier, "bosses", names[0], row)
                print(f"{tier} {names[0]}: {row} (aimed at {want:.0%})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
