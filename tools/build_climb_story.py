#!/usr/bin/env python3
"""Somebody with Your Name (tools/second_name.py): the quests, letters, fights and people that only somebody who's prestiged ever meets.

    PYTHONPATH=.:tools python3 tools/build_climb_story.py [--check]

Writes data/quests/climb_story.json ("climb_" files are kept through a prestige, world/prestige.KEEPS_FILES), the letters (mail_starters.json), the fights
(quest_fights.json, with "stars": they grow with the party's constellation), the answers (homebrew_topics.json), the bosses and Wendel. Everything's stood on
the live maps: a spot's the nearest free tile to somebody who's already there, and a fight's outside the door that it's named for.
"""
import contextlib
import copy
import io
import json
import subprocess
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import first_steps_again         # noqa: E402
import second_name               # noqa: E402
import second_roads              # noqa: E402
import middle_roads              # noqa: E402
import far_roads                 # noqa: E402
import high_roads                # noqa: E402
import sky_roads                 # noqa: E402
import deep_roads                # noqa: E402
import odd_roads                 # noqa: E402
import under_roads               # noqa: E402
import home_roads                # noqa: E402
import long_roads                # noqa: E402
import city_roads                # noqa: E402
import deep_ends                 # noqa: E402
import wide_roads               # noqa: E402
import salt_roads               # noqa: E402
import wayside                  # noqa: E402
import upcountry                # noqa: E402
import second_ends              # noqa: E402
import round_again              # noqa: E402


#: every batch of them. Each has its own prefix, its own quest file and its own block of sprite rules
BATCHES = (second_name, first_steps_again, second_roads, middle_roads, far_roads, high_roads, sky_roads, deep_roads, odd_roads, under_roads, home_roads, long_roads, city_roads, deep_ends, wide_roads, salt_roads, wayside, upcountry, second_ends, round_again)
D = second_name

Q, PRE, FILE, HEAD = ROOT / "data" / "quests", "sn_", "climb_story", "THE CLIMB'S STORY"
XP, GOLD = (lambda lv: 75 * lv + 60), (lambda lv: 320 * lv)
TUNE = {"the_debt": (0.85, 0.5), "the_farm": (1.1, 2.0), "the_gunner": (1.2, 1.8), "the_wall": (1.2, 1.9), "the_toll": (1.5, 2.8)}      # tools/sim_quest_fight.py --level
BOSS_TUNE = {"Haddo the Collector": (1.6, 0.9), "Captain Rhosk": (2.0, 0.8), "Marl Oxley, Gunner of the Drownbell": (2.4, 0.8), "Old Hungry, Who Walks in the Middle": (2.6, 0.8), "Garrick Sloane, Who Wasn't": (3.0, 0.9)}



def turn_to(batch):
    """Everything below works on one batch at a time."""
    global D, PRE, FILE, HEAD, TUNE, BOSS_TUNE
    D, PRE, FILE, HEAD = batch, getattr(batch, "PRE", "sn_"), getattr(batch, "FILE", "climb_story"), getattr(batch, "HEAD", "THE CLIMB'S STORY")
    TUNE, BOSS_TUNE = getattr(batch, "TUNE", FIRST[0]), getattr(batch, "BOSS_TUNE", FIRST[1])


FIRST = (TUNE, BOSS_TUNE)


class Maps:
    def __init__(self):
        from world.zone_manager import ZoneManager
        with contextlib.redirect_stdout(io.StringIO()):
            self.zm = ZoneManager()
        self.npcs = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]
        self.kept = {}

    def zone(self, name):
        from world.zone_keys import zone_key
        z = next(n for n in self.zm.zones if zone_key(n) == zone_key(name))
        if z not in self.kept:
            with contextlib.redirect_stdout(io.StringIO()):
                self.zm.transition_to_zone(z)
            self.kept[z] = self.zm.current_zone
        return self.kept[z]

    def flood(self, t, start, most=10 ** 9):
        """Tiles you can walk to from one, nearest first."""
        seen, todo, out = {start}, deque([start]), []
        while todo and len(out) < most:
            x, y = todo.popleft()
            out.append((x, y))
            for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if n not in seen and 0 <= n[0] < t.width and 0 <= n[1] < t.height and t.is_walkable(*n):
                    seen.add(n)
                    todo.append(n)
        return out

    def beside(self, npc_id, far=2, taken=()):
        """The nearest free tile that's a couple of steps from somebody."""
        from world.zone_keys import zone_key
        n = next((n for n in self.npcs if n["npc_id"] == npc_id), None)
        if n is None:
            raise SystemExit(f"nobody called {npc_id}")
        t = self.zone(n["zone"])
        busy = {(m["x"], m["y"]) for m in self.npcs if zone_key(m["zone"]) == zone_key(n["zone"])} | set(taken) | {(e.x, e.y) if hasattr(e, "x") else tuple(e)[:2] for e in getattr(t, "exits", None) or ()}
        for x, y in self.flood(t, (n["x"], n["y"]), 900):
            if abs(x - n["x"]) + abs(y - n["y"]) >= far and (x, y) not in busy:
                return x, y
        raise SystemExit(f"no room beside {npc_id}")

    def outside(self, zone, door, steps=14):
        """A clear place a short walk from the way into a town."""
        t = self.zone(zone)
        at = None
        from world.portal_manager import PortalManager
        for (x, y), to in next((v for k, v in PortalManager()._links.items() if k.lower() == zone.lower()), {}).items():
            if str(to[0]).lower() == door.lower():
                at = (x, y)
        if at is None:
            raise SystemExit(f"no door from {zone} to {door}")
        walk = self.flood(t, at, 4000)
        for x, y in walk:
            if abs(x - at[0]) + abs(y - at[1]) >= steps and all(t.is_walkable(x + dx, y + dy) for dx in range(-3, 4) for dy in range(-3, 4)):
                return x, y
        raise SystemExit(f"nowhere open outside {door}")


def _merge(path, change):
    from tools.build_return_voyage_content import _detect_format
    raw = path.read_text(encoding="utf-8")
    d = json.loads(raw)
    change(d)
    ind, _nl = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")


def problems():
    from tools.build_tempest_quests import voice_problems
    bad, ids = [], {q["quest_id"] for q in D.QUESTS}
    said = [(L["id"], t) for L in D.LETTERS for t in (L["body"], L["item"]["description"])]
    said += [(q["quest_id"], q[k]) for q in D.QUESTS for k in ("description", "accept_text", "turn_in_text")]
    said += [(k, s[1]) for k, v in D.SPOTS.items() for s in v[1]] + [(k, t) for k, f in D.FIGHTS.items() for t in (f["intro"], f["won"], *f["between"])]
    said += [(k, x) for k, ts in D.TOPICS.items() for t in ts.values() for x in t] + [(n["npc_id"], n["greeting"]) for n in D.NPCS]
    for who, t in said:
        t = t.replace("\n\n", " ")
        for name in ("Delia Thorne.", "Wendel Croft.", "Hesper Dunn, Tally-Clerk.", "Osric Vey.", "Quill Sparkfeather, Postmaster.", "Marisol."):
            t = t.removesuffix(" " + name)
        bad += [f"{who}: {p}" for p in voice_problems(t) if not (who in getattr(D, "PLAIN", ()) and "no contraction" in p)]
    known = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    items = {PRE + k: v for k, v in getattr(D, "ITEMS", {}).items()}
    bad += [f"{k}: {c} isn't anybody" for k, (_n, _d, who) in items.items() for c in who if c not in known]
    said_of = [(k, d) for k, (_n, d, _w) in items.items()]
    bad += [f"{k}: {p}" for k, d in said_of for p in voice_problems(d) if "no contraction" not in p]
    wanted = {o["target"] for q in D.QUESTS for o in q["objectives"] if o["type"] == "fight"}
    if wanted != {PRE + f for f in D.FIGHTS}:
        bad.append(f"fights: {wanted ^ {PRE + f for f in D.FIGHTS}}")
    for k, f in D.FIGHTS.items():
        bad += [f"{k}: {n} isn't anybody" for w in f["waves"] for n in w if n not in known and n not in D.BOSSES]
        if len(f["between"]) != len(f["waves"]) - 1:
            bad.append(f"{k}: {len(f['waves'])} waves and {len(f['between'])} lines between them")
    for q in D.QUESTS:
        if q["next_quest_id"] and q["next_quest_id"] not in ids:
            bad.append(f"{q['quest_id']}: what's {q['next_quest_id']}?")
        bad += [f"{q['quest_id']}: {o['target']} isn't anybody" for o in q["objectives"] if o["type"] in ("kill", "kill_boss") and o["target"] not in known]
        bad += [f"{q['quest_id']}: nobody carries {o['target']}" for o in q["objectives"] if o["type"] == "fetch" and o["target"] not in items]
        if len(q["accept_text"]) > 200:
            bad.append(f"{q['quest_id']}: a long goodbye")
    return bad


def write():
    import levelling_zone as LZ
    from tools import build_silithus_content as SI, build_white_expanse_content as WX
    maps = Maps()

    class R:
        ROSTER = {n: (b[0], b[1], b[1], b[2], b[3], b[4], b[5], b[6], None) for n, b in D.BOSSES.items()}
        HEAVY = {n: b[7] for n, b in D.BOSSES.items()}
    SI.SPRITE_HEAD, SI.SPRITE_FOOT = f"    # {HEAD} (generated by tools/build_climb_story.py; do not edit by hand)\n", f"    # end of {HEAD.lower()}\n"
    where = {k: list(maps.outside(f["zone"], f["door"])) for k, f in D.FIGHTS.items()}      # before a file's touched: this is what goes wrong
    if R.ROSTER:
        SI.write_sprite_rules(R.ROSTER)
    kit = LZ._shapes(R)
    LZ.merge_json(LZ.CREATURES, "creatures", {n: {"template": b[0], "level_range": [b[1], b[1]], "is_boss": True, "ability_kit": LZ.kit_slug(n), "boss_multiplier": b[2], "tune": {"health": BOSS_TUNE[n][0], "damage": BOSS_TUNE[n][1]}}
                                              for n, b in D.BOSSES.items()}, "creatures.json")
    LZ.merge_json(LZ.KITS, "kits", {LZ.kit_slug(n): kit(n) for n in D.BOSSES}, "ability_kits.json")
    gifts = {}
    for key, (lv, pool) in D.POOLS.items():
        loot, _rows = WX.build_loot({key: pool}, {key: ("humanoid_warrior", lv, lv, 2.0)}, 3, PRE)
        gifts[key] = [{k: v for k, v in i.items() if k not in ("item_id", "spread_role")} for i in loot[key]]
    # who's new, first, so that the spots can keep out of their way
    npcs = []
    for n in D.NPCS:
        n = dict(n)
        maps.npcs = [m for m in maps.npcs if m["npc_id"] != n["npc_id"]]
        n["x"], n["y"] = maps.beside(n.pop("near"), 3)
        n["gone_after"], n["facing"] = [n.pop("until")], "down"
        maps.npcs.append(n)
        npcs.append(n)
    _merge(ROOT / "data/npcs/ambient_npcs.json", lambda d: d.update(npcs=[m for m in d["npcs"] if m["npc_id"] not in {x["npc_id"] for x in D.NPCS}] + npcs))
    qs = copy.deepcopy(D.QUESTS)
    for q in qs:
        lv = q["level_min"]
        n = 1 + sum(o["type"] in ("fight", "kill", "steps", "fetch", "kill_boss") for o in q["objectives"])
        q["reward_exp"], q["reward_gold"] = (0 if lv >= 60 else XP(lv) * n), GOLD(lv) * n
        pool = q.pop("POOL", None)
        if pool:
            q["unique_item_defs"] = gifts[pool]
            q["gear_reward_gear_level"], q["gear_reward_rarity"] = gifts[pool][0]["item_level"], "rare"
        for o in q["objectives"]:
            if o["type"] == "steps" and isinstance(o["spots"], str):      # a list is spots already placed by hand
                zone, spots, wrong = D.SPOTS[o["spots"]]
                got = []
                for who, text in spots:
                    x, y = maps.beside(who, 2, [(s["x"], s["y"]) for s in got])
                    got.append({"x": x, "y": y, "text": text})
                o.update(zone=zone, spots=got, **({"wrong": wrong} if wrong else {}))
            if o["type"] == "dialogue":
                o["choose"] = True
                o.pop("need_any", None)
    (Q / f"{FILE}.json").write_text(json.dumps({"_notes": f"Written by tools/build_climb_story.py from tools/{D.__name__}.py. A prestige never resets these, and `prestige` is how many of them it takes to see each one.", "quests": qs},
                                                   indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if D.LETTERS:
        _merge(Q / "mail_starters.json", lambda d: d.update(starters=[s for s in d["starters"] if not s["id"].startswith("second_name_")] + D.LETTERS))
    def drops(d):
        for who in list(d["drops"]):
            d["drops"][who] = [r for r in d["drops"][who] if not str(r.get("item_id")).startswith(PRE)]
            if not d["drops"][who]:
                del d["drops"][who]
        for k, (name, text, carriers) in getattr(D, "ITEMS", {}).items():
            for c in carriers:
                d["drops"].setdefault(c, []).append({"item_id": PRE + k, "name": name, "category": "quest", "description": text, "chance": 0.75})
    _merge(ROOT / "data/creatures/quest_drops.json", drops)
    fights = {}
    for k, f in D.FIGHTS.items():
        f = dict(f)
        f["at"] = where[k]
        f.pop("door")
        fights[PRE + k] = dict(f, radius=4, objective=PRE + k, scales=True, rescale_kits=True, stars=True, tune={"health": TUNE[k][0], "damage": TUNE[k][1]})
    _merge(Q / "quest_fights.json", lambda d: d.update(fights={**{k: v for k, v in d["fights"].items() if not k.startswith(PRE)}, **fights}))
    _merge(Q / "homebrew_topics.json", lambda d: d["topics"].update({q: {t: {"label": a, "response": b} for t, (a, b) in ts.items()} for q, ts in D.TOPICS.items()}))
    for args in (["vary_clones.py", "--write"], ["curve_pass.py"], ["vary_clones.py", "--write"], ["whole_number_gear.py"], ["qa_rating_stats.py", "--fix"], ["vary_clones.py", "--write"]):
        subprocess.run([sys.executable, str(ROOT / "tools" / args[0]), *args[1:]], check=True, stdout=subprocess.DEVNULL, cwd=ROOT)


def main():
    worst = 0
    only = next((a for a in sys.argv[1:] if not a.startswith("-")), None)
    for batch in BATCHES:
        if only and batch.__name__ != only:
            continue
        turn_to(batch)
        bad = problems()
        for b in bad:
            print("  -", b)
        if bad:
            print(f"{D.__name__}: {len(bad)} things to put right, nothing written")
            worst = 1
            continue
        if "--check" not in sys.argv:
            write()
        print(f"{D.__name__}: {len(D.QUESTS)} quests, {len(D.LETTERS)} letters, {len(D.FIGHTS)} fights")
    return worst


if __name__ == "__main__":
    sys.exit(main())
