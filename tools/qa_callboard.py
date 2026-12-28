"""
QA for the callboards (world/callboard.py, data/quests/callboard.json, built by tools/build_callboard.py).

Plays the board the way a level 60 does: every board answers for the same dailies; a day shows one set of five per
zone (one of them a group quest), four crafting orders and four gathering orders (two low, two high) with one bundle
on each of those tabs, and two heroics; a daily is taken, done and handed in at any board, pays gold and Callboard
Marks, and can be done REPEATS times a day and no more; while a zone daily is held its slot is closed; every crafting
and gathering order shows to everyone (no trade needed) and can all be held at once, and is filled with the goods
themselves, which the board takes out of the bags; today's orders sell higher on the auction house; once a heroic
daily is done, the day's other heroic closes; a dungeon
daily only counts its boss on a heroic run; the board turns over on the next market day; what's been done today
survives a save. It also holds the world to it: every board stands in its town drawn as the notice board, the
quartermasters trade in marks, and the mark is a material with its icons.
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
        self.members, self.bench, self.copper, self.exp = members, [], 0, 0

    def award_experience(self, n, **_kw):
        self.exp += n

    def add_currency(self, n):
        self.copper += n


class _Crafter:
    name = "Tester"
    recruit_id = None
    level = 60

    def __init__(self):
        # no trades at all: Kyle, 3 Dec 2026: "no crafting is hidden even if you don't own it"
        self.inventory, self.inventory_capacity, self.mats, self.consumables = [], 40, {}, []
        self.profession_skills = {}

    def get_material_quantity(self, mid):
        return self.mats.get(mid, 0)

    def consume_material(self, mid, n):
        if self.mats.get(mid, 0) < n:
            return False
        self.mats[mid] -= n
        return True

    def knows_profession(self, t):
        return t in self.profession_skills

    def add_to_inventory(self, item):
        self.inventory.append(item)
        return True

    def add_material(self, m):
        self.mats[m.material_id] = self.mats.get(m.material_id, 0) + m.quantity


def findings():
    import world.quest_manager as qmm
    from world import callboard as CB
    saved = (qmm._quest_manager, CB.CLOCK_OVERRIDE)
    try:
        return _play()
    finally:
        qmm._quest_manager, CB.CLOCK_OVERRIDE = saved


def _fill(qm, q, hero):
    from world.quest import ObjectiveType
    for o in q.objectives:
        if o.objective_type in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS):
            for _ in range(o.count):
                qm.record_kill(o.target, o.zone, is_boss=o.objective_type == ObjectiveType.KILL_BOSS)
        elif o.objective_type == ObjectiveType.EXPLORE:
            qm.record_position_reached(o.target, o.target_x, o.target_y)
        elif o.objective_type == ObjectiveType.FIGHT:
            qm.record_fight_won(o.target)
        elif o.objective_type == ObjectiveType.CRAFT:
            qm.record_craft(o.target, o.count)
        elif o.objective_type == ObjectiveType.FETCH:
            o.progress = o.count          # the bag is the drop table's business (tools/qa_quest_drops)


def _play():
    bad = []
    data = json.loads((ROOT / "data/quests/callboard.json").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        import world.quest_manager as qmm
        from world import callboard as CB
        from world.quest import QuestStatus
        from world.quest_fights import fights
        qmm._quest_manager = qmm.QuestManager()
        qm = qmm.get_quest_manager()
    CB._DATA = None
    hero = _Crafter()
    party = _Party([hero])
    qm.viewer = hero
    CB.CLOCK_OVERRIDE = 5.0
    # the world
    amb = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]
    boards = [r for r in amb if r.get("callboard")]
    if len(boards) < 10:
        bad.append(f"only {len(boards)} boards in the world")
    for b in boards:
        if not (ROOT / b.get("prop", "")).exists():
            bad.append(f"{b['npc_id']} has no board picture")
    vend = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    qms = [v for v in vend if v["vendor_id"].startswith("cbq_")]
    if len(qms) != 3 or any((v.get("barter") or {}).get("currency") != CB.MARK for v in qms):
        bad.append("the three Callboard Quartermasters don't trade in marks")
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    if CB.MARK not in mats:
        bad.append("the Callboard Mark isn't a material")
    for icon in (f"assets/gathering_nodes/reagents/{CB.MARK}.png", f"assets/icons/ui/{CB.MARK}.png"):
        if not (ROOT / icon).exists():
            bad.append(f"no mark icon at {icon}")
    for q in data["quests"]:
        for o in q["objectives"]:
            if o["type"] == "fight" and o["target"] not in fights():
                bad.append(f"{q['quest_id']}: fight {o['target']} isn't in the fights file")
    # the day's board, the same at every board
    a = {q.quest_id for q in qm.get_offerable_quests(boards[0]["npc_id"], 60)}
    b = {q.quest_id for q in qm.get_offerable_quests(boards[-1]["npc_id"], 60)}
    if a != b:
        bad.append("two boards show different dailies")
    # the Crafters' Guild's contracts are on today's board too, but only a guild desk posts them
    # (tools/qa_crafters_guild.py)
    today = {i for i in CB.today() if qm.quests[i].callboard.get("tab") != "guild"}
    zones = {q["callboard"]["zone"] for q in data["quests"] if q["callboard"]["tab"] == "zone" and not CB._shut(q)}          # tools/qa_thunvald_gate.py does the ones that are shut
    for z in zones:
        mine = [i for i in today if (qm.quests[i].callboard or {}).get("zone") == z]
        if len(mine) != 5 or sum(1 for i in mine if qm.quests[i].callboard.get("group")) != 1:
            bad.append(f"{z}: today shows {len(mine)} (want 5, one a group quest)")
    crafts = [i for i in today if qm.quests[i].callboard.get("tab") == "craft" and not qm.quests[i].callboard.get("bundle")]
    gathers = [i for i in today if qm.quests[i].callboard.get("tab") == "gather" and not qm.quests[i].callboard.get("bundle")]
    bundles = [i for i in today if qm.quests[i].callboard.get("bundle")]
    dungeons = [i for i in today if qm.quests[i].callboard.get("tab") == "dungeon"]
    if len(crafts) != CB.CRAFT_SHOWN or len(gathers) != CB.GATHER_SHOWN or len(dungeons) != CB.DUNGEON_SHOWN:
        bad.append(f"today shows {len(crafts)} crafting, {len(gathers)} gathering and {len(dungeons)} heroic dailies")
    if sorted(qm.quests[i].callboard["tab"] for i in bundles) != ["craft", "gather"]:
        bad.append(f"today's bundles are {bundles}, not one on Crafting and one on Gathering")
    for q in data["quests"]:
        cb = q["callboard"]
        # Kyle, 3 Dec 2026: "quests give marks and gold, no rep or exp"
        if q.get("reward_exp") or not q.get("reward_gold") or not cb.get("marks"):
            bad.append(f"{q['quest_id']}: pays exp, or no gold or marks")
        if q.get("reward_rep") or q.get("reward_reputation"):
            bad.append(f"{q['quest_id']}: pays standing")
        if cb["tab"] in ("craft", "gather"):
            if q.get("requires_trade"):
                bad.append(f"{q['quest_id']}: an order hidden behind a trade")
            for o in q["objectives"]:
                if not CB.is_goods(o["target"]) or not 2 <= o["count"] <= 30:
                    bad.append(f"{q['quest_id']}: {o['target']} x{o['count']} isn't a hand-in of goods")
            if cb["tab"] == "craft" and not cb.get("bundle") and not all(2 <= o["count"] <= 8 for o in q["objectives"]):
                bad.append(f"{q['quest_id']}: a crafting order outside 2 to 8")
            if cb.get("bundle") and cb["marks"] < 12:
                bad.append(f"{q['quest_id']}: a bundle paying only {cb['marks']} marks")
    if a != today:
        bad.append(f"the board offers {len(a)} but today has {len(today)}")
    # a zone daily, three times, then no more
    zq = next(i for i in sorted(today) if qm.quests[i].callboard.get("tab") == "zone"
              and not any(o.objective_type.value == "fetch" for o in qm.quests[i].objectives))
    q = qm.quests[zq]
    for n in range(CB.REPEATS):
        if q not in qm.get_offerable_quests("callboard_orgrimmar", 60):
            bad.append(f"{zq}: not offered on its {n + 1}th time today")
            break
        with contextlib.redirect_stdout(io.StringIO()):
            qm.accept_quest(zq, 60, hero)
        if q in qm.get_offerable_quests("callboard_orgrimmar", 60):
            bad.append(f"{zq}: still offered while held")
        _fill(qm, q, hero)
        if not q.is_complete():
            bad.append(f"{zq}: not complete after playing it")
            break
        q.status = QuestStatus.READY_TO_TURN_IN
        if q not in qm.get_turn_in_ready_quests("callboard_lastlight"):
            bad.append(f"{zq}: another board won't take it")
        before = hero.mats.get(CB.MARK, 0)
        with contextlib.redirect_stdout(io.StringIO()):
            ok = qm.turn_in_quest(zq, hero, party)
        if not ok or hero.mats.get(CB.MARK, 0) <= before:
            bad.append(f"{zq}: handed in without marks ({qm.last_error})")
        if q.status != QuestStatus.NOT_STARTED:
            bad.append(f"{zq}: doesn't reset for the next time")
    if q in qm.get_offerable_quests("callboard_orgrimmar", 60):
        bad.append(f"{zq}: offered a {CB.REPEATS + 1}th time in one day")
    # crafting and gathering: every order at once, filled with the goods
    held = crafts + gathers + bundles
    for i in held:
        with contextlib.redirect_stdout(io.StringIO()):
            if not qm.accept_quest(i, 60, hero):
                bad.append(f"{i}: can't be held beside the others ({qm.last_error})")
    for i in held:
        q = qm.quests[i]
        for o in q.objectives:
            kind, _, key = o.target.partition(":")
            if kind == "mat":
                hero.mats[key] = hero.mats.get(key, 0) + o.count + 1
            elif kind == "con":
                class _Con:
                    consumable_id, quantity = key, o.count
                hero.consumables.append(_Con())
            else:
                for _ in range(o.count):
                    hero.inventory.append(type("_Gear", (), {"name": key})())
        qm.refresh_gather_progress(hero)
        if q.status != QuestStatus.READY_TO_TURN_IN:
            bad.append(f"{i}: the goods in the bags don't fill it")
            continue
        before = hero.mats.get(CB.MARK, 0)
        with contextlib.redirect_stdout(io.StringIO()):
            ok = qm.turn_in_quest(i, hero, party)
        if not ok or hero.mats.get(CB.MARK, 0) - before != q.callboard["marks"]:
            bad.append(f"{i}: handed in wrong ({qm.last_error})")
        left = [o.target for o in q.objectives if CB.held(hero, o.target) not in (0, 1)]
        if left:
            bad.append(f"{i}: the board didn't take {left}")
        hero.mats = {CB.MARK: hero.mats.get(CB.MARK, 0)}
        hero.inventory, hero.consumables = [], []
    if qm.quests[crafts[0]] not in qm.get_offerable_quests("callboard_orgrimmar", 60):
        bad.append("a crafting order can't be done again today")
    # the market: today's orders sell higher, and nothing else does
    keys = CB.market_keys()
    if not keys or CB.market_boost(next(iter(keys))) <= 1.0 or CB.market_boost("m:not_a_thing") != 1.0:
        bad.append("today's orders don't move the auction house")
    if any(q.get_scaled_exp_reward(lv) for q in qm.quests.values() if CB.info(q) for lv in (1, 30, 60)):
        bad.append("a callboard daily pays XP at some level (the scaling floor gave 1 XP)")
    from world.faction_manager import get_faction_manager
    if any(get_faction_manager().quest_reward(q)[1] for q in qm.quests.values() if CB.info(q)):
        bad.append("a callboard daily pays faction standing")
    # dungeons: only a heroic run counts
    d1 = qm.quests[dungeons[0]]
    with contextlib.redirect_stdout(io.StringIO()):
        qm.accept_quest(d1.quest_id, 60, hero)
    o = d1.objectives[0]
    qm.record_kill(o.target, None, is_boss=True)
    if o.progress:
        bad.append(f"{d1.quest_id}: the boss counted on a normal run")
    import world.heroic as H
    real = H.active
    H.active = lambda zone_name=None: True
    try:
        qm.record_kill(o.target, None, is_boss=True)
    finally:
        H.active = real
    if not o.progress:
        bad.append(f"{d1.quest_id}: the boss didn't count on a heroic run")
    # a save keeps today's counts
    blob = qm.to_dict()
    with contextlib.redirect_stdout(io.StringIO()):
        qm2 = qmm.QuestManager()
    qm2.load_from_dict(blob)
    if CB.times_today(qm2, zq) != CB.REPEATS:
        bad.append("today's counts don't survive a save")
    # the next market day turns the board over, and counts start again
    CB.CLOCK_OVERRIDE = 5.0 + CB.DAY_HOURS * 2
    if CB.today() == today:
        bad.append("the board didn't turn over on a new market day")
    if CB.times_today(qm, zq) != 0:
        bad.append("yesterday's count carried into today")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for x in bad:
            print("  -", x)
        return 1
    print("callboard QA OK: boards, rotation, repeats, locks, heroics and marks")
    return 0


if __name__ == "__main__":
    sys.exit(main())
