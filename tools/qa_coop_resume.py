"""A friend's own save through a co-op session, and back to solo where they left off.

Kyle, 19 Dec 2026: "if Marco joins Kyle and Kyle hosts, Marco saves his game on his own system and when Marco plays
solo, he loads right where he left off." This drives two full games over real sockets, each writing real saves to its
own folder (two computers in the real thing). Marco joins Kyle's game, groups, wins a group fight, then is in a second
one when Kyle's game drops out. Checks, on the files on disk: every save Marco's game writes holds only his own
characters, his own gear and his own bar, with the XP his own game paid him; Kyle's saves never hold Marco's
characters; after Marco leaves co-op and loads his slot, everything is as it was when he saved (level, XP, coin,
party, gear, bar, the potion count, where he stood).

Run: python tools/qa_coop_resume.py   (heavy: not alongside another game harness)
"""
import contextlib
import io
import json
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


def gear_of(ch):
    eq = getattr(getattr(ch, "equipment", None), "slots", {}) or {}
    return {k: getattr(v, "id", None) or getattr(v, "name", None) for k, v in eq.items() if v is not None}


def bar_of(ch):
    out = []
    for a in list(ch.hotbar) + list(getattr(ch, "extra_slots", []) or []):
        if a is None or isinstance(a, str):
            out.append(a)
        else:
            out.append((getattr(a, "consumable_id", None), getattr(a, "quantity", None)))
    return out


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    gscreen = pygame.Surface((1280, 720))
    import coop.exchange as X
    import coop.friends as FR
    import ui.coop_panel as CP
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    X.LEDGER_DIR = Path(tempfile.mkdtemp())
    CP.REMEMBER = Path(tempfile.mkdtemp()) / "coop.json"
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
        g._save_system().save_dir = Path(tempfile.mkdtemp())     # each game its own disk
        g.get_party().add_member(Character(name=recruit[0], char_class=recruit[1], level=24))
        zm.player_x, zm.player_y = 60, 120
        g.current_state = GameState.OVERWORLD
        return g, zm, zn

    sm, zm, zname = game("Kyle", "Warrior", ("Selene", "Priest"))
    sm2, _zm2, _ = game("Marco", "Shaman", ("Brakka", "Hunter"))
    sm.current_save_file = "character.json"
    pot = get_consumable_manager().get_consumable("healing_potion_minor", quantity=3)
    sm2.player.add_consumable(pot)
    pot = next(c for c in sm2.player.consumables if c.consumable_id == "healing_potion_minor")
    sm2.player.hotbar[9] = pot
    sm2.get_party().copper = 12345
    from entities.loot_generator import LootGenerator
    lg = LootGenerator()
    for ch, cls in ((sm2.player, "Shaman"), (sm2.get_party().members[1], "Hunter")):
        for slot in ("head", "chest", "legs", "main_hand"):
            it = lg.generate_item_for_class(cls, 24, slot=slot)
            if it:
                ch.equipment.equip(it)
    check(sm2.save_game("save_slot_3.json"), "Marco saves solo into his own slot 3")
    marco_file = sm2._save_system().save_dir / "save_slot_3.json"
    kyle_dir = sm._save_system().save_dir
    gear0 = {m.name: gear_of(m) for m in sm2.get_party().members}
    xp0 = sm2.player.experience
    check(sum(len(v) for v in gear0.values()) >= 4, f"he's wearing gear to check ({sum(len(v) for v in gear0.values())} pieces)")

    from coop.fight import Fights
    from coop.group import Groups, get_groups
    from coop.rolls import Rolls
    from coop.session import Session, get_session
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47641, bind="127.0.0.1") is None, "Kyle hosts")
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mf = Fights(ms, mg)
    mr = Rolls(ms)
    sm2.coop_fights = mf
    mf.bind(sm2)
    mr.bind(sm2)
    ms.join("127.0.0.1:47641")

    def frame(n=1, host=True):
        for _ in range(n):
            ms.tick(1 / 30, {"name": "Marco", "level": sm2.player.level, "cls": "Shaman", "race": "tauren",
                             "gender": "male", "variant": 4, "zone": zname, "x": 62, "y": 121, "f": "left",
                             "busy": None, "hp": sm2.player.current_health, "mhp": sm2.player.health})
            mg.tick()
            mf.tick()
            mr.tick()
            if host:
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
    check(mg.mine() is not None if hasattr(mg, "mine") else True, "Marco is in Kyle's group")

    cm = zm.creature_manager
    pool = sorted(n for n, d in cm.creatures.items() if not d.get("is_boss") and
                  18 <= (d.get("level_range") or [0, 0])[0] <= 22)
    cs = sm.states[GameState.COMBAT]
    cs2 = sm2.states[GameState.COMBAT]

    def fight(weak, drop_after=None):
        random.seed(5)
        foes = [cm.spawn_creature(n, level=21, zone_name=None) for n in pool[:3]]
        for f in foes:
            f.current_health = max(1, f.max_health // (6 if weak else 1))
        sm.current_enemy, sm.current_enemies = foes[0], foes
        sm.transition_to(GameState.COMBAT)
        acted, seen = set(), {"saved": None, "host_up": True}
        for _step in range(4000):
            frame(1, host=seen["host_up"])
            g = mf.guest
            if g is not None and g.end is not None:
                break
            eng = cs.combat_engine
            if eng is None:
                continue
            if seen["saved"] is None and sm2.current_state == GameState.COMBAT and g is not None and \
                    cs2.combat_engine is g.mirror:
                sm2.save_game()                          # a quicksave in the middle of the fight
                seen["saved"] = json.loads(marco_file.read_text(encoding="utf-8"))
            if seen["host_up"] and not eng.is_active:
                break
            actor = eng.current_actor if seen["host_up"] else None
            if actor is None:
                continue
            if cs._acting_member() is actor:
                cs._do_action("attack")
            elif getattr(actor, "_coop_owner", None):
                if not (g and g.turn and g.sent != g.turn["turn"] and cs2.combat_engine is g.mirror
                        and g.turn["turn"] not in acted):
                    continue
                frame(2)
                a2 = cs2._acting_member()
                if a2 is None:
                    continue
                acted.add(g.turn["turn"])
                slot = next((i for i, a in enumerate(a2.hotbar) if isinstance(a, str) and
                             getattr(a2.ability_book.get_ability(a), "target_type", "") == "enemy" and
                             a2.ability_book.get_ability(a).is_usable_by(a2)), None)
                if slot is None:
                    cs2._do_action("attack")
                else:
                    cs2._use_hotbar_slot(slot)
                    if cs2.targeting_mode:
                        cs2._execute_ability(a2, cs2.targeting_mode[0], cs2.targeting_valid_targets[0])
                frame(4)
                if drop_after is not None and len(acted) >= drop_after and seen["host_up"]:
                    co.stop(quiet=True)                  # Kyle's game goes away mid-fight
                    seen["host_up"] = False
        frame(30, host=seen["host_up"])
        return seen

    def space(c):
        c.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0))

    def names_in(data):
        return [m.get("name") for m in (data.get("party") or {}).get("members", [])]

    # ---------------------------------------------------------------- a group fight, won
    seen = fight(weak=True)
    check(seen["saved"] is not None and names_in(seen["saved"]) == ["Brakka"] and
          seen["saved"]["character"]["name"] == "Marco",
          f"a quicksave mid-fight writes Marco and his own recruit only ({names_in(seen['saved'] or {})})")
    check(cs.combat_engine is not None and cs.combat_engine.victory, "the group won")
    space(cs2)
    frame(3)
    space(cs)
    frame(3)
    check(sm2.current_state == GameState.OVERWORLD and mf.guest is None, "Marco is back on his own map")
    after1 = json.loads(marco_file.read_text(encoding="utf-8"))
    text1 = marco_file.read_text(encoding="utf-8")
    check(names_in(after1) == ["Brakka"] and after1["character"]["name"] == "Marco",
          "the save after the fight is Marco's own party")
    check("Selene" not in text1 and '"Kyle"' not in text1, "and nothing of Kyle's characters is in his file")
    check(after1["character"].get("experience") == sm2.player.experience > xp0,
          f"the XP his own game paid him is on his disk ({xp0} -> {after1['character'].get('experience')})")
    check({m.name: gear_of(m) for m in sm2.get_party().members} == gear0, "his gear is exactly as it was")
    kyle_files = list(kyle_dir.glob("*.json"))
    check(kyle_files and all("Brakka" not in f.read_text(encoding="utf-8") and
                             '"Marco"' not in f.read_text(encoding="utf-8") for f in kyle_files),
          f"Kyle's own saves never hold Marco's characters ({len(kyle_files)} file)")

    # ---------------------------------------------------------------- Kyle's game drops in the middle of a fight
    seen = fight(weak=False, drop_after=1)
    g = mf.guest
    check(g is not None and g.end is not None and g.end.get("result") in ("lost touch", "fled"),
          f"Marco's game ends the fight cleanly when Kyle's drops ({g.end.get('result') if g and g.end else None})")
    space(cs2)
    frame(3, host=False)
    check(sm2.current_state == GameState.OVERWORLD and mf.guest is None and
          [m.name for m in sm2.get_party().members] == ["Marco", "Brakka"],
          "and puts him back on his own map with his own party")
    check(not hasattr(sm2.get_party(), "_coop_home"), "with nothing of the fight left on it")
    after2 = json.loads(marco_file.read_text(encoding="utf-8"))
    check(names_in(after2) == ["Brakka"], "his save after the dropped fight is still his own party")

    # ---------------------------------------------------------------- back to solo: load where he left off
    zm.player_x, zm.player_y = 71, 133
    sm2.save_game()
    ms.stop(quiet=True)
    want = {"level": sm2.player.level, "xp": sm2.player.experience,
            "copper": sm2.get_party().copper,
            "party": [m.name for m in sm2.get_party().members],
            "gear": {m.name: gear_of(m) for m in sm2.get_party().members},
            "bar": bar_of(sm2.player), "pos": (71, 133), "zone": zm.current_zone.name}
    # mess the live game up, so the load has to put it all back
    zm.player_x, zm.player_y = 10, 10
    sm2.player.experience = 0
    sm2.player.hotbar[9] = None
    with contextlib.redirect_stdout(io.StringIO()):
        ok = sm2.load_game("save_slot_3.json")
    check(ok, "Marco, solo now, loads his slot 3")
    p = sm2.player
    got = {"level": p.level, "xp": p.experience,
           "copper": sm2.get_party().copper,
           "party": [m.name for m in sm2.get_party().members],
           "gear": {m.name: gear_of(m) for m in sm2.get_party().members},
           "bar": bar_of(p), "pos": (zm.player_x, zm.player_y), "zone": zm.current_zone.name}
    for k in want:
        check(got[k] == want[k], f"{k} is where he left it ({got[k] if k not in ('gear', 'bar') else 'match'})"
              if got[k] == want[k] else f"{k}: saved {want[k]}, loaded {got[k]}")
    check(p.hotbar[9] is not None and getattr(p.hotbar[9], "quantity", 0) == pot.quantity,
          f"the potion on his bar is the same stack ({getattr(p.hotbar[9], 'quantity', None)} left)")
    check(not any(getattr(m, "_coop_owner", None) for m in sm2.get_party().members),
          "no co-op leftovers on any of his characters")

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
