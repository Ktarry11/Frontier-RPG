"""Co-op friends (coop/friends.py, ui/coop_panel.py, ui/coop_trade.FriendMenu).

Real sockets on localhost. Checks: add, remove and keep across a restart; a host's address is remembered when you
join their game and given to them when they're (or become) a friend; the online alert (a chat line and a toast)
for a friend and none for anyone else; the host's name on the joiner's side; the Co-op window's Add friend, Remove,
add-by-hand and one-click Join; the friend menu's Add friend / Remove friend. Nothing is written to data/saves.

Run: python tools/qa_coop_friends.py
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


def pump(sessions, secs=0.6, looks=None):
    end = time.monotonic() + secs
    while time.monotonic() < end:
        for s in sessions:
            me = (looks or {}).get(id(s))
            s.tick(1 / 30, me)
        time.sleep(0.01)


def look(name, lvl=20):
    return {"name": name, "level": lvl, "cls": "Mage", "race": "human", "gender": "male", "variant": 1,
            "zone": "Orgrimmar", "x": 50, "y": 40, "f": "down", "busy": None}


def main():
    pygame.init()
    pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    import coop.session as CS
    tmp = Path(tempfile.mkdtemp())
    FR.PATH = tmp / "friends.json"

    # --- the list itself
    fr = FR.Friends(tmp / "a.json")
    check(fr.add("Marco") and fr.is_friend("marco"), "add a friend, case-insensitive")
    check(not fr.add("   "), "a blank name isn't added")
    fr.note_host("Dani", "100.88.12.4")
    fr.add("Dani")
    check(fr.friends["dani"]["address"] == "100.88.12.4", "adding someone whose game you've joined keeps the address")
    fr.note_host("Marco", "100.70.1.2")
    check(fr.friends["marco"]["address"] == "100.70.1.2", "joining a friend's game updates their address")
    again = FR.Friends(tmp / "a.json")
    check(again.is_friend("Marco") and again.hosts.get("dani") == "100.88.12.4", "friends and hosts survive a restart")
    again.remove("MARCO")
    check(not FR.Friends(tmp / "a.json").is_friend("Marco"), "remove sticks")
    check(FR.ago(0) == "never" and FR.ago(time.time() - 7200) == "2 hours ago", "last-seen wording")

    # --- online alert over real sockets: Kyle hosts, Marco (a friend) and Jess (not) join
    host = CS.get_session()
    friends = FR.get_friends()
    friends.add("Marco")
    check(host.host(port=47411, bind="127.0.0.1") is None, "host starts")
    marco, jess = CS.Session(), CS.Session()
    marco._name, jess._name = "Marco", "Jess"
    marco.join("127.0.0.1:47411")
    jess.join("127.0.0.1:47411")
    looks = {id(host): look("Kyle", 30), id(marco): look("Marco"), id(jess): look("Jess")}
    pump([host, marco, jess], 1.5, looks)
    texts = [t for _w, _n, t, k in host.chat if k == "system"]
    check("Your friend Marco is online." in texts, "a friend joining posts the online line")
    check(not any("Jess is online" in t for t in texts), "no alert for someone who isn't a friend")
    check([t for t, _c in host.toasts] == ["Marco is online"], "one toast, for the friend")
    check(marco.host_name == "Kyle", "the joiner knows the host's name")
    check(friends.friends["marco"]["seen"] > 0, "the friend's last-seen is stamped")

    # --- the Co-op window
    import ui.coop_panel as CP
    from ui.coop_panel import CoopPanel
    CP.REMEMBER = tmp / "coop.json"
    from ui.renderer import Renderer
    screen = pygame.display.get_surface()
    panel = CoopPanel(Renderer())
    panel.render(screen)

    def click(action, arg=None):
        for rect, a, g in panel.hits:
            if a == action and (arg is None or g == arg):
                panel.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=rect.center))
                panel.render(screen)
                return True
        return False

    check(click("befriend", "Jess") and friends.is_friend("Jess"), "Add friend from the players list")
    check(not any(a == "befriend" for _r, a, _g in panel.hits), "everyone listed is now marked a friend")
    check(click("tab", "friends"), "Friends tab opens")
    listed = [g for _r, a, g in panel.hits if a == "unfriend"]
    check(sorted(listed) == ["Jess", "Marco"], "the Friends tab lists both, with Remove")
    check(not any(a == "join" for _r, a, _g in panel.hits), "no Join buttons while you're already in co-op")
    check(click("unfriend", "Jess") and not friends.is_friend("Jess"), "Remove from the Friends tab")
    panel.add_name.set("Sasha")
    panel.add_addr.set("100.64.9.21")
    check(click("add") and friends.friends["sasha"]["address"] == "100.64.9.21", "add a friend by hand with an address")

    # --- the friend menu
    from ui.coop_trade import FriendMenu
    from coop.exchange import get_exchange
    p = host.peer_named("Jess")
    menu = FriendMenu(p, (300, 300))
    said = menu.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=menu.friend.rect.center),
                             get_exchange())
    check(friends.is_friend("Jess") and "on your friends list" in said, "friend menu adds")
    menu = FriendMenu(p, (300, 300))
    check(menu.friend.label == "Remove friend", "friend menu offers Remove for a friend")
    menu.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=menu.friend.rect.center),
                      get_exchange())
    check(not friends.is_friend("Jess"), "friend menu removes")

    # --- one-click join: Kyle leaves, Sasha hosts, Kyle clicks Join on her row
    for s in (marco, jess):
        s.stop(quiet=True)
    host.stop(quiet=True)
    sasha = CS.Session()
    sasha._name = "Sasha"
    check(sasha.host(port=47412, bind="127.0.0.1") is None, "a friend hosts")
    friends.friends["sasha"]["address"] = "127.0.0.1:47412"
    panel.tab = "friends"
    panel.render(screen)
    check(click("join", "127.0.0.1:47412"), "Join button on a hosting friend's row")
    looks = {id(host): look("Kyle", 30), id(sasha): look("Sasha")}
    pump([host, sasha], 1.5, looks)
    check(host.connected and host.host_name == "Sasha", "one click and you're in the friend's game")
    check(friends.hosts.get("sasha") == "127.0.0.1:47412", "their game's address is remembered under their name")
    host.stop(quiet=True)
    sasha.stop(quiet=True)
    check(friends.path == FR.PATH, "the friends file lives in the temp dir")

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
