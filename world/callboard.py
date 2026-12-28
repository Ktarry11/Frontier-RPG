"""Callboards: level 60 dailies on a board in every 55-60 town (Kyle, 3 Dec 2026).

Kyle's rules:
  * every 55-60 town has a board, and every board shows the same thing;
  * five tabs: Open World, Crafting, Gathering, Heroics and Timewalking. A notice says which zone it's for; you
    don't pick a zone, you pick notices;
  * ZONES: each endgame zone has about fifteen dailies in sets; a day shows one set of five per zone: one group
    quest (an elite, so a rare) and four others: kill quests over four or five kinds of enemy across the zone's
    subzones, gathering from several kinds, and "go here" quests;
  * CRAFTING: three or four on offer a day, a mix of high and low recipes ("make 6 linen tunics", "make 2 runecloth
    headbands"), and some orders want two things made. You can hold every one of them at once ("for crafting it won't
    always be just 1 either");
  * GATHERING: the same for raw goods (ore, herbs, leather, fish, wood), low and high, handed over at the board;
  * HEROICS: "complete heroic Scholomance": the last boss down on a heroic run; you take one of them;
  * TIMEWALKING: the day's two or three timewalking runs (world/timewalking.py): a dungeon of level 52 or under, run
    at its own level with the party scaled down to it; you take one;
  * a daily you've taken never vanishes from your journal when the board turns over, but while you hold it you can't
    take another one like it (the same zone and slot, another copy of the same order, another heroic daily);
  * pay is gold and Callboard Marks, no reputation. Marks buy levelling gear for alts, heirlooms, mounts and
    cosmetics, upgrade kits and research at the Callboard Quartermasters; never high-end gear.

THE DAY is the market's (world/market/market.py): 24 market hours, the same day heroics lock on. A board shows the
same thing all day, from a fixed seed, and turns over at the next market day.

THE DATA is data/quests/callboard.json (tools/build_callboard.py): ordinary quests with giver and turn-in
"callboard", repeatable, each with a "callboard" block: {"tab": "zone"|"craft"|"gather"|"dungeon"|"timewalk", "zone": key, "set": n,
"slot": n, "marks": n}. Every board NPC (npc_id "callboard_<town>") answers for "callboard".
"""
import json
import random
import zlib
from pathlib import Path

GIVER = "callboard"
DAY_HOURS = 24.0
CRAFT_SHOWN = 4
GATHER_SHOWN = 4
DUNGEON_SHOWN = 2
TABS = (("zone", "Open World"), ("craft", "Crafting"), ("gather", "Gathering"), ("dungeon", "Heroics"),
        ("timewalk", "Timewalking"))
#: A BOARD'S OWN TAB (Mulgore's Act 4; Kyle, 5 Dec 2026: "so special callboards here works"): shown only on the boards
#: listed, after the shared five. The Horn's bounties at Bloodhoof: named elites that keep rising, BOUNTY_SHOWN a day,
#: each once a day, all of them holdable at once (data/quests/callboard_mulgore.json, tools/build_mulgore_bounties.py).
LOCAL_TABS = {"callboard_bloodhoof_approach": (("bounty", "Horn Bounties"),),
              "callboard_bloodhoof": (("bounty", "Horn Bounties"),)}
BOUNTY_SHOWN = 4
#: daily repeats where a tab differs from REPEATS
#: a heroic or timewalking run can only be entered once a market day, so its daily can only be done once
REPEATS_BY_TAB = {"bounty": 1, "guild": 1, "dungeon": 1, "timewalk": 1, "envoy": 1}


#: THE CRAFTERS' GUILD (Kyle, 7 Dec 2026: "crafting should be on par with raids", "we can have entire crafter paths for
#: rep too....rather than heroic dungeon grinding", "tokens from crafting. Like crafter commendations", "We can have a
#: crafter's guild too", and the hubs: Everlook, Booty Bay, the Undercity, Orgrimmar and Aurelion). A guild desk is a
#: board (npc_id "callboard_guild_<town>") that shows only its own tab: the guild's contracts, which pay Crafter
#: Commendations instead of marks, up to a week's worth (WEEK_CAP, about what a week of heroics pays in Frontier
#: Marks), and send rep to whoever's tabard you wear, as a heroic boss does (REP_PER_COMMENDATION). Built by
#: tools/build_crafters_guild.py into data/quests/callboard_guild.json.
GUILD_PREFIX = "callboard_guild_"
GUILD_TABS = (("guild", "Guild Contracts"),)
GUILD_SHOWN = 5
COMMENDATION = "crafter_commendation"
WEEK_DAYS = 7
WEEK_CAP = 75
#: a heroic boss pays its dungeon's factions 75 (data/factions/factions.json dungeon_rep per_boss) and one Frontier
#: Mark a head: a Commendation is the crafter's mark, so it's worth the same to a tabard
REP_PER_COMMENDATION = 75


#: YOUR TOWN'S BOARD (world/town): it shows only the envoy's requests, ENVOY_SHOWN a day while a faction's envoy is in
#: town (world/town/visitors.envoy_here), each once a day; they pay a little gold and the envoy's faction's standing,
#: up to Revered (world/town/visitors.reward_envoy). data/quests/callboard_town.json.
TOWN_BOARD = "callboard_town"
TOWN_TABS = (("envoy", "Envoy Requests"),)
ENVOY_SHOWN = 2


def is_guild(npc_id):
    return isinstance(npc_id, str) and npc_id.startswith(GUILD_PREFIX)


def tabs_for(npc_id):
    """The tabs a board shows: the shared five, and its own. A guild desk shows only the guild's."""
    if is_guild(npc_id):
        return GUILD_TABS
    if npc_id == TOWN_BOARD:
        return TOWN_TABS
    return tuple(TABS) + tuple(LOCAL_TABS.get(npc_id, ()))


def posts_here(npc_id, quest):
    """Whether this board shows (and takes in) this notice: a guild desk the guild's contracts and nothing else,
    every other board everything but them."""
    if not is_board(npc_id) or npc_id == GIVER:
        return True
    tab = info(quest).get("tab")
    if (tab == "envoy") != (npc_id == TOWN_BOARD):
        return False            # the envoy's requests only on your town's board, and that board shows nothing else
    return (tab == "guild") == is_guild(npc_id)


def repeats(tab):
    return REPEATS_BY_TAB.get(tab, REPEATS)


def week(on_day=None):
    return (day() if on_day is None else on_day) // WEEK_DAYS


def commendations_this_week(qm, on_day=None):
    rec = getattr(qm, "commendations_week", None)
    if isinstance(rec, (list, tuple)) and len(rec) == 2 and int(rec[0]) == week(on_day):
        return int(rec[1])
    return 0


def commendations_left(qm, on_day=None):
    return max(0, WEEK_CAP - commendations_this_week(qm, on_day))


#: the tabs where you hold one daily at a time and are locked to the one you picked that day
ONE_A_DAY = ("dungeon", "timewalk")
MARK = "callboard_mark"
#: Kyle, 3 Dec 2026: "we could usually repeat the daily about 3 to 4 times per day"
REPEATS = 3

_PATH = Path(__file__).resolve().parent.parent / "data" / "quests" / "callboard.json"
_DATA = None
#: a test (or the QA) can pin the clock here; otherwise the live party's market clock is read
CLOCK_OVERRIDE = None


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _DATA = {"quests": [], "zones": {}}
        # a board's own notices live in their own files (callboard_<board>.json), built by their own tools
        for extra in sorted(_PATH.parent.glob("callboard_*.json")):
            try:
                more = json.loads(extra.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            _DATA.setdefault("quests", []).extend(more.get("quests", []))
            _DATA.setdefault("zones", {}).update(more.get("zones", {}))
    return _DATA


def is_board(npc_id):
    return isinstance(npc_id, str) and (npc_id == GIVER or npc_id.startswith("callboard_"))


def giver_key(npc_id):
    """Every board answers for the one giver."""
    return GIVER if is_board(npc_id) else npc_id


def clock():
    if CLOCK_OVERRIDE is not None:
        return float(CLOCK_OVERRIDE)
    try:
        from world.market.market import _LIVE, market_of
        party = _LIVE.get("party")
        return float(market_of(party).clock) if party is not None else 0.0
    except Exception:                                   # noqa: BLE001 - a board must open whatever the market does
        return 0.0


def day():
    return int(clock() // DAY_HOURS)


def hours_left():
    return DAY_HOURS - (clock() % DAY_HOURS)


def info(quest):
    return getattr(quest, "callboard", None) or {}


_BY_TAB = {"key": None, "tabs": {}}


def _by(tab):
    # Indexed once per load of the table: the quest markers ask every frame, and a scan of every notice per call
    # cost Booty Bay 3.7 seconds a frame (Kyle, 16 Dec 2026: "booty bay is too laggy to play").
    quests = data().get("quests", [])
    key = (id(quests), len(quests))
    if _BY_TAB["key"] != key:
        tabs = {}
        for q in quests:
            tabs.setdefault((q.get("callboard") or {}).get("tab"), []).append(q)
        _BY_TAB["key"], _BY_TAB["tabs"] = key, tabs
    return _BY_TAB["tabs"].get(tab, [])


_TODAY = {}


def _envoy_on(d):
    try:
        from world.town.visitors import envoy_here
        from world.town.state import own_town
        return envoy_here(d * DAY_HOURS + 12.0, own_town())
    except Exception:                                   # noqa: BLE001 - a board must open whatever the town does
        return None


def today(on_day=None):
    """The quest ids every board shows today. Worked out once per day (and per envoy), then remembered."""
    return set(_today_frozen(on_day))


def _today_frozen(on_day=None):
    d = day() if on_day is None else on_day
    _by("zone")                                         # makes sure the index (and its key) is current
    key = (d, _envoy_on(d), _BY_TAB["key"], _doors())
    hit = _TODAY.get(key)
    if hit is None:
        if len(_TODAY) > 8:
            _TODAY.clear()
        hit = _TODAY[key] = frozenset(_work_out_today(d))
    return hit


def _doors():
    """Which of the raids that keep a country shut have been beaten: today's draw is made again when that changes."""
    from world import raid_tiers
    from world.zone_gates import ZONE_NEEDS_RAID
    return tuple(raid_tiers.beaten(*n) for n in sorted(set(map(tuple, ZONE_NEEDS_RAID.values()))))


def _shut(q):
    """Is this notice about somewhere that isn't open yet (world/zone_gates.sealed)? Then no board has it, and the day's draw goes on as if it weren't there."""
    from world.zone_gates import sealed
    cb = q["callboard"]
    return sealed(cb.get("dungeon") or zone_name(cb.get("zone")) or "")


def _work_out_today(d):
    out = set()
    zone_sets = {}
    for q in _by("zone"):
        if _shut(q):
            continue
        cb = q["callboard"]
        zone_sets.setdefault(cb["zone"], set()).add(cb["set"])
    pick = {}
    for zone, sets in zone_sets.items():
        sets = sorted(sets)
        pick[zone] = sets[(d + zlib.crc32(zone.encode("utf-8"))) % len(sets)]
    for q in _by("zone"):
        cb = q["callboard"]
        if pick.get(cb["zone"]) == cb["set"]:
            out.add(q["quest_id"])
    rng = random.Random(zlib.crc32(f"callboard:{d}".encode("utf-8")))
    for tab, shown in (("craft", CRAFT_SHOWN), ("gather", GATHER_SHOWN)):
        rows = _by(tab)
        low = [q["quest_id"] for q in rows if q["callboard"].get("band") == "low" and not q["callboard"].get("bundle")]
        high = [q["quest_id"] for q in rows if q["callboard"].get("band") == "high" and not q["callboard"].get("bundle")]
        half = shown // 2
        out.update(rng.sample(low, min(half, len(low))))
        out.update(rng.sample(high, min(shown - min(half, len(low)), len(high))))
        # one big bundle a day on each of these tabs, on top of the regular orders
        bundles = [q["quest_id"] for q in rows if q["callboard"].get("bundle")]
        if bundles:
            out.add(rng.choice(bundles))
    guild = _by("guild")
    grng = random.Random(zlib.crc32(f"guild:{d}".encode("utf-8")))
    orders = sorted(q["quest_id"] for q in guild if not q["callboard"].get("bundle"))
    out.update(grng.sample(orders, min(GUILD_SHOWN, len(orders))))
    commissions = sorted(q["quest_id"] for q in guild if q["callboard"].get("bundle"))
    if commissions:
        out.add(grng.choice(commissions))
    bounties = [q["quest_id"] for q in _by("bounty")]
    out.update(random.Random(zlib.crc32(f"bounty:{d}".encode("utf-8"))).sample(bounties,
                                                                                min(BOUNTY_SHOWN, len(bounties))))
    dungeon = [q["quest_id"] for q in _by("dungeon") if not _shut(q)]
    out.update(rng.sample(dungeon, min(DUNGEON_SHOWN, len(dungeon))))
    # YOUR TOWN'S BOARD: the envoy's requests, only while an envoy's in town
    try:
        from world.town.visitors import envoy_here
        from world.town.state import own_town
        if envoy_here(d * DAY_HOURS + 12.0, own_town()) is not None:
            asks = sorted(q["quest_id"] for q in _by("envoy"))
            out.update(random.Random(zlib.crc32(f"envoy:{d}".encode("utf-8"))).sample(asks,
                                                                                    min(ENVOY_SHOWN, len(asks))))
    except Exception:                                   # noqa: BLE001 - a board must open whatever the town does
        pass
    # TIMEWALKING: the day's two or three runs (world/timewalking.todays), the same ones every door offers
    try:
        from world.timewalking import todays
        runs = set(todays(d))
        out.update(q["quest_id"] for q in _by("timewalk") if (q.get("callboard") or {}).get("dungeon") in runs)
    except Exception:                                   # noqa: BLE001 - a board must open whatever the Atlas does
        pass
    return out


_HELD = {"key": None, "infos": ()}


def _held(qm, pred):
    """True if a daily you're holding matches pred. The held dailies are found once per change to any quest's status
    (Quest.STATUS_VERSION), not by walking every quest in the game on every ask."""
    from world.quest import Quest, QuestStatus
    key = (id(qm), len(qm.quests), Quest.STATUS_VERSION)
    if _HELD["key"] != key:
        _HELD["infos"] = tuple(info(q) for q in qm.quests.values()
                               if q.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN) and info(q))
        _HELD["key"] = key
    return any(pred(i) for i in _HELD["infos"])


def times_today(qm, quest_id, on_day=None):
    """How many times this daily has been handed in today."""
    d = day() if on_day is None else on_day
    rec = (getattr(qm, "daily_done", {}) or {}).get(quest_id)
    if isinstance(rec, (list, tuple)) and len(rec) == 2 and int(rec[0]) == d:
        return int(rec[1])
    return 0


def why_not(qm, quest):
    """Why a callboard daily can't be taken right now, or None if it can."""
    cb = info(quest)
    if not cb:
        return None
    d = day()
    if quest.quest_id not in _today_frozen(d):
        return "That isn't on the board today."
    tab = cb.get("tab")
    if cb.get("commendations") and commendations_left(qm, d) <= 0:
        return ("The guild's paid you a full week of Commendations already. Its ledger starts a new week in "
                f"{WEEK_DAYS - d % WEEK_DAYS} day{'s' if WEEK_DAYS - d % WEEK_DAYS != 1 else ''}.")
    cap = REPEATS_BY_TAB.get(tab, REPEATS)
    if times_today(qm, quest.quest_id, d) >= cap:
        if cap == 1:
            return "You've done that one today. The board turns over at the next market day."
        return f"You've done that one {cap} times today. The board turns over at the next market day."
    if tab == "zone":
        if _held(qm, lambda o: o.get("tab") == "zone" and o.get("zone") == cb.get("zone")
                 and o.get("slot") == cb.get("slot")):
            return "You're still holding one like it. Finish or abandon it first."
    elif tab in ONE_A_DAY:
        if _held(qm, lambda o: o.get("tab") == tab):
            return f"You already hold a {dict(TABS)[tab].lower()} daily. Finish or abandon it first."
        # you take one of the day's offers: once you've done one, it's that one for the rest of the day
        others = {q["quest_id"] for q in _by(tab)} - {quest.quest_id}
        if any(times_today(qm, i, d) for i in others):
            return f"You've picked today's {dict(TABS)[tab].lower()} daily already. The board turns over at the next market day."
    return None


def on_turned_in(qm, quest, player):
    """Count the daily done for today and pay its marks."""
    cb = info(quest)
    if not cb:
        return 0
    if not hasattr(qm, "daily_done") or qm.daily_done is None:
        qm.daily_done = {}
    d = day()
    qm.daily_done[quest.quest_id] = [d, times_today(qm, quest.quest_id, d) + 1]
    try:                                       # for the achievements (world/achievements.py)
        from world.atlas import record
        record().bump("callboard")
        record().bump("callboard:" + str(cb.get("tab")))
    except Exception:                          # noqa: BLE001
        pass
    n = int(cb.get("marks", 0))
    if n and player is not None:
        mat = mark(n)
        if mat is not None and hasattr(player, "add_material"):
            player.add_material(mat)
    c = pay_commendations(qm, int(cb.get("commendations", 0)), player, d)
    if cb.get("tab") == "envoy":
        from world.town.visitors import reward_envoy
        from world.town.state import own_town
        reward_envoy(clock(), own_town())
    return n or c


def pay_commendations(qm, n, player, on_day=None):
    """Pay a guild contract: Commendations up to the week's cap, and rep to the faction of the tabard the party's
    leader wears, as a heroic boss pays it. Returns what was paid."""
    qm.guild_rep = None
    if n <= 0:
        return 0
    d = day() if on_day is None else on_day
    n = min(n, commendations_left(qm, d))
    if n <= 0:
        return 0
    qm.commendations_week = [week(d), commendations_this_week(qm, d) + n]
    if player is None:
        return n
    from world.gathering_manager import get_gathering_node_manager
    mat = get_gathering_node_manager().make_material_instance(COMMENDATION)
    if mat is not None and hasattr(player, "add_material"):
        mat.quantity = n
        player.add_material(mat)
    try:
        from world.tabards import worn_by
        fid = worn_by(player)
        from world.faction_manager import get_faction_manager
        fm = get_faction_manager()
        if fid and fid in fm.factions and not fm.factions[fid].secret:
            from world.tabards import guild_rate
            gained, _up = fm.award(fid, int(round(n * REP_PER_COMMENDATION * guild_rate(fid))), reason="guild")
            qm.guild_rep = (fm.factions[fid].name, gained)
    except Exception:                                   # noqa: BLE001 - the pay is made whatever the rep does
        pass
    return n


def mark(count=1):
    """Callboard Marks, as a material ready for Character.add_material, or None."""
    from world.gathering_manager import get_gathering_node_manager
    mat = get_gathering_node_manager().make_material_instance(MARK)
    if mat is not None:
        mat.quantity = count
    return mat


def zone_name(key):
    return (data().get("zones") or {}).get(key, key)


# ------------------------------------------------------------------------------------------------- hand-ins
# Crafting and gathering orders are filled with the things themselves, made or bought (Kyle, 3 Dec 2026: anyone can
# take any order, and "the dailies should impact the market"). An order's target says what counts:
#   "mat:<material_id>"   a material (ore, herb, bar, bolt, leather, fish, wood, an upgrade kit)
#   "con:<consumable_id>" a consumable (a potion, a meal, a stone)
#   "gear:<item name>"    a crafted piece, matched by name, so a piece off the auction house counts too
PREFIXES = ("mat:", "con:", "gear:")


def is_goods(target):
    return isinstance(target, str) and target.startswith(PREFIXES)


def _gear_matches(item, name):
    from entities.consumable import Consumable
    from entities.loot_item import LootItem
    return (not isinstance(item, (Consumable, LootItem)) and getattr(item, "name", None) == name
            and not getattr(item, "soulbound_to_quest", False))


def held(player, target):
    """How many of an order's goods this character carries (bags only; nothing worn counts)."""
    if player is None or not is_goods(target):
        return 0
    kind, _, key = target.partition(":")
    if kind == "mat":
        return int(player.get_material_quantity(key)) if hasattr(player, "get_material_quantity") else 0
    if kind == "con":
        return sum(int(getattr(c, "quantity", 1) or 1) for c in (getattr(player, "consumables", None) or [])
                   if getattr(c, "consumable_id", None) == key) + \
            sum(int(getattr(c, "quantity", 1) or 1) for c in (getattr(player, "inventory", None) or [])
                if getattr(c, "consumable_id", None) == key)
    return sum(1 for it in (getattr(player, "inventory", None) or []) if _gear_matches(it, key))


def take(player, target, n):
    """Hand n of an order's goods over. All or nothing: False (and nothing taken) if they aren't all there."""
    if held(player, target) < n:
        return False
    kind, _, key = target.partition(":")
    if kind == "mat":
        return bool(player.consume_material(key, n))
    if kind == "con":
        left = n
        for bag in (getattr(player, "consumables", None), getattr(player, "inventory", None)):
            for c in list(bag or []):
                if left <= 0:
                    break
                if getattr(c, "consumable_id", None) != key:
                    continue
                q = int(getattr(c, "quantity", 1) or 1)
                use = min(q, left)
                left -= use
                if use >= q:
                    bag.remove(c)
                else:
                    c.quantity = q - use
        return left <= 0
    left = n
    for it in list(player.inventory):
        if left <= 0:
            break
        if _gear_matches(it, key):
            player.inventory.remove(it)
            left -= 1
    return left <= 0


# ------------------------------------------------------------------------------------------------- the market
#: today's orders sell for this much more on the auction house, and settle back when the board turns over
MARKET_BOOST = 1.35
_KEYS = {}


def _market_key(target, recipe_of=None):
    kind, _, key = target.partition(":")
    if kind == "mat":
        return "m:" + key
    if kind == "con":
        return "c:" + key
    rid = (recipe_of or {}).get(key)
    return ("g:crafted_" + rid) if rid else None


def market_keys(on_day=None):
    """The auction house keys of everything today's crafting and gathering orders ask for."""
    d = day() if on_day is None else on_day
    if d in _KEYS:
        return _KEYS[d]
    names = (data().get("gear_recipes") or {})
    ids = today(d)
    out = set()
    for q in data().get("quests", []):
        if q["quest_id"] not in ids or (q.get("callboard") or {}).get("tab") not in ("craft", "gather"):
            continue
        for o in q.get("objectives", []):
            if is_goods(o.get("target")):
                k = _market_key(o["target"], names)
                if k:
                    out.add(k)
    _KEYS.clear()
    _KEYS[d] = out
    return out


def market_boost(ikey):
    try:
        return MARKET_BOOST if ikey in market_keys() else 1.0
    except Exception:                                   # noqa: BLE001 - prices must never fail over a board
        return 1.0


def not_yet(qm, quest):
    """A notice somewhere the story hasn't opened yet (Mulgore's west before Act 6's road, the foot before Act 7): its
    callboard "after" list. The board still shows it, the same to everyone (tools/qa_callboard: every board shows the
    same day), and only taking it is refused, with the reason."""
    from world.quest import QuestStatus
    for req in (getattr(quest, "callboard", None) or {}).get("after") or ():
        other = qm.quests.get(req)
        if other is None or other.status != QuestStatus.COMPLETED:
            return "Nobody's been sent that far yet. The Horn will say when the road's open."
    return None
