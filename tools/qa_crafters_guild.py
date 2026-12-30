"""
QA for the Crafters' Guild (tools/build_crafters_guild.py, world/callboard.GUILD_*, docs/crafters_guild.md).

Plays it the way a level 60 crafter does: five halls (Everlook, Booty Bay, the Undercity, Orgrimmar, Aurelion) each have
a desk and a quartermaster; a desk shows only the guild's contracts and an ordinary board shows none of them; a day
shows GUILD_SHOWN orders and one commission, the same at every desk; every order wants goods a level 60 can get; a
contract is taken, filled from the bags and handed in at another desk, pays Crafter Commendations, and can be done once
a day; a tabard sends the Commendations' worth of rep to its faction; the week's cap holds, pays what's left of it, then
closes the desks' contracts; the week's count survives a save; the quartermasters' shelf resolves, prices everything in
Commendations, and carries the heroic line, every T0 token and every T1 token.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

from qa_callboard import _Crafter, _Party          # noqa: E402

HALLS = ("everlook", "booty_bay", "undercity", "orgrimmar", "aurelion")


class _Slots:
    def __init__(self, tabard):
        self.slots = {"tabard": tabard}


def _tabard(name):
    return type("_Tabard", (), {"slot": "tabard", "name": name})()


def findings():
    import world.quest_manager as qmm
    from world import callboard as CB
    saved = (qmm._quest_manager, CB.CLOCK_OVERRIDE, CB._DATA)
    try:
        return _play()
    finally:
        qmm._quest_manager, CB.CLOCK_OVERRIDE, CB._DATA = saved


def _stock(hero, q, CB):
    for o in q.objectives:
        kind, _, key = o.target.partition(":")
        if kind == "mat":
            hero.mats[key] = hero.mats.get(key, 0) + o.count
        elif kind == "con":
            class _Con:
                consumable_id, quantity = key, o.count
            hero.consumables.append(_Con())
        else:
            for _ in range(o.count):
                hero.inventory.append(type("_Gear", (), {"name": key})())


def _play():
    bad = []
    data = json.loads((ROOT / "data/quests/callboard_guild.json").read_text(encoding="utf-8"))
    with contextlib.redirect_stdout(io.StringIO()):
        import world.quest_manager as qmm
        from world import callboard as CB
        from world.quest import QuestStatus
        CB._DATA = None
        qmm._quest_manager = qmm.QuestManager()
        qm = qmm.get_quest_manager()
    hero = _Crafter()
    hero.equipment = _Slots(None)
    party = _Party([hero])
    qm.viewer = hero
    CB.CLOCK_OVERRIDE = 5.0
    # the halls
    amb = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]
    desks = {r["zone"]: r for r in amb if r.get("guild_board")}
    vend = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    qms = {v["zone"]: v for v in vend if v["vendor_id"].startswith("cg_")}
    for h in HALLS:
        d = desks.get(h)
        if d is None or not CB.is_guild(d["npc_id"]) or not (ROOT / d.get("prop", "")).exists():
            bad.append(f"{h}: no guild desk drawn as a board")
        v = qms.get(h)
        if v is None or (v.get("barter") or {}).get("currency") != CB.COMMENDATION:
            bad.append(f"{h}: no quartermaster trading in Commendations")
    if set(desks) != set(HALLS) or set(qms) != set(HALLS):
        bad.append(f"guild halls are {sorted(desks)} and {sorted(qms)}, not the five")
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    if CB.COMMENDATION not in mats:
        bad.append("the Commendation isn't a material")
    for icon in (f"assets/gathering_nodes/reagents/{CB.COMMENDATION}.png", f"assets/icons/ui/{CB.COMMENDATION}.png"):
        if not (ROOT / icon).exists():
            bad.append(f"no Commendation icon at {icon}")
    # the contracts: goods a level 60 can get, Commendations and gold, no exp or standing
    from entities.material_tiers import is_postgame, LEVEL60_TOP
    import build_mulgore_t1 as T1
    from world.recipe_manager import _load_all_recipes
    made = set()
    for _rid, (_p, r) in _load_all_recipes().items():
        out = r.get("output") or {}
        made.add("gear:" + str((out.get("item") or {}).get("name") or r.get("name")))
        if out.get("consumable_id"):
            made.add("con:" + out["consumable_id"])
        if out.get("material_id"):
            made.add("mat:" + out["material_id"])
    reach = set(T1.MATERIALS) | {m for ids in LEVEL60_TOP.values() for m in ids}
    for q in data["quests"]:
        cb = q["callboard"]
        if cb.get("tab") != "guild" or not cb.get("commendations") or q.get("reward_exp") or not q.get("reward_gold"):
            bad.append(f"{q['quest_id']}: not a guild contract paying Commendations and gold")
        for o in q["objectives"]:
            kind, _, key = o["target"].partition(":")
            if o["type"] != "fetch" or not CB.is_goods(o["target"]) or not 1 <= o["count"] <= 14:
                bad.append(f"{q['quest_id']}: {o['target']} x{o['count']} isn't a hand-in of goods")
            if kind == "mat" and key not in mats:
                bad.append(f"{q['quest_id']}: {key} isn't a material")
            if kind == "mat" and o["target"] not in made and is_postgame(key, mats) and key not in reach:
                bad.append(f"{q['quest_id']}: {key} can't be had yet")
            if kind in ("gear", "con") and o["target"] not in made:
                bad.append(f"{q['quest_id']}: nobody can make {key}")
    # the day: GUILD_SHOWN orders and a commission, only at a desk, the same at every desk
    today = {i for i in CB.today() if qm.quests[i].callboard.get("tab") == "guild"}
    orders = [i for i in today if not qm.quests[i].callboard.get("bundle")]
    if len(orders) != CB.GUILD_SHOWN or len(today) != CB.GUILD_SHOWN + 1:
        bad.append(f"today shows {len(orders)} guild orders and {len(today) - len(orders)} commissions")
    a = {q.quest_id for q in qm.get_offerable_quests("callboard_guild_everlook", 60)}
    b = {q.quest_id for q in qm.get_offerable_quests("callboard_guild_aurelion", 60)}
    if a != today or b != today:
        bad.append(f"a guild desk offers {len(a)} and another {len(b)}, but the guild's day has {len(today)}")
    if any(CB.info(q).get("tab") == "guild" for q in qm.get_offerable_quests("callboard_orgrimmar", 60)):
        bad.append("an ordinary callboard posts guild contracts")
    if [k for k, _l in CB.tabs_for("callboard_guild_everlook")] != ["guild"]:
        bad.append("a guild desk shows tabs besides the guild's")
    # play one: taken, filled, handed in at another desk, paid; once a day
    hero.equipment = _Slots(_tabard("Tabard of Orgrimmar"))
    from world.faction_manager import get_faction_manager
    fm = get_faction_manager()
    rep0 = fm.factions["orgrimmar"].standing if "orgrimmar" in fm.factions else None
    first = sorted(orders)[0]
    q = qm.quests[first]
    with contextlib.redirect_stdout(io.StringIO()):
        if not qm.accept_quest(first, 60, hero):
            bad.append(f"{first}: can't be taken ({qm.last_error})")
    _stock(hero, q, CB)
    qm.refresh_gather_progress(hero)
    if q.status != QuestStatus.READY_TO_TURN_IN:
        bad.append(f"{first}: the goods in the bags don't fill it")
    if q in qm.get_turn_in_ready_quests("callboard_orgrimmar"):
        bad.append(f"{first}: an ordinary board takes in a guild contract")
    if q not in qm.get_turn_in_ready_quests("callboard_guild_booty_bay"):
        bad.append(f"{first}: another guild desk won't take it")
    with contextlib.redirect_stdout(io.StringIO()):
        ok = qm.turn_in_quest(first, hero, party)
    pay = q.callboard["commendations"]
    if not ok or hero.mats.get(CB.COMMENDATION, 0) != pay:
        bad.append(f"{first}: handed in for {hero.mats.get(CB.COMMENDATION, 0)} Commendations, not {pay} "
                   f"({qm.last_error})")
    if rep0 is not None and fm.factions["orgrimmar"].standing - rep0 != pay * CB.REP_PER_COMMENDATION:
        bad.append(f"the tabard earned {fm.factions['orgrimmar'].standing - rep0} rep, not "
                   f"{pay * CB.REP_PER_COMMENDATION}")
    if rep0 is not None:
        fm.factions["orgrimmar"].standing = rep0
    if q in qm.get_offerable_quests("callboard_guild_everlook", 60):
        bad.append(f"{first}: offered twice in one day")
    # the week's cap: pays what's left, then the contracts close
    second = sorted(orders)[1]
    q2 = qm.quests[second]
    qm.commendations_week = [CB.week(), CB.WEEK_CAP - 1]
    hero.mats[CB.COMMENDATION] = 0
    with contextlib.redirect_stdout(io.StringIO()):
        qm.accept_quest(second, 60, hero)
    _stock(hero, q2, CB)
    qm.refresh_gather_progress(hero)
    with contextlib.redirect_stdout(io.StringIO()):
        qm.turn_in_quest(second, hero, party)
    if hero.mats.get(CB.COMMENDATION, 0) != 1 or CB.commendations_left(qm) != 0:
        bad.append(f"the week's cap paid {hero.mats.get(CB.COMMENDATION, 0)} with one left")
    if any(CB.info(x).get("tab") == "guild" for x in qm.get_offerable_quests("callboard_guild_everlook", 60)):
        bad.append("guild contracts still offered with the week's Commendations paid")
    blob = qm.to_dict()
    with contextlib.redirect_stdout(io.StringIO()):
        qm2 = qmm.QuestManager()
    qm2.load_from_dict(blob)
    if CB.commendations_this_week(qm2) != CB.WEEK_CAP:
        bad.append("the week's Commendations don't survive a save")
    CB.CLOCK_OVERRIDE = 5.0 + CB.DAY_HOURS * CB.WEEK_DAYS
    if CB.commendations_left(qm) != CB.WEEK_CAP:
        bad.append("the cap didn't reset on a new week")
    # the shelf
    from world.vendor_stock import resolve_vendor_item
    v = qms.get("everlook") or {}
    lines = v.get("line_by_id") or {}
    prices = (v.get("barter") or {}).get("prices") or {}
    toks = json.loads((ROOT / "data/items/set_tokens.json").read_text(encoding="utf-8"))["tokens"]
    for tid in toks:
        if not tid.startswith("t2_") and f"token:{tid}" not in prices:          # (Thunvald's are off its raids' bosses, and that's all)
            bad.append(f"the shelf doesn't sell {tid}")
    if not any(ln == "heroic" for ln in lines.values()):
        bad.append("the shelf has no heroic line")
    for sid in v.get("sells", []):
        if sid not in prices or sid not in lines:
            bad.append(f"{sid}: on the shelf without a price or a line")
    for sid in [s for s in v.get("sells", []) if s.startswith("token:")][:8] + \
            [s for s in v.get("sells", []) if not s.startswith("token:")][:8]:
        item = resolve_vendor_item(sid)
        if item is None:
            bad.append(f"{sid}: doesn't resolve to an item")
        elif sid.startswith("token:") and getattr(item, "is_sellable", True):
            bad.append(f"{sid}: a token that sells to a vendor")
    return bad


def main():
    bad = findings()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print("Crafters' Guild OK: five halls, the day's contracts at the desks only, Commendations to the week's cap, "
          "tabard rep, and the shelf")
    return 0


if __name__ == "__main__":
    sys.exit(main())
