"""Looking round a friend's town (co-op, claude/coop_design.md #17).

Kyle, 19 Dec 2026: friends get there from a capital's waystone while the owner is in the co-op game; a visitor can go
everywhere, their house included (look only); buying from the town's shops pays the owner's town a share; and the
owner's settlers say a friendly hello. "Same screens, same style": the visit is the owner's town drawn by the town's
own code (world/town/state.start_visit swaps in a copy of their town), so it looks exactly as it does for them.

What a visitor can't do there is anything that would change the town, which is only a copy: build (Z), furnish, use
the house's rooms, open the town's mail or its board, or go through its Unmapped gate. Each says so in a line
instead. Its festival games are open to you (Kyle, 20 Dec 2026: "no restrictions"): you're up against its townsfolk,
there's no prize, and your go counts towards your own bests (world/town/games.note_best, coop/festival.py).

The share: SHARE % of what a visitor pays at the town's own shops (its townsfolk and the travelling merchant) goes to
the owner, on the co-op ledger (coop/exchange.py send_cut), so it's never lost and never paid twice. The visitor pays
the normal price; the share isn't taken from them.
"""
import zlib

from world.town.state import visiting
from world.town.town_map import TOWN_ZONE

SHARE = 10                 # percent of a visitor's spending at the town's shops that goes to its owner


def is_town_zone(name):
    """The town's map or the inside of one of its buildings."""
    if not name:
        return False
    if name == TOWN_ZONE:
        return True
    from world.town.interiors import uid_of_zone
    return uid_of_zone(name) is not None


def owner():
    """Whose town you're standing in when you're visiting, else None."""
    v = visiting()
    return v["owner"] if v is not None else None


def presence_zone(zone, me):
    """The zone your friends are told you're in. Every town is "Frontier Claim" on its own machine, so a town's zones
    carry the owner's name: two friends each at home aren't shown in each other's town, and a visitor is shown in the
    town they're visiting."""
    if not is_town_zone(zone):
        return zone
    return f"{zone}@{owner() or me}"


def place_of(raw, my_town_owner):
    """A friend's zone as this game should compare it: a town's zone is only the same as yours when it's the same
    town. Untagged names (anything not a town) come back as they are."""
    if not raw or "@" not in str(raw):
        return raw
    zone, _, who = str(raw).rpartition("@")
    if not is_town_zone(zone):
        return raw
    return zone if my_town_owner and who.lower() == str(my_town_owner).lower() else raw


def where_label(raw, me):
    """Where a friend is, in words: "Marco's town" rather than the zone's inside name."""
    if not raw or "@" not in str(raw):
        return raw
    zone, _, who = str(raw).rpartition("@")
    if not is_town_zone(zone):
        return raw
    return "your town" if me and who.lower() == str(me).lower() else f"{who}'s town"


# ---------------------------------------------------------------------- sending a town
def pack(state):
    """A town as a short string for the co-op line (a big town's buildings and furniture are a lot of JSON)."""
    import base64
    import json
    raw = json.dumps(state.to_dict(), separators=(",", ":")).encode("utf-8")
    return base64.b64encode(zlib.compress(raw, 6)).decode("ascii")


def unpack(text):
    import base64
    import json
    return json.loads(zlib.decompress(base64.b64decode(text.encode("ascii"))).decode("utf-8"))


# ---------------------------------------------------------------------- what you can't do there
def refusal(npc):
    """Why a visitor can't use this here, or None. Only asked while visiting."""
    who = owner()
    if who is None or npc is None:
        return None
    if getattr(npc, "house_room", None):
        return f"This is {who}'s house. You can look round, but you'd better leave their things where they are."
    if getattr(npc, "unmapped_gate", False) or getattr(npc, "unmapped_outpost", False):
        return f"{who}'s gate only opens for {who}. Your own gate is the way into the Unmapped."
    if getattr(npc, "unmapped_wall", False):
        return f"{who}'s runs are carved here. Yours are on your own wall."
    if getattr(npc, "is_mailbox", False):
        return f"That's {who}'s mailbox. Any capital's mailbox will take your letters."
    from world.callboard import TOWN_BOARD
    if getattr(npc, "npc_id", None) == TOWN_BOARD:
        return f"The notices on {who}'s board are for the people who live here."
    return None


def can_build():
    """Building, clearing land and furnishing are for the owner (the copy you're in is thrown away when you leave)."""
    who = owner()
    return None if who is None else f"This is {who}'s town. Only {who} can build here."


# ---------------------------------------------------------------------- the owner's settlers
HELLOS = [
    "{name} gives you a warm nod. \"You're one of {owner}'s friends, aren't you? Make yourself at home, as long as "
    "you don't move the furniture.\"",
    "\"{owner} said you might come by. The inn's the best place to start if you're looking round.\"",
    "{name} gives you a smile. \"It's good to see a new face. {owner} keeps us busy, but we've always got time for a visitor.\"",
    "\"Welcome to {town}. If {owner} asks, I was working the whole time you were here.\"",
    "{name} looks you over and seems to approve. \"Any friend of {owner}'s is welcome. The shops are open if you need "
    "anything.\"",
]


def hello(rid, name, day=0):
    v = visiting()
    who = v["owner"] if v else "the owner"
    town = (v["state"].name if v else None) or "the town"
    line = HELLOS[(zlib.crc32(str(rid).encode("utf-8")) + int(day)) % len(HELLOS)]
    return line.format(name=name, owner=who, town=town)


_NONE = []
_SETTLERS = {"key": None, "out": _NONE}


def settler_npcs():
    """The owner's settlers where their day has them, as ambient-NPC records with their own art: a hello, and no talks,
    gifts or romance with somebody else's recruits. Asked every frame, so the same list comes back until the town's
    clock moves on a tenth of an hour (world/ambient_npc_manager keeps its NPCs while it does)."""
    v = visiting()
    if v is None:
        return _NONE
    t = v["state"]
    from world.town.settlers import location
    from world.town.works import now
    key = (id(t), round(now(), 1))
    if _SETTLERS["key"] == key:
        return _SETTLERS["out"]
    from world.bond_manager import get_bond_manager
    bm = get_bond_manager()
    day = int(now() // 24)
    out = []
    for rid in sorted(t.settlers):
        at = location(rid)
        if at is None:
            continue
        name = bm.name_of(rid)
        if not name or name == rid:
            name = str(rid).split("_")[0].title()
        out.append({"npc_id": f"visit_settler_{rid}", "name": name, "zone": at[0], "x": at[1], "y": at[2],
                    "facing": "down", "greeting": hello(rid, name, day), "art_dir": f"assets/npcs/recruits/{rid}",
                    "race": "human", "gender": "male"})
    _SETTLERS["key"], _SETTLERS["out"] = key, out
    return out


# ---------------------------------------------------------------------- the owner's share of the shops
def is_town_shop(vendor):
    """The town's own shops: its townsfolk at work and the travelling merchant on their week there."""
    if vendor is None or not is_town_zone(getattr(vendor, "zone", None)):
        return False
    return True


def shop_cut(vendor, copper, what=""):
    """A visitor just paid `copper` at one of the town's shops: the owner's share goes onto the co-op ledger. Returns
    the share (0 if there's none)."""
    v = visiting()
    if v is None or copper <= 0 or not is_town_shop(vendor):
        return 0
    cut = max(1, int(int(copper) * (SHARE / 100.0)))
    try:
        from coop.exchange import get_exchange
        get_exchange().send_cut(v["owner"], cut, str(getattr(vendor, "name", "") or "a shop"), str(what or ""))
    except Exception as exc:                # noqa: BLE001 - a purchase never fails over its share
        print(f"co-op town share: {exc}")
        return 0
    return cut


# ---------------------------------------------------------------------- arriving and leaving
def drop_town_zones(zone_manager):
    """Take the town's map and every built room out of the zone manager (they're rebuilt from whichever town is
    current the next time anyone goes in)."""
    from world.town.interiors import uid_of_zone
    zones = getattr(zone_manager, "zones", None)
    if not isinstance(zones, dict):
        return
    for name in [n for n in zones if n == TOWN_ZONE or uid_of_zone(n) is not None]:
        zones.pop(name, None)


def arrive(zone_manager, data, owner, pid, their_clock, back):
    """Stand in a friend's town: the copy goes in and its map is built. Returns the tile to land on."""
    from world.town.state import start_visit
    from world.town.works import now
    from world.town import install, arrival_tile
    mine = now() if visiting() is None else now() - visiting()["offset"]
    drop_town_zones(zone_manager)
    start_visit(data, owner, pid, offset=float(their_clock) - float(mine), back=back)
    tm = install(zone_manager)
    if tm is None:
        from world.town.state import end_visit
        end_visit()
        return None
    tm.visit_owner = owner
    return arrival_tile()


def leave(zone_manager):
    """The visit's over: the copy is thrown away and your own town is yours again. Returns where you came from
    ((zone, x, y) of the waystone you used), or None if you weren't visiting."""
    from world.town.state import end_visit
    v = end_visit()
    if v is None:
        return None
    drop_town_zones(zone_manager)             # your own town's map is built again the next time you go home
    return v.get("back")


def leave_if_away(zone_manager, zone_name):
    """Going anywhere that isn't the town or one of its buildings (a hearth, a teleport, the Unmapped with a group)
    ends a visit on the way."""
    if visiting() is not None and not is_town_zone(zone_name):
        leave(zone_manager)
