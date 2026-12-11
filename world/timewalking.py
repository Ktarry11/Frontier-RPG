"""Timewalking (docs/timewalking_design.md, the callboard's fifth tab).

Kyle, 4 Dec 2026: "eventually all them, but 2-3 cycle per day. all sub 52", then "scale us down and cap our talents and
skill levels, scale our gear down as well", and "Waymarks, a timewalking gives marks for completing AND killing
bosses. Can give loot at the appropriate normal level".

Heroics already bring every old dungeon up to 60 (world/heroic.py). Timewalking is the other way round: the party
goes DOWN to the dungeon's level and plays it as it was built.

  * THE POOL is every run in the Atlas topping out at POOL_MAX_LEVEL or under; a new one joins by itself.
  * THE DAY: two or three of them a market day, never one that was up the day before. A level 60 walking into one
    of today's gets a third choice at the door beside Normal and Heroic. Each locks for the day once entered.
  * THE SCALING, on every party member above the dungeon's top level (lower ones are left alone):
      - their level becomes the dungeon's top level, and their core stats are what that level gives;
      - their talents are cut back to the points that level has, the deepest tiers first;
      - every ability drops to the rank that level allows, and one learned above it is out of reach;
      - every piece of gear above that item level is worn as a scaled copy: stats, gems, enchantment, armour,
        block and weapon damage times the item curve's budget at the dungeon's level over its own;
      - no experience is earned while scaled.
    Walking out of the dungeons puts all of it back. Nothing scaled is ever saved: a save taken mid-run writes the
    real character (Character.to_dict asks save_dict below), and loading one puts the scaling back on at the next
    fight or door.
  * THE DUNGEON keeps its own level, with a bump (MONSTER_BUMP) so a full kit at the old numbers still has to work.
  * REWARDS: Waymarks from every boss (MARKS_PER_BOSS), and the board's daily for the clear. Loot is the normal run's,
    because everybody's level is the dungeon's.
"""
import copy
import random
import zlib

#: the top of the pool (Kyle: "all sub 52", the Mother Vein's 52 included)
POOL_MAX_LEVEL = 52
#: the level a timewalking run opens at
OPEN_LEVEL = 60
#: how many runs are up a day: two or three
PER_DAY = (2, 3)
#: Waymarks from each boss on a timewalking run (the clear pays the board's daily on top)
MARKS_PER_BOSS = 2
#: the monsters' bump over a normal run, so a full kit at the old numbers still has to pay attention
#: (the sims, 4 Dec 2026: a scaled 60 party already loses a little more than a native party at the dungeon's level,
#: so the monsters stay exactly as a normal run has them; raise these if timewalking reads too easy in play)
MONSTER_BUMP = {"health": 1.0, "damage": 1.0}
WEAPON_EXP = 0.8
DAY_HOURS = 24.0


# ----------------------------------------------------------------------------------------------- the pool and the day
_POOL = None


def pool():
    """{run name: its top level}, every run in the Atlas at POOL_MAX_LEVEL or under."""
    global _POOL
    if _POOL is None:
        from world.atlas import build_catalogue
        out = {}
        for run in build_catalogue():
            lv = run.get("levels") or [0, 0]
            if run.get("hidden") or not run.get("bosses") or not lv or int(lv[-1]) > POOL_MAX_LEVEL:
                continue
            out[run["run"]] = int(lv[-1])
        _POOL = out
    return _POOL


def level_of(run):
    return pool().get(run)


def day_of(clock):
    return int(float(clock or 0.0) // DAY_HOURS)


def _count(day):
    return PER_DAY[zlib.crc32(f"timewalking:{day}".encode("utf-8")) % len(PER_DAY)]


def _cycle():
    """The pool in one fixed, shuffled order: the days walk round it two or three at a time (Kyle: "2-3 cycle per
    day"), so every run comes round in turn and no two days running share one."""
    names = sorted(pool())
    random.Random(4122026).shuffle(names)
    return names


def todays(day):
    """The runs open for timewalking on this market day: the next two or three round the cycle."""
    names = _cycle()
    if not names:
        return []
    day = max(0, int(day))
    start = sum(_count(d) for d in range(day))
    n = min(_count(day), len(names))
    return sorted(names[(start + k) % len(names)] for k in range(n))


def market_clock(party=None):
    try:
        from world.market.market import market_of
        return market_of(party).clock
    except Exception:                                   # noqa: BLE001
        return 0.0


# ----------------------------------------------------------------------------------------------- the run
def _tm():
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


def _party():
    from world import player_difficulty
    return getattr(player_difficulty, "_PARTY", None)


def _members(party):
    if party is None:
        return []
    out = list(getattr(party, "members", []) or [])
    return out


def offers(dest_zone, leader, clock, qm=None):
    """True when a timewalking run of dest_zone is open today to this leader: it's one of today's runs, the leader is
    60, and the leader holds the board's timewalking notice for it (Kyle, 11 Dec 2026: "Time walking only is given as
    a choice if you have the quest")."""
    return (dest_zone in pool() and dest_zone in todays(day_of(clock))
            and (getattr(leader, "level", 0) or 0) >= OPEN_LEVEL and holds_notice(dest_zone, qm))


def holds_notice(dest_zone, qm=None):
    """True when the quest log holds an unfinished callboard timewalking notice for this dungeon."""
    try:
        if qm is None:
            from world.quest_manager import get_quest_manager
            qm = get_quest_manager()
        from world import callboard
        from world.quest import QuestStatus
    except Exception:
        return False
    for q in (getattr(qm, "quests", {}) or {}).values():
        cb = callboard.info(q)
        if (cb and cb.get("tab") == "timewalk" and cb.get("dungeon") == dest_zone
                and q.status == QuestStatus.ACTIVE):
            return True
    return False


def locked_today(run, clock, tm=None):
    tm = tm or _tm()
    return (getattr(tm, "timewalk_locks", {}) or {}).get(run) == day_of(clock)


def start(run, clock, party=None, tm=None):
    """Begin a timewalking run of `run`. -> (ok, message). Locks it for the day and scales the party down."""
    tm = tm or _tm()
    if run not in pool():
        return False, f"{run} has no timewalking."
    if run not in todays(day_of(clock)):
        return False, f"{run} isn't on today's timewalking. The board turns over at the next market day."
    if locked_today(run, clock, tm):
        return False, f"You've timewalked {run} today. It opens again when it's next on the board."
    if not hasattr(tm, "timewalk_locks") or tm.timewalk_locks is None:
        tm.timewalk_locks = {}
    tm.timewalk_locks[run] = day_of(clock)
    tm.timewalk_run = run
    tm.heroic_run = None
    ensure_party(party if party is not None else _party(), tm)
    return True, (f"Timewalking {run}: you're level {level_of(run)} for the run, and so is your gear. "
                  f"It all comes back at the door.")


def leave(party=None, tm=None):
    tm = tm or _tm()
    tm.timewalk_run = None
    for m in _members(party if party is not None else _party()):
        restore(m)


def on_zone_change(from_zone, to_zone, tm=None, party=None):
    """Called on every zone change (world/zone_manager.transition_to_zone): walking out of the dungeons ends the run
    and puts everybody back; walking deeper keeps everyone scaled (a recruit who joined at the door included)."""
    from world.zone_classification import is_dungeon
    tm = tm or _tm()
    party = party if party is not None else _party()
    if getattr(tm, "timewalk_run", None) and not is_dungeon(to_zone or ""):
        leave(party, tm)
    elif getattr(tm, "timewalk_run", None):
        ensure_party(party, tm)
    else:
        for m in _members(party):           # a run that ended some other way: nobody stays scaled
            restore(m)


def active(zone_name=None):
    """True when the party is on a timewalking run and standing in one of its dungeons."""
    try:
        tm = _tm()
    except Exception:                                   # noqa: BLE001
        return False
    if not getattr(tm, "timewalk_run", None):
        return False
    if zone_name is None:
        try:
            from world.zone_manager import LIVE
            zone_name = LIVE.current_zone.name
        except Exception:                               # noqa: BLE001
            return False
    from world.zone_classification import dungeon_name
    return dungeon_name(zone_name) is not None


def ensure_party(party=None, tm=None):
    """Everybody in the party scaled to the run's level (a recruit who joined mid-run, a game just loaded)."""
    tm = tm or _tm()
    run = getattr(tm, "timewalk_run", None)
    lvl = level_of(run) if run else None
    if not lvl:
        return
    for m in _members(party if party is not None else _party()):
        apply(m, lvl)


# ----------------------------------------------------------------------------------------------- scaling a character
def _hotbars(char):
    return {"hotbar": list(getattr(char, "hotbar", []) or []),
            "extra_slots": list(getattr(char, "extra_slots", []) or []),
            "hotbar_autofilled_ids": set(getattr(char, "hotbar_autofilled_ids", set()) or set())}


def _fractions(char):
    hp = (char.current_health / char.health) if getattr(char, "health", 0) else 1.0
    mana = (char.current_mana / char.mana) if getattr(char, "mana", 0) else 1.0
    return max(0.0, min(1.0, hp)), max(0.0, min(1.0, mana))


def _put_fractions(char, hp, mana):
    if getattr(char, "health", 0):
        char.current_health = max(1 if hp > 0 else 0, int(round(char.health * hp)))
    if getattr(char, "mana", 0):
        char.current_mana = int(round(char.mana * mana))


def _trim_talents(char, allowed):
    """Take points back, deepest tier first, until no more than `allowed` are spent."""
    trees = getattr(char, "talent_trees", {}) or {}
    spent = sum(t.total_points_spent() for t in trees.values())
    while spent > allowed:
        best = None
        for t in trees.values():
            for node in t.nodes.values():
                if node.points_spent > 0 and (best is None or node.tier > best.tier):
                    best = node
        if best is None:
            break
        best.points_spent -= 1
        spent -= 1


def apply(char, lvl):
    """Scale one character down to `lvl` for the run. Idempotent; a character at or under `lvl` is left alone."""
    if char is None or getattr(char, "tw_saved", None):
        return False
    real = int(getattr(char, "level", 1) or 1)
    if real <= lvl:
        return False
    hp, mana = _fractions(char)
    char.tw_saved = {
        "level": real,
        "talents": {tid: {nid: n.points_spent for nid, n in t.nodes.items()}
                    for tid, t in (getattr(char, "talent_trees", {}) or {}).items()},
        **_hotbars(char),
    }
    char.tw_level = int(lvl)
    char.level = int(lvl)
    char._apply_level_scaling()
    _trim_talents(char, max(0, lvl - 4) if lvl >= 5 else 0)
    char._grant_talent_points()
    char.talent_points_available = 0          # nothing to spend while timewalking
    char._refresh_ability_ranks()
    char._recalculate_derived_stats()         # scales the gear (scale_equipped) on its way through
    for pet in getattr(char, "all_pets", []) or []:
        if hasattr(pet, "sync_to_owner_level"):
            pet.sync_to_owner_level()
    _put_fractions(char, hp, mana)
    return True


def restore(char):
    """Put a scaled character back exactly as they were. Idempotent."""
    saved = getattr(char, "tw_saved", None) if char is not None else None
    if not saved:
        return False
    hp, mana = _fractions(char)
    char.tw_saved = None
    char.tw_level = None
    unscale_equipped(char)
    char.level = int(saved["level"])
    char._apply_level_scaling()
    for tid, nodes in (saved.get("talents") or {}).items():
        tree = (getattr(char, "talent_trees", {}) or {}).get(tid)
        if tree is None:
            continue
        for nid, pts in nodes.items():
            node = tree.nodes.get(nid)
            if node is not None:
                node.points_spent = int(pts)
    char._grant_talent_points()
    char._refresh_ability_ranks()
    char._recalculate_derived_stats()
    char.hotbar = list(saved["hotbar"])
    char.extra_slots = list(saved["extra_slots"])
    char.hotbar_autofilled_ids = set(saved["hotbar_autofilled_ids"])
    for pet in getattr(char, "all_pets", []) or []:
        if hasattr(pet, "sync_to_owner_level"):
            pet.sync_to_owner_level()
    _put_fractions(char, hp, mana)
    return True


def save_dict(char):
    """Character.to_dict for a scaled character: the real one is written, and the scaling put back after."""
    lvl = getattr(char, "tw_level", None)
    restore(char)
    try:
        # a deep copy: the dict holds the character's own lists (the hotbar), and putting the scaling back prunes them
        return copy.deepcopy(char.to_dict())
    finally:
        if lvl:
            apply(char, lvl)


# ----------------------------------------------------------------------------------------------- scaling the gear
#: STRONGER GEAR STAYS STRONGER (Kyle, 11 Dec 2026: "I want to ensure time walking drops it down BUT stronger starting
#: gear is still stronger when reduced"). Scaling every piece to exactly the run's budget made an ilvl 69 staff come out
#: weaker than an ilvl 66 one. Now a piece keeps a compressed share of what it had over the run's level: a little over
#: the run's own budget up to fresh level-60 gear (REF_ITEM_LEVEL), and a larger share above that, so 66 < 69 < 72 < 75
#: in a run as they are outside one, with the gap squeezed and nothing ever below a native piece of the run's level.
REF_ITEM_LEVEL = 66
EDGE_KEEP = 0.12          # share kept between the run's level and REF_ITEM_LEVEL
TOP_KEEP = 0.6            # share kept above REF_ITEM_LEVEL


def scaled_budget(own_budget, run_budget, ref_budget):
    """The budget a piece is worn at in the run: monotone in its own budget, never under the run's."""
    if own_budget <= run_budget:
        return own_budget
    ref = max(ref_budget, run_budget)
    if own_budget <= ref:
        return run_budget * (own_budget / run_budget) ** EDGE_KEEP
    at_ref = run_budget * (ref / run_budget) ** EDGE_KEEP
    return at_ref * (own_budget / ref) ** TOP_KEEP


def item_scale(item, lvl):
    """The factor a piece above the run's level is worn at, or None when it's at or under it."""
    from entities.item_budget import budget_level
    own = getattr(item, "item_level", None) or getattr(item, "required_level", None) or 0
    if not own or own <= lvl:
        return None
    rarity = getattr(item, "rarity", None)
    have = budget_level(own, rarity)
    want = budget_level(lvl, rarity)
    if not have or want >= have:
        return None
    return scaled_budget(have, want, budget_level(REF_ITEM_LEVEL, rarity)) / float(have)


def _scaled(item, f, lvl):
    c = copy.copy(item)
    c.primary_stats = {k: int(round(v * f)) if isinstance(v, (int, float)) else v
                       for k, v in (getattr(item, "primary_stats", {}) or {}).items()}
    c.secondary_stats = {k: (round(v * f, 2) if isinstance(v, float) else int(round(v * f)))
                         if isinstance(v, (int, float)) else v
                         for k, v in (getattr(item, "secondary_stats", {}) or {}).items()}
    for attr in ("armor_value", "block_value"):
        v = getattr(item, attr, None)
        if isinstance(v, (int, float)):
            setattr(c, attr, int(round(v * f)))
    # weapon damage doesn't climb with the budget one for one: f ** WEAPON_EXP lands a scaled weapon where a weapon
    # of the dungeon's own level sits (tools/sim_endgame party, 20 to 50)
    wf = f ** WEAPON_EXP
    for attr in ("weapon_damage_min", "weapon_damage_max"):
        v = getattr(item, attr, None)
        if isinstance(v, (int, float)) and v:
            setattr(c, attr, max(1, int(round(v * wf))))
    c.tw_original = item
    c.tw_scale = f
    c.item_level = lvl
    return c


def original(item):
    """The real item behind a scaled copy (or the item itself)."""
    return getattr(item, "tw_original", None) or item


def scale_equipped(char):
    """Every piece worn above the run's level becomes a scaled copy (Character._recalculate_derived_stats calls this)."""
    lvl = getattr(char, "tw_level", None)
    eq = getattr(char, "equipment", None)
    if not lvl or eq is None:
        return
    for slot, item in list(eq.slots.items()):
        if item is None or getattr(item, "tw_original", None) is not None:
            continue
        f = item_scale(item, lvl)
        if f is not None:
            eq.slots[slot] = _scaled(item, f, lvl)


def unscale_equipped(char):
    eq = getattr(char, "equipment", None)
    if eq is None:
        return
    for slot, item in list(eq.slots.items()):
        if item is not None and getattr(item, "tw_original", None) is not None:
            eq.slots[slot] = item.tw_original


# ----------------------------------------------------------------------------------------------- the monsters and marks
def monster_factor(monster, what):
    return float(MONSTER_BUMP.get(what, 1.0)) if getattr(monster, "_timewalk", False) else 1.0


def boss_marks(count=MARKS_PER_BOSS):
    """Waymarks for a timewalking boss (world/callboard.mark)."""
    from world.callboard import mark
    return mark(count)
