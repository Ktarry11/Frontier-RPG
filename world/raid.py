"""RAIDS (claude/raid_tier1_design.md, "The raid system").

Kyle, 13 Dec 2026: "we should do the other raid set up before fallen bluffs", then "Raid system then 3 small raids",
and his calls on how a raid works:

  * a raid is fought by the same party of five as a dungeon, tuned harder, like the leviathans;
  * WEEKLY LOCKOUTS, WoW style: a raid resets once a week, and a boss or group of enemies you've killed stays dead
    (and pays nothing again) until the reset;
  * A WIPE KEEPS PROGRESS: back to the raid's entrance, with everything already killed still dead, and the boss you died
    to back to full (world/cave_spawns.restore does that part);
  * THREE ITEMS A BOSS, item level 75: two from the boss's own pool of about twelve (entities/boss_loot reads each
    raid's loot file) and a T1 set token every kill (world/set_tokens.py);
  * TRASH WITH ITS OWN DROPS: "where groups not strong enough to kill raid bosses would farm trash for epics";
  * THE KEY: the final boss drops the raid's key "100% first time he's killed. I don't want to punish alts".
    14 Dec 2026, Kyle: "each final boss of a raid will drop an account-wide collection item that allows alts to skip
    the quest chain to unlock the raid (but people can still do the quests if they want)". So the key is a Collection
    entry (collectables() below, merged in by world/collection.data(), on the Travel tab): the final boss drops it
    until the account has learned it, and once it's learned every character has the raid open. The unlock chain
    still works on its own for anyone who wants to do it. The old bag key (raid_key_<id>) still works: using it
    teaches the account the same entry.

A raid is in data/raids/raids.json:

  "raid_id": {
      "name": "Gallery Zero",
      "maps": ["Gallery Zero"],              every map of the raid; the first is the way in
      "bosses": ["...", "..."],              in the order they're met; the last is the final boss
      "unlock_quest": "quest_id",            finishing this unlocks the raid for the character
      "sealed": "what you're told at the way in before then",
      "key_name": "...", "key_text": "...", "key_icon": "...",   the account key the final boss drops
      "loot": "data/loot/raid_<id>_loot.json",  its bosses' pools, plus "_trash_epics" and "_material"
      "trash_epic_chance": 0.01,             per trash enemy killed
      "material_chance": 0.15
  }

What's saved is on the character, in its TravelManager: the raids it has unlocked, each raid's kills this week, and the
final bosses it has killed at least once.
"""
import json
import random
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "raids" / "raids.json"

#: what every raid monster is
LEVEL = 60
#: raid loot (claude/raid_tier1_design.md)
ITEM_LEVEL = 75                         # a tier 1 raid's; a raid with an "item_level" of its own in raids.json has that (item_level())
DROPS_PER_BOSS = 3          # two from the pool and the T1 token

_EXTRA = {}         # raids added at run time (the QA's test raid)


@lru_cache(maxsize=1)
def _load():
    try:
        return json.loads(DATA.read_text(encoding="utf-8")).get("raids") or {}
    except (OSError, ValueError):
        return {}


def raids():
    out = dict(_load())
    out.update(_EXTRA)
    return out


def get(raid_id):
    return raids().get(raid_id)


def item_level(raid_id):
    """What this raid's bosses drop on Normal: 75 in tier 1, 86 and up in tier 2."""
    return int((get(raid_id) or {}).get("item_level") or ITEM_LEVEL)


def raid_of_zone(zone_name):
    """The raid a map belongs to, or None."""
    if not zone_name:
        return None
    for rid, r in raids().items():
        if zone_name in (r.get("maps") or []):
            return rid
    return None


def final_boss(raid_id):
    r = get(raid_id) or {}
    bosses = r.get("bosses") or []
    return bosses[-1] if bosses else None


def raid_of_boss(name):
    for rid, r in raids().items():
        if name in (r.get("bosses") or []):
            return rid
    return None


def _tm(tm=None):
    if tm is not None:
        return tm
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


# ---------------------------------------------------------------------- the week
def week():
    """This raid week: the market week (world/callboard.week), so a raid resets with the rest of the week."""
    try:
        from world.callboard import week as _week
        return _week()
    except Exception:                       # noqa: BLE001
        return 0


def save(raid_id, tm=None):
    """This week's save for a raid: {"week": n, "killed": [keys]}. A save from an earlier week is cleared."""
    tm = _tm(tm)
    saves = getattr(tm, "raid_saves", None)
    if saves is None:
        tm.raid_saves = saves = {}
    from world.raid_tiers import save_key             # each difficulty has a week of its own
    key = save_key(raid_id, tm)
    s = saves.get(key)
    w = week()
    if not s or int(s.get("week", -1)) != w:
        s = saves[key] = {"week": w, "killed": []}
    return s


def killed_this_week(raid_id, tm=None):
    return set(save(raid_id, tm)["killed"])


def _group_run(raid_id):
    """The group leader's run of this raid that we're following (coop/dungeon.py), or None."""
    import sys
    if "coop.dungeon" not in sys.modules:
        return None
    try:
        t = sys.modules["coop.dungeon"].get_runs().theirs
    except Exception:                       # noqa: BLE001
        return None
    return t if t and t.get("run") == (get(raid_id) or {}).get("name") else None


def bosses_down(raid_id, tm=None):
    """The raid's bosses killed this week, in the raid's order. In a group leader's raid it's their week."""
    r = get(raid_id) or {}
    run = _group_run(raid_id) if tm is None else None
    if run is not None:
        return [b for b in (r.get("bosses") or []) if b in (run.get("down") or ())]
    down = {k.split("|")[-1] for k in killed_this_week(raid_id, tm) if k.startswith("boss|")}
    return [b for b in (r.get("bosses") or []) if b in down]


def spawn_key(zone_name, sp):
    """A spawn's name in a raid's save: its boss, or its map and where it stands."""
    if getattr(sp, "is_boss", False):
        return f"boss|{sp.creature_name}"
    x, y = getattr(sp, "raid_origin", None) or (sp.x, sp.y)
    return f"group|{zone_name}|{x},{y}"


# ---------------------------------------------------------------------- the way in
def collection_id(raid_id):
    """The raid's account-wide key in the Collection."""
    return f"raid_{raid_id}"


def collectables():
    """The Collection's entries for every raid's key (world/collection.data() merges them in). Found only: the final
    boss carries it, so it never turns up on the auction house."""
    out = []
    for rid, r in raids().items():
        if not r.get("bosses"):
            continue
        out.append({"id": collection_id(rid), "name": r.get("key_name") or f"Key to {r.get('name', rid)}",
                    "kind": "travel", "price": 0, "rarity": "epic",
                    "blurb": r.get("key_text") or f"It opens {r.get('name', rid)}.",
                    "effect": {"raid": rid, "raid_name": r.get("name", rid), "from": final_boss(rid)},
                    "icon_id": r.get("key_icon") or "qi_tablet", "art": r.get("key_icon") or "qi_tablet",
                    "needs_art": False, "found_only": True, "source": f"raid:{rid}"})
    return out


def account_has_key(raid_id):
    try:
        from world.collection import learned
        return learned(collection_id(raid_id))
    except Exception:                       # noqa: BLE001
        return False


def unlocked(raid_id, tm=None):
    tm = _tm(tm)
    if raid_id in (getattr(tm, "raid_unlocks", None) or set()):
        return True
    if account_has_key(raid_id):
        return True
    q = (get(raid_id) or {}).get("unlock_quest")
    if q:
        try:
            from world.quest_manager import get_quest_manager
            quest = get_quest_manager().quests.get(q)
            if quest is not None and quest.ever_done:
                tm.raid_unlocks = set(getattr(tm, "raid_unlocks", set()) or set()) | {raid_id}
                return True
        except Exception:                   # noqa: BLE001
            pass
    return False


def unlock(raid_id, tm=None):
    tm = _tm(tm)
    tm.raid_unlocks = set(getattr(tm, "raid_unlocks", set()) or set()) | {raid_id}


def refusal(zone_name, player=None, tm=None, from_zone=None):
    """What you're told at the way into a raid you haven't unlocked, or None. Moving between a raid's own maps is
    never stopped."""
    rid = raid_of_zone(zone_name)
    if rid is None or (from_zone and raid_of_zone(from_zone) == rid):
        return None
    r = get(rid) or {}
    if player is not None and getattr(player, "level", LEVEL) < LEVEL:
        return f"{r.get('name', zone_name)} is a raid. You'll need to be level {LEVEL} to go in."
    if unlocked(rid, tm) or (tm is None and _group_run(rid) is not None):       # the leader's key lets the group in
        return None
    return r.get("sealed") or f"The way into {r.get('name', zone_name)} is sealed to you."


def door_refusal(zone_name, x, y, tm=None):
    """A raid door that opens only once a boss is down this week, or None. A raid's "doors" in raids.json:
    {"<map>|<x>,<y>": {"after": "<boss>", "sealed": "what you're told until then"}}. "after" can be a list, for a
    door that waits on several (the Underforge's Storm Heart opens once both other wings' last bosses are down)."""
    rid = raid_of_zone(zone_name)
    if rid is None:
        return None
    door = ((get(rid) or {}).get("doors") or {}).get(f"{zone_name}|{x},{y}")
    if not door:
        return None
    need = door.get("after")
    need = need if isinstance(need, list) else [need]
    down = bosses_down(rid, tm)
    if all(b in down for b in need):
        return None
    return door.get("sealed") or "That way isn't open yet."


# ---------------------------------------------------------------------- the Darkened wing
#: the sims' switch: a set of boss names to treat as Darkened, or None to ask the save
FORCE_DARK = None


def wing_of(boss):
    """(raid id, wing) for a boss that belongs to one of a raid's "wings" (raids.json: {wing: [bosses]}), or None."""
    for rid, r in raids().items():
        for wing, names in (r.get("wings") or {}).items():
            if boss in names:
                return rid, wing
    return None


def darkened(boss, tm=None):
    """THE WING LEFT UNTIL LAST (Kyle, 23 Dec 2026: "yes, order can matter"): once every other wing's bosses are down this
    week, the last wing's are Darkened. They hit harder, use their phase once more and drop one more item each."""
    if FORCE_DARK is not None:
        return boss in FORCE_DARK
    got = wing_of(boss)
    if got is None:
        return False
    rid, wing = got
    try:
        down = set(bosses_down(rid, tm))
    except Exception:                       # noqa: BLE001
        return False
    return all(b in down for w, names in raids()[rid]["wings"].items() if w != wing for b in names)


KEY_PREFIX = "raid_key_"


def key_raid(item):
    """The raid an item is the key to, or None."""
    iid = str(getattr(item, "item_id", "") or "")
    return iid[len(KEY_PREFIX):] if iid.startswith(KEY_PREFIX) and get(iid[len(KEY_PREFIX):]) else None


def use_key(item, tm=None):
    """Using an old bag key (from before the key went into the Collection): the account learns the raid's key, so it
    opens for every character, and this one has it open whatever happens. -> (used, message)."""
    rid = key_raid(item)
    r = get(rid) if rid else None
    if r is None:
        return False, "Nothing happens."
    if account_has_key(rid):
        return False, f"{r['name']} is already open to all your characters."
    unlock(rid, tm)
    try:
        from world.collection import grant
        if grant(collection_id(rid)):
            return True, f"{r['name']} is open to all your characters now."
    except Exception:                       # noqa: BLE001
        pass
    return True, f"{r['name']} is open to you now."


# ---------------------------------------------------------------------- inside
def on_enter(zm, tm=None):
    """Called when a map's spawns are laid out: in a raid, everything killed this week stays dead."""
    zone = getattr(zm.current_zone, "name", None) if zm is not None else None
    return apply_save(zone, getattr(zm.cave_spawns, "spawns", []) or [], tm)


def apply_save(zone, spawns, tm=None):
    """Mark the spawns of a raid's map that this character's week says are dead. -> how many."""
    rid = raid_of_zone(zone)
    if rid is None:
        return 0
    dead = killed_this_week(rid, tm)
    gone = 0
    for sp in list(spawns):
        if not hasattr(sp, "raid_origin"):
            sp.raid_origin = (sp.x, sp.y)
        if spawn_key(zone, sp) in dead:
            sp.defeated = True
            gone += 1
    return gone


def record_kill(zm, sp, tm=None, zone=None):
    """A raid fight won: what it was stays dead this week. A final boss's first kill gives the key. -> [lines].
    zone: the map it stood on, when that isn't the one we're on (a group mate's pull, coop/dungeon.py)."""
    zone = zone or (getattr(zm.current_zone, "name", None) if zm is not None else None)
    if raid_of_zone(zone) is None or sp is None:
        return []
    return record_key(zone, spawn_key(zone, sp), tm)


def record_key(zone, key, tm=None):
    """record_kill by the spawn's name in the save: a group mate's own game records a kill that way (coop/payout.py)."""
    rid = raid_of_zone(zone)
    if rid is None:
        return []
    tm = _tm(tm)
    s = save(rid, tm)
    if key not in s["killed"]:
        s["killed"].append(key)
    lines = []
    if key == f"boss|{final_boss(rid)}":
        tm.raid_first_kills = set(getattr(tm, "raid_first_kills", set()) or set()) | {rid}
        from world import raid_tiers
        raid_tiers.note_beaten(rid, raid_tiers.current(rid, None))
        # the account's key, every kill until the account has learned it (learning it is what opens the raid for
        # the alts, so a key nobody has learned yet must never be withheld)
        if not account_has_key(rid):
            item = make_key(rid)
            if item is not None:
                lines.append(("key", item))
        if _part_wanted(rid):
            lines.append(("part", part_of(rid)))
    return lines


def part_of(raid_id):
    """What this raid's last boss has on it that opens another one (raids.json "part"), as an item for the bags, or None. Kyle, 31 Dec 2026: "I want a lock on fallen bluffs. You get the items from the other 3 raids"."""
    p = (get(raid_id) or {}).get("part")
    if not p:
        return None
    from entities.loot_item import LootItem
    return LootItem(p["item"], p["name"], category="quest", rarity="epic", stack_limit=1, sell_price=0, icon_id=p.get("icon"), description=p["text"])


def _part_wanted(raid_id):
    """It's left every week until the raid it's for is open to this character, or it's already been handed in."""
    p = (get(raid_id) or {}).get("part")
    return bool(p) and not unlocked(p["for"])


def give_part(player, item):
    """It's never lost to a full bag. -> what's said, or "" if they've got one already."""
    if any(getattr(i, "item_id", None) == item.item_id for i in player.inventory):
        return ""
    player.inventory.append(item)
    from world.quest_manager import get_quest_manager
    get_quest_manager().refresh_gather_progress(player)
    return f"You take {item.name}. It's one of the three that Torvah Gloomwalker needs for the lift at the Fallen Bluff."


def make_key(raid_id):
    """The raid's key: the Collection item, learned from the bags for every character on the account."""
    try:
        from world.collection import make_item
        item = make_item(collection_id(raid_id))
        if item is not None:
            return item
    except Exception:                       # noqa: BLE001
        pass
    return make_bag_key(raid_id)


def make_bag_key(raid_id):
    """The old per-character bag key, kept so one already in somebody's bags still builds and still works."""
    r = get(raid_id) or {}
    try:
        from entities.loot_item import LootItem
        return LootItem(KEY_PREFIX + raid_id, r.get("key_name") or f"Key to {r.get('name', raid_id)}",
                        category="material", rarity="epic", stack_limit=1, sell_price=0,
                        icon_id=r.get("key_icon"),
                        description=r.get("key_text") or f"Use it to open {r.get('name', raid_id)} to you.")
    except Exception:                       # noqa: BLE001
        return None


def _loot_file(raid_id):
    """The raid's loot: its bosses' pools (read by entities/boss_loot like every other loot file), and its trash's
    own, under "_trash_epics" and "_material"."""
    r = get(raid_id) or {}
    path = r.get("loot")
    if not path:
        return {}
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def trash_drops(enemy, zone_name, rng=random):
    """A raid's trash enemy's own drops: now and then a trash-only epic, and the raid's material. -> [item]."""
    rid = raid_of_zone(zone_name)
    if rid is None or getattr(enemy, "is_boss", False) or getattr(enemy, "is_summoned", False):
        return []
    r = get(rid) or {}
    loot = _loot_file(rid)
    out = []
    epics = loot.get("_trash_epics") or []
    if epics and rng.random() < float(r.get("trash_epic_chance", 0.0)):
        from entities.boss_loot import _item_from_def
        from world.raid_tiers import of_zone, tier_def
        out.append(_item_from_def(tier_def(rng.choice(epics), of_zone(zone_name))))
    mat = loot.get("_material") or {}
    if mat.get("item_id") and rng.random() < float(r.get("material_chance", 0.0)):
        from entities.loot_item import LootItem
        out.append(LootItem(mat["item_id"], mat.get("name", mat["item_id"]), category="material",
                            rarity=mat.get("rarity", "rare"), description=mat.get("description", ""),
                            sell_price=int(mat.get("sell_price", 0)), icon_id=mat.get("icon_id")))
    return out


#: A RAID'S CRAFTING POOL (Kyle, 14 Dec 2026: "expand out raid crafting a lot. For all professions"): a boss's kill or
#: a trash enemy's now and then drops one of the raid's own patterns (world/recipe_finds.raid_pool), on top of a boss's
#: own named pattern
PATTERN_CHANCE_BOSS = 0.3
PATTERN_CHANCE_TRASH = 0.015


def roll_pattern(enemy, zone_name, rng=random):
    """The recipe id of a raid pattern this kill drops, or None."""
    rid = raid_of_zone(zone_name)
    if rid is None or getattr(enemy, "is_summoned", False):
        return None
    from world.recipe_finds import raid_pool
    pool = raid_pool(rid)
    if not pool:
        return None
    chance = PATTERN_CHANCE_BOSS if getattr(enemy, "is_boss", False) else PATTERN_CHANCE_TRASH
    return rng.choice(pool) if rng.random() < chance else None


def summary(raid_id, tm=None):
    """For the map and the way in: (bosses down, bosses in all, groups killed)."""
    r = get(raid_id) or {}
    killed = killed_this_week(raid_id, tm)
    return (len(bosses_down(raid_id, tm)), len(r.get("bosses") or []),
            sum(1 for k in killed if k.startswith("group|")))
