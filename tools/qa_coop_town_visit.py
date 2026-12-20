"""Visiting a friend's town (co-op #17: world/town/visit.py, coop/towns.py, the overworld's waystone).

Part one, real sockets on localhost, two sessions: asking for a friend's town brings back their town as it stands,
packed and unpacked whole; a friend with no town says so; a town zone is only "the same place" when it's the same
town (two friends each at home aren't in each other's town, a visitor is in the town they visit); the owner leaving
sends the visitor home; and the owner's share of a visitor's shopping goes over on the ledger, paid once however often
it's sent.

Part two, one real game: the capital's waystone offers your town and your friends' towns; picking a friend's puts you
in their town (their name, their biome, their buildings, their townsfolk and their settlers saying hello), and none of
your own town is touched; building, the house's rooms, the mailbox, the board and the Unmapped gate say why not; a
building's inside works; buying from the town's shop pays the owner a share; a save made there saves your own town and
puts you back where you set out; the waystone, the recall stone and the hearth all end the visit; and the frame time.
Screenshots in /tmp/shots.

Run: python tools/qa_coop_town_visit.py   (heavy for its second part: not alongside another game harness)
"""
import contextlib
import io
import os
import sys
import tempfile
import time
import types
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame  # noqa: E402

FAILS = []
SHOTS = Path("/tmp/shots")


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def friends_town():
    """Marco's town: on the coast, a bakery with a baker who keeps shop, an inn, cabins, and two settlers."""
    from world.town.state import TownState
    from world.town import townsfolk as F
    from world.town import settlers as S
    import world.town.rank as Rk
    t = TownState()
    t.deed = True
    t.name = "Saltmarsh Hollow"
    real_rank = Rk.rank
    Rk.rank = lambda s=None: 3
    try:
        t.start_day = 0
        t.found("coast")
        for cy in range(-2, 3):
            for cx in range(-2, 3):
                t.chunks.add((cx, cy))

        def put(item, x, y):
            r = {"uid": t._next_uid, "item": item, "x": x, "y": y, "rot": 0, "mirror": False}
            t._next_uid += 1
            t.placed.append(r)
            return r
        bakery = put("bakery", -8, 4)
        put("cabin", 6, 4)
        c2 = put("cabin", 12, 4)
        c3 = put("cabin", 18, 4)
        t.folk_day = -1
        F.tick(24.0 * 4 + 10, t)
        F.tick(24.0 * 5 + 1, t)
        rids = [r for r in S.lines() if Path(f"assets/npcs/recruits/{r}/down.png").exists()][:2]
        for rid, home in zip(rids, (c2, c3)):
            t.settlers[rid] = {"home": home["uid"], "since": 0.0, "met": True, "said": 0}
    finally:
        Rk.rank = real_rank
    return t, bakery, rids


def part_one():
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    import coop.exchange as EX
    EX.LEDGER_DIR = Path(tempfile.mkdtemp())
    from coop.session import Session, get_session, set_town_owner
    from coop.towns import Towns, get_towns
    from world.town import state as ST
    from world.town.visit import pack, unpack, presence_zone, place_of

    marco_town, _bakery, _rids = friends_town()
    big = pack(marco_town)
    print(f"     (a town with {len(marco_town.placed)} things placed packs to {len(big)} bytes)")
    check(unpack(big) == marco_town.to_dict(), "a town packs and unpacks whole")

    # this process is Marco, the owner: his own town is the global one
    ST.end_visit()
    own = ST.own_town()
    own.load_dict(marco_town.to_dict())

    co = get_session()
    co._name = "Marco"
    check(co.host(port=47671, bind="127.0.0.1") is None, "host starts")
    owner_towns = get_towns()
    ks = Session()
    ks._name = "Kyle"
    visitor = Towns(ks)
    ks.join("127.0.0.1:47671")

    def pump(secs=0.5, kzone="Orgrimmar", mzone="Frontier Claim@Marco"):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            co.tick(1 / 30, {"name": "Marco", "level": 30, "cls": "Shaman", "race": "orc", "gender": "male",
                             "variant": 1, "zone": mzone, "x": 300, "y": 300, "f": "down", "busy": None})
            ks.tick(1 / 30, {"name": "Kyle", "level": 30, "cls": "Druid", "race": "tauren", "gender": "male",
                             "variant": 1, "zone": kzone, "x": 50, "y": 50, "f": "down", "busy": None})
            owner_towns.tick()
            visitor.tick()
            time.sleep(0.005)

    pump(1.2)
    marco = next((p for p in ks.peers.values() if p.name == "Marco"), None)
    check(marco is not None, "the visitor sees the owner in the game")
    check([p.name for p in visitor.friends()] == ["Marco"], "the waystone would offer Marco's town")

    visitor.ask(marco.id)
    pump(0.8)
    r = visitor.ready
    check(r is not None and r["owner"] == "Marco" and r["data"]["name"] == "Saltmarsh Hollow"
          and r["data"]["biome"] == "coast" and len(r["data"]["placed"]) == len(marco_town.placed),
          "asking at the waystone brings back Marco's town as it stands")
    check(r is not None and isinstance(r["clock"], float), "it comes with the town's hour")
    visitor.ready = None

    # no town yet
    saved = own.to_dict()
    own.reset()
    visitor.ask(marco.id)
    pump(0.6)
    check(visitor.ready is None and visitor.note and "hasn't claimed any land" in visitor.note,
          f"a friend with no town says so ({visitor.note})")
    visitor.note = None
    own.load_dict(saved)

    # the same zone name, different towns
    set_town_owner("Kyle")
    check(presence_zone("Frontier Claim", "Kyle") == "Frontier Claim@Kyle", "your town's zone carries your name")
    check(place_of("Frontier Claim@Marco", "Kyle") != "Frontier Claim",
          "Marco at home isn't in Kyle's town")
    check(place_of("Frontier Claim@Marco", "Marco") == "Frontier Claim", "a visitor in Marco's town is there with him")
    check(place_of("Frontier Claim: inside 7@Marco", "Marco") == "Frontier Claim: inside 7",
          "inside a building too")
    check(place_of("Orgrimmar", "Kyle") == "Orgrimmar", "other zones are untouched")
    pump(0.5, mzone="Frontier Claim@Marco")
    check(marco.zone != "Frontier Claim" and marco.where == "Marco's town",
          f"on Kyle's panel Marco is in \"{marco.where}\", not Kyle's own town")
    set_town_owner("Marco")
    check(marco.zone == "Frontier Claim", "once Kyle's visiting Marco, they're in the same place")
    set_town_owner(None)

    # the share, on the ledger
    kex = EX.Exchange(ks)
    kex.sm = types.SimpleNamespace(player=types.SimpleNamespace(name="Kyle"), get_party=lambda: None)
    kex.me = "Kyle"
    kex._load()
    mex = EX.get_exchange()
    mparty = types.SimpleNamespace(copper=0)
    mparty.add_currency = lambda c: setattr(mparty, "copper", mparty.copper + c)
    mex.sm = types.SimpleNamespace(player=types.SimpleNamespace(name="Marco"), get_party=lambda: mparty)
    mex.me = "Marco"
    mex._load()
    news_before = len(own.news)
    cid = kex.send_cut("Marco", 123, "Bryn Ashworth", "4 x Fresh Bread")
    for _ in range(40):
        kex.tick()
        mex.tick()
        pump(0.05)
        if not kex.pending_for("Marco"):
            break
    check(mparty.copper == 123, f"the owner is paid the share ({mparty.copper}c)")
    check(not kex.pending_for("Marco"), "the share leaves the visitor's ledger once it's there")
    check(len(own.news) == news_before + 1 and "Kyle bought 4 x Fresh Bread" in own.news[-1],
          f"the town's news says who and what ({own.news[-1] if own.news else ''})")
    # the same share again (a resend after a lost answer) is taken once
    peer_k = next(p for p in co.peers.values() if p.name == "Kyle")
    mex._on_cut(peer_k, {"id": cid, "sender": "Kyle", "copper": 123, "shop": "x", "what": "y"})
    check(mparty.copper == 123, "a share sent twice is paid once")

    # the owner leaves: the visitor's sent home
    ST.start_visit(marco_town.to_dict(), "Marco", pid=marco.id)
    co.stop(quiet=True)
    pump(1.0)
    check(visitor.check_owner() == "Marco", "the owner leaving the game is noticed")
    ST.end_visit()
    ks.stop(quiet=True)
    own.reset()


def _draw(g, screen):
    """One finished frame, as the player sees it once a window has opened: the real loop clears every frame
    (main.py), and a panel eases in over FADE_TIME (core/game_state.py), so a shot waits that out."""
    if getattr(g, "_fade_from", None) is not None:
        time.sleep(g.FADE_TIME + 0.02)
    screen.fill((10, 12, 26))
    g.render(screen)


def part_two():
    from core.game_states import GameState
    import ui.screens.overworld_screen  # noqa: F401
    from core.game_state import GameStateManager
    from entities.character import Character
    from world.zone_keys import zone_key
    from world import town
    from world.town import state as ST
    from world.town.visit import arrive, is_town_zone, SHARE
    from world.market.market import market_of
    screen = pygame.display.get_surface()
    SHOTS.mkdir(exist_ok=True)


    marco_town, bakery, rids = friends_town()
    with contextlib.redirect_stdout(io.StringIO()):
        g = GameStateManager(screen)
        g.player = Character(name="Kyle", char_class="Druid", level=30)
        zm = g._live_zone_manager()
        org = next(n for n in zm.zones if zone_key(n) == "orgrimmar")
        zm.transition_to_zone(org, via_portal=False)
    g.current_state = GameState.OVERWORLD
    ow = g.states[GameState.OVERWORLD]
    party = g.get_party()
    party.add_currency(500000)

    # Kyle's own town: a forest town with a settler of his own
    from world.town import testing as TT
    with contextlib.redirect_stdout(io.StringIO()):
        TT.found("forest")
    mine = ST.own_town()
    mine.name = "Kyle's Rest"
    my_rid = next(r for r in __import__("world.town.settlers", fromlist=["lines"]).lines() if r not in rids)
    mine.settlers[my_rid] = {"home": 1, "since": 0.0, "met": True, "said": 0}
    before = mine.to_dict()

    # the waystone, with a friend in the game
    from coop.towns import get_towns
    from coop.session import Peer
    towns = get_towns()
    p = Peer("p9")
    p.name = "Marco"
    towns.co.peers["p9"] = p
    from world.ambient_npc_manager import get_ambient_npc_manager
    amb = get_ambient_npc_manager()
    stone = next((n for n in amb.get_npcs_in_zone(org) if getattr(n, "town_waystone", None) == "capital"), None)
    if stone is None:
        from world.ambient_npc_manager import AmbientNPC
        x, y = town.CAPITAL_WAYSTONES["Orgrimmar"]
        stone = AmbientNPC({"npc_id": "town_waystone_orgrimmar", "name": "Waystone", "zone": org, "x": x, "y": y,
                            "town_waystone": "capital"})
    ow._use_waystone(stone)
    check(ow.waystone_menu is stone, "a capital's waystone asks where to, with a friend in the game")
    _draw(g, screen)
    picks = [k for _r, k in ow.waystone_rects]
    check(picks == ["home", "p9", None], f"it offers your town, Marco's town and Stay ({picks})")
    pygame.image.save(screen, str(SHOTS / "visit_waystone_menu.png"))
    sent = []
    real_ask = towns.ask
    towns.ask = lambda pid: sent.append(pid) or True     # (no live line in this part: part one sends it for real)
    ow._waystone_pick("p9")
    check(sent == ["p9"] and ow.waystone_menu is None, "picking Marco's town asks his game for it")
    towns.ask = real_ask

    # Marco's town arrives (as coop/towns would hand it over), at the hour his town is at
    towns.check_owner = lambda: None               # Marco "stays" in the game for this part
    towns.asking = None
    towns.ready = {"pid": "p9", "owner": "Marco", "data": marco_town.to_dict(), "clock": 24.0 * 5 + 10}
    t0 = time.perf_counter()
    for _ in range(3):
        g.update(1 / 30)
    arrive_ms = (time.perf_counter() - t0) * 1000
    check(ST.visiting() is not None and zm.current_zone.name == town.TOWN_ZONE,
          f"you arrive in Marco's town ({arrive_ms:.0f} ms to build it)")
    check(town.get_town().name == "Saltmarsh Hollow" and town.get_town().biome == "coast",
          "it's Marco's town: his name, his coast")
    check(ST.own_town().to_dict() == before, "your own town isn't touched")
    from world.zone_levels import banner
    shown = banner(town.TOWN_ZONE)
    for _ in range(6):
        g.update(1 / 30)
        _draw(g, screen)
    pygame.image.save(screen, str(SHOTS / "visit_arrived.png"))
    check("Saltmarsh Hollow" in shown, f"the zone's banner reads Marco's town's name ({shown})")

    # who's there
    from world.recruit_manager import get_recruit_manager
    rm = get_recruit_manager()
    from world.town.interiors import zone_name as _room
    for rec in ST.get_town().placed:
        _room(rec["uid"])
    here = amb.get_npcs_in_zone(town.TOWN_ZONE) + sum(
        (amb.get_npcs_in_zone(_room(r["uid"])) for r in ST.get_town().placed), [])
    settler_ids = {n.npc_id for n in here if n.npc_id.startswith("visit_settler_")}
    from world.town.settlers import location
    placed = [r for r in rids if location(r) is not None]
    check(settler_ids == {f"visit_settler_{r}" for r in placed} and placed,
          f"Marco's settlers stand in his town ({sorted(settler_ids)})")
    s_npc = next((n for n in here if n.npc_id.startswith("visit_settler_")), None)
    check(s_npc is not None and s_npc.art_dir.endswith(s_npc.npc_id[len("visit_settler_"):])
          and "Marco" in s_npc.greeting and "\u2014" not in s_npc.greeting and " - " not in s_npc.greeting,
          f"each is drawn as the recruit they are and says hello ({s_npc.greeting if s_npc else ''})")
    my_rec = rm.recruits.get(my_rid)
    check(my_rec is None or rm.current_location(my_rec) is None,
          "your own settlers aren't put in Marco's town (or anywhere else) while you're there")
    other = [r for r in rids if r in rm.recruits]
    check(all(rm.current_location(rm.recruits[r]) is None or not is_town_zone(rm.current_location(rm.recruits[r])[0])
              for r in other), "your copies of Marco's settlers aren't placed in his town as recruits")

    # the friendly hello opens the game's own talk screen
    if s_npc is not None:
        zm.player_x, zm.player_y = s_npc.x, s_npc.y + 1
        g.state_manager = g
        g.transition_to(GameState.QUEST_DIALOG, current_quest_npc=s_npc)
        for _ in range(3):
            g.update(1 / 30)
            _draw(g, screen)
        pygame.image.save(screen, str(SHOTS / "visit_settler_hello.png"))
        check(g.current_state == GameState.QUEST_DIALOG, "talking to a settler opens the usual talk screen")
        g.transition_to(GameState.OVERWORLD)

    # what a visitor can't do
    note = []
    real_notify = ow._notify
    ow._notify = lambda text, *a, **k: note.append(text) or real_notify(text, *a, **k)
    ow.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_z, mod=0, unicode="z", scancode=0))
    check(getattr(ow, "build_mode", None) is None and note and "Only Marco can build here" in note[-1], f"Z says why not ({note[-1:]})")
    _draw(g, screen)
    pygame.image.save(screen, str(SHOTS / "visit_no_build.png"))
    from world.town.visit import refusal
    check(refusal(types.SimpleNamespace(town_game="race")) is None,
          "the festival games are open to a visitor (Kyle: no restrictions)")
    for attrs, want in (({"house_room": "bedroom"}, "Marco's house"), ({"is_mailbox": True}, "Marco's mailbox"),
                        ({"unmapped_gate": True}, "Your own gate"),
                        ({"npc_id": "town_board"}, "board")):
        fake = types.SimpleNamespace(**attrs)
        if attrs.get("npc_id") == "town_board":
            from world.callboard import TOWN_BOARD
            fake.npc_id = TOWN_BOARD
        why = refusal(fake)
        check(why and want in why, f"{list(attrs)[0]}: \"{why}\"")
    # the lines themselves follow the writing rules
    from world.town import visit as V
    words = list(V.HELLOS) + [refusal(types.SimpleNamespace(**a)) for a in
                              ({"house_room": 1}, {"is_mailbox": 1}, {"unmapped_gate": 1},
                               {"unmapped_wall": 1})] + [V.can_build()]
    import re
    bad = [w for w in words if "\u2014" in w or "\u2013" in w or " - " in w
           or any(len(x.split()) <= 2 for x in re.split(r"(?<=[.!?])\s+", w.replace('"', "")) if x.strip())]
    check(not bad, f"no dashes or one- or two-word sentences in the visit's lines {bad[:2]}")

    # inside a building
    from world.town import interiors as I
    from world.town.settlers import door
    from world.town.town_map import to_map
    dx, dy = to_map(*door(bakery))
    zm.player_x, zm.player_y = dx, dy
    went = ow._try_enter_building()
    for _ in range(4):
        g.update(1 / 30)
        _draw(g, screen)
    pygame.image.save(screen, str(SHOTS / "visit_inside_bakery.png"))
    check(went and getattr(zm.current_zone, "is_town_interior", False) and ST.visiting() is not None,
          "a building's inside works, and you're still visiting")

    # the shop: Marco's baker at work
    from world.vendor_manager import get_vendor_manager
    vm = get_vendor_manager() if callable(get_vendor_manager) else None
    shops = vm.get_vendors_in_zone(zm.current_zone.name) if vm else []
    check(bool(shops), f"Marco's baker keeps shop inside ({[v.name for v in shops]})")
    import coop.exchange as EX
    EX.LEDGER_DIR = Path(tempfile.mkdtemp())
    ex = EX.get_exchange()
    ex.me = "Kyle"
    ex._load()
    if shops:
        g.transition_to(GameState.VENDOR, current_vendor=shops[0])
        _draw(g, screen)
        vs = g.states.get(GameState.VENDOR)
        item = next((x for x in vs.vendor_inventory if not vs._is_gear(x)), None)
        vs.selected_vendor_item = item
        vs.buy_qty = 4
        purse = party.copper
        vs._buy_item()
        paid = purse - party.copper
        _draw(g, screen)
        pygame.image.save(screen, str(SHOTS / "visit_shop.png"))
        cuts = [o for o in ex.ledger["out"] if o.get("kind") == "cut"]
        check(paid > 0 and cuts and cuts[-1]["to"] == "Marco" and cuts[-1]["copper"] == max(1, paid * SHARE // 100),
              f"buying there pays {SHARE}% to Marco on the ledger (paid {paid}c, share "
              f"{cuts[-1]['copper'] if cuts else 0}c)")
        check(party.copper == purse - paid, "you pay the shelf price and no more")
        g.transition_to(GameState.OVERWORLD)

    # a save made in Marco's town
    from core.save_system import SaveSystem
    world_d = SaveSystem._world_state(zm)
    check(world_d is not None and world_d["town"] == ST.own_town().to_dict(),
          "a save made there saves your own town, not Marco's")
    check(world_d is not None and world_d["zone"] == org, f"and puts you back at the waystone you used ({world_d and world_d['zone']})")

    # frame time in Marco's town
    I_out = ow._try_leave_building()
    for _ in range(5):
        g.update(1 / 30)
        _draw(g, screen)
    times = []
    for _ in range(90):
        t1 = time.perf_counter()
        g.update(1 / 30)
        _draw(g, screen)
        times.append((time.perf_counter() - t1) * 1000)
    times.sort()
    print(f"     (frame in Marco's town: median {times[45]:.1f} ms, worst {times[-1]:.1f} ms)")
    check(I_out and times[45] < 40, "frames stay quick in a friend's town")

    # the waystone home
    from world.town import home_npcs
    hs = next(n for n in home_npcs() if n["npc_id"] == "town_waystone_home")
    from world.ambient_npc_manager import AmbientNPC
    ow._use_waystone(AmbientNPC(hs))
    check(ST.visiting() is None and zm.current_zone.name == org and town.TOWN_ZONE not in zm.zones,
          "Marco's waystone sends you back to Orgrimmar, and his town is put away")
    check(town.get_town() is ST.own_town() and town.get_town().name == "Kyle's Rest", "your own town is yours again")
    ow._waystone_chosen = True
    ow._use_waystone(stone)
    for _ in range(3):
        g.update(1 / 30)
        _draw(g, screen)
    check(zm.current_zone.name == town.TOWN_ZONE and town.get_town().biome == "forest",
          "your own waystone trip takes you to your own forest town")
    t0 = time.perf_counter()
    town.install(zm)
    print(f"     (building your own town's map, for comparison: {(time.perf_counter() - t0) * 1000:.0f} ms)")
    pygame.image.save(screen, str(SHOTS / "visit_back_home.png"))
    zm.transition_to_zone(org, *town.CAPITAL_WAYSTONES["Orgrimmar"], via_portal=False)

    # the hearth from a friend's town ends the visit
    ow._waystone_from = (org,) + town.CAPITAL_WAYSTONES["Orgrimmar"]
    at = arrive(zm, marco_town.to_dict(), "Marco", "p9", 24.0 * 5 + 10, ow._waystone_from)
    zm.transition_to_zone(town.TOWN_ZONE, *at, via_portal=False)
    check(ST.visiting() is not None, "(back in Marco's town)")
    zm.transition_to_zone(org, 60, 60, via_portal=False)
    check(ST.visiting() is None and town.TOWN_ZONE not in zm.zones, "going anywhere else (a hearth) ends the visit")

    # the recall stone from a friend's town goes home
    t0 = time.perf_counter()
    at = arrive(zm, marco_town.to_dict(), "Marco", "p9", 24.0 * 5 + 10, ow._waystone_from)
    zm.transition_to_zone(town.TOWN_ZONE, *at, via_portal=False)
    print(f"     (Marco's town a second time: {(time.perf_counter() - t0) * 1000:.0f} ms)")
    from world.travel_manager import get_travel_manager
    get_travel_manager().town_steps_left = 0
    check(get_travel_manager().town_recall_block_reason(town.TOWN_ZONE) is None,
          "the recall stone works in a friend's town")
    ow._use_town_recall()
    for _ in range(3):
        g.update(1 / 30)
    check(ST.visiting() is None and zm.current_zone.name == town.TOWN_ZONE and town.get_town().biome == "forest"
          and ST.own_town().return_to[0] == org, "and takes you to your own town; its waystone goes back to Orgrimmar")

    # Marco leaves while you're in his town
    at = arrive(zm, marco_town.to_dict(), "Marco", "p9", 24.0 * 5 + 10, (org,) + town.CAPITAL_WAYSTONES["Orgrimmar"])
    zm.transition_to_zone(town.TOWN_ZONE, *at, via_portal=False)
    del towns.check_owner
    towns.co.peers.pop("p9", None)
    g.update(1 / 30)
    _draw(g, screen)
    pygame.image.save(screen, str(SHOTS / "visit_owner_left.png"))
    check(ST.visiting() is None and zm.current_zone.name == org, "Marco leaving the game sends you back")


def main():
    pygame.init()
    pygame.display.set_mode((1280, 720))
    part_one()
    part_two()
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
