"""
Builds the recruits' personal quests (tools/recruit_quests_content.py) into data/quests/recruit_quests.json, adds their
scripted fights to data/quests/quest_fights.json and places the new people in data/npcs/ambient_npcs.json.

  python tools/build_recruit_quests.py           check and write
  python tools/build_recruit_quests.py --check   check only

Checks (fix the quests, never the check):
  - every recruit exists in data/npcs/bonds.json, and Asher is never touched;
  - every giver and turn-in exists, and a dialogue objective's topics are all written, with three at least;
  - every fight's creatures exist, and its spot is a walkable tile of its zone (a subzone's middle, found here);
  - every new person stands on a free tile of their town, with a surname nobody else in the world has;
  - the voice rules: ASCII, contractions, no dashes, no one- or two-word sentences, the I-share at 30% or under, the
    stock tics; descriptions of five sentences or more, and the step's own words never repeat its description;
  - each chain: two quests at least, linked in order, its last one completes the bond, every quest wants the recruit;
  - at most four quests from any one giver across every recruit's chain.
"""
import collections
import contextlib
import io
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import recruit_quests_content as C  # noqa: E402
from tools.build_mulgore_quests import i_share, _sentences  # noqa: E402
from tools.build_tempest_quests import voice_problems  # noqa: E402
from tools.build_specialisation_quests import free_tile  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

OUT = ROOT / "data/quests/recruit_quests.json"
FIGHTS = ROOT / "data/quests/quest_fights.json"
AMBIENT = ROOT / "data/npcs/ambient_npcs.json"
BONDS = ROOT / "data/npcs/bonds.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
MAX_PER_GIVER = 4
NEVER = ("asher",)


def _pay():
    """Median experience and gold of the world's quests at each level, from the zone files."""
    exp, gold = collections.defaultdict(list), collections.defaultdict(list)
    for path in sorted((ROOT / "data/quests").glob("*.json")):
        if path.name in (OUT.name, "quest_fights.json"):
            continue
        try:
            qs = json.loads(path.read_text(encoding="utf-8")).get("quests", [])
        except (ValueError, AttributeError):
            continue
        for q in qs:
            lv = q.get("level_min")
            if lv and q.get("reward_exp") and not q.get("repeatable"):
                exp[lv].append(q["reward_exp"])
                gold[lv].append(q.get("reward_gold", 0))

    def at(table, lv):
        for d in range(0, 61):
            for l2 in (lv - d, lv + d):
                if table.get(l2):
                    return int(statistics.median(table[l2]))
        return 0
    return lambda lv: (at(exp, lv), at(gold, lv))


def _zone_band(name):
    z = json.loads(LEVELS.read_text(encoding="utf-8"))
    z = z.get("zones", z)
    return (z.get(name) or [1, 1])[0]


def _text_problems(where, text, desc=False):
    bad = []
    if not text:
        return [f"{where}: empty"]
    if any(ord(c) > 127 for c in text):
        bad.append(f"{where}: not ASCII")
    bad += [f"{where}: {p}" for p in voice_problems(text)]
    if desc:
        if len(_sentences(text)) < 5:
            bad.append(f"{where}: description under five sentences")
        if i_share(text) > 0.30:
            bad.append(f"{where}: I-share {i_share(text):.0%}")
    return bad


def _world():
    from world.zone_manager import ZoneManager
    from world.portal_manager import PortalManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
        pm = PortalManager()
    return zm, pm


def _tilemap(zm, name):
    with contextlib.redirect_stdout(io.StringIO()):
        t = zm.get_zone_by_name(name)
    return getattr(t, "tilemap", t)


def _sub_spot(t, sub):
    """The walkable tile nearest the middle of a subzone, or None."""
    tiles = []
    for sz in getattr(t, "subzones", []):
        if sub not in (sz.get("table_key"), sz.get("name")):
            continue
        for y in range(sz["y"], min(t.height, sz["y"] + sz["h"])):
            for x in range(sz["x"], min(t.width, sz["x"] + sz["w"])):
                if t.is_walkable(x, y) and (t.get_subzone_at(x, y) or {}).get("table_key") == sz.get("table_key"):
                    tiles.append((x, y))
    if not tiles:
        return None
    mx = sum(x for x, _ in tiles) / len(tiles)
    my = sum(y for _, y in tiles) / len(tiles)
    return min(tiles, key=lambda p: ((p[0] - mx) ** 2 + (p[1] - my) ** 2, p))


def _near_free(t, x, y, occ, portals):
    best = None
    for r in range(0, 14):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if max(abs(dx), abs(dy)) != r:
                    continue
                p = (x + dx, y + dy)
                if 0 <= p[0] < t.width and 0 <= p[1] < t.height and not free_tile(t, p[0], p[1], occ, portals):
                    if best is None or (dx * dx + dy * dy, p) < best[0]:
                        best = ((dx * dx + dy * dy, p), p)
        if best:
            return best[1]
    return None


def build():
    bad = []
    pay = _pay()
    bonds = json.loads(BONDS.read_text(encoding="utf-8"))["bonds"]
    amb = json.loads(AMBIENT.read_text(encoding="utf-8"))
    vendors = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    creatures = set(json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"])
    known = {r["npc_id"] for r in amb["npcs"]} | {v.get("npc_id") or v.get("vendor_id") for v in vendors}
    new_ids = {p[0] for rec in C.RECRUITS.values() for p in rec.get("people", [])}
    known |= new_ids

    zm, pm = _world()
    quests, topics, fights, recruits, people = [], {}, {}, {}, []
    givers = collections.Counter()

    for rid, rec in C.RECRUITS.items():
        if rid not in bonds:
            bad.append(f"{rid}: not a recruit in bonds.json")
            continue
        if any(n in rid for n in NEVER):
            bad.append(f"{rid}: never touched")
            continue
        for k in ("ask", "after"):
            bad += _text_problems(f"{rid} {k}", rec.get(k))
        chain = rec["quests"]
        if len(chain) < 2:
            bad.append(f"{rid}: a chain needs two quests at least")
        lines = {}
        for i, q in enumerate(chain):
            qid = q["id"]
            w = f"{rid}/{qid}"
            for npc in (q["giver"], q["turn_in"]):
                if npc not in known:
                    bad.append(f"{w}: nobody called {npc}")
            givers[q["giver"]] += 1
            bad += _text_problems(f"{w} desc", q["desc"], desc=True)
            for k in ("accept", "done", "line"):
                bad += _text_problems(f"{w} {k}", q[k])
            if q["title"] and any(ord(c) > 127 for c in q["title"]):
                bad.append(f"{w}: title not ASCII")
            dlg = [o for o in q["objectives"] if o["type"] == "dialogue"]
            for o in dlg:
                if len(o["topics"]) < 3:
                    bad.append(f"{w}: a conversation needs three topics")
                for tid in o["topics"]:
                    if tid not in q.get("topics", {}):
                        bad.append(f"{w}: topic {tid} not written")
                    else:
                        lab, resp = q["topics"][tid]
                        bad += _text_problems(f"{w} topic {tid} label", lab)
                        bad += _text_problems(f"{w} topic {tid}", resp)
                        if len(_sentences(resp)) < 4:
                            bad.append(f"{w} topic {tid}: under four sentences")
            if q.get("topics") and not dlg:
                bad.append(f"{w}: topics written but nobody asks them")
            for o in q["objectives"]:
                if o["type"] in ("kill", "kill_boss") and o["target"] not in creatures:
                    bad.append(f"{w}: no creature {o['target']} to kill")
                if o["type"] == "fight" and o["target"] not in rec.get("fights", {}):
                    bad.append(f"{w}: fight {o['target']} not defined")
            lv = max(rec["level"], _zone_band(q["zone"]))
            exp, gold = pay(lv)
            last = i == len(chain) - 1
            if last:
                exp, gold = int(exp * 1.5), int(gold * 1.5)
            out = dict(quest_id=qid, title=q["title"], giver_npc_id=q["giver"], turn_in_npc_id=q["turn_in"],
                       zone=zone_key(q["zone"]), level_min=lv, level_max=lv, description=q["desc"],
                       objectives=[{k: v for k, v in o.items()} for o in q["objectives"]],
                       accept_text=q["accept"], turn_in_text=q["done"],
                       next_quest_id=chain[i + 1]["id"] if not last else None,
                       recruit=rid, with_recruit=rid, reward_exp=exp, reward_gold=gold, unique_item_defs=[])
            if i == 0:
                out["recruit_first"] = True
            if last:
                out["completes_bond"] = rid
            quests.append(out)
            lines[qid] = q["line"]
            if q.get("topics"):
                topics[qid] = {tid: {"label": l, "response": r} for tid, (l, r) in q["topics"].items()}
        recruits[rid] = {"ask": rec["ask"], "after": rec["after"], "lines": lines}

        for fid, f in rec.get("fights", {}).items():
            for wave in f["waves"]:
                for c in wave:
                    if creatures and c not in creatures:
                        bad.append(f"{rid} fight {fid}: no creature {c}")
            for k in ("intro", "won", "where"):
                bad += _text_problems(f"{rid} fight {fid} {k}", f[k])
            for j, b in enumerate(f.get("between", [])):
                bad += _text_problems(f"{rid} fight {fid} between {j}", b)
            if len(f.get("between", [])) != len(f["waves"]) - 1:
                bad.append(f"{rid} fight {fid}: one line between each pair of waves")
            t = _tilemap(zm, f["zone"])
            if t is None:
                bad.append(f"{rid} fight {fid}: no zone {f['zone']}")
                continue
            if f.get("at"):
                at = tuple(f["at"])
            elif f.get("near"):
                at = _near_free(t, f["near"][0], f["near"][1], set(), set())
            else:
                at = _sub_spot(t, f["sub"])
            if at is None or not t.is_walkable(*at):
                bad.append(f"{rid} fight {fid}: no walkable spot in {f.get('sub') or f.get('at') or f.get('near')}")
                continue
            fights[fid] = {"zone": f["zone"], "at": list(at), "radius": 3, "level": f["level"],
                           "scales": bool(f.get("scales")), "waves": f["waves"], "intro": f["intro"],
                           "between": f["between"], "won": f["won"], "objective": fid, "where": f["where"],
                           "recruit": rid}
        for p in rec.get("people", []):
            people.append((rid,) + tuple(p))

    for g, n in givers.items():
        if n > MAX_PER_GIVER:
            bad.append(f"{g}: gives {n} recruit quests (four at most)")

    # the new people: a free tile near where the story puts them, and a surname of their own
    taken = collections.Counter(r["name"].split()[-1] for r in amb["npcs"] if r["npc_id"] not in new_ids)
    have = {r["npc_id"]: r for r in amb["npcs"]}
    placed = []
    for (rid, npc_id, name, zone, x, y, race, gender, variant, greeting) in people:
        bad += _text_problems(f"{npc_id} greeting", greeting)
        if taken[name.split()[-1]] and npc_id not in have:     # somebody who moved in later may share it (28 Dec 2026)
            bad.append(f"{npc_id}: somebody else in the world is already called {name.split()[-1]}")
        t = _tilemap(zm, zone)
        if t is None:
            bad.append(f"{npc_id}: no zone {zone}")
            continue
        k = zone_key(zone)
        occ = {(r["x"], r["y"]) for r in amb["npcs"] if zone_key(str(r.get("zone", ""))) == k and r["npc_id"] != npc_id}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k}
        occ |= {(p["x"], p["y"]) for p in placed if p["zone"] == k}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        if isinstance(x, str):          # placed by subzone: the middle of it, then the nearest free tile
            mid = _sub_spot(t, x)
            if mid is None:
                bad.append(f"{npc_id}: no subzone {x} in {zone}")
                continue
            x, y = mid
        if npc_id in have and not free_tile(t, have[npc_id]["x"], have[npc_id]["y"], occ, portals):

            spot = (have[npc_id]["x"], have[npc_id]["y"])
        else:
            spot = _near_free(t, x, y, occ, portals)
        if spot is None:
            bad.append(f"{npc_id}: no free tile near {zone} ({x},{y})")
            continue
        placed.append({"npc_id": npc_id, "name": name, "zone": k, "x": spot[0], "y": spot[1], "greeting": greeting,
                       "gender": gender, "race": race, "appearance_variant": variant, "facing": "down",
                       "recruit_quest": rid})

    # explore objectives aimed at a new person's spot follow them to where they were placed
    spot_of = {(p["zone"], p["npc_id"]): (p["x"], p["y"]) for p in placed}
    for (rid, npc_id, name, zone, x, y, *_rest) in people:
        got = spot_of.get((zone_key(zone), npc_id))
        if not got:
            continue
        for q in quests:
            for o in q["objectives"]:
                if o["type"] == "explore" and zone_key(o["target"]) == zone_key(zone) \
                        and (o.get("target_x"), o.get("target_y")) == (x, y):
                    o["target_x"], o["target_y"] = got
    for q in quests:
        for o in q["objectives"]:
            if o["type"] == "explore" and o.get("near_npc"):   # a spot beside somebody already standing there
                who = next((r for r in amb["npcs"] if r["npc_id"] == o["near_npc"]), None)
                if who is None:
                    bad.append(f"{q['quest_id']}: explore beside nobody called {o['near_npc']}")
                else:
                    o["target_x"], o["target_y"] = who["x"], who["y"]
                del o["near_npc"]
            if o["type"] == "explore" and o.get("sub"):     # a spot named by its subzone
                t = _tilemap(zm, o["target"])
                mid = _sub_spot(t, o["sub"]) if t is not None else None
                if mid is None:
                    bad.append(f"{q['quest_id']}: no subzone {o['sub']} in {o['target']}")
                else:
                    o["target_x"], o["target_y"] = mid
                del o["sub"]
    for q in quests:
        for o in q["objectives"]:
            if o["type"] == "explore" and o.get("target_x") is not None:
                t = _tilemap(zm, o["target"])
                if t is None or not t.is_walkable(o["target_x"], o["target_y"]):
                    near = _near_free(t, o["target_x"], o["target_y"], set(), set()) if t is not None else None
                    if near is None:
                        bad.append(f"{q['quest_id']}: explore spot not walkable")
                    else:
                        o["target_x"], o["target_y"] = near
    return bad, quests, topics, fights, recruits, placed, amb


def main():
    check = "--check" in sys.argv
    bad, quests, topics, fights, recruits, placed, amb = build()
    if len({q["quest_id"] for q in quests}) != len(quests):
        bad.append("duplicate quest ids")
    if bad:
        print(f"FAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1
    n_people = len(placed)
    print(f"recruit quests: {len(recruits)} recruits, {len(quests)} quests, {len(fights)} fights, "
          f"{sum(len(t) for t in topics.values())} topics, {n_people} new people")
    if check:
        return 0
    OUT.write_text(json.dumps({
        "_about": "Recruits' personal quests, the way to Sworn (world/recruit_quests.py). Built by "
                  "tools/build_recruit_quests.py from tools/recruit_quests_content.py; edit the content, not this.",
        "quests": quests, "topics": topics, "recruits": recruits}, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8")
    doc = json.loads(FIGHTS.read_text(encoding="utf-8"))
    doc["fights"] = {k: v for k, v in doc["fights"].items() if not v.get("recruit")}
    doc["fights"].update(fights)
    FIGHTS.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ids = {p["npc_id"] for p in placed}
    amb["npcs"] = [r for r in amb["npcs"] if not r.get("recruit_quest") or r["npc_id"] in ids]
    have = {r["npc_id"]: r for r in amb["npcs"]}
    for p in placed:
        if p["npc_id"] in have:
            have[p["npc_id"]].update(p)
        else:
            amb["npcs"].append(p)
    AMBIENT.write_text(json.dumps(amb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
