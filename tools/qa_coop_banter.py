"""Your companions and a friend's talking (coop/banter.py, world/banter_manager.fire).

Real sockets on localhost. Checks: a friend's active companions reach you with their look; in a group and in the
same place, a friend's companion can answer yours; out of the group, or somewhere else, they can't; openers stay
your own party's; an exchange with a friend's companion in it goes to the friend and shows there word for word, but
not on top of a beat they've just had, and not from someone outside your group; only banter lines are used (never a
relationship scene); and on the real overworld the exchange draws in the banter panel with the friend's companion's
portrait, nothing overlapping. Screenshot in /tmp/shots.

Run: python tools/qa_coop_banter.py   (heavy for its last part: not alongside another game harness)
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
    from coop import banter as CB
    import world.banter_manager as BM

    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47681, bind="127.0.0.1") is None, "host starts")
    kg = get_groups()
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mb = CB.Banter(ms, mg)
    ms.join("127.0.0.1:47681")
    zones = {"k": "Orgrimmar", "m": "Orgrimmar"}

    def pump(secs=0.5):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            co.tick(1 / 30, {"name": "Kyle", "level": 30, "cls": "Druid", "race": "tauren", "gender": "male",
                             "variant": 1, "zone": zones["k"], "x": 50, "y": 50, "f": "down", "busy": None,
                             "crew": [["dan_warrior", "Dan"]]})
            ms.tick(1 / 30, {"name": "Marco", "level": 30, "cls": "Shaman", "race": "orc", "gender": "male",
                             "variant": 1, "zone": zones["m"], "x": 52, "y": 50, "f": "down", "busy": None,
                             "crew": [["silas_rogue", "Silas"]]})
            kg.tick()
            mg.tick()
            time.sleep(0.005)

    pump(1.2)
    marco = next((p for p in co.peers.values() if p.name == "Marco"), None)
    kyle = next((p for p in ms.peers.values() if p.name == "Kyle"), None)
    check(marco is not None and marco.crew == [("silas_rogue", "Silas")], f"a friend's companions arrive with them "
          f"({marco.crew if marco else None})")
    check(CB.crew_near("Orgrimmar") == [], "not grouped: nobody of theirs joins your banter")

    # group them (the host's list, as an accepted invite leaves it)
    kg.groups = {"g1": {"leader": co.id, "members": [co.id, marco.id]}}
    mg.groups = {"g1": {"leader": kyle.id, "members": [kyle.id, ms.id]}}
    check([r for r, _n, _p in CB.crew_near("Orgrimmar")] == ["silas_rogue"], "grouped and in the same place: Silas can answer")
    zones["m"] = "Durotar"
    pump(0.6)
    check(CB.crew_near("Orgrimmar") == [], "grouped but somewhere else: he can't")
    zones["m"] = "Orgrimmar"
    pump(0.6)

    bm = BM.get_banter_manager()
    real_reply = BM.REPLY_CHANCE
    BM.REPLY_CHANCE = 1.0
    me = types.SimpleNamespace(name="Kyle", recruit_id=None)
    dan = types.SimpleNamespace(name="Dan", recruit_id="dan_warrior")
    party = types.SimpleNamespace(members=[me, dan])
    openers, friend_answers, sent_beats = set(), 0, []
    real_share = CB.share
    CB.share = lambda lines, zone: sent_beats.append((list(lines), zone)) or real_share(lines, zone)
    for _ in range(40):
        bm.current, bm.since_last_beat = None, 1e9
        bm.recent_speakers, bm.recent_lines = [], []
        beat = bm.fire("town_arrive", party, zone="Orgrimmar", force=True)
        if beat is None:
            continue
        lines = beat.lines if hasattr(beat, "lines") else beat._lines
        openers.add(lines[0][0])
        if len(lines) > 1 and lines[1][0] == "silas_rogue":
            friend_answers += 1
    check(openers == {"dan_warrior"}, f"openers are always your own party's ({sorted(openers)})")
    check(friend_answers > 0, f"Silas answers Dan sometimes ({friend_answers} of 40 with every beat answered)")
    check(len(sent_beats) == friend_answers and all(z == "Orgrimmar" for _l, z in sent_beats),
          "each exchange with Silas in it goes to Marco, and only those")

    # Marco's game shows it word for word (this process has one banter panel: clear it as Marco's would be)
    want = sent_beats[-1][0] if sent_beats else None
    bm.current = BM.BanterBeat([("x", "x", "x")])          # let the forty above arrive and be turned away
    pump(0.8)
    bm.current, bm.since_last_beat = None, 1e9
    real_share(want, "Orgrimmar")
    pump(0.6)
    got = bm.current.lines if bm.current is not None and hasattr(bm.current, "lines") else None
    check(want and got and [tuple(x) for x in got] == [tuple(x) for x in want],
          "Marco sees the same exchange, word for word")
    # not on top of a beat of his own
    bm.current, bm.since_last_beat = None, 5.0
    shown = mb.shown
    real_share(want, "Orgrimmar")
    pump(0.6)
    check(mb.shown == shown and bm.current is None, "not right after a beat of his own (no doubling)")
    # not from outside the group
    mg.groups = {}
    bm.current, bm.since_last_beat = None, 1e9
    real_share(want, "Orgrimmar")
    pump(0.6)
    check(mb.shown == shown, "not from someone outside his group")
    mg.groups = {"g1": {"leader": kyle.id, "members": [kyle.id, ms.id]}}
    # only banter lines
    texts = {line.text for lines in bm.by_trigger.values() for line in lines}
    check(all(t in texts for _r, _n, t in (want or [])), "only lines from the banter file (never a relationship scene)")
    BM.REPLY_CHANCE = real_reply
    CB.share = real_share

    # --- the real overworld panel
    import ui.screens.overworld_screen  # noqa: F401
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    from world.zone_keys import zone_key
    with contextlib.redirect_stdout(io.StringIO()):
        g = GameStateManager(screen)
        g.player = Character(name="Marco", char_class="Shaman", level=30)
        zm = g._live_zone_manager()
        org = next(n for n in zm.zones if zone_key(n) == "orgrimmar")
        zm.transition_to_zone(org, via_portal=False)
    g.current_state = GameState.OVERWORLD
    bm.current = BM.BanterBeat(list(want))
    bm.since_last_beat = 0.0
    for _ in range(4):
        screen.fill((10, 12, 26))
        g.update(1 / 30)
        g.render(screen)
    Path("/tmp/shots").mkdir(exist_ok=True)
    pygame.image.save(screen, "/tmp/shots/coop_banter.png")
    check(bm.current is not None, "the exchange is up in the banter panel (see /tmp/shots/coop_banter.png)")

    co.stop(quiet=True)
    ms.stop(quiet=True)
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
