"""The festival games against your group (coop/festival.py, world/town/games.note_best, the Leaderboard's Festival
games view).

Kyle, 20 Dec 2026: play at the same time in the same town or at different times, no restrictions; no prize but
bragging; only group mates.

Real sockets on localhost. Checks: a finished go is noted against your best ever (a worse one isn't); it's told to
your group mates, who get a chat line and keep it for their board; someone outside your group isn't told; the
footrace counts lower as better; your town's earlier years count towards your bests; bests ride on your profile
stats and are checked on the way in. In a friend's town: their festival games are open, their own goes don't use up
yours, you're set against their town and get no prize, the go counts towards your bests (marked as played in their
town), and none of it touches your own town's records or wins. Then the Leaderboard's Festival games view draws you
and your group mate with every score inside its column. Screenshot in /tmp/shots.

Run: python tools/qa_coop_festival.py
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


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    from coop.session import Session, get_session
    from coop.group import Groups, get_groups
    from coop.festival import Festival, get_festival, show
    from world.town import games as G
    from world.town import state as ST

    ST.reset_town()
    own = ST.own_town()
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47711, bind="127.0.0.1") is None, "host starts")
    kg = get_groups()
    get_festival()
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mf = Festival(ms, mg)
    ms.join("127.0.0.1:47711")

    def pump(secs=0.5):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            for s, nm in ((co, "Kyle"), (ms, "Marco")):
                s.tick(1 / 30, {"name": nm, "level": 30, "cls": "x", "race": "orc", "gender": "male", "variant": 1,
                                "zone": "Orgrimmar", "x": 50, "y": 50, "f": "down", "busy": None})
            time.sleep(0.005)

    pump(1.2)
    marco = next(p for p in co.peers.values() if p.name == "Marco")
    kyle = next(p for p in ms.peers.values() if p.name == "Kyle")

    # not grouped: nobody's told
    check(G.note_best("archery", 38, 38) and own.game_bests["archery"]["shown"] == 38, "a first go is your best")
    pump(0.6)
    check("Kyle" not in mf.mates, "out of a group, nobody hears about it")

    kg.groups = {"g1": {"leader": co.id, "members": [co.id, marco.id]}}
    mg.groups = {"g1": {"leader": kyle.id, "members": [kyle.id, ms.id]}}
    before = len(ms.chat)
    check(G.note_best("archery", 44, 44), "a better go is a new best")
    pump(0.6)
    check(mf.mates.get("Kyle", {}).get("archery", {}).get("shown") == 44, "your group mate keeps it for their board")
    lines = [str(c[2]) if isinstance(c, (list, tuple)) and len(c) > 2 else str(c) for c in list(ms.chat)[before:]]
    check(any("Kyle finished the archery" in ln and "44 of 50" in ln for ln in lines),
          f"and gets a chat line ({lines[-1:] if lines else lines})")
    check(not G.note_best("archery", 30, 30) and own.game_bests["archery"]["shown"] == 44, "a worse go isn't a best")
    pump(0.4)
    check(mf.mates["Kyle"]["archery"]["shown"] == 44, "and doesn't lower what your mate shows")

    check(G.note_best("race", 40.0, 0.92, {"seconds": 40.0}) and not G.note_best("race", 50.0, 1.1, {"seconds": 50.0})
          and G.note_best("race", 36.0, 0.85, {"seconds": 36.0}), "the footrace counts a lower pace as better")
    check(show("race", 0.85, 36.0) == "36.0 s, 85% of par" and show("cooking", 41, None) == "41 of 50"
          and show("lanterns", 10) == "10 of 10", "scores read in words")

    # earlier years of your own town count
    own.games["3"] = {"cooking": {"score": 41, "shown": 41, "place": 1}}
    check(G.bests()["cooking"]["shown"] == 41, "your town's earlier years count towards your bests")

    # on the profile stats, checked on the way in
    from coop.profile import _clean_stats
    st = _clean_stats({"level": 30, "fest": {"archery": {"shown": 44, "seconds": None}, "race": {"shown": "x"},
                                             "bogus": {"shown": 1}}})
    check(st["fest"] == {"archery": {"shown": 44.0, "seconds": None}}, f"bests ride on your stats, checked ({st['fest']})")

    # a friend's town
    from world.town.state import TownState
    theirs = TownState()
    theirs.deed = True
    theirs.name = "Saltmarsh Hollow"
    theirs.found("coast")
    day = G._day()
    theirs.games = {day: {"archery": {"score": 47, "place": 1, "shown": 47}}}
    own_before = {k: dict(v) for k, v in own.games.items()}
    wins_before = G.wins(own)
    ST.start_visit(theirs.to_dict(), "Marco", pid=marco.id)
    check(G.record("archery") is None, "Marco's own go doesn't use up yours in his town")
    from world.town.visit import refusal
    import types
    check(refusal(types.SimpleNamespace(town_game="archery")) is None, "his festival games are open to you")
    sent = []
    G.MAILBOX = types.SimpleNamespace(deliver=lambda letter: sent.append(letter))
    said = G.finish("archery", 49, 49)
    G.MAILBOX = None
    check(not sent and "prize" not in said, f"you're set against his town and there's no prize ({said})")
    check(own.game_bests["archery"]["shown"] == 49 and own.game_bests["archery"]["where"] == "Marco",
          "the go counts towards your best, played in Marco's town")
    check(own.games == own_before and G.wins(own) == wins_before, "your own town's records and wins are untouched")
    ST.end_visit()
    pump(0.6)
    lines = [str(c[2]) if isinstance(c, (list, tuple)) and len(c) > 2 else str(c) for c in list(ms.chat)]
    check(any("in your town: 49 of 50" in ln for ln in lines), "Marco hears you did it in his town")

    # the Festival games view
    from ui.coop_panel import CoopPanel
    from ui.renderer import Renderer
    rend = Renderer()
    sm = types.SimpleNamespace(player=types.SimpleNamespace(name="Kyle"), get_party=lambda: None)
    panel = CoopPanel(rend, sm)
    panel.tab = "board"
    panel.board_view = "festival"
    ok = True
    for key, _label in CoopPanel.FEST:
        panel.fest_by = key
        screen.fill((10, 12, 26))
        try:
            panel.render(screen)
        except Exception as exc:                              # noqa: BLE001
            print(key, exc)
            ok = False
    check(ok, "the Festival games view draws ranked by every game")
    panel.fest_by = "archery"
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_festival_board.png")
    rows = get_festival().board("Kyle")
    check([n for n, _b, _m in rows] == ["Kyle", "Marco"], f"you and your group mate are on it ({[n for n, _b, _m in rows]})")
    f = rend._get_font("small")
    _box, name_w, colw = panel.fest_layout
    widest = max(f.size(show(g, (b.get(g) or {}).get("shown"), (b.get(g) or {}).get("seconds")))[0]
                 for _n, b, _m in rows for g, _l in CoopPanel.FEST)
    check(widest < colw - 10, f"every score fits its column, the footrace's pace included ({widest} px in {colw - 10})")
    names_w = max(f.size(n + "  (you)")[0] for n, _b, _m in rows)
    check(52 + names_w < name_w, f"names stay left of the first column ({52 + names_w} px in {name_w})")
    check(any(a == "bview" for _r, a, _g in panel.hits) and any(a == "frank" for _r, a, _g in panel.hits),
          "the view and its headings can be clicked")
    panel.board_view = "standings"
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_standings_board.png")

    co.stop(quiet=True)
    ms.stop(quiet=True)
    ST.reset_town()
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
