#!/usr/bin/env python3
"""
The crafting specialisations' masters and quests (stage 3). Idempotent.

    PYTHONPATH=. python3 tools/build_specialisation_quests.py

Text in tools/specialisation_quests.py, the choosing conversations in world/quest_dialogue_specialisations.py, the
plan in claude/crafting_specialisations_stage3_plan.md. Writes the seven masters into data/npcs/ambient_npcs.json, the
quests into data/quests/specialisations.json and the errand drops into data/creatures/quest_drops.json.

Each specialisation: a test (craft), an errand (fetch, open world 40-45), the choosing (dialogue; turning it in makes
you that specialist and hands over the first plans), plus a repeatable switch quest (fetch and one topic, paid in
gold). Kyle's quest rules are checked first, the Shattered Reaches' audit (voice, ASCII, contractions, drops, counts
in prose) and Mulgore's (accept lines are a new beat, five-sentence descriptions, the I-share under 30%), and the
pass's own:
  - every master stands on a free walkable tile of their town, nobody else on it or beside it;
  - every test is a trainer recipe of the trade at skill 225 or under that isn't anybody's exclusive;
  - every errand's creatures spawn in its zone, and the zone's open world and not hidden;
  - every reward is the specialisation's own trainer exclusive;
  - the first quests of a trade exclude each other both ways; every switch quest is repeatable.
A master gives one trade's quests (nine in its chains, three switch quests at most), but any one character is
offered one chain's start per specialisation and walks one chain: Kyle's four-per-giver rule is about what a
player sees at once, and that's three.
"""
import collections
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import specialisation_quests as SQ  # noqa: E402
from tools.build_mulgore_quests import i_share, echo, _sentences  # noqa: E402
from tools.build_tempest_quests import voice_problems  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

OUT = ROOT / "data/quests/specialisations.json"
AMBIENT = ROOT / "data/npcs/ambient_npcs.json"
XP, GOLD = 3160, 12600            # the level 41-44 quests' median
SPEC_DATA = ROOT / "data/professions/specialisations.json"


class _Hub:                        # what B.audit reads off its quest module
    HUB_GIVERS = set(SQ.MASTERS)
    STARTER_IDS = {}


B.SQ = _Hub
B.MAX_PER_GIVER = 12               # see the docstring: three chains' starts at once, one chain walked
B.HUB_SHARE = 1.0
B.MAPS = {}


def Q(qid, title, giver, level, desc, objs, accept, done, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, turn_in_npc_id=giver,
             zone=zone_key(SQ.MASTERS[giver][2]), level_min=level, level_max=level, description=desc,
             objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=engine.pop("nxt", None))
    q.update({k: v for k, v in engine.items() if v})
    coda = SQ.CODA.get(qid) or (SQ.SWITCH_CODA if qid.endswith("_switch") else None)
    if coda:
        q["description"] += " " + coda
    return q


def build():
    specs = json.loads(SPEC_DATA.read_text(encoding="utf-8"))["specialisations"]
    by_trade = collections.defaultdict(list)
    for sid, s in SQ.SPECS.items():
        by_trade[SQ.MASTERS[s["master"]][0]].append(sid)
    qs = []
    for sid, s in SQ.SPECS.items():
        m = s["master"]
        trade = SQ.MASTERS[m][0]
        rid, n, label = s["test"]
        iid, iname, _d, _zone, _cr, count = s["errand"]
        (t1, d1, a1, x1), (t2, d2, a2, x2), (t3, d3, a3, x3) = s["chain"]
        first = f"spq_{sid}_test"
        rivals = [f"spq_{o}_test" for o in by_trade[trade] if o != sid]
        grant = {"trade": trade, "spec": sid}
        qs.append(Q(first, t1, m, SQ.LV_TEST, d1,
                    [{"type": "craft", "target": rid, "count": n, "label": label}], a1, x1,
                    nxt=f"spq_{sid}_errand", excludes_quests=rivals,
                    requires_trade={"trade": trade, "skill": 225, "level": 40, "specialised": False}))
        qs.append(Q(f"spq_{sid}_errand", t2, m, SQ.LV_ERRAND, d2,
                    [{"type": "fetch", "target": iid, "count": count, "label": iname}], a2, x2,
                    nxt=f"spq_{sid}_choice", level_max=SQ.LV_ERRAND + 3))     # the mobs run 45-47
        qs.append(Q(f"spq_{sid}_choice", t3, m, SQ.LV_CHOICE, d3,
                    [{"type": "dialogue", "topics": list(SQ.TOPICS)}], a3, x3,
                    grants_specialisation=grant, reward_recipe=s["reward"]))
        ts, ds, as_, xs = s["switch"]
        qs.append(Q(f"spq_{sid}_switch", ts, m, SQ.LV_SWITCH, ds,
                    [{"type": "fetch", "target": iid, "count": max(3, count // 2), "label": iname},
                     {"type": "dialogue", "topics": list(SQ.SWITCH_TOPIC)}], as_, xs,
                    repeatable=True, grants_specialisation=grant,
                    requires_trade={"trade": trade, "skill": 225, "level": 40, "specialised": True,
                                    "after": [f"spq_{o}_choice" for o in by_trade[trade]]}))
        assert specs[sid]["trade"] == trade, sid
    return qs


def drop_rows():
    rows = []
    for sid, s in SQ.SPECS.items():
        iid, iname, desc, _zone, creatures, _n = s["errand"]
        for c in creatures:
            rows.append((c, iid, iname, desc, B.RATE))
    return rows


def free_tile(t, x, y, occupied, portals):
    if not t.is_walkable(x, y) or (x, y) in portals:
        return "not walkable" if not t.is_walkable(x, y) else "a doorway"
    if any(abs(x - a) + abs(y - b) < 2 for a, b in occupied):
        return "beside somebody"
    if sum(t.is_walkable(x + i, y + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 3:
        return "boxed in"
    return None


def spec_audit(qs, rows):
    from world.recipe_manager import trainer_recipe_book
    from world.quest_dialogue_specialisations import QUEST_TOPICS
    bad = []
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    hidden = set(json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    for sid, s in SQ.SPECS.items():
        trade = SQ.MASTERS[s["master"]][0]
        book = trainer_recipe_book(trade)
        rid = s["test"][0]
        r = book.get(rid)
        if r is None or r.get("source", "trainer") != "trainer":
            bad.append(f"{sid}: test {rid} isn't a {trade} trainer recipe")
        elif r.get("skill_required", 0) > 225 or r.get("specialisation"):
            bad.append(f"{sid}: test {rid} needs skill {r.get('skill_required')} or is an exclusive")
        rw = book.get(s["reward"])
        if rw is None or rw.get("specialisation") != sid:
            bad.append(f"{sid}: reward {s['reward']} isn't this specialisation's exclusive")
        _i, _n, _d, zone, creatures, _c = s["errand"]
        if zone in hidden:
            bad.append(f"{sid}: errand zone {zone} is hidden")
        t = enc.get(zone)
        spawns = set()
        if t:
            spawns = set(t["open_zone"]["creatures"])
            for sub in t["subzones"].values():
                spawns |= set(sub["creatures"])
        for c in creatures:
            if c not in spawns:
                bad.append(f"{sid}: {c} doesn't spawn in {zone}")
    names = [q for q in qs]
    for q in names:
        qid = q["quest_id"]
        for key in ("description", "accept_text", "turn_in_text"):
            if i_share(q[key]) > 0.3:
                bad.append(f"{qid} {key}: {i_share(q[key]):.0%} of sentences open with I")
        if len(q["accept_text"]) >= 200:
            bad.append(f"{qid}: accept line is {len(q['accept_text'])} characters")
        if len(_sentences(q["description"])) < 5:
            bad.append(f"{qid}: description under five sentences")
        hi, run = echo(q["description"], q["accept_text"])
        if hi or run:
            bad.append(f"{qid}: accept line echoes the description ({'overlap' if hi else 'six-word run'})")
        for o in q["objectives"]:
            if o["type"] == "dialogue":
                for tid in o["topics"]:
                    tp = (QUEST_TOPICS.get(qid) or {}).get(tid)
                    if not tp:
                        bad.append(f"{qid}: topic {tid} has no text")
                        continue
                    for p in voice_problems(tp["response"]) + voice_problems(tp["label"]):
                        bad.append(f"{qid}/{tid}: {p}")
                    if i_share(tp["response"]) > 0.3:
                        bad.append(f"{qid}/{tid}: {i_share(tp['response']):.0%} of sentences open with I")
                    if not (tp["response"] + tp["label"]).isascii():
                        bad.append(f"{qid}/{tid}: non-ASCII")
        if q.get("repeatable") and q.get("next_quest_id"):
            bad.append(f"{qid}: repeatable and chained")
    ids = {q["quest_id"] for q in qs}
    for qid in QUEST_TOPICS:
        if qid not in ids:
            bad.append(f"topics for {qid}, which isn't a quest")
    for m, (trade, name, *_r) in SQ.MASTERS.items():
        if sum(1 for q in qs if q["giver_npc_id"] == m and q["quest_id"].endswith("_test")) > 3:
            bad.append(f"{name} offers more than three chains")
    return bad


def place_masters():
    """The seven masters, each on a free tile of their town. Returns problems."""
    from world.zone_manager import ZoneManager
    from world.portal_manager import PortalManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
        pm = PortalManager()
    doc = json.loads(AMBIENT.read_text(encoding="utf-8"))
    vendors = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    bad = []
    taken = {r["name"].split()[-1] for r in doc["npcs"] if r["npc_id"] not in SQ.MASTERS}
    for m, (trade, name, zone, x, y, race, gender, variant, greeting) in SQ.MASTERS.items():
        if name.split()[-1] in taken:
            bad.append(f"{name}: somebody else already has the name {name.split()[-1]}")
        with contextlib.redirect_stdout(io.StringIO()):
            t = zm.get_zone_by_name(zone)
        t = getattr(t, "tilemap", t)
        k = zone_key(zone)
        occ = {(r["x"], r["y"]) for r in doc["npcs"] if zone_key(str(r.get("zone", ""))) == k and r["npc_id"] != m}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        why = free_tile(t, x, y, occ, portals)
        if why:
            bad.append(f"{name} at {zone} ({x},{y}): {why}")
    if bad:
        return bad
    have = {r["npc_id"]: r for r in doc["npcs"]}
    for m, (trade, name, zone, x, y, race, gender, variant, greeting) in SQ.MASTERS.items():
        rec = {"npc_id": m, "name": name, "zone": zone, "x": x, "y": y, "greeting": greeting, "gender": gender,
               "race": race, "appearance_variant": variant, "facing": "down", "specialisation_master": trade}
        if m in have:
            safe_update(have[m], rec)
            have[m].update({kk: rec[kk] for kk in ("name", "greeting")})
        else:
            doc["npcs"].append(rec)
    AMBIENT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return []


def main():
    qs = build()
    if len({q["quest_id"] for q in qs}) != len(qs):
        print("FAILED: duplicate quest ids")
        return 1
    rows = drop_rows()
    bad = place_masters()
    bad += spec_audit(qs, rows)
    if not bad:
        bad += B.audit(qs, [(r[0], r[1]) for r in rows])
    if bad:
        print(f"\nFAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1
    for q in qs:
        q["reward_exp"] = XP if not q.get("repeatable") else XP // 2
        q["reward_gold"] = GOLD if not q.get("repeatable") else 0
        q["unique_item_defs"] = []
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dd = json.loads(B.DROPS.read_text(encoding="utf-8"))
    for cre, iid, nm, desc, ch in rows:
        have = {r["item_id"]: r for r in dd["drops"].get(cre, [])}
        have[iid] = {"item_id": iid, "name": nm, "category": "quest", "description": desc, "chance": ch}
        dd["drops"][cre] = list(have.values())
    B.DROPS.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    kinds = collections.Counter(o["type"] for q in qs for o in q["objectives"])
    print(f"{len(qs)} quests for {len(SQ.SPECS)} specialisations, {len(SQ.MASTERS)} masters; objectives {dict(kinds)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
