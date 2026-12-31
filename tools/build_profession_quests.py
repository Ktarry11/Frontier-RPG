#!/usr/bin/env python3
"""The trainers' profession quests (tools/profession_quests.py). Idempotent.

    PYTHONPATH=. python3 tools/build_profession_quests.py

Writes data/quests/profession_quests.json. Each quest: a craft at the trainer's own trade, offered to anyone with the
trade at the test's skill and the quest's level (specialised or not), paid in a world pattern of the trade a little
above the test that no trainer teaches. Checked first:
  - the giver trains that trade and gives no more than Kyle's four quests in all;
  - the test is a trainer recipe of the trade (so anybody at that skill can make it);
  - the reward is a world pattern (a drop first, else an ordinary seller's; never a hidden seller's, a place's
    exclusive, a heroic or a specialisation's own),
    each quest's different and none another quest already gives;
  - the Shattered Reaches' audit (voice, contractions, ASCII, counts in prose) and Mulgore's (five-sentence
    descriptions, accept lines a new beat and under 200 characters, under 30% of sentences opening with I).
"""
import collections
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import profession_quests as PQ  # noqa: E402
from tools.build_mulgore_quests import i_share, echo, _sentences  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

OUT = ROOT / "data/quests/profession_quests.json"
#: experience and copper by level: about the median quest of that level (a craft is a short job, so a little under)
PAY = {12: (700, 1500), 20: (1300, 3500), 28: (2000, 6000), 35: (2500, 8500), 42: (3000, 11000),
       52: (4500, 18000), 58: (5500, 22000), 31: (2200, 7000), 50: (4200, 16000), 53: (4800, 19000)}
MAX_PER_GIVER = 4


class _Hub:
    HUB_GIVERS = {q[1] for q in PQ.QUESTS} | {q[1] for q in PQ.ERRANDS}
    STARTER_IDS = {}


B.SQ = _Hub
B.MAX_PER_GIVER = MAX_PER_GIVER
B.HUB_SHARE = 1.0
B.MAPS = {}


def quality(r):
    o = r.get("output") or {}
    it = o.get("item") or {}
    return {"epic": 3, "rare": 2, "uncommon": 1}.get(it.get("rarity") or o.get("rarity"), 0) + \
        (1 if o.get("kind") in ("armor", "weapon") else 0)


def given_elsewhere():
    out = {}
    for f in glob.glob(str(ROOT / "data/quests/*.json")):
        if Path(f) == OUT:
            continue
        try:
            qs = json.loads(Path(f).read_text(encoding="utf-8")).get("quests") or []
        except ValueError:
            continue
        for q in qs:
            if isinstance(q, dict):
                out[q["quest_id"]] = q
    return out


def main():
    from world.recipe_manager import _load_all_recipes
    from world.recipe_finds import exclusive_ids
    R = _load_all_recipes()
    ex = exclusive_ids()
    npcs = {r["npc_id"]: r for r in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]}
    teaches = json.loads((ROOT / "data/training/trainers.json").read_text(encoding="utf-8"))["profession_trainers"]     # what the game goes by
    other = given_elsewhere()
    taken = {q.get("reward_recipe") for q in other.values() if q.get("reward_recipe")}
    already = collections.Counter(q.get("giver_npc_id") for k, q in other.items() if not q.get("prestige"))
    # a pattern a hidden seller stocks stays theirs (Kyle's secrets stay secret, and so does what they sell)
    from world.secrets import get_secrets
    sec = get_secrets()
    hidden_stock = set()
    for v in json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]:
        if v.get("hidden") or sec.is_hidden_vendor(v["vendor_id"]):
            hidden_stock |= set(v.get("sells") or [])
    # and a faction's reward patterns stay the faction's (bought with standing, data/factions/factions.json)
    from world.faction_manager import reward_stock
    hidden_stock |= set(reward_stock())
    # a quest that's already in the game keeps the pattern and the pay it's got, whatever's come along since
    was = {q["quest_id"]: q for q in json.loads(OUT.read_text(encoding="utf-8"))["quests"]} if OUT.is_file() else {}
    taken |= {q["reward_recipe"] for q in was.values()}
    bad, qs = [], []
    # a job with an errand: a component off the creatures of a nearby zone first (tools/profession_quests.ERRANDS)
    errand_of = {}
    jobs = list(PQ.QUESTS)
    for qid, giver, trade, level, test, errand, title, desc, accept, done in PQ.ERRANDS:
        jobs.append((qid, giver, trade, level, test, title, desc, accept, done))
        errand_of[qid] = errand
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    hidden_z = set(json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    rows = []
    for qid, (iid, iname, idesc, zone, creatures, _c) in errand_of.items():
        t = enc.get(zone)
        spawns = set()
        if t and zone not in hidden_z:
            spawns = set(t["open_zone"]["creatures"])
            for sub in (t.get("subzones") or {}).values():
                spawns |= set(sub["creatures"])
        for c in creatures:
            if c not in spawns:
                bad.append(f"{qid}: {c} doesn't spawn in {zone} (or the zone's hidden)")
            rows.append((c, iid, iname, idesc, B.RATE))
    for qid, giver, trade, level, (rid, n, label), title, desc, accept, done in jobs:
        g = npcs.get(giver)
        if g is None or trade not in teaches.get(giver, g.get("trains_profession") or []):
            bad.append(f"{qid}: {giver} doesn't train {trade}")
            continue
        prof, r = R.get(rid, (None, None))
        if prof != trade or (r.get("source", "trainer") != "trainer"):
            bad.append(f"{qid}: test {rid} isn't a {trade} trainer recipe")
            continue
        skill = r.get("skill_required", 0)
        best = None
        # a world drop first, then an ordinary seller's pattern; a trade whose first ones start late reaches further
        # (and when a trade's world patterns above the test are all spoken for, one a little below it)
        if qid in was and was[qid]["reward_recipe"] in R:
            best = (0, 0, was[qid]["reward_recipe"])
        for sources, below, reach in () if best else (({"drop"}, -5, 45), ({"drop", "vendor"}, -5, 45), ({"drop", "vendor"}, -5, 90),
                                      ({"drop", "vendor"}, 40, 90)):
            for wid, (p, w) in R.items():
                sk = w.get("skill_required", 0)
                if p != trade or w.get("source") not in sources or wid in ex or wid in taken or wid in hidden_stock:
                    continue
                if w.get("specialisation") or not (skill - below <= sk <= skill + reach):
                    continue
                cand = (quality(w), -abs(sk - (skill + 20)), wid)
                if best is None or cand > best:
                    best = cand
            if best:
                break
        if not best:
            bad.append(f"{qid}: no world pattern of {trade} between {skill + 5} and {skill + 90} is free")
            continue
        taken.add(best[2])
        xp, cu = (was[qid]["reward_exp"], was[qid]["reward_gold"]) if qid in was else PAY[level]
        if qid in PQ.CODA:
            desc = desc + " " + PQ.CODA[qid]
        qs.append(dict(quest_id=qid, title=title, giver_npc_id=giver, turn_in_npc_id=giver, zone=zone_key(g["zone"]),
                       level_min=level, level_max=level, description=desc,
                       objectives=([{"type": "fetch", "target": errand_of[qid][0], "count": errand_of[qid][5],
                                     "label": errand_of[qid][1]}] if qid in errand_of else [])
                       + [{"type": "craft", "target": rid, "count": n, "label": label}],
                       accept_text=accept, turn_in_text=done, next_quest_id=None,
                       requires_trade={"trade": trade, "skill": skill, "level": level, "specialised": "any"},
                       reward_recipe=best[2], reward_exp=xp, reward_gold=cu, unique_item_defs=[]))
    mine = collections.Counter(q["giver_npc_id"] for q in qs)
    for g, k in mine.items():
        if k + already[g] > MAX_PER_GIVER:
            bad.append(f"{g} would give {k + already[g]} quests")
    for q in qs:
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
    if not bad:
        bad += B.audit(qs, [(r[0], r[1]) for r in rows])
    if bad:
        print(f"\nFAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    dd = json.loads(B.DROPS.read_text(encoding="utf-8"))
    for cre, iid, nm, idesc, ch in rows:
        have = {r["item_id"]: r for r in dd["drops"].get(cre, [])}
        have[iid] = {"item_id": iid, "name": nm, "category": "quest", "description": idesc, "chance": ch}
        dd["drops"][cre] = list(have.values())
    B.DROPS.write_text(json.dumps(dd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(qs)} profession quests from {len(mine)} trainers, "
          f"{dict(collections.Counter(q['requires_trade']['trade'] for q in qs))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
