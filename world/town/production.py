"""What your town's working buildings make (claude/unmapped_town_design.md, 3.7 and 4).

Kyle: "farms, mines and docks yield materials each market day", and settlers "pick their own job in town, fitting
their personality and kit. You don't manage them."

YIELD. Once a market day every finished working building makes its town goods (YIELD) and they go straight into your
stores, noted in the town's news. A building with a settler working in it makes half as much again (WORKED).

JOBS. Settlers take the jobs themselves. Each settler who isn't out on an errand works in at most one building, and
each building takes at most one settler: the settlers fill them in the order they moved in, taking the building that
suits their class best (FITS), then the oldest open one. Where they work also sets where they stand in the morning
(world/town/settlers.py).
"""
from world.town.state import get_town

YIELD = {
    "sawmill": {"town_timber": 5},
    "quarry": {"town_stone": 5},
    "farm": {"town_cloth": 4},
    "smithy": {"town_iron": 3},
    "dock": {"town_cloth": 2, "town_iron": 2},
    "mine": {"town_iron": 3, "town_stone": 2},
    "woodcutter": {"town_timber": 4},
}
WORKED = 1.5
#: which kinds of work each class leans towards, best first (anything else takes whatever's left)
FITS = {
    "Warrior": ["smithy", "quarry", "mine"], "Paladin": ["smithy"], "Guardian": ["smithy", "quarry", "mine"],
    "Templar": ["smithy"], "Knight of Xoroth": ["smithy"], "Barbarian": ["quarry", "sawmill", "woodcutter"],
    "Primalist": ["quarry", "farm", "mine"], "Shaman": ["farm", "dock"], "Druid": ["farm"], "Hunter": ["sawmill", "farm", "woodcutter"],
    "Ranger": ["sawmill", "woodcutter"], "Rogue": ["dock"], "Tinker": ["smithy", "sawmill"], "Stormbringer": ["dock"],
    "Witch Doctor": ["farm"], "Venomancer": ["farm"], "Witch Hunter": ["sawmill", "woodcutter"], "Runemaster": ["smithy"],
    "Starcaller": ["farm", "dock"], "Sun Cleric": ["farm"], "Reaper": ["quarry", "mine"], "Felsworn": ["smithy"],
    "Priest": ["farm"], "Mage": ["smithy"], "Warlock": ["quarry", "mine"], "Pyromancer": ["smithy"],
    "Necromancer": ["quarry"], "Cultist": ["quarry"], "Chronomancer": ["smithy"], "Bloodmage": ["farm"],
}


def _kind(rec):
    from world.town.catalog import kind_of
    return kind_of(rec["item"])


def workplaces(state=None):
    """Finished working buildings, oldest first."""
    from world.town.works import status
    t = state or get_town()
    return sorted((r for r in t.placed if _kind(r) in YIELD and status(r) == "done"), key=lambda r: r["uid"])


def _class_of(rid):
    try:
        from world.recruit_manager import get_recruit_manager
        r = get_recruit_manager().recruits.get(rid)
        return getattr(r, "char_class", None)
    except Exception:          # noqa: BLE001
        return None


def jobs(state=None):
    """{rid: building uid} for every settler at work this market day."""
    t = state or get_town()
    open_ = list(workplaces(t))
    out = {}
    order = sorted(t.settlers.items(), key=lambda kv: (float(kv[1].get("since", 0)), kv[0]))
    for rid, _s in order:
        if rid in t.errands or not open_:
            continue
        likes = FITS.get(_class_of(rid) or "", [])
        pick = next((b for k in likes for b in open_ if _kind(b) == k), open_[0])
        out[rid] = pick["uid"]
        open_.remove(pick)
    return out


def job_of(rid, state=None):
    t = state or get_town()
    uid = jobs(t).get(rid)
    return next((r for r in t.placed if r["uid"] == uid), None) if uid is not None else None


def made(state=None):
    """{good: n} the town makes in one market day."""
    t = state or get_town()
    worked = set(jobs(t).values())
    out = {}
    for rec in workplaces(t):
        mult = WORKED if rec["uid"] in worked else 1.0
        for g, n in YIELD[_kind(rec)].items():
            out[g] = out.get(g, 0) + int(round(n * mult))
    return out


def collect(clock, wallet, state=None):
    """Make this market day's goods if they haven't been made. Returns what was made."""
    t = state or get_town()
    day = int(float(clock) // 24)
    if wallet is None or day <= t.made_day:
        return {}
    first = t.made_day < 0
    t.made_day = day
    if first:
        return {}
    goods = made(t)
    if goods:
        wallet.give(goods)
        from world.town.economy import GOODS
        said = ", ".join(f"{n} {GOODS[g]['name']}" for g, n in goods.items())
        t.news = (list(t.news) + [f"Your town's workers made {said}."])[-8:]
    return goods
