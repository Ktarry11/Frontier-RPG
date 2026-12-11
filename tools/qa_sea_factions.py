#!/usr/bin/env python3
"""The sea's factions, mounts and dailies (tools/build_sea_factions.py, tools/build_sea_dailies.py,
world/faction_dailies.py, world/travel_manager.py). Kyle, 10 Dec 2026: sea mounts are "Sea only, faster there",
"Ground mounts don't work underwater", "Some from initial quests"; the dailies come from "Faction givers, pay rep".

    PYTHONPATH=. python3 tools/qa_sea_factions.py

Checks:
  1. both factions exist, with a quartermaster on walkable ground in their town and every shelf entry resolving to a
     real thing; three mounts on each shelf, at Honored, Revered and Exalted, and none of them on sale a step early;
  2. every sea quest pays one of the two (an Oaren giver the Oaren), and every kill-rep creature exists;
  3. the mounts: a ground mount won't come out underwater, a sea mount won't come out on land, R picks the right kind
     on each side, crossing the surface takes the wrong one off you, and a sea mount swims faster in the sea;
  4. the quest mounts are learned when their quests are handed in;
  6. the five heroic-only dungeons: no Normal, the door starts the run at 60, item level 69, two drops of four;
  5. the dailies: four a day from each giver, the same four all day, a different set on another day, once a day each,
     150 standing to the giver's faction, and the giver wears blue markers.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

FIDS = ("deepcallers", "oaren")
QUEST_FILES = ("sea_shallows", "sea_kelp", "sea_coral", "sea_abyss")


def _load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def _shelves(bad):
    from world.faction_manager import FactionManager
    from world.vendor_stock import resolve_vendor_item
    import build_sea_factions as F
    with contextlib.redirect_stdout(io.StringIO()):
        fm = FactionManager()
    fac = _load("data/factions/factions.json")["factions"]
    vendors = {v["vendor_id"]: v for v in _load("data/npcs/vendors.json")["vendors"]}
    for fid in FIDS:
        if fid not in fac or fid not in fm.factions:
            bad.append(f"{fid} isn't a faction")
            continue
        stock = (fac[fid].get("rewards") or {}).get("vendor_stock") or {}
        qm = F.QM[fid]
        if qm not in stock or qm not in vendors:
            bad.append(f"{fid}: no quartermaster {qm}")
            continue
        for tier, rows in stock[qm].items():
            for e in rows:
                if e.startswith("collection:"):
                    from world.collection import get_entry
                    if get_entry(e.split(":", 1)[1]) is None:
                        bad.append(f"{fid} {tier}: {e} isn't a collectable")
                    continue
                if resolve_vendor_item(e) is None:
                    bad.append(f"{fid} {tier}: {e} doesn't resolve")
        f = fm.factions[fid]
        at = {t["id"]: t["at"] for t in f.tiers}
        for tier, cid in F.SHELF_MOUNTS[fid].items():
            earlier = {"honored": "friendly", "revered": "honored", "exalted": "revered"}[tier]
            f.standing = at[earlier]
            if f"collection:{cid}" in fm.vendor_unlocks(qm):
                bad.append(f"{fid}: {cid} is on sale at {earlier}")
            f.standing = at[tier]
            if f"collection:{cid}" not in fm.vendor_unlocks(qm):
                bad.append(f"{fid}: {cid} isn't on sale at {tier}")
        f.standing = 0
    from world import rep_items as RI
    need = RI._table()[0]
    for fid in FIDS:
        for tier, cid in F.SHELF_MOUNTS[fid].items():
            if need.get(f"collectable_{cid}") != (fid, tier):
                bad.append(f"{cid} isn't held to {tier} with {fid} (rep_items: {need.get(f'collectable_{cid}')})")


def _walkable(bad):
    import qa_sea_shallows as Q
    zm = Q._zm()
    vendors = {v["vendor_id"]: v for v in _load("data/npcs/vendors.json")["vendors"]}
    people = {v["npc_id"]: v for v in _load("data/npcs/ambient_npcs.json")["npcs"]}
    for pid, town in (("pw_deepcallers_quartermaster", "Pearlwatch"), ("td_oaren_quartermaster", "Tidelight"),
                      ("pw_tide_captain", "Pearlwatch"), ("td_day_warden", "Tidelight")):
        r = vendors.get(pid) or people.get(pid)
        z = zm.get_zone_by_name(town)
        if r is None:
            bad.append(f"{pid} doesn't exist")
        elif z is None or not z.is_walkable(r["x"], r["y"]):
            bad.append(f"{pid} isn't on walkable ground in {town}")


def _quest_rep(bad):
    from world.faction_manager import FactionManager
    from sea_faction_map import FACTION_BY_GIVER
    with contextlib.redirect_stdout(io.StringIO()):
        fm = FactionManager()
    people = {v["npc_id"]: v for v in _load("data/npcs/ambient_npcs.json")["npcs"]}
    for f in QUEST_FILES:
        for q in _load(f"data/quests/{f}.json")["quests"]:
            fid, amt = fm.quest_reward(q)
            if fid not in FIDS or not amt:
                bad.append(f"{q['quest_id']} pays no sea faction ({fid}, {amt})")
                continue
            g = q["giver_npc_id"]
            race = (people.get(g) or {}).get("race")
            if race == "oaren" and fid != "oaren":
                bad.append(f"{q['quest_id']}: an Oaren giver pays {fid}")
            if g in FACTION_BY_GIVER and FACTION_BY_GIVER[g] != fid:
                bad.append(f"{q['quest_id']} pays {fid}, not {FACTION_BY_GIVER[g]}")
    cre = _load("data/creatures/creatures.json")["creatures"]
    fac = _load("data/factions/factions.json")["factions"]
    for fid in FIDS:
        for n in ((fac[fid].get("kill_rep") or {}).get("creatures") or {}):
            if n not in cre:
                bad.append(f"{fid} pays for killing {n}, who doesn't exist")


def _mounts(bad):
    from world.travel_manager import TravelManager
    land = {"id": "test_land", "name": "Test Horse", "tier": 1}
    sea = {"id": "test_sea", "name": "Test Turtle", "tier": 1, "sea": True}
    tm = TravelManager()
    tm.riding_rank = 1
    tm.owned_mounts = ["test_land", "test_sea"]
    tm.get_mount = lambda i: {"test_land": land, "test_sea": sea}.get(i)
    tm.all_mounts = lambda: ["test_land", "test_sea"]
    tm.owned = lambda: [land, sea]
    tm.riding_skill = lambda rank: {"speed_mult": 1.6, "encounter_mult": 1.0, "name": "x", "level": 20, "price": 0}
    tm.active_mount = "test_land"
    ok, _m = tm.toggle_mount(False, True)
    if not ok or tm.current_mount() is not sea:
        bad.append("underwater, R didn't bring out the sea mount")
    if abs(tm.speed_mult() - 1.6 * TravelManager.SEA_SPEED) > 1e-9:
        bad.append(f"a sea mount in the sea moves at {tm.speed_mult()}, not {1.6 * TravelManager.SEA_SPEED}")
    if not tm.entered_map(False) or tm.mounted:
        bad.append("surfacing on a sea mount didn't take it off you")
    ok, _m = tm.toggle_mount(False, False)
    if not ok or tm.current_mount() is not land:
        bad.append("on land, R didn't bring out the ground mount")
    if abs(tm.speed_mult() - 1.6) > 1e-9:
        bad.append(f"a ground mount on land moves at {tm.speed_mult()}, not 1.6")
    if not tm.entered_map(True) or tm.mounted:
        bad.append("diving on a ground mount didn't take it off you")
    ok, msg = tm.choose_mount("test_land", False, True)
    if ok:
        bad.append("a ground mount came out underwater")
    ok, msg = tm.choose_mount("test_sea", False, False)
    if ok:
        bad.append("a sea mount came out on land")
    only_land = TravelManager()
    only_land.riding_rank = 1
    only_land.get_mount = lambda i: land if i == "test_land" else None
    only_land.all_mounts = lambda: ["test_land"]
    only_land.owned = lambda: [land]
    only_land.active_mount = "test_land"
    ok, _m = only_land.toggle_mount(False, True)
    if ok:
        bad.append("with only a ground mount, R still rode underwater")
    from world.collection import entries
    sea_mounts = [e for e in entries() if e["kind"] == "mount" and (e.get("effect") or {}).get("sea")]
    if len(sea_mounts) != 8:
        bad.append(f"{len(sea_mounts)} sea mounts, not 8")
    srcs = {e.get("source") for e in sea_mounts}
    for q in ("quest:pw_down_the_anchor_line", "quest:cw_the_city_of_light"):
        if q not in srcs:
            bad.append(f"no sea mount comes from {q}")


def _quest_mount_learned(bad):
    from world import collection as C
    from world.quest_manager import QuestManager
    from world.quest import QuestStatus
    got = []
    real = C.grant
    C.grant = lambda cid: got.append(cid)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            qm = QuestManager()
        q = qm.quests["pw_down_the_anchor_line"]
        q.status = QuestStatus.READY_TO_TURN_IN
        player = SimpleNamespace(inventory=[], level=60, add_gold=lambda *a, **k: None, gain_exp=lambda *a, **k: None)
        party = SimpleNamespace(award_experience=lambda *a, **k: None, add_currency=lambda *a, **k: None,
                                members=[player], copper=0)
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                qm.turn_in_quest("pw_down_the_anchor_line", player, party)
            except Exception:                                   # noqa: BLE001 - only the grant matters here
                pass
    finally:
        C.grant = real
    if "deepcallers_green_sea_turtle" not in got:
        bad.append("handing in Down the Anchor Line doesn't give the Green Sea Turtle")


def _dailies(bad):
    from world import callboard as CB
    from world import faction_dailies as FD
    from world.quest_manager import QuestManager
    from world.faction_manager import FactionManager
    with contextlib.redirect_stdout(io.StringIO()):
        qm = QuestManager()
        fm = FactionManager()
    saved = CB.CLOCK_OVERRIDE
    try:
        for giver, fid in (("pw_tide_captain", "deepcallers"), ("td_day_warden", "oaren")):
            pool = FD.pool(qm, giver)
            if len(pool) != 12:
                bad.append(f"{giver} has {len(pool)} dailies, not 12")
            CB.CLOCK_OVERRIDE = 5 * CB.DAY_HOURS + 1
            offered = {q.quest_id for q in qm.get_offerable_quests(giver, 60)}
            if len(offered) != FD.SHOWN:
                bad.append(f"{giver} offers {len(offered)} today, not {FD.SHOWN}")
            CB.CLOCK_OVERRIDE = 5 * CB.DAY_HOURS + 20
            if {q.quest_id for q in qm.get_offerable_quests(giver, 60)} != offered:
                bad.append(f"{giver}'s offers changed during the day")
            if qm.get_indicator_for_npc(giver, 60) != "blue_exclaim":
                bad.append(f"{giver} wears {qm.get_indicator_for_npc(giver, 60)}, not a blue marker")
            days = {frozenset(FD.today(qm, giver, d)) for d in range(10)}
            if len(days) < 3:
                bad.append(f"{giver}'s offers barely change from day to day")
            qid = sorted(offered)[0]
            q = qm.quests[qid]
            FD.on_turned_in(qm, q)
            if qid in {x.quest_id for x in qm.get_offerable_quests(giver, 60)}:
                bad.append(f"{qid} can be taken twice in one day")
            CB.CLOCK_OVERRIDE = 6 * CB.DAY_HOURS + 1
            if FD.done_today(qm, qid):
                bad.append(f"{qid} stays done into the next day")
            got, amt = fm.quest_reward(q)
            if (got, amt) != (fid, 150):
                bad.append(f"{qid} pays {amt} to {got}, not 150 to {fid}")
    finally:
        CB.CLOCK_OVERRIDE = saved


def _dungeons(bad):
    """The five heroic-only dungeons: no Normal, the door starts the run at 60 (not 59), the same day picks it back
    up, every boss drops two of four at 69, seven bosses or more each."""
    from world import heroic as H
    from entities import boss_loot as BL
    import sea_dungeons_data as SD
    lead60, lead59 = SimpleNamespace(level=60), SimpleNamespace(level=59)
    for f, (outside, _d, _a) in __import__("handbuilt_sea_dungeons").OUTSIDE.items():
        if H.offers_choice(f, outside, lead60):
            bad.append(f"{f} asks Normal or Heroic")
        if not H.walks_in_heroic_only(f, outside, lead60) or H.walks_in_heroic_only(f, outside, lead59):
            bad.append(f"{f}'s door doesn't start a heroic run at 60 only")
        if H.item_level_for(f) != 69:
            bad.append(f"{f} drops item level {H.item_level_for(f)}, not 69")
        tm = SimpleNamespace(heroic_run=None, heroic_outer=None, heroic_locks={})
        ok1, _m = H.walk_in_heroic_only(f, 5 * H.DAY_HOURS, tm)
        tm.heroic_run = None
        ok2, m2 = H.walk_in_heroic_only(f, 5 * H.DAY_HOURS + 3, tm)
        if not (ok1 and ok2 and tm.heroic_run == f and "pick up" in m2):
            bad.append(f"{f}: walking back in the same day didn't pick the run up")
        if len(SD.ORDER[f]) < 7:
            bad.append(f"{f} has {len(SD.ORDER[f])} bosses, under 7")
    table = BL._load_boss_loot_tables()
    for b in SD.BOSSES:
        if len(table.get(b) or []) != 4 or BL.MULTI_DROP.get(b) != 2:
            bad.append(f"{b} doesn't drop two of four")
        elif any(d.get("item_level") != 69 for d in table[b]):
            bad.append(f"{b} has loot off item level 69")


def findings():
    bad = []
    _dungeons(bad)
    _shelves(bad)
    _walkable(bad)
    _quest_rep(bad)
    _mounts(bad)
    _quest_mount_learned(bad)
    _dailies(bad)
    return bad


def main():
    bad = findings()
    for b in bad:
        print("FAIL", b)
    print("sea factions QA OK" if not bad else f"{len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
