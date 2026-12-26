"""
QA for the world chains (data/quests/world_chains.json, built by tools/build_world_chains.py).

Plays every chain end to end on a fresh game, the way play does it: a gated opener isn't offered until its gate is
done, then it is; each step is offered at its giver only once the step before it is handed in; accepting a deliver
step puts the thing to deliver in the bag; objectives are filled the way play fills them (topics asked, fights won,
kills, spots reached, the bag carried); the turn-in NPC is the one who takes it; the last step pays a reward. It also
holds the file to the builder's own promises: every chain leaves the zone it starts in, every fight is in the fights
file, every new person stands in the world. A chain opened by a drop (the endgame set, 9 Dec 2026) is checked for the drop
being on a creature, not falling until its gate is done, and stopping once it's held; a chain's title is in the
Collection; a chain's epic has its own icon and its line of lore.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


class _Party:
    def __init__(self, members):
        self.members = members
        self.bench = []
        self.copper = 0
        self.exp = 0

    def award_experience(self, n, **_kw):
        self.exp += n

    def add_currency(self, n):
        self.copper += n


class _M:
    name = "Tester"
    recruit_id = None

    def __init__(self, level=60):
        self.level = level
        self.inventory = []
        self.inventory_capacity = 40

    def add_to_inventory(self, item):
        self.inventory.append(item)
        return True


def findings():
    import world.quest_manager as qmm
    saved = qmm._quest_manager
    try:
        return _play()
    finally:
        qmm._quest_manager = saved


def _play():
    bad = []
    data = json.loads((ROOT / "data/quests/world_chains.json").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        import world.quest_manager as qmm
        from world.quest import QuestStatus, ObjectiveType
        from world.quest_dialogue import get_topic
        from world.quest_fights import fights
        qmm._quest_manager = qmm.QuestManager()
        qm = qmm.get_quest_manager()
    amb = {r["npc_id"] for r in json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]}
    drops = json.loads((ROOT / "data/creatures/quest_drops.json").read_text(encoding="utf-8"))["drops"]
    col = json.loads((ROOT / "data/collection/collectables.json").read_text(encoding="utf-8"))["collectables"]
    chains = {}
    for q in data["quests"]:
        chains.setdefault(q["world_chain"], []).append(q)
    for cid, chain in chains.items():
        zones = {q["zone"] for q in chain} | {o.get("zone") or o.get("target") for q in chain for o in q["objectives"]
                                              if o["type"] in ("kill", "explore")}
        if len(zones - {None}) < 2:
            bad.append(f"{cid}: never leaves its zone")
        if not chain[-1].get("unique_item_defs"):
            bad.append(f"{cid}: no reward at the end")
        first = qm.quests.get(chain[0]["quest_id"])
        if first is None:
            bad.append(f"{cid}: not loaded by the quest manager")
            continue
        gate = chain[0].get("requires_quests") or []
        # chains share gates, and an earlier chain's play-through will have completed them: start this one clean
        for g in gate:
            if g in qm.quests:
                qm.quests[g].status = QuestStatus.NOT_STARTED
        hero = _M()
        party = _Party([hero])
        starter = first.giver_npc_id[5:] if first.giver_npc_id.startswith("item:") else None
        if starter:
            # A DROP OPENS IT: the drop is on a creature, and it doesn't fall until every zone in the gate is done
            # (world/quest_manager.still_needs_item), which is the Linken's Sword shape these chains promise
            if not any(d.get("starts_quest") == first.quest_id for rows in drops.values() for d in rows):
                bad.append(f"{cid}: nothing drops {starter}")
            # an ungated drop (a lower-level chain) is meant to fall from the start
            if gate and qm.still_needs_item(hero, starter):
                bad.append(f"{cid}: {starter} drops before its gate {gate}")
        elif gate and first in qm.get_offerable_quests(first.giver_npc_id, 60):
            bad.append(f"{cid}: offered before its gate {gate}")
        for g in gate:
            qm.quests[g].status = QuestStatus.COMPLETED
        if starter:
            if not qm.still_needs_item(hero, starter):
                bad.append(f"{cid}: {starter} never drops, even with its gate done")
            from entities.loot_item import add_loot_item
            add_loot_item(hero, starter, starter, category="quest", starts_quest_id=first.quest_id)
            if qm.still_needs_item(hero, starter):
                bad.append(f"{cid}: {starter} keeps dropping once it's in the bag")
        for i, qd in enumerate(chain):
            qid = qd["quest_id"]
            q = qm.quests[qid]
            for npc in (qd["giver_npc_id"], qd["turn_in_npc_id"]):
                if npc not in amb and not npc.startswith("item:"):
                    if npc.startswith("wc_"):
                        bad.append(f"{qid}: {npc} isn't standing in the world")
            if i + 1 < len(chain) and qm.quests[chain[i + 1]["quest_id"]] in \
                    qm.get_offerable_quests(chain[i + 1]["giver_npc_id"], 60):
                bad.append(f"{chain[i + 1]['quest_id']}: offered before {qid} is done")
            if q.giver_npc_id.startswith("item:"):
                pass                                  # taken from the bag, checked above
            elif q not in qm.get_offerable_quests(q.giver_npc_id, 60):
                bad.append(f"{qid}: not offered at {q.giver_npc_id}")
                break
            with contextlib.redirect_stdout(io.StringIO()):
                ok = qm.accept_quest(qid, 60, hero)
            if not ok:
                bad.append(f"{qid}: couldn't be accepted")
                break
            for o in q.objectives:
                if o.objective_type == ObjectiveType.DIALOGUE:
                    for tid in o.topics:
                        if not get_topic(qid, tid):
                            bad.append(f"{qid}: topic {tid} has no text in game")
                        o.topics_asked.append(tid)
                elif o.objective_type == ObjectiveType.FIGHT:
                    if o.target not in fights():
                        bad.append(f"{qid}: fight {o.target} missing")
                    qm.record_fight_won(o.target)
                elif o.objective_type in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS):
                    for _ in range(o.count):
                        qm.record_kill(o.target, o.zone, is_boss=o.objective_type == ObjectiveType.KILL_BOSS)
                elif o.objective_type == ObjectiveType.EXPLORE:
                    qm.record_position_reached(o.target, o.target_x, o.target_y)
                elif o.objective_type == ObjectiveType.DELIVER:
                    if not any(getattr(it, "item_id", None) == o.target for it in hero.inventory):
                        bad.append(f"{qid}: {o.target} wasn't put in the bag on accept")
            qm.refresh_gather_progress(hero)
            if not q.is_complete():
                bad.append(f"{qid}: objectives not complete after playing them")
                break
            q.status = QuestStatus.READY_TO_TURN_IN
            if q not in qm.get_turn_in_ready_quests(qd["turn_in_npc_id"]):
                bad.append(f"{qid}: {qd['turn_in_npc_id']} won't take it")
            with contextlib.redirect_stdout(io.StringIO()):
                ok = qm.turn_in_quest(qid, hero, party)
            if not ok:
                bad.append(f"{qid}: refused at turn-in ({qm.last_error})")
                break
            for o in qd["objectives"]:
                if o["type"] == "deliver" and any(getattr(it, "item_id", None) == o["target"] for it in hero.inventory):
                    bad.append(f"{qid}: {o['target']} still in the bag after the hand-in")
        if party.exp <= 0 or party.copper <= 0:
            bad.append(f"{cid}: the chain paid nothing")
        title = next((t for t in data.get("titles", []) if t["quest"] == chain[-1]["quest_id"]), None)
        if title and not any(e["id"] == title["id"] and e.get("source") == f"quest:{title['quest']}" for e in col):
            bad.append(f"{cid}: its title {title['id']} isn't in the Collection (tools/build_collection.py --write)")
    # ONE ICON PER ITEM (Kyle, 16 Nov 2026): a chain's epic draws art no other epic in the game draws
    epic_users = {}

    def walk(o, where):
        if isinstance(o, dict):
            if o.get("rarity") == "epic" and isinstance(o.get("icon_id"), str) and o.get("name"):
                epic_users.setdefault(o["icon_id"], set()).add(o["name"])
            for v in o.values():
                walk(v, where)
        elif isinstance(o, list):
            for v in o:
                walk(v, where)
    for f in sorted((ROOT / "data").rglob("*.json")):
        try:
            walk(json.loads(f.read_text(encoding="utf-8")), f.name)
        except (OSError, ValueError):
            continue
    for q in data["quests"]:
        for d in q.get("unique_item_defs") or []:
            if d.get("rarity") == "epic":
                others = epic_users.get(d.get("icon_id"), set()) - {d["name"]}
                if others:
                    bad.append(f"{d['name']} shares its icon {d.get('icon_id')} with {sorted(others)[:3]}")
                if not d.get("flavor_text"):
                    bad.append(f"{d['name']}: an epic without its line of lore")
    # QUEST HUNTS: a chain's own monster walks only where it's put, only while a quest wants it, and never in any
    # ordinary encounter table (world/creature_manager.quest_hunt)
    import random as _r
    from world.creature_manager import CreatureManager
    cm = CreatureManager()
    tables = json.dumps(cm.encounters)
    for name, row in cm.quest_spawns.items():
        if not row.get("world_chain"):
            continue
        if not cm.creatures.get(name, {}).get("quest_only"):
            bad.append(f"hunt {name}: not marked quest_only")
        if json.dumps(name) in tables:
            bad.append(f"hunt {name}: sits in an ordinary encounter table")
        zone = row["zones"][0]
        sub = (row.get("subzones") or [None])[0]
        _r.seed(7)
        if any(cm.quest_hunt(zone, sub, set()) for _ in range(200)):
            bad.append(f"hunt {name}: came without anybody hunting it")
        if not any(cm.quest_hunt(zone, sub, {name}) for _ in range(200)):
            bad.append(f"hunt {name}: never came while it was hunted in {zone}")
        if any(cm.quest_hunt("Durotar" if zone != "Durotar" else "Mulgore", sub, {name}) for _ in range(50)):
            bad.append(f"hunt {name}: came outside its own zone")
    for fid, f in fights().items():
        if f.get("chain") and f["chain"] not in chains:
            bad.append(f"fight {fid}: belongs to a chain that isn't in the file")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for x in bad:
            print("  -", x)
        return 1
    print("world chains QA OK: every chain played end to end")
    return 0


if __name__ == "__main__":
    sys.exit(main())
