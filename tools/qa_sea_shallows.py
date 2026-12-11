#!/usr/bin/env python3
"""QA for the sea's way in (claude/underwater_zone_brief.md): the letter at level 60, the salvage boat, the breath-pearl.

    PYTHONPATH=. python3 tools/qa_sea_shallows.py

Plays the opening through the real systems, not the data alone:
  1. the letter (data/quests/mail_starters.json) names a real quest, starts it from its item, and its trigger is 60
  2. the post sends it to a level 60 party and not to a level 59 one, and only once
  3. Booty Bay's salvage boat refuses you until the letter's quest is taken, then takes you
  4. the dive off Pearlwatch's Diving Platform refuses you until the first breath-pearl is set, then takes you
  5. every portal in and out of the three maps leads to a walkable tile on a map that exists, and the maps are gated
     to level 60
"""
import contextlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

LETTER, BERTH, BREATH = "pearlwatch_invite", "pw_a_berth_east", "pw_first_breath"
BOAT, DIVE = ("Booty Bay", 100, 36), ("Pearlwatch", 70, 52)
#: the pearl's later breaths: (gate tile, the quest that opens it)
BREATHS = [(("The Outer Reef", 130, 62), "pw_the_second_breath"), (("The Holdfasts", 100, 110), "kf_the_third_breath"),
           (("The Coral Gardens", 146, 88), "cw_the_fourth_breath"),
           (("The Glow Plains", 110, 128), "db_a_spark_of_the_glow")]
MAPS = ("Pearlwatch", "The Pearl Lagoon", "The Outer Reef", "The Sunlit Canopy", "The Kelp Halls", "The Holdfasts",
        "The Reef Wall", "The Coral Gardens", "The Brine Marches",
        "The Glow Plains", "The Lantern Trench", "Bellmoor", "Tidelight",
        "Lastglow",
        # the hidden maps (world/hidden_zones.py): their doors are secrets, and every link still has to land walkable
        "The White Reef", "The Bakunawa's Cradle", "Ryugu's Ruin", "The Taniwha's Deep", "The Challenger Deep",
        # the five heroic-only dungeons (tools/handbuilt_sea_dungeons.py): every door and fast exit lands walkable
        "The Drowned Fleet", "The Tide-Spire", "The Coral Throne", "The Black Chimneys", "The Drowned Lantern")


def _play(qm):
    from qa_quest_mail import _Hero, _Party
    from world import quest_mail, zone_gates
    from world.mail import Mailbox
    from world.quest import QuestStatus
    bad = []
    row = next((r for r in quest_mail.rows() if r.get("id") == LETTER), None)
    if row is None:
        return ["the level-60 letter isn't in the mail table"]
    if row.get("quest_id") != BERTH or row.get("trigger") != {"level": 60}:
        bad.append(f"the letter should start {BERTH} at level 60, not {row.get('quest_id')} at {row.get('trigger')}")
    q = qm.quests.get(BERTH)
    if q is None:
        return bad + [f"{BERTH} isn't a quest"]
    if q.giver_npc_id != "item:" + row["item"]["id"]:
        bad.append(f"{BERTH} is given by {q.giver_npc_id}, not the letter's item")
    saved = {qid: x.status for qid, x in qm.quests.items() if qid in (BERTH, BREATH) or qid in dict(
        (q, 1) for _t, q in BREATHS)}
    try:
        for qid in saved:
            qm.quests[qid].status = QuestStatus.NOT_STARTED
        # other letters (tools/build_mail_calls.py, levels 31-51) rightly arrive at 59; only Grindla's must wait
        if LETTER in (quest_mail.process(1.0, _Party(_Hero(59)), Mailbox(), qm) or []):
            bad.append("the letter came at level 59")
        box = Mailbox()
        if LETTER not in (quest_mail.process(2.0, _Party(_Hero(60)), box, qm) or []):
            bad.append("the letter didn't come at level 60")
        if LETTER in (quest_mail.process(3.0, _Party(_Hero(60)), box, qm) or []):
            bad.append("the letter came twice")
        if not zone_gates.door_refusal(*BOAT):
            bad.append("the salvage boat sails before the letter's quest is taken")
        qm.quests[BERTH].status = QuestStatus.ACTIVE
        if zone_gates.door_refusal(*BOAT):
            bad.append("the salvage boat refuses you with the letter's quest taken")
        if not zone_gates.door_refusal(*DIVE):
            bad.append("the dive opens before the first breath-pearl")
        qm.quests[BREATH].status = QuestStatus.COMPLETED
        if zone_gates.door_refusal(*DIVE):
            bad.append("the dive stays shut with the first breath-pearl set")
        for tile, qid in BREATHS:
            if qid not in qm.quests:
                bad.append(f"{qid} isn't a quest, so {tile} can never open")
                continue
            qm.quests[qid].status = QuestStatus.NOT_STARTED
            if not zone_gates.door_refusal(*tile):
                bad.append(f"{tile} opens before {qid}")
            qm.quests[qid].status = QuestStatus.COMPLETED
            if zone_gates.door_refusal(*tile):
                bad.append(f"{tile} stays shut with {qid} done")
    finally:
        for qid, st in saved.items():
            qm.quests[qid].status = st
    return bad


_ZM = []


def _zm():
    """One ZoneManager for every check here: building the world twice doubles the QA's time."""
    if not _ZM:
        from world.zone_manager import ZoneManager
        with contextlib.redirect_stdout(io.StringIO()):
            _ZM.append(ZoneManager())
    return _ZM[0]


def _secret_ground(zone, x, y):
    """A hidden map's way home lands on its door, on secret ground that's only walkable once the secrets are opened
    (world/secrets.apply_all), which this QA's bare zone manager never does."""
    from world.secrets import get_secrets
    return get_secrets().is_secret_tile(zone, x, y)


def _portals():
    from world import zone_gates
    bad = []
    zm = _zm()
    for name in MAPS + ("Booty Bay",):
        if zm.get_zone_by_name(name) is None:
            bad.append(f"{name} isn't a map")
    for name in MAPS:
        if zone_gates.min_level(name) != 60:
            bad.append(f"{name} isn't gated to level 60")
        z = zm.get_zone_by_name(name)
        for (x, y) in zm.portal_manager.get_portal_positions(name):
            dest = zm.portal_manager.get_destination(name, x, y)
            if not dest:
                continue
            d = zm.get_zone_by_name(dest[0])
            if d is None:
                bad.append(f"{name} ({x},{y}) leads to {dest[0]}, which isn't a map")
            elif not d.is_walkable(dest[1], dest[2]) and not _secret_ground(dest[0], dest[1], dest[2]):
                bad.append(f"{name} ({x},{y}) lands you on an unwalkable tile in {dest[0]} {dest[1:]}")
            if z is not None and z.get_interaction(x, y) not in ("portal", "boat"):
                bad.append(f"{name} ({x},{y}) is in the portal table but isn't a portal tile")
    dest = zm.portal_manager.get_destination(*BOAT)
    if not dest or dest[0] != "Pearlwatch":
        bad.append(f"Booty Bay's salvage berth leads to {dest}, not Pearlwatch")
    return bad


def _hidden():
    """The sea's hidden maps: each has its door, the door lands on its one way out, and the way out leads home."""
    from world.portal_manager import PortalManager
    from world.secrets import get_secrets
    want = {"The White Reef": "The Outer Reef", "The Bakunawa's Cradle": "The Sunlit Canopy",
            "Ryugu's Ruin": "The Reef Wall", "The Taniwha's Deep": "The Lantern Trench",
            "The Challenger Deep": "The Taniwha's Deep"}
    bad = []
    doors = {to: (zone, x, y, tx, ty) for (zone, x, y, to, tx, ty) in get_secrets().doors()}
    pm = PortalManager()
    zm = _zm()
    for hidden, parent in want.items():
        if hidden not in doors:
            bad.append(f"{hidden} has no door")
            continue
        zone, x, y, tx, ty = doors[hidden]
        if zone != parent:
            bad.append(f"{hidden}'s door is on {zone}, not {parent}")
        z = zm.get_zone_by_name(hidden)
        if z is None or z.get_tile(tx, ty, "interaction") != "portal":
            bad.append(f"{hidden}: its door lands on ({tx},{ty}), which isn't its way out")
        back = pm.get_destination(hidden, tx, ty) if hasattr(pm, "get_destination") else None
        if back is not None and tuple(back[:1]) != (parent,):
            bad.append(f"{hidden}'s way out leads to {back}, not {parent}")
    return bad


def _currents():
    """The currents between the towns going down (tools/build_sea_currents.py): one per town, each keeper standing on
    walkable ground in their own town, offering the current, and no current reaching the surface."""
    from world.travel_manager import TravelManager, travel_data, find_flight_master, services_for_npc
    bad = []
    zm = _zm()
    nodes = {k: v for k, v in travel_data()["flight_nodes"].items() if v.get("continent") == "sea"}
    for town in ("The Pearl Lagoon", "Bellmoor", "Tidelight", "Lastglow"):
        if not any(n["zone"] == town for n in nodes.values()):
            bad.append(f"no current reaches {town}")
    for nid, n in nodes.items():
        m = find_flight_master(n)
        if m is None:
            bad.append(f"current {nid}: no keeper {n.get('master')!r}")
            continue
        z = zm.get_zone_by_name(n["zone"])
        t = z if z is not None else None
        if t is None or not t.is_walkable(m.x, m.y):
            bad.append(f"current {nid}: {m.name} isn't on walkable ground in {n['zone']}")
        if "flight" not in services_for_npc(m):
            bad.append(f"current {nid}: {m.name} doesn't offer the current")
        if TravelManager.can_fly_between(nid, "pearlwatch"):
            bad.append(f"current {nid} reaches the surface")
    return bad


def findings():
    import world.quest_manager as qmm
    saved = qmm._quest_manager
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            qmm._quest_manager = qmm.QuestManager()
            qm = qmm.get_quest_manager()
        return _play(qm) + _portals() + _currents() + _hidden()
    finally:
        qmm._quest_manager = saved


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("sea QA OK: the letter comes at 60, the boat sails on it, the pearl opens the dive, every portal lands, the currents run")
    return 0


if __name__ == "__main__":
    sys.exit(main())
