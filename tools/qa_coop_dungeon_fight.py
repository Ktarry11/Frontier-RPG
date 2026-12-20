"""A follower's pull in the group leader's dungeon run, fought in two real games (coop/dungeon.py, coop/fight.py,
the combat screen on both sides).

Kyle leads; both games are in Ragefire Chasm. Marco walks into one of the run's packs: Kyle's game starts that fight
on its own combat screen and calls Marco in, Marco plays his turns on his own combat screen, the group wins, and the
pack is dead in both games. The two games share one loaded world to keep the test's memory down, which is why the
layout itself is checked in tools/qa_coop_dungeon.py.

Run: python tools/qa_coop_dungeon_fight.py   (heavy: not alongside another game harness)
"""
import contextlib
import io
import os
import random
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
    gscreen = pygame.Surface((1280, 720))
    import coop.exchange as X
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    X.LEDGER_DIR = Path(tempfile.mkdtemp())
    import ui.screens.overworld_screen as OW
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    from entities.consumable_manager import get_consumable_manager
    from world.zone_keys import zone_key
    shared = {}

    def game(name, cls, recruit):
        with contextlib.redirect_stdout(io.StringIO()):
            if shared:
                real = OW.ZoneManager
                OW.ZoneManager = lambda *a, **k: shared["zm"]
            g = GameStateManager(screen)
            g.player = Character(name=name, char_class=cls, level=24)
            if shared:
                OW.ZoneManager = real
            zm = g._live_zone_manager()
            shared.setdefault("zm", zm)
            zn = next(n for n in zm.zones if zone_key(n) == "durotar")
            if zm.current_zone is None or zm.current_zone.name != zn:
                zm.transition_to_zone(zn, via_portal=False)
        g.save_game = lambda *a, **k: None
        g.get_party().add_member(Character(name=recruit[0], char_class=recruit[1], level=24))
        zm.player_x, zm.player_y = 60, 120
        g.current_state = GameState.OVERWORLD
        return g, zm, zn

    sm, zm, name = game("Kyle", "Warrior", ("Selene", "Priest"))
    sm2, _zm2, _ = game("Marco", "Shaman", ("Brakka", "Hunter"))
    from coop.dungeon import Runs, get_runs
    from coop.fight import Fights
    from coop.group import Groups, get_groups
    from coop.rolls import Rolls
    from coop.session import Session, get_session
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47681, bind="127.0.0.1") is None, "host starts")
    kr = get_runs()
    kr.bind(sm)
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mr = Runs(ms, mg)
    mr.bind(sm2)
    mf = Fights(ms, mg)
    mf.runs = mr
    mrl = Rolls(ms)
    sm2.coop_fights = mf
    mf.bind(sm2)
    mrl.bind(sm2)
    ms.join("127.0.0.1:47681")
    dungeon = "Ragefire Chasm"

    def frame(n=1):
        for _ in range(n):
            zone = zm.current_zone.name
            ms.tick(1 / 30, {"name": "Marco", "level": 24, "cls": "Shaman", "race": "tauren", "gender": "male",
                             "variant": 4, "zone": zone, "x": 6, "y": 6, "f": "left", "busy": None,
                             "hp": sm2.player.current_health, "mhp": sm2.player.health})
            mg.tick()
            mf.tick()
            mrl.tick()
            mr.tick()
            sm.update(1 / 30)
            sm.render(screen)
            if sm2.current_state == GameState.COMBAT:
                c2 = sm2.states[GameState.COMBAT]
                c2.update(1 / 30)
                c2.render(gscreen)
            time.sleep(0.005)

    frame(40)
    get_groups().invite(co.peer_named("Marco"))
    frame(8)
    mg.answer(True)
    frame(8)
    with contextlib.redirect_stdout(io.StringIO()):
        zm.transition_to_zone(dungeon, via_portal=False)
    frame(20)
    check(kr.leading(dungeon) and mr.following(dungeon), "Kyle leads a run of Ragefire Chasm and Marco's in it")
    live = [sp for sp in zm.cave_spawns.spawns if not sp.defeated and not sp.is_boss]
    sp = live[0]
    idx = zm.cave_spawns.spawns.index(sp)
    want = sorted(m[2] for m in sp.members)
    random.seed(3)
    check(mr.pull(dungeon, sp), "Marco walks into a pack")
    cs = sm.states[GameState.COMBAT]
    cs2 = sm2.states[GameState.COMBAT]
    seen = {}
    acted = set()
    for _step in range(5000):
        frame(1)
        eng = cs.combat_engine
        if eng is None:
            continue
        g = mf.guest
        if "foes" not in seen and eng.is_active:
            for e in eng.enemies:
                e.current_health = max(1, e.max_health // 4)
            seen["foes"] = sorted(e.name for e in eng.enemies)
            seen["allies"] = [a.name for a in eng.allies]
        if "guest" not in seen and g is not None and cs2.combat_engine is g.mirror and g.snap:
            seen["guest"] = True
            frame(3)
            cs2.render(gscreen)
            pygame.image.save(gscreen, "/tmp/shots/run_pull_guest.png")
        if not eng.is_active:
            break
        actor = eng.current_actor
        if actor is None:
            continue
        if cs._acting_member() is actor:
            cs._do_action("attack")
        elif getattr(actor, "_coop_owner", None):
            if g and g.turn and g.sent != g.turn["turn"] and cs2.combat_engine is g.mirror and \
                    g.turn["turn"] not in acted:
                frame(2)
                a2 = cs2._acting_member()
                if a2 is None:
                    continue
                acted.add(g.turn["turn"])
                cs2._do_action("attack")
                if cs2.targeting_mode:
                    cs2._execute_ability(a2, cs2.targeting_mode[0], cs2.targeting_valid_targets[0])
                frame(3)
    frame(20)
    check(sm.current_state == GameState.COMBAT and seen.get("foes") == want,
          f"Kyle's game runs that pack's fight ({seen.get('foes')})")
    check(seen.get("allies") == ["Kyle", "Selene", "Marco", "Brakka"], f"with Marco in it ({seen.get('allies')})")
    check(seen.get("guest"), "Marco plays it on his own combat screen")
    check(cs.combat_engine is not None and cs.combat_engine.victory, "the group wins")
    space = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0)
    cs2.handle_event(space)
    frame(3)
    cs.handle_event(space)
    frame(10)
    # (one world is loaded for both games here, so each game's copy of the layout is checked by its index)
    check(kr.points[dungeon][idx].defeated and mr.theirs and mr.theirs["parts"][dungeon][idx]["d"],
          "the pack is dead in the run, for both games")
    check(sm.current_state == GameState.OVERWORLD and sm2.current_state == GameState.OVERWORLD,
          "and both are back on the map")
    ms.stop(quiet=True)
    co.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
