"""The player's town (claude/unmapped_town_design.md). The glue between the town and the rest of the game.

  * the deed letter at level 25 (deliver_deed, run beside the quest letters on the market clock);
  * the waystones: one beside the mailbox in each capital, and one in the town that takes you back (WAYSTONES,
    added to the ambient NPCs by world/ambient_npc_manager.py, the way the five's barrel is);
  * putting the town's map into the zone manager (install), which happens on load, on founding and whenever the
    land changes, because the town is built at runtime and never lives in the ready world.

Art: the town's own sheet (claude/town_art_prompts_round1.md, TB1) replaces the stand-ins in art() the moment its
pictures are in assets/buildings/.
"""
import os

from world.town.state import get_town, reset_town, WAYSTONE_AT          # noqa: F401
from world.town.town_map import TOWN_ZONE, to_map

#: level the deed comes at
DEED_LEVEL = 25

#: The capitals' waystones, beside each one's mailbox (picked 11 Dec 2026: walkable, clear of people and doors).
CAPITAL_WAYSTONES = {
    "Orgrimmar": (92, 52),
    "Undercity": (122, 135),
    "Aurelion": (138, 218),
    "Booty Bay": (26, 34),
}

#: What each waystone says if anything ever asks it to talk (pressing Space uses it instead). One line each.
WAYSTONE_LINES = {
    "Orgrimmar": "A standing stone beside the mailbox with a brass compass in its face. The orcs walk round it and don't ask.",
    "Undercity": "A standing stone by the post, warm in a city where nothing else is, its brass compass glowing.",
    "Aurelion": "A rough standing stone that looks out of place among the houses' fine stonework, a brass compass in its face.",
    "Booty Bay": "A standing stone by the mailbox with a brass compass in its face. Somebody's tried to pry the brass off it.",
    "home": "Your own waystone, its brass compass glowing warm. It knows the way back to wherever you came from.",
}

_STAND_IN = {
    "tb_waystone": "assets/tiles/cave_entrances/ent_side_mulgore_waystone_a.png",
    "tb_first_tent": "assets/buildings/dw_canvas_tent.png",
}


def art(sprite_id):
    """The town's own art if it's in, else the stand-in."""
    own = f"assets/buildings/{sprite_id}.png"
    return own if os.path.exists(own) else _STAND_IN.get(sprite_id, own)


def waystones():
    """The waystones as ambient-NPC records."""
    out = []
    for zone, (x, y) in CAPITAL_WAYSTONES.items():
        out.append({"npc_id": f"town_waystone_{zone.lower().replace(' ', '_')}", "name": "Waystone", "zone": zone,
                    "x": x, "y": y, "greeting": WAYSTONE_LINES[zone], "prop": art("tb_waystone"), "town_waystone": "capital",
                    "sprite_scale": 2.0})
    # your own waystone and Mabry beside it go wherever you move the stone, so they're made from the town as it
    # stands (home_npcs, added by world/town/townsfolk.people), not listed here once at startup
    return out


def home_npcs(state=None):
    """Your waystone, used from the ground in front of it (the stone you built is the picture), and Mabry beside it."""
    t = state or get_town()
    if not t.founded:
        return []
    wx, wy = t.waystone_at()
    hx, hy = to_map(wx, wy + 1)
    out = [{"npc_id": "town_waystone_home", "name": "Waystone", "zone": TOWN_ZONE, "x": hx, "y": hy,
            "greeting": WAYSTONE_LINES["home"], "town_waystone": "home", "invisible": True}]
    from world.town.intro import mabry
    out.append(mabry(t))                   # the first settler (world/town/intro.py)
    out += mailboxes(t)
    out += gates(t)
    from world.town.games import station          # tonight's festival game, if there is one (world/town/games.py)
    st = station(t)
    if st:
        out.append(st)
    from world.town.house import npcs as house_npcs     # your house's rooms (world/town/house.py)
    out += house_npcs(t)
    return out


def gates(state=None):
    """The Unmapped gate (world/unmapped): stand in front of it and press Space to start a run. The Unmapped Outpost
    likewise: its shop (world/unmapped/loadout.py)."""
    t = state or get_town()
    from world.town.works import status
    out = []
    for rec in t.placed:
        if rec["item"] not in ("unmapped_gate", "unmapped_outpost", "wall_of_runs") or status(rec) != "done":
            continue
        gx, gy = to_map(rec["x"], rec["y"] + 1)
        if rec["item"] == "unmapped_gate":
            out.append({"npc_id": f"town_unmapped_gate_{rec['uid']}", "name": "The Unmapped Gate", "zone": TOWN_ZONE,
                        "x": gx, "y": gy, "greeting": "The way into the Unmapped.", "unmapped_gate": True,
                        "invisible": True})
        elif rec["item"] == "wall_of_runs":
            out.append({"npc_id": f"town_wall_of_runs_{rec['uid']}", "name": "The Wall of Runs", "zone": TOWN_ZONE,
                        "x": gx, "y": gy, "greeting": "Your deepest runs, carved in stone.", "unmapped_wall": True,
                        "invisible": True})
        else:
            out.append({"npc_id": f"town_unmapped_outpost_{rec['uid']}", "name": "The Unmapped Outpost",
                        "zone": TOWN_ZONE, "x": gx, "y": gy, "greeting": "Blessings for the Unmapped.",
                        "unmapped_outpost": True, "invisible": True})
    return out


def mailboxes(state=None):
    """Your town's mailbox opens your mail, the same as a city's (world/mail.py): stand in front of a finished one and
    press Space. The mailbox you built is the picture, so the record itself isn't drawn."""
    t = state or get_town()
    from world.town.catalog import kind_of
    from world.town.works import status
    out = []
    for rec in t.placed:
        if kind_of(rec["item"]) != "mailbox" or status(rec) != "done":
            continue
        # from in front, the front corners or either side, not only the one tile straight in front (Kyle, 18 Dec 2026:
        # "mailbox DOES work in town, just finnicky as shit")
        for i, (dx, dy) in enumerate(((0, 1), (-1, 1), (1, 1), (-1, 0), (1, 0))):
            mx, my = to_map(rec["x"] + dx, rec["y"] + dy)
            out.append({"npc_id": f"town_mailbox_{rec['uid']}" + (f"_{i}" if i else ""), "name": "Mailbox",
                        "zone": TOWN_ZONE, "x": mx, "y": my, "greeting": "Your town's own mailbox.",
                        "is_mailbox": True, "invisible": True})
    return out


def install(zone_manager):
    """Build the town's map from its state and put it in the zone manager. Before founding there's no map."""
    town = get_town()
    if zone_manager is None:
        return None
    if not town.founded:
        zone_manager.zones.pop(TOWN_ZONE, None)
        return None
    from world.town.town_map import build
    from world.town.works import now
    tm = build(town, now())
    was_here = zone_manager.current_zone is not None and zone_manager.current_zone.name == TOWN_ZONE
    zone_manager.zones[TOWN_ZONE] = {"tilemap": tm}
    if was_here:
        zone_manager.current_zone = tm
    return tm


def arrival_tile():
    """Where you land: just in front of your waystone, wherever it stands."""
    x, y = to_map(*get_town().waystone_at())
    return x, y + 2


# ---------------------------------------------------------------------- the deed
DEED_SENDER = "T."
DEED_SUBJECT = "A deed, and a place to put it"
DEED_BODY = (
    "This deed is yours. It names a stretch of ground past the edge of every map you've seen, where the land is "
    "still being made. Nobody has a claim on it, and now you do.\n\n"
    "There's a waystone beside the mailbox in every great city. Put your hand on it and it'll take you there, and "
    "the one waiting on your land will bring you back.\n\n"
    "Build what you like. Bring whoever you like. The ground goes further than you'll think it does.")


def deliver_deed(clock, party, mail):
    """Post the deed once, the first time the hero is level 25 or more."""
    town = get_town()
    if town.deed or mail is None:
        return False
    who = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    if int(getattr(who, "level", 0) or 0) < DEED_LEVEL:
        return False
    # the deed carries the starter for the town's first quest (world/town/intro.py), like every mail starter
    from world.quest_mail import letter_for
    from world.town.intro import DEED_ROW
    mail.deliver(letter_for(dict(DEED_ROW, body=DEED_BODY), clock))
    town.deed = True
    return True


# ---------------------------------------------------------------------- time passing
def tick(zone_manager=None, wallet=None):
    """Pay for queued plans, finish buildings and clearing that are due (world/town/works.py). What happened is kept
    in the town's news until you next arrive; the map is rebuilt if anything changed. Never while you're visiting a
    friend's town (that's only a copy of theirs; yours catches up as soon as you're back, the clock being day based)."""
    from world.town.state import visiting
    if visiting() is not None:
        return []
    t = get_town()
    if not t.founded:
        return []
    from world.town import works
    said = works.tick(t, wallet)
    from world.town.rank import settle as _rank_up
    said += _rank_up(t)
    from world.unmapped.plots import settle as _plots
    said += _plots(t)
    from world.town.hosted import plan as _hosted
    _hosted(works.now(), t)                 # a settler due a party of their own takes a free evening
    from world.town.festival import schedule as _party
    party_news = _party(works.now(), t)
    if party_news:
        said.append(party_news)
    from world.town.raids import roll as _raid
    from world.town.halls import _in_town
    raid_news = _raid(works.now(), _in_town(), t)
    if raid_news:
        said.append(raid_news)
    from world.town.seasons import plan as _season
    season_news = _season(works.now(), t)
    if season_news:
        said.append(season_news)
    from world.town.visitors import news as _visitor
    came = _visitor(works.now(), t)
    if came:
        said.append(came)
    from world.town.guests import news as _guests
    looking = _guests(works.now(), t)
    if looking:
        said.append(looking)
    from world.town.townsfolk import tick as _folk
    said += _folk(works.now(), t)
    from world.town.trainers import news as _trainers
    said += _trainers(t)
    from world.town.roads import newly_earned as _meadows
    meadow_news = _meadows(t)
    if meadow_news:
        said.append(meadow_news)
    from world.town.visitors import envoy_pay as _envoy_pay
    _envoy_pay(works.now(), t)
    # rent, once a market day (world/town/rent.py)
    from world.town import rent as _rent
    w = wallet or works.live_wallet()
    if w is not None:
        _rent.collect(works.now(), w, getattr(w.hero, "level", 1))
        from world.town import production as _prod
        _prod.collect(works.now(), w)
    from world.town.intro import refresh_quests
    refresh_quests()
    from world.town.events import decor as _decor
    up = tuple(_decor(t))
    decor_changed = up != getattr(t, "_decor_up", ())
    t._decor_up = up
    if said or decor_changed:
        t.news = (list(getattr(t, "news", [])) + said)[-8:]
        if zone_manager is None:
            try:
                from world.market.market import _LIVE
                zone_manager = _LIVE.get("zone_manager")
            except Exception:          # noqa: BLE001
                zone_manager = None
        install(zone_manager)
    return said


def take_news():
    t = get_town()
    news, t.news = list(getattr(t, "news", [])), []
    return news
