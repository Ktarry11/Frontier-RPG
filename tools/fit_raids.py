#!/usr/bin/env python3
"""Fit every raid boss and leviathan to players in real item level 69-75 gear -> data/raids/scale.json.

    PYTHONPATH=. python3 tools/fit_raids.py --raid gallery_zero|sunless_call|underforge|leviathans [--only NAME] [--trash]
    PYTHONPATH=. python3 tools/fit_raids.py --report [--raid ...]      the table: careful and careless, at 69, 72 and 75

Kyle, 23 Dec 2026: "scaled for peak T1 raiding. The players should have ilvl 69-75 gear", and his bar for any boss was 15 to
20 actions a member, and on 30 Dec, "A raid boss should be about 20+ turns, no?". Two steps a boss, with the party of tools/sim_endgame.py in tools/raid_gear.py's gear, buffed, fed and
enchanted, playing carefully (it interrupts, dispels, braces and kills what it's told to):
    1. health, until a careful party at 69 takes ACTIONS actions a member
    2. hits and kit together, until that party wins WIN[place] of its fights: most of them on a raid's first boss, about
       one in three on its last, so the last one wants some raid gear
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
OUT = ROOT / "data/raids/scale.json"
ACTIONS = 20
#: where a boss stands in its raid (first ... last) -> the share of fights a careful item level 69 party should win
WIN_FIRST, WIN_LAST = 0.75, 0.35
#: a raid's gatekeeper, half a boss: shorter, and most parties get past it
MINI = {"Doorwatch Colossus": (9, 0.9), "Lancer Prime Kaedris": (12, 0.75)}
#: a scripted hit is never scaled past this: at more, one missed interrupt is the whole party on the floor. A boss that
#: needs to be harder than that is made harder with its ordinary attacks, which a tank and a healer can answer
HITS_CAP = 2.2
TRASH_ACTIONS, TRASH_WIN = 5, 0.95
#: THE FALLEN BLUFF IS A STEP ABOVE (docs/fallen_bluff_raid_design.md): a careful party in 69s gets past the Lift-Warden and not much
#: else, the rises want 72, the High Rise wants 75, and Cairne wins half his fights with a party in full 75s. {boss: (the item level
#: it's fitted at, the share that party wins, actions a member, the most its scripted hits are scaled)}
_RISE, _HIGH = (72, 0.6, 20, 2.6), (75, 0.6, 21, 3.0)
GOALS = {"The Lift-Warden": (69, 0.65, 19, 2.4), "Nahari, the Huntress Who Rises": (72, 0.5, 22, 2.6), "The Mourning Mother": (72, 0.5, 22, 2.6),
         "Neyani Gloomwalker, the Unbloomed": (72, 0.5, 22, 2.6), "Ixaveth, Mother of Hooks": (75, 0.55, 22, 3.0),
         "Cairne Bloodhoof, Unmade": (75, 0.5, 28, 3.0),
         # the Unwound Hours' hardest (Kyle, 23 Dec 2026: "Morrigan champion can be the hardest boss")
         "Morrigan's Champion": (75, 0.5, 24, 3.0),
         **{n: _RISE for n in ("The Hungering Pack", "Skorrag the Tanner", "Oroken, the Strung Shaman", "The Vision-Drinker", "The Choir of Elders",
                               "The Ancestor-Engine")},
         **{n: _HIGH for n in ("The Totem of Mouths", "Vorghast, the Butcher of the Bluff")}}
#: TIER 2 (docs/himmelhval_raid.md) starts where tier 1 stops: Unbound's 84s and Thunvald's heroics, and the 66 points of stars that a group has by the time it's beaten Unbound (tools/fit_raid_tiers.py). By the back
#: half of a raid they've got some of its own 86s on. Kyle, 28 Dec 2026: normal's harder than usual there
_T2, _T2B = (85, 0.6, 20, 5.0), (86, 0.5, 21, 5.0)
GOALS.update({"Hrafnir Ironhook": (85, 0.7, 20, 5.0), **{n: _T2 for n in ("Harvestmaster Ulfgrim", "Sligra, the Lamprey Queen", "Jarnkett, the Chain Colossus", "Blodvarr, the Red Tide")},
              **{n: _T2B for n in ("Perlind, the Pearl Warden", "Vargrind, the Iron Warden")}, "The Heart of Himmelhval": (86, 0.4, 26, 5.0)})
GOALS.update({"Haldan, the Forge King": (85, 0.7, 20, 5.0), **{n: _T2 for n in ("The Kings' Champions", "High King Eystein", "Nidgrim, the House-Eater", "Aurvald, the Lantern King")},
              **{n: _T2B for n in ("Morkvind, the Night Lord", "Vigmar, the Last Giant")}, "Himmelhval, the Broken Chain": (86, 0.4, 26, 5.0)})
GOALS.update({"Gholm Shellbreaker": (85, 0.7, 20, 5.0), **{n: _T2 for n in ("Moragh the Lurker", "Velissa Blacktide")}, "Uthgar, King of the Deep": (86, 0.4, 26, 5.0)})
GOALS.update({n: _T2 for n in ("Steingrund, the Walking Mountain", "Valkra, the Thunderbird", "Azhar of the Golden Mask", "Kagemori, the Moonlit Blade", "Amberis, the Hive Queen", "Cindrak, the Comet Drake",
                               "Brannok of the Lava", "Mahagan the War Elephant", "Skagrath the Kraken")})
#: the large raid of tier 2 (item level 89) is met in what the three before it drop
_T89 = (86, 0.6, 20, 5.0)
GOALS.update({"Vemund, the Marble King": (86, 0.7, 20, 5.0), **{n: _T89 for n in ("Sigvat, the Drowned King", "Sverker, the Weeping King", "Arnbjorn, the Mire King", "Roald, the Harvest King", "Eirvind Hartsblood", "Hrodgar Stormcrown", "Thorkel, the Winter King",
                                                                          "Haldan Emberhand", "Aurvald, Light of Lysby", "Vardulf Chainbearer")}, "Nobody's King": (86, 0.5, 22, 5.0), "The Oath of Eighteen": (89, 0.45, 26, 5.0)})
STARS = {"eighteen_thrones": 66, "t2_hunts": 66, "himmelhval": 66, "three_nights": 66, "longfall": 66}
UF, SC = "The Underforge of the First House", "The Sunless Call"
RAIDS = {
    "eighteen_thrones": ("The Eighteen Thrones", [["Vemund, the Marble King"], ["Sigvat, the Drowned King"], ["Sverker, the Weeping King"], ["Arnbjorn, the Mire King"], ["Roald, the Harvest King"], ["Eirvind Hartsblood"], ["Hrodgar Stormcrown"], ["Thorkel, the Winter King"], ["Haldan Emberhand"], ["Aurvald, Light of Lysby"], ["Vardulf Chainbearer"], ["Nobody's King"], ["The Oath of Eighteen"]]),
    "longfall": ("Longfall", [["Gholm Shellbreaker"], ["Moragh the Lurker"], ["Velissa Blacktide"], ["Uthgar, King of the Deep"]]),
    "three_nights": ("The Three Nights", [["Haldan, the Forge King"], ["The Kings' Champions"], ["High King Eystein"], ["Nidgrim, the House-Eater"], ["Aurvald, the Lantern King"], ["Morkvind, the Night Lord"],
                                          ["Vigmar, the Last Giant"], ["Himmelhval, the Broken Chain"]]),
    "himmelhval": ("Himmelhval", [["Hrafnir Ironhook"], ["Harvestmaster Ulfgrim"], ["Sligra, the Lamprey Queen"], ["Jarnkett, the Chain Colossus"], ["Blodvarr, the Red Tide"], ["Perlind, the Pearl Warden"],
                                  ["Vargrind, the Iron Warden"], ["The Heart of Himmelhval"]]),
    "fallen_bluff": ("The Fallen Bluff", [["The Lift-Warden"], ["The Hungering Pack"], ["Skorrag the Tanner"],
                                          ["Nahari, the Huntress Who Rises"], ["Oroken, the Strung Shaman"], ["The Vision-Drinker"],
                                          ["The Mourning Mother"], ["The Choir of Elders"], ["The Ancestor-Engine"],
                                          ["Neyani Gloomwalker, the Unbloomed"], ["The Totem of Mouths"],
                                          ["Vorghast, the Butcher of the Bluff"], ["Ixaveth, Mother of Hooks"],
                                          ["Cairne Bloodhoof, Unmade"]]),
    "gallery_zero": ("Gallery Zero", [["Doorwatch Colossus"], ["Overseer Sannoreth"], ["The Counterpart"], ["The Hinge"]]),
    "sunless_call": (SC, [["The Chorus of Nine"], ["Tidewarden Ssarath"], ["The Drowning Hand"], ["High Tidecaller Ysandra"],
                          ["Shadow of Tethys"]]),
    "underforge": (UF, [["Skarnvald, the Gate-Thane"], ["Skald-Chief Vey'thrar"], ["The Foundry Sentinel"],
                        ["Calyx, the Living Crucible"], ["Corvane the Grafted"], ["Lancer Prime Kaedris"],
                        ["Forgemaster Ilvane Ostra"], ["Thrundvar, the Engine That Hungers"]]),
    "leviathans": (None, [["The Pale Shark"], ["The Lure"], ["Grandmother Coil"], ["The Bell Mother"], ["The Trench Ghost"],
                          ["The Walking Hill"], ["The Boiling Fist"]]),
    "t2_hunts": (None, [["Steingrund, the Walking Mountain"], ["Valkra, the Thunderbird"], ["Azhar of the Golden Mask"], ["Kagemori, the Moonlit Blade"], ["Amberis, the Hive Queen"], ["Cindrak, the Comet Drake"],
                        ["Brannok of the Lava"], ["Mahagan the War Elephant"], ["Skagrath the Kraken"]]),
    "caverns": (None, [["The First Animal"], ["The Last Wave"], ["Lord Aelthas of the Lanterns"], ["The Farseer Who Noticed"], ["The Governor of Kalimdor"],
                       ["The Last Warchief"], ["Morrigan's Champion"]]),
}


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


class Rig:
    def __init__(self):
        import raid_gear
        import sim_endgame as SE
        from entities.loot_generator import LootGenerator
        from world.creature_manager import CreatureManager
        with quiet():
            self.cm, self.gen = CreatureManager(), LootGenerator()
        self.RG, self.SE, self.V = raid_gear, SE, SE.V

    def one(self, zone, names, cap, rep, policy):
        """One fight -> (won, deaths, actions a member)."""
        from world.difficulty import apply_health
        SE, V = self.SE, self.V
        random.seed(zlib.crc32(f"{names[0]}|{cap}|{rep}".encode()))
        V.BUFFS, V.CONSUMABLES, V.POLICY = True, policy == "smart", policy
        with quiet():
            chars = [self.RG.make(s, r, cap, self.gen) for r, s in SE.PARTY]
            for c, (r, _s) in zip(chars, SE.PARTY):
                SE.enchant_all(c, r)
                c.current_health = c.health
            roles = {id(c): r for c, (r, _s) in zip(chars, SE.PARTY)}
            foes = []
            for n in names:
                m = self.cm.spawn_creature(n, level=60)
                m.location_type = "cave" if zone else "open"
                m.spawn_zone = zone or "The Sunlit Canopy"
                apply_health(m)
                foes.append(m)
        for i, c in enumerate(chars):
            c.name = f"{c.name}#{i}"
        won, deaths, turns, _hp = V.fight(chars, roles, foes)
        return bool(won), deaths, turns / len(chars)

    def many(self, zone, names, cap, n, policy="smart", start=0):
        rows = [self.one(zone, names, cap, start + r, policy) for r in range(n)]
        return (sum(w for w, _d, _t in rows) / n, st.mean(d for _w, d, _t in rows), st.mean(t for _w, _d, t in rows))


def load():
    try:
        return json.loads(OUT.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"_about": "Raid bosses' and leviathans' own scale: health, scripted hits, and ordinary attacks. Fitted by "
                          "tools/fit_raids.py, read by combat/encounters/raid.py.", "bosses": {}}


def save(name, row, kind="bosses"):
    data = load()                         # read again: another raid's fit may be running beside this one
    data.setdefault(kind, {})[name] = {k: round(v, 3) for k, v in row.items()}
    OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def split(x, top=HITS_CAP):
    """One damage dial -> (scripted hits, ordinary attacks)."""
    return min(x, top), x


def curve(seen, want):
    """The damage where a falling S-curve (in log damage) through every (damage, wins) point crosses `want`."""
    import math
    best = None
    for i in range(121):
        mid = 0.2 * (90 if max(x for x, _w in seen) > 5 else 30) ** (i / 120)
        for steep in (4, 7, 11, 16):
            err = sum((w - 1 / (1 + (x / mid) ** steep)) ** 2 for x, w in seen)
            if best is None or err < best[0]:
                best = (err, mid, steep)
    _e, mid, steep = best
    return min(mid * math.exp(math.log(1 / want - 1) / steep), 1.1 * max(x for x, _w in seen))        # and no further than it's been tried


def packs(raid):
    """The raid's packs as its maps lay them out, each different one once."""
    import importlib
    P = importlib.import_module(f"tools.handbuilt_{raid}").PACKS
    rows = P if isinstance(P, list) else [p for ps in P.values() for p in ps]
    return sorted({tuple(sorted(m[2] for m in p)) for p in rows if not {m[2] for m in p} & set(MINI)})


def fit_trash(rig, raid, zone, per):
    """One scale for a raid's ordinary creatures: health for TRASH_ACTIONS actions a member, damage until a careful
    party at 69 wins TRASH_WIN of them."""
    import world.difficulty as D
    from combat.encounters import raid as R
    R.scale("x", "health")
    D.creature_tune("x", "health")
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    mine = [n for n, d in cre.items() if d.get("raid") == raid and not d.get("is_boss") and n not in R._SCALE]
    row = dict(R._TRASH.get(raid) or {"health": 2.0, "damage": 1.0, "hits": 1.0})
    groups = packs(raid)

    def use():
        R._TRASH[raid] = row
        for n in mine:
            D._TUNES[n] = {k: v * row.get(k, 1.0) for k, v in cre[n]["tune"].items()}

    def run(policy="smart", start=0, n=per):
        use()
        rows = [rig.many(zone, list(g), 86 if raid == "eighteen_thrones" else 85 if raid in STARS else 69, n, policy, start) for g in groups]
        return [st.mean(r[i] for r in rows) for i in range(3)], rows

    row["damage"] *= 0.6
    for _ in range(3):
        (_w, _d, acts), _r = run(n=2)
        row["health"] *= min(3.0, max(0.4, TRASH_ACTIONS / max(0.5, acts)))
    lo, hi, seen = 0.2, 16.0 if raid in STARS else 8.0, []
    for _ in range(5):
        x = (lo * hi) ** 0.5
        row["damage"], row["hits"] = x, max(1.0, min(5.0, x))
        (w, d, acts), _r = run(start=10)
        seen.append((x, w))
        print(f"   {raid} trash: health x{row['health']:.2f} damage x{x:.2f}: wins {w:.0%}, {d:.1f} dead, {acts:.1f} actions", flush=True)
        lo, hi = (x, hi) if w >= TRASH_WIN else (lo, x)
    row["damage"] = curve(seen, TRASH_WIN)
    row["hits"] = max(1.0, min(5.0, row["damage"]))
    for policy in ("careless", "smart"):
        (w, d, acts), rows = run(policy, start=40)
        print(f"   {raid} trash, {policy}: {w:.0%}, {d:.1f} dead, {acts:.1f} actions; "
              + ", ".join(f"{g[0]} {r[0]:.0%}" for g, r in zip(groups, rows)), flush=True)
    return row


def fit(rig, zone, names, want, fights):
    from combat.encounters import raid as R
    name = names[0]
    goal, want = MINI.get(name, (ACTIONS, want))
    cap, want, goal, top = GOALS.get(name, (69, want, goal, HITS_CAP))
    R.scale("x", "health")
    row = dict(R._SCALE.get(name) or {"health": 4.0, "hits": 1.0, "kit": 1.0})
    R._SCALE[name] = row
    lo, hi = 0.6, 14.0 if cap >= 85 else 4.4          # past that a swing that isn't physical takes half a tank at once
    # 1. health: with its damage low enough that the party lives to finish
    keep = row["hits"], row["kit"]
    row["hits"], row["kit"] = min(1.0, keep[0]) * 0.6, min(1.0, keep[1]) * 0.6
    for _ in range(5 if cap >= 85 else 3):
        _w, _d, acts = rig.many(zone, names, cap, 3)
        row["health"] = max(0.5, min(90.0, row["health"] * min(2.5, max(0.4, goal / max(1.0, acts)))))
    # 2. damage: bracket it, then read the answer off a curve through every point (one lucky batch of fights doesn't pick)
    top_lo, top_hi = lo, hi
    for again in range(2 if cap >= 85 else 1):
        if again:                                          # tier 2 hits hard enough that a party spends turns on staying up: take that back off its health, and go round once more
            acts = rig.many(zone, names, cap, fights, start=40)[2]
            if acts < goal * 1.12:
                break
            row["health"] *= max(0.6, goal / acts)
            lo, hi = max(top_lo, row["kit"] * 0.6), min(top_hi, row["kit"] * 2.2)
        seen = []
        for _step in range(4 if again else 6):
            x = (lo * hi) ** 0.5
            row["hits"], row["kit"] = split(x, top)
            w, d, acts = rig.many(zone, names, cap, fights, start=10)
            seen.append((x, w))
            print(f"   {name}: health x{row['health']:.2f} damage x{x:.2f}: wins {w:.0%}, {d:.1f} dead, {acts:.0f} actions", flush=True)
            if w > want:
                lo = x if lo < x else lo
                hi = max(hi, x * 1.05)
            else:
                hi = x
        row["hits"], row["kit"] = split(min(14.0 if cap >= 85 else 4.4, curve(seen, want)), top)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raid", default=",".join(RAIDS))
    ap.add_argument("--only")
    ap.add_argument("--start", type=int, default=0, help="the boss to begin at, counted from 0 (a fit that was stopped)")
    ap.add_argument("--stop", type=int, default=0, help="the boss to stop before")
    ap.add_argument("--fights", type=int, default=8)
    ap.add_argument("--trash", action="store_true", help="only the raid's ordinary creatures")
    ap.add_argument("--bosses", action="store_true", help="only its bosses")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    rig = Rig()
    for raid in a.raid.split(","):
        zone, bosses = RAIDS[raid]
        if raid in STARS:                                 # a party with prestige behind it
            import fit_raid_tiers
            rig = fit_raid_tiers.Rig()
            rig.stars = STARS[raid]
        if a.trash or not (a.only or a.report or a.bosses or raid in ("leviathans", "caverns", "t2_hunts")):
            row = fit_trash(rig, raid, zone, max(2, a.fights // 3))
            if not a.dry_run:
                save(raid, row, "trash")
            print(f"{raid} trash: {row}", flush=True)
            if a.trash:
                continue
        bosses = [b for b in bosses if a.report or b[0] not in MINI] + [b for b in bosses if b[0] in MINI and not a.report]
        for i, names in enumerate(bosses):
            if i < a.start or (a.stop and i >= a.stop):
                continue
            if a.only and a.only.lower() not in names[0].lower():
                continue
            if a.report:
                cells = []
                for policy, cap in ((("careless", 86), ("smart", 86), ("smart", 89)) if raid == "eighteen_thrones" else (("careless", 85), ("smart", 85), ("smart", 86)) if raid in STARS else (("careless", 69), ("smart", 69), ("smart", 72), ("smart", 75))):
                    w, d, t = rig.many(zone, names, cap, a.fights, policy, start=50)
                    cells.append(f"{policy} {cap}: {w:4.0%} {d:.1f} dead {t:3.0f}")
                print(f"{names[0][:28]:29s}" + "  |  ".join(cells), flush=True)
                continue
            place = min(1.0, i / max(1, sum(b[0] not in MINI for b in bosses) - 1)) if raid not in ("leviathans", "t2_hunts") else 0.4
            want = WIN_FIRST + (WIN_LAST - WIN_FIRST) * place
            row = fit(rig, zone, names, want, a.fights)
            if not a.dry_run:
                save(names[0], row)
            print(f"{names[0]}: {row} (aimed at {want:.0%})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
