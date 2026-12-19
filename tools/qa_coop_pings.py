"""Co-op map pings and friends on the maps (coop/pings.py, ui/coop_maps.py, the map screen and world map).

Real sockets on localhost. Checks: a ping reaches everyone, the host included, with a chat line; your own shows at
once; one a second from you; the host drops a flood; bad pings are ignored; pings fade out; right-click on the zone
map pings the tile under the mouse, and on the world map the zone and tile under it; out of co-op a ping says why;
the drawing code runs for the zone map, the world map, and on the ground both on and off screen.

Run: python tools/qa_coop_pings.py
"""
import os
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame  # noqa: E402

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def pump(sessions, secs=0.6):
    end = time.monotonic() + secs
    while time.monotonic() < end:
        for s in sessions:
            s.tick(1 / 30, {"name": s._name, "level": 20, "cls": "Mage", "race": "human", "gender": "male",
                            "variant": 1, "zone": "Durotar", "x": 50, "y": 40, "f": "down", "busy": None})
        time.sleep(0.01)


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    import coop.pings as P
    import coop.session as CS

    out = CS.Session()
    check(P.Pings(out).ping("Durotar", 5, 5) and "co-op" in P.Pings(out).ping("Durotar", 5, 5),
          "out of co-op, a ping says why")

    host = CS.get_session()
    host._name = "Kyle"
    check(host.host(port=47451, bind="127.0.0.1") is None, "host starts")
    hp = P.get_pings()
    a, b = CS.Session(), CS.Session()
    a._name, b._name = "Marco", "Jess"
    ap, bp = P.Pings(a), P.Pings(b)
    a.join("127.0.0.1:47451")
    b.join("127.0.0.1:47451")
    pump([host, a, b], 1.2)

    check(ap.ping("Durotar", 66, 112) is None, "a friend pings")
    check([(n, z, x, y) for _g, n, z, x, y, m in ap.current() if m] == [("Marco", "Durotar", 66, 112)],
          "your own ping shows at once")
    pump([host, a, b], 0.6)
    got = [(n, z, x, y) for _g, n, z, x, y, _m in hp.current()]
    check(("Marco", "Durotar", 66, 112) in got, "the host sees it")
    check(("Marco", "Durotar", 66, 112) in [(n, z, x, y) for _g, n, z, x, y, _m in bp.current()],
          "another friend sees it")
    check("Marco pinged Durotar." in [t for _w, _n, t, k in host.chat if k == "system"], "a chat line says who pinged")
    before = len(ap.live)
    ap.ping("Durotar", 1, 1)
    check(len(ap.live) == before, "one ping a second from you")

    # a flood: someone's game sending pings as fast as it can is cut off at the host
    for i in range(12):
        a.send_all({"t": "mping", "zone": "Durotar", "x": i, "y": i})
    pump([host, a, b], 0.8)
    flood = [x for _g, n, z, x, y, _m in bp.current() if n == "Marco" and x < 12]
    check(0 < len(flood) <= CS.PING_BURST, f"the host passes at most {CS.PING_BURST} pings in a burst")
    n_live = len(hp.live)
    hp._on_ping(a.peer_named("Kyle") or next(iter(host.peers.values())), {"zone": "", "x": 1, "y": 1})
    hp._on_ping(next(iter(host.peers.values())), {"zone": "Durotar", "x": "a", "y": 1})
    hp._on_ping(next(iter(host.peers.values())), {"zone": "Durotar", "x": 99999, "y": 1})
    check(len(hp.live) == n_live, "pings with no zone, bad numbers or off the map are ignored")
    hp.live = [(time.monotonic() - P.LASTS - 1, "Old", "Durotar", 1, 1, False)] + hp.live
    check(all(n != "Old" for _g, n, *_r in hp.current()), "pings fade out")

    # --- the map screen: right-click on the zone map, then on the world map
    import contextlib
    import io

    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    from world.zone_keys import zone_key
    with contextlib.redirect_stdout(io.StringIO()):
        sm = GameStateManager(screen)
        sm.player = Character(name="Kyle", char_class="Warrior", level=30)
        zm = sm._live_zone_manager()
        name = next(n for n in zm.zones if zone_key(n) == "durotar")
        zm.transition_to_zone(name, via_portal=False)
    zm.player_x, zm.player_y = 60, 120
    sm.current_state = GameState.MAP
    sm.render(screen)
    ms = sm.states[GameState.MAP]
    tilemap, rect = ms._ping_area
    hp._last = 0
    spot = (rect.x + rect.w // 4, rect.y + rect.h // 2)
    ms.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=3, pos=spot))
    mine = [(z, x, y) for _g, _n, z, x, y, m in hp.current() if m]
    want = (name, int(rect.w // 4 / rect.w * tilemap.width), int(rect.h // 2 / rect.h * tilemap.height))
    check(mine and mine[-1] == want, "right-click on the zone map pings that tile")
    pump([host, a, b], 0.6)
    check(any(n == "Kyle" and (z, x, y) == want for _g, n, z, x, y, _m in ap.current()), "and friends get it")
    sm.render(screen)                                      # draws friends and pings on the zone map
    ms.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_TAB, mod=0, unicode="", scancode=0))
    sm.render(screen)
    wv = ms._world()
    cid = wv.continent
    from ui.coop_maps import world_tile_at
    rects = wv._zone_rects(cid)
    target = next(r for n, r, _b, u in rects if n == name and u is None)
    hit = world_tile_at(wv, cid, rects, target.center)
    check(hit is not None and hit[0] == name, "the world map knows which zone is under the mouse")
    hp._last = 0
    ms.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=3, pos=target.center))
    check(any(m and z == name for _g, _n, z, x, y, m in hp.current()), "right-click on the world map pings")
    sm.render(screen)                                      # draws friends and pings on the world map

    # --- on the ground: one ping on screen, one far off (the edge arrow)
    from ui import coop_maps

    class _Cam:
        def world_to_screen(self, x, y, ts):
            return (x - 47) * ts, (y - 110) * ts
    hp.live = [(time.monotonic(), "Marco", name, 60, 120, False), (time.monotonic(), "Jess", name, 2, 2, False)]
    try:
        coop_maps.draw_ground(screen, sm.states[GameState.OVERWORLD].renderer, _Cam(), pygame.Rect(20, 20, 800, 600),
                              32, name)
        ok = True
    except Exception as exc:                               # noqa: BLE001
        print(exc)
        ok = False
    check(ok, "pings draw on the ground, on screen and as an edge arrow")
    for s in (a, b, host):
        s.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
