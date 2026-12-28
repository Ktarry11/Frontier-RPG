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

#: PRODUCTION CHAINS (Kyle, 12 Dec 2026: two-step chains). Raw buildings make raw goods from the land; processing
#: buildings turn raw goods into the four building goods, up to so many a day, and sit idle with nothing to work.
#:   woodcutter's yard -> Logs        -> sawmill  -> Timber
#:   quarry, mine      -> Rough Stone -> workshop -> Stone   (the workshop dresses stone)
#:   mine, dock        -> Ore         -> smithy   -> Iron Fittings
#:   farm, dock        -> Flax        -> tailor's loft -> Cloth
#: Clearing land still pays finished goods (trees to Timber, rocks to Stone), so a new town isn't stuck.
RAW = {
    "woodcutter": {"town_logs": 6},
    "quarry": {"town_rough_stone": 6},
    "mine": {"town_ore": 4, "town_rough_stone": 2},
    "farm": {"town_flax": 5},
    "dock": {"town_flax": 2, "town_ore": 2},
}
#: kind -> (raw good in, building good out, most it can work in a day); one in makes one out
PROCESS = {
    "sawmill": ("town_logs", "town_timber", 6),
    "workshop": ("town_rough_stone", "town_stone", 6),
    "smithy": ("town_ore", "town_iron", 4),
    "tailor_loft": ("town_flax", "town_cloth", 5),
}
#: every working building and what it makes at most (for the overview, the jobs and the mood hints)
YIELD = dict(RAW, **{k: {out: n} for k, (_in, out, n) in PROCESS.items()})
WORKED = 1.5
#: which kinds of work each class leans towards, best first (anything else takes whatever's left)
FITS = {
    "Warrior": ["smithy", "quarry", "mine"], "Paladin": ["smithy"], "Guardian": ["smithy", "quarry", "mine"], "Legionnaire": ["smithy", "quarry", "mine"],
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


def made(state=None, have=None):
    """(made, used): {good: n} the town makes in one market day, and {raw good: n} the processing uses up.
    `have(good)` says what's in your stores; without it, every processor is assumed to have all it can use (the
    overview's "up to" figure). Raw goods made today can be worked the same day."""
    t = state or get_town()
    from world.town.townsfolk import jobs as folk_jobs
    worked = set(jobs(t).values()) | set(folk_jobs(t).values())     # townsfolk work too (world/town/townsfolk.py)
    out, used = {}, {}
    for rec in workplaces(t):
        k = _kind(rec)
        if k in RAW:
            mult = WORKED if rec["uid"] in worked else 1.0
            for g, n in RAW[k].items():
                out[g] = out.get(g, 0) + int(round(n * mult))
    for rec in workplaces(t):
        k = _kind(rec)
        if k not in PROCESS:
            continue
        mult = WORKED if rec["uid"] in worked else 1.0
        src, dst, cap = PROCESS[k]
        cap = int(round(cap * mult))
        if have is None:
            n = cap
        else:
            n = min(cap, int(have(src)) + out.get(src, 0) - used.get(src, 0))
        if n <= 0:
            continue
        used[src] = used.get(src, 0) + n
        out[dst] = out.get(dst, 0) + n
    return out, used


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
    goods, used = made(t, wallet.count)
    if goods:
        wallet.give(goods)
    spend = {g: n for g, n in used.items() if n}
    if spend:
        wallet.pay(goods=spend)
    net = {g: goods.get(g, 0) - used.get(g, 0) for g in set(goods) | set(used)}
    net = {g: n for g, n in net.items() if n > 0}
    if net:
        from world.town.economy import GOODS
        said = ", ".join(f"{n} {GOODS[g]['name']}" for g, n in net.items())
        t.news = (list(t.news) + [f"Your town's workers made {said}."])[-8:]
    return net
