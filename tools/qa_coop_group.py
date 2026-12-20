"""Co-op groups (coop/group.py, ui/coop_group.py).

Real sockets on localhost, six games. Checks: invite, join, decline; only the leader invites, kicks and promotes;
a group holds five; accepting another invite moves you; a leader who drops hands the lead on; a group of one breaks
up; someone joining the game late hears the groups; invites run out; only the host's word on groups counts; leaving
co-op clears the groups; the frames, the leader's menu and the invite banner work by clicking.

Run: python tools/qa_coop_group.py
"""
import os
import sys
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


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.group as G
    import coop.session as CS

    games = []

    def pump(secs=0.5):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            for s, g in games:
                s.tick(1 / 30, {"name": s._name, "level": 20, "cls": "Mage", "race": "human", "gender": "male",
                                "variant": 1, "zone": "Durotar", "x": 1, "y": 1, "f": "down", "busy": None,
                                "hp": 50, "mhp": 100})
                g.tick()
            time.sleep(0.01)

    host = CS.get_session()
    host._name = "Kyle"
    hg = G.get_groups()
    games.append((host, hg))
    check(host.host(port=47551, bind="127.0.0.1") is None, "host starts")
    by = {"Kyle": (host, hg)}
    for n in ("Marco", "Jess", "Dani", "Ana", "Bo"):
        s = CS.Session()
        s._name = n
        g = G.Groups(s)
        s.join("127.0.0.1:47551")
        games.append((s, g))
        by[n] = (s, g)
    pump(1.5)

    def peer(of, name):
        return by[of][0].peer_named(name)

    def members(g):
        m = g.mine()
        return sorted(g.name_of(p) for p in m["members"]) if m else []

    check("co-op" in G.Groups(CS.Session()).invite(peer("Kyle", "Marco")), "out of co-op, groups say why")
    hg.invite(peer("Kyle", "Marco"))
    pump()
    check(by["Marco"][1].asked and by["Marco"][1].asked[1] == "Kyle", "the invite reaches them")
    by["Marco"][1].answer(True)
    pump()
    check(members(hg) == ["Kyle", "Marco"] and members(by["Jess"][1]) == [], "they join; others see the group")
    check(by["Jess"][1].groups and by["Jess"][1].mine() is None, "everyone hears the groups")
    check(by["Marco"][1].invite(peer("Marco", "Jess")) == "Only the group leader can invite.", "only the leader invites")
    check(hg.invite(peer("Kyle", "Marco")) == "Marco is already in your group.", "no inviting a member twice")
    hg.invite(peer("Kyle", "Jess"))
    pump()
    by["Jess"][1].answer(False)
    pump()
    check(members(hg) == ["Kyle", "Marco"] and "Jess declined your invite." in
          [t for _w, _n, t, k in host.chat if k == "system"], "a decline is said")
    for n in ("Jess", "Dani", "Ana"):
        hg.invite(peer("Kyle", n))
        pump(0.4)
        by[n][1].answer(True)
        pump(0.4)
    check(len(members(hg)) == 5, "a group of five")
    check(hg.invite(peer("Kyle", "Bo")) == f"A group can hold up to {G.MAX_GROUP} players.", "a sixth is refused")

    # Bo starts his own group with Ana: Ana moves over
    by["Bo"][1].invite(peer("Bo", "Ana"))
    pump()
    by["Ana"][1].answer(True)
    pump()
    check(members(by["Bo"][1]) == ["Ana", "Bo"] and "Ana" not in members(hg), "accepting another invite moves you")

    # the loot rule
    check(hg.loot_rule() == "uncommon", "a new group rolls for green and up")
    check(by["Marco"][1].set_loot("rare") == "Only the group leader sets the loot rule.", "only the leader sets it")
    hg.set_loot("rare")
    pump()
    check(by["Jess"][1].loot_rule() == "rare" and hg.loot_rule() == "rare", "everyone in the group sees the new rule")
    check(any("blue gear and better goes to Need/Greed" in t for _w, _n, t, k in by["Jess"][0].chat if k == "system"),
          "and is told what it means")
    check(hg.set_loot("shiny") is not None or hg.loot_rule() == "rare", "a rule that doesn't exist changes nothing")
    pump()
    check(hg.loot_rule() == "rare", "the rule stands")

    # promote, kick
    check(by["Marco"][1].kick(peer("Marco", "Jess")) is None, "a non-leader's kick goes to the host")
    pump()
    check("Jess" in members(hg), "and the host refuses it")
    hg.promote(peer("Kyle", "Marco"))
    pump()
    check(by["Marco"][1].is_leader() and not hg.is_leader(), "promote hands the lead")
    by["Marco"][1].kick(peer("Marco", "Dani"))
    pump()
    check("Dani" not in members(hg) and by["Dani"][1].mine() is None, "the leader removes someone")
    check("You were removed from the group." in [t for _w, _n, t, k in by["Dani"][0].chat if k == "system"],
          "and they're told")

    # the leader drops: the next member leads
    by["Marco"][0].stop(quiet=True)
    games.remove(by["Marco"])
    pump(1.0)
    m = hg.mine()
    check(m and set(members(hg)) == {"Kyle", "Jess"} and hg.name_of(m["leader"]) == "Kyle",
          "a leader who drops hands the lead on")
    # Bo's group of two: Ana leaves, the group breaks up
    by["Ana"][1].leave()
    pump()
    check(by["Bo"][1].mine() is None and "The group broke up." in
          [t for _w, _n, t, k in by["Bo"][0].chat if k == "system"], "a group of one breaks up")

    # someone joining late hears the groups
    late = CS.Session()
    late._name = "Late"
    lg = G.Groups(late)
    late.join("127.0.0.1:47551")
    games.append((late, lg))
    pump(1.2)
    check(any(len(g["members"]) == 2 for g in lg.groups.values()), "someone joining late hears the groups")

    # only the host speaks for the groups
    jess_s, jess_g = by["Jess"]
    jess_s.send_all({"t": "g_state", "groups": {"fake": {"leader": jess_s.id, "members": [jess_s.id, late.id]}}})
    pump()
    check(lg.mine() is None and "fake" not in lg.groups, "a group list from anyone but the host is ignored")

    # invites run out
    hg.invite(peer("Kyle", "Dani"))
    pump()
    hg.invites[by["Dani"][0].id]["at"] -= G.INVITE_FOR + 1
    by["Dani"][1].answer(True)
    pump()
    check("Dani" not in members(hg), "an old invite can't be taken up")

    # --- the screens
    from ui.coop_group import GroupAsk, GroupFrames
    from ui.renderer import Renderer
    rend = Renderer()
    gf = GroupFrames()
    y = gf.draw(screen, rend, 840, 300, 236, "Durotar")
    check(y > 300 and any(a == "frame" for _r, a, _p in gf.hits), "the group frames draw")
    rect = next(r for r, a, _p in gf.hits if a == "frame")
    gf.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=rect.center), None)
    check(gf.menu is not None and len(gf.menu.btns) == 3, "the leader's menu has Inspect, Make leader, Remove")
    gf.render_menu(screen, rend)
    kick = next(b for a, b in gf.menu.btns if a == "kick")
    gf.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=kick.rect.center), None)
    pump()
    check(hg.mine() is None, "Remove from the menu works (and a group of one breaks up)")
    lg.invite(late.peer_named("Kyle"))
    pump()
    ask = GroupAsk()
    vp = pygame.Rect(20, 20, 800, 600)
    ask.render(screen, rend, vp)
    check(hg.asked is not None, "the banner has an invite to show")
    ask.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=ask.yes.rect.center), vp)
    pump()
    check(members(hg) == ["Kyle", "Late"] and hg.name_of(hg.mine()["leader"]) == "Late", "Join on the banner works")
    leave = next(r for r, a, _p in gf.hits if a == "leave")
    gf.draw(screen, rend, 840, 300, 236, "Durotar")
    leave = next(r for r, a, _p in gf.hits if a == "leave")
    gf.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=leave.center), None)
    pump()
    check(hg.mine() is None and lg.mine() is None, "Leave on the frames works")

    # leaving co-op clears everything
    hg.invite(peer("Kyle", "Jess"))
    pump()
    jess_g.answer(True)
    pump()
    jess_s.stop(quiet=True)
    games.remove(by["Jess"])
    jess_g.tick()
    check(jess_g.mine() is None and not jess_g.groups, "leaving co-op clears your groups")
    for s, _g in games:
        s.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
