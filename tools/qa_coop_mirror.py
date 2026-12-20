"""A friend's group fight on their own real combat screen (coop/mirror.py, the combat screen's mirror mode).

Kyle, 19 Dec 2026, on the first friend's view: "why does it not look like the original game bro?". This drives two
full games over real sockets: Kyle's runs the fight, and Marco's draws it on its own CombatScreen. Checks: Marco's
game opens the fight on the combat screen with the mirror as its engine; the party strip has everyone in the fight;
a save in the middle of it holds only Marco's own party; his hotbar and targeting work exactly as in a solo fight and
the host does what he chose; a potion from his bar is drunk by the host's copy and comes off his own stack after; the
result panel shows what his own game paid him; leaving puts him back on the map with his own party. The two games
share one loaded world to keep the test's memory down (a game alone peaks at about 3.4 GB).

Run: python tools/qa_coop_mirror.py   (heavy: not alongside another game harness)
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
    potion = get_consumable_manager().get_consumable("healing_potion_minor", quantity=3)
    sm2.player.add_consumable(potion)
    potion = next(c for c in sm2.player.consumables if c.consumable_id == "healing_potion_minor")
    sm2.player.hotbar[9] = potion
    from coop.fight import Fights
    from coop.group import Groups, get_groups
    from coop.rolls import Rolls
    from coop.session import Session, get_session
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47631, bind="127.0.0.1") is None, "host starts")
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mf = Fights(ms, mg)
    mr = Rolls(ms)
    sm2.coop_fights = mf
    mf.bind(sm2)
    mr.bind(sm2)
    ms.join("127.0.0.1:47631")

    def frame(n=1):
        for _ in range(n):
            ms.tick(1 / 30, {"name": "Marco", "level": 24, "cls": "Shaman", "race": "tauren", "gender": "male",
                             "variant": 4, "zone": name, "x": 62, "y": 121, "f": "left", "busy": None,
                             "hp": sm2.player.current_health, "mhp": sm2.player.health})
            mg.tick()
            mf.tick()
            mr.tick()
            sm.update(1 / 30)
            sm.render(screen)
            if sm2.current_state == GameState.COMBAT:
                cs2 = sm2.states[GameState.COMBAT]
                cs2.update(1 / 30)
                cs2.render(gscreen)
            time.sleep(0.005)

    frame(40)
    get_groups().invite(co.peer_named("Marco"))
    frame(8)
    mg.answer(True)
    frame(8)
    cm = zm.creature_manager
    pool = sorted(n for n, d in cm.creatures.items() if not d.get("is_boss") and
                  18 <= (d.get("level_range") or [0, 0])[0] <= 22)
    random.seed(5)
    foes = [cm.spawn_creature(n, level=21, zone_name=None) for n in pool[:3]]
    for f in foes:
        f.current_health = f.max_health // 6
    sm.current_enemy, sm.current_enemies = foes[0], foes
    sm.transition_to(GameState.COMBAT)
    cs = sm.states[GameState.COMBAT]
    cs2 = sm2.states[GameState.COMBAT]
    info = {"strip": None, "saved": None, "targeted": False, "forwarded": False, "drank": False}
    marco_hp_before = None
    acted = set()
    for _step in range(3000):
        frame(1)
        eng = cs.combat_engine
        if eng is None:
            continue
        if sm2.current_state == GameState.COMBAT and cs2.combat_engine is not None and info["strip"] is None and \
                mf.guest and cs2.combat_engine is mf.guest.mirror:
            info["strip"] = [m.name for m in sm2.get_party().members]
            info["saved"] = [m["name"] for m in sm2.get_party().to_dict()["members"]]
        if not eng.is_active:
            break
        actor = eng.current_actor
        if actor is None:
            continue
        if cs._acting_member() is actor:
            cs._do_action("attack")
        elif getattr(actor, "_coop_owner", None):
            g = mf.guest
            if not (g and g.turn and g.sent != g.turn["turn"] and cs2.combat_engine is g.mirror
                    and g.turn["turn"] not in acted):
                continue
            frame(2)
            a2 = cs2._acting_member()
            if a2 is None:
                continue
            acted.add(g.turn["turn"])
            if a2 is sm2.player and not info["drank"]:
                # a potion off Marco's own bar, through the screen's own hotbar path; it doesn't spend the turn
                actor.current_health = actor.health // 2
                marco_hp_before = actor.current_health
                cs._coop_host()._snap_key = None          # the host sends its next snapshot straight away
                frame(6)                                  # ...and Marco's screen sees he's hurt
                info["host_bar"] = type(actor.hotbar[9]).__name__
                cs2._use_hotbar_slot(9)
                info["drank"] = True
                acted.discard(g.turn["turn"])
                frame(6)
                info["healed"] = actor.current_health > marco_hp_before
                info["same_turn"] = eng.current_actor is actor and cs2._acting_member() is a2
                continue
            slot = next((i for i, a in enumerate(a2.hotbar) if isinstance(a, str) and
                         getattr(a2.ability_book.get_ability(a), "target_type", "") == "enemy" and
                         a2.ability_book.get_ability(a).is_usable_by(a2)), None)
            if slot is None:
                cs2._do_action("attack")
                continue
            before = len(cs.message_log)
            cs2._use_hotbar_slot(slot)
            if cs2.targeting_mode:
                info["targeted"] = True
                cs2._execute_ability(a2, cs2.targeting_mode[0], cs2.targeting_valid_targets[0])
            frame(4)
            if any(a2.name in str(line) for line in cs.message_log[before:]):
                info["forwarded"] = True
    frame(20)
    check(mf.guest is not None and cs2.combat_engine is mf.guest.mirror, "Marco's combat screen draws the mirror")
    check(info["strip"] == ["Kyle", "Selene", "Marco", "Brakka"], f"his party strip has everyone fighting "
                                                                    f"({info['strip']})")
    check(info["saved"] == ["Brakka"], f"a save mid-fight holds only his own party ({info['saved']})")
    check(info["targeted"], "his own targeting screen came up for an ability with a choice")
    check(info["forwarded"], "and the host did what he chose")
    check(info.get("host_bar") == "Consumable", "the host's copy of Marco has the potion on the same slot")
    check(info["drank"] and info.get("healed"), "he drank a potion from his bar and the host's copy of him healed")
    check(info.get("same_turn"), "and it was still his turn after (a potion doesn't spend it)")
    eng = cs.combat_engine
    check(eng.victory, "the group won")
    g = mf.guest
    check(g is not None and g.end and g.end.get("result") == "won", "Marco's game got the result")
    check(cs2.combat_engine is not None and not cs2.combat_engine.is_active and cs2.combat_engine.victory,
          "his screen shows the victory")
    check(cs2.combat_engine.exp_earned == getattr(getattr(g, "paid_engine", None), "exp_earned", -1) > 0,
          "the victory panel shows what his own game paid him")
    check(potion.quantity == 2, f"the potion came off his own stack ({potion.quantity} left of 3)")
    cs2.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0))
    check(sm2.current_state == GameState.OVERWORLD and mf.guest is None, "Space puts him back on the map")
    check([m.name for m in sm2.get_party().members] == ["Marco", "Brakka"], "with his own party")
    check(not hasattr(sm2.get_party(), "_coop_home"), "and nothing of the fight left on it")
    cs.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0))
    frame(3)
    check([m.name for m in sm.get_party().members] == ["Kyle", "Selene"], "the host's party is its own again")
    ms.stop(quiet=True)
    co.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
