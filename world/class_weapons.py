"""CLASS WEAPONS: one for each class, earned by a chain of quests of its own, and it changes.

Kyle, 29 Dec 2026: "Quests that give class specific gear or changing weapons....", "Make them fun and unique to our game", and "100% we want class weapons upgradable! So
they don't fall off".

HOW IT GOES
  It starts with a drop. At 60, the last boss of a heroic dungeon or any boss of a raid may leave you something that isn't finished (roll_start). It's never more than
      TRIES kills away. Right-click it, and the chain begins. Everything about each class is in data/items/class_weapons.json (tools/build_class_weapons.py).
  It's a PARTY's quest from the start to the end, all over the world, and it's one story. The last fight has a rule that's about what the class is for
      (combat/encounters/trials.py), and everybody helps with it.
  The weapon has a FORM for each way that the class fights. You turn it from one into another whenever you aren't fighting, and each form keeps its own enchantment and gems.
  ANYBODY YOU'VE GOT can have one. A chain opens for you or for a recruit, at 60. After that another of the same can be made
      for raid material (another), for the second druid.
  It has RANKS. A clear opens the next one, and what the raids leave behind pays for it. All of its forms go up together.

An item knows what it is by item.class_weapon = {"id": class key, "form": form key, "rank": 1.., "kept": {form: its enchantment, gems and attachment}}.
"""
import copy
import json
import random
from functools import lru_cache
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "items" / "class_weapons.json"

#: (item level, the clear that opens it (world/storied.has_done), what that is in words, how much raid material). It keeps pace with the last boss of the last raid at each
#: difficulty. T2's raids carry it on: a new tier is new rows here and the same rows in the builder (RANKS), and everything that's been earned can take them.
RANKS = [
    (78, None, "", 0),
    (81, "uncharted", "Clear a raid on Uncharted", 6),
    (84, "untamed", "Clear a raid on Untamed", 9),
    (87, "unbound", "Clear a raid on Unbound", 12),
    # tier 2's raids (30 Dec 2026): the same four clears, over again, in Thunvald
    (90, "t2_normal", "Clear a raid in Thunvald", 12),
    (93, "t2_uncharted", "Clear a raid in Thunvald on Uncharted", 15),
    (96, "t2_untamed", "Clear a raid in Thunvald on Untamed", 18),
    (99, "t2_unbound", "Clear a raid in Thunvald on Unbound", 21),
]
#: what the raids leave behind. Any of them will do, and in any mix
#: how many of them are tier 1's
TIER_ONE = 4
PAYS = ("zero_glass", "stormtide_pearl", "storm_forged_ingot", "eclipse_ember", "cooled_iron_band", "unforged_link", "drowned_iron", "crown_gold")
#: one in this many, for the last boss of a heroic and for a raid's bosses, and the most that anybody has to kill
HEROIC_ODDS, RAID_ODDS, TRIES = 5, 3, 6
_KEEP = ("enchant_id", "sockets", "socket_bonus", "attachment")


@lru_cache(maxsize=1)
def everything():
    try:
        return json.loads(PATH.read_text(encoding="utf-8"))["classes"]
    except (OSError, ValueError, KeyError):
        return {}


def key_of(char_class):
    return str(char_class or "").lower().replace(" ", "_")


def for_class(char_class):
    return everything().get(key_of(char_class))


def of(item):
    """The class weapon's own record, or None."""
    c = getattr(item, "class_weapon", None)
    return c if c and c.get("id") in everything() else None


def why_not_wear(character, item):
    c = of(item)
    if c and key_of(getattr(character, "char_class", None)) != c["id"]:
        who = everything()[c["id"]]["class"]
        return f"Only a {who} can use this" if who[0] not in "AEIOU" else f"Only an {who} can use this"
    return ""


# ------------------------------------------------------------------------------------------------ making one
def make(cid, form=None, rank=1):
    from entities.boss_loot import _item_from_def
    row = everything().get(cid)
    if row is None:
        return None
    form = form or row["forms"][0]["key"]
    f = next((x for x in row["forms"] if x["key"] == form), None)
    if f is None:
        return None
    rank = max(1, min(rank, len(RANKS)))
    item = _item_from_def(copy.deepcopy(f["ranks"][rank - 1]))
    item.item_id = f"class_weapon_{cid}"
    item.class_weapon = {"id": cid, "form": form, "rank": rank, "kept": {}}
    item.waymark_bound = True                               # it's yours: never sold on the auction house, never traded
    return item


def forms(item):
    c = of(item)
    return everything()[c["id"]]["forms"] if c else []


def _become(item, form, rank):
    """The same item, in another form or at another rank, with what's been put into that form still in it."""
    c = of(item)
    kept = dict(c.get("kept") or {})
    kept[c["form"]] = {k: copy.deepcopy(getattr(item, k, None)) for k in _KEEP}
    new = make(c["id"], form, rank)
    item.__dict__.update({k: v for k, v in new.__dict__.items()})
    mine = kept.get(form) or {}
    for k in ("enchant_id", "attachment"):
        if mine.get(k):
            setattr(item, k, mine[k])
    for i, s in enumerate(mine.get("sockets") or []):
        if i < len(item.sockets or []) and isinstance(s, dict) and s.get("gem"):
            item.sockets[i] = s
    item.class_weapon["kept"] = kept
    return item


def _worn_in(character, item):
    return next((s for s, i in character.equipment.slots.items() if i is item), None)


def turn(character, item, form, bag=None):
    """Turn it into another of its forms, wherever it is. -> (ok, words). If it's in your hands and the new form wants both of them, what's in the other goes in the bag."""
    c = of(item)
    if c is None or form == c["form"] or not any(f["key"] == form for f in forms(item)):
        return False, "It's already that."
    worn, bag = _worn_in(character, item), bag or character
    new = make(c["id"], form, c["rank"])
    place = lambda slot: slot if slot in ("ranged", "off_hand") else "hands"         # noqa: E731
    was = "ranged" if worn == "ranged" else place(item.slot)
    # from the hands to the shooting slot or a shield's arm, or back (or a second blade that's turning into a two-hander): it comes off, changes, and goes on again
    if worn and (was != place(new.slot) or worn == "off_hand" and character.equipment._is_two_handed(new)):
        if len(bag.inventory) + 2 >= bag.inventory_capacity:
            return False, "Make some room in your bags first."
        character.equipment.slots[worn] = None
        _become(item, form, c["rank"])
        character.inventory.append(item)
        if not character.equip_item(item):
            character._recalculate_derived_stats()
            if bag is not character:
                character.inventory.remove(item)
                bag.inventory.append(item)
            return True, f"It's {item.name} now, and it's in your bags."
        if bag is not character:                               # and whatever was there before goes in the bags that the screen's showing
            for old in [i for i in character.inventory if getattr(i, "is_gear", True)]:
                character.inventory.remove(old)
                bag.inventory.append(old)
        empty = new.slot == "off_hand" and character.equipment.get_equipped("main_hand") is None
        return True, f"It's {item.name} now." + (" You'll want a weapon for your other hand." if empty else "")
    off = character.equipment.get_equipped("off_hand")
    if worn == "main_hand" and off is not None and character.equipment._is_two_handed(new) \
            and not character.unequip_item("off_hand", into=bag):
        return False, "Make some room in your bags first, for what's in your other hand."
    _become(item, form, c["rank"])
    if worn:
        character._recalculate_derived_stats()
    return True, f"It's {item.name} now."


def mend(character):
    """A form that's been made into something else since the save (the Last Word was a sword before 31 Dec 2026) is what it is now, and if it's in the wrong hand it goes in the bags."""
    for item in [i for i in list(character.inventory) + list(character.equipment.slots.values()) if i is not None and of(i)]:
        c = of(item)
        f = next((x["ranks"][0] for x in forms(item) if x["key"] == c["form"]), None)
        if f is None or f["weapon_type"] == item.weapon_type:
            continue
        worn = _worn_in(character, item)
        _become(item, c["form"], c["rank"])
        if worn and worn != item.slot:
            character.equipment.slots[worn] = None
            character.inventory.append(item)


# ------------------------------------------------------------------------------------------------ making it stronger
def ranks():
    """The ranks that there are to be had. Tier 2's stay out of sight until Thunvald's open (world/zone_gates.py)."""
    from world.zone_gates import sealed
    return RANKS[:TIER_ONE] if sealed("Skarhavn") else RANKS


def paid(player):
    return sum(int(player.get_material_quantity(m) or 0) for m in PAYS)


def next_rank(player, item):
    """What the next rank asks for: {rank, item_level, needs, met, cost, have}, or None when there's no more."""
    c = of(item)
    if c is None or c["rank"] >= len(ranks()):
        return None
    from world.storied import has_done
    il, deed, words, cost = RANKS[c["rank"]]
    return dict(rank=c["rank"] + 1, item_level=il, needs=words, met=has_done(player, deed), cost=cost, have=paid(player))


def strengthen(player, item, wearer=None):
    """-> (ok, words). It stays where it is, and in the form that it's in."""
    ask = next_rank(player, item)
    if ask is None:
        return False, "It's as strong as it gets, for now."
    if not ask["met"]:
        return False, f"{ask['needs']} first."
    if ask["have"] < ask["cost"]:
        return False, f"That takes {ask['cost']} raid materials, and you have {ask['have']}."
    _pay(player, ask["cost"])
    c = of(item)
    _become(item, c["form"], ask["rank"])
    who = wearer or player
    if _worn_in(who, item):
        who._recalculate_derived_stats()
    return True, f"{item.name} is item level {item.item_level} now."


# ------------------------------------------------------------------------------------------------ another one
#: what a second one costs, in raid material. Kyle, 29 Dec 2026: "we need the option to get more than one class weapon. If I main a druid and have a druid recruit...."
ANOTHER = 8


def another(player, item):
    """Have a second one made, once this one's been earned, for somebody else of the same class. It starts at the first rank. -> (ok, words)"""
    c = of(item)
    if c is None:
        return False, "There's nothing to copy."
    if paid(player) < ANOTHER:
        return False, f"That takes {ANOTHER} raid materials, and you have {paid(player)}."
    if len(player.inventory) >= player.inventory_capacity:
        return False, "Make some room in your bags first."
    _pay(player, ANOTHER)
    new = make(c["id"], c["form"], 1)
    player.inventory.append(new)
    return True, f"There's another {new.name} in your bags."


def _pay(player, left):
    for m in PAYS:
        n = min(left, int(player.get_material_quantity(m) or 0))
        if n:
            player.consume_material(m, n)
            left -= n


# ------------------------------------------------------------------------------------------------ how it starts
def _party():
    from world import player_difficulty
    return player_difficulty._PARTY


def everybody(party=None, bench=True):
    """You, and whoever's with you."""
    party = party or _party()
    if party is None:
        return []
    home = getattr(party, "_trial_home", None) or getattr(party, "_coop_home", None) or party.members
    out = [party.player] + [m for m in home if m is not party.player] + (list(party.bench) if bench else [])
    return [m for m in out if m is not None and not getattr(m, "_trial_guest", False) and not getattr(m, "_coop_owner", None) and not getattr(m, "finder_guest", None)
            and getattr(m, "recruit_id", None) != "asher"]


def whose(for_class, party=None):
    """Who a class's chain is for: you, if it's your class, or else the first one of yours that it is. They've to be 60."""
    want = key_of(for_class)
    return next((m for m in everybody(party) if key_of(m.char_class) == want and m.level >= 60), None)


def _started(row, player):
    """Whether the chain has begun, or you're carrying what starts it."""
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    q = get_quest_manager().quests.get(row["first"])
    if q is None or q.status != QuestStatus.NOT_STARTED:
        return True
    return any(getattr(i, "item_id", None) == row["start"]["item_id"] for i in player.inventory)


def roll_start(player, boss, heroic, party=None):
    """A boss is down. -> the drop (data/creatures/quest_drops.json's shape) if it left what starts a chain for you or for somebody who's in the fight with you, or None.
    Yours comes first, and after that it's whichever of theirs hasn't begun."""
    if getattr(player, "level", 1) < 60:
        return None
    rows = [r for r in (for_class(m.char_class) for m in ([player] + [m for m in everybody(party, bench=False) if m is not player]) if m.level >= 60) if r]
    row = next((r for r in rows if not _started(r, player)), None)
    if row is None:
        return None
    from world import atlas
    raid = any(boss in r["bosses"] for r in atlas.raid_runs())
    if not raid:
        if not heroic:
            return None
        name = atlas.run_of_boss(boss)
        run = next((r for r in atlas.catalogue() if r["run"] == name), None)
        order = atlas.bosses_for(run, "heroic") if run else None
        if not order or boss != order[-1]:
            return None
    player.class_weapon_tries = int(getattr(player, "class_weapon_tries", 0) or 0) + 1
    if player.class_weapon_tries < TRIES and random.randrange(RAID_ODDS if raid else HEROIC_ODDS):
        return None
    player.class_weapon_tries = 0
    s = row["start"]
    return dict(item_id=s["item_id"], name=s["name"], description=s["description"], icon_id=s["icon"], category="quest", amount=1, rarity="epic", starts_quest_id=row["first"])


def may_take(quest):
    """Whether there's anybody here that a class's own quest is for."""
    want = getattr(quest, "for_class", None)
    return not want or whose(want) is not None
