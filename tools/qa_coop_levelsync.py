"""Level sync in group fights (coop/levelsync.py, built on world/timewalking.py).

Kyle's answers (claude/coop_design.md): "Sync to the leader (higher players scale down to the content)" and "synced
down, you still get full rewards for your real level (grouping never worse than solo)". Two full games over real
sockets. Kyle leads the group at level 20 with Selene (30) in his party; Marco joins at 26 with Brakka (20). Checks:
everyone above 20 fights at 20 on both games (level, ability ranks, scaled gear) and nobody under it is scaled up; the
log says so; a save mid-fight writes the real characters; after the win everyone's back exactly as they were (level,
the very same gear, hotbar), Marco's game pays him the XP a solo level 26 Marco gets for those kills, and Selene's
own save on Kyle's side is her real self. Also: a party already timewalking is left to timewalking.

Run: python tools/qa_coop_levelsync.py   (heavy: not alongside another game harness)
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


def gear_ids(ch):
    return {k: id(v) for k, v in ch.equipment.slots.items() if v is not None}


def bar(ch):
    return [a if a is None or isinstance(a, str) else id(a) for a in list(ch.hotbar) + list(ch.extra_slots or [])]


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

    def game(name, cls, lv, recruit):
        with contextlib.redirect_stdout(io.StringIO()):
            if shared:
                real = OW.ZoneManager
                OW.ZoneManager = lambda *a, **k: shared["zm"]
            g = GameStateManager(screen)
            g.player = Character(name=name, char_class=cls, level=lv)
            if shared:
                OW.ZoneManager = real
            zm = g._live_zone_manager()
            shared.setdefault("zm", zm)
            zn = next(n for n in zm.zones if zone_key(n) == "durotar")
            if zm.current_zone is None or zm.current_zone.name != zn:
                zm.transition_to_zone(zn, via_portal=False)
        g.save_game = lambda *a, **k: None
        g.get_party().add_member(Character(name=recruit[0], char_class=recruit[1], level=recruit[2]))
        zm.player_x, zm.player_y = 60, 120
        g.current_state = GameState.OVERWORLD
        return g, zm, zn

    sm, zm, name = game("Kyle", "Warrior", 20, ("Selene", "Priest", 30))
    sm2, _zm2, _ = game("Marco", "Shaman", 26, ("Brakka", "Hunter", 20))
    from entities.loot_generator import LootGenerator
    lg = LootGenerator()
    selene = sm.get_party().members[1]
    marco, brakka = sm2.player, sm2.get_party().members[1]
    for ch, cls in ((selene, "Priest"), (marco, "Shaman"), (brakka, "Hunter")):
        for slot in ("head", "chest", "legs", "main_hand"):
            it = lg.generate_item_for_class(cls, ch.level, slot=slot)
            if it:
                ch.equipment.equip(it)
        ch._recalculate_derived_stats()
        ch.current_health = ch.health
    before = {c.name: {"lv": c.level, "gear": gear_ids(c), "bar": bar(c), "hp": c.health}
              for c in (selene, marco, brakka)}
    marco_save = marco.to_dict()
    brakka_save = brakka.to_dict()
    sm._save_system().save_dir = Path(tempfile.mkdtemp())
    sm.current_save_file = "character.json"
    sm.save_game = type(sm).save_game.__get__(sm)

    from coop.fight import Fights
    from coop.group import Groups, get_groups
    from coop.rolls import Rolls
    from coop.session import Session, get_session
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47651, bind="127.0.0.1") is None, "host starts")
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mf = Fights(ms, mg)
    mr = Rolls(ms)
    sm2.coop_fights = mf
    mf.bind(sm2)
    mr.bind(sm2)
    ms.join("127.0.0.1:47651")

    def frame(n=1):
        for _ in range(n):
            ms.tick(1 / 30, {"name": "Marco", "level": 26, "cls": "Shaman", "race": "tauren", "gender": "male",
                             "variant": 4, "zone": name, "x": 62, "y": 121, "f": "left", "busy": None,
                             "hp": marco.current_health, "mhp": marco.health})
            mg.tick()
            mf.tick()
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
    check(get_groups().leader() == co.id, "Kyle leads the group")
    cm = zm.creature_manager
    pool = sorted(n for n, d in cm.creatures.items() if not d.get("is_boss") and
                  18 <= (d.get("level_range") or [0, 0])[0] <= 22)
    random.seed(7)
    foes = [cm.spawn_creature(n, level=21, zone_name=None) for n in pool[:2]]
    for f in foes:
        f.current_health = max(1, f.max_health // 5)
    foe_names = [(f.name, f.level) for f in foes]
    sm.current_enemy, sm.current_enemies = foes[0], foes
    sm.transition_to(GameState.COMBAT)
    cs = sm.states[GameState.COMBAT]
    cs2 = sm2.states[GameState.COMBAT]
    seen = {}
    for _step in range(4000):
        frame(1)
        eng = cs.combat_engine
        if eng is None:
            continue
        g = mf.guest
        if "host" not in seen and eng.is_active:
            copy_m = next(c for c in eng.allies if c.name == "Marco")
            seen["host"] = {c.name: c.level for c in eng.allies}
            seen["host_gear"] = max((getattr(i, "item_level", 0) or 0) for i in copy_m.equipment.slots.values() if i)
            seen["host_log"] = [m for m in cs.message_log if "Level sync" in str(m)]
            seen["selene_scaled"] = any(getattr(i, "tw_original", None) for i in selene.equipment.slots.values() if i)
            sm.save_game()
            data = json.loads((sm._save_system().save_dir / "character.json").read_text(encoding="utf-8"))
            seen["kyle_save"] = {m["name"]: m["level"] for m in data["party"]["members"]}
            pygame.image.save(screen, "/tmp/shots/sync_host.png")
        if "guest" not in seen and g is not None and cs2.combat_engine is g.mirror and g.snap:
            frame(3)
            seen["guest"] = {c.name: c.level for c in g.mirror.allies}
            seen["guest_log"] = [m for m in cs2.message_log if "Level sync" in str(m)]
            seen["marco_save"] = marco.to_dict()["level"]
            seen["marco_learned_high"] = [a.ability_id for a in marco.ability_book.get_all_abilities()
                                          if getattr(a, "is_learned", False) and a.ranks and
                                          a.ranks[0]["level_req"] > 20]
            cs2.render(gscreen)
            pygame.image.save(gscreen, "/tmp/shots/sync_guest.png")
        if not eng.is_active:
            break
        actor = eng.current_actor
        if actor is None:
            continue
        if cs._acting_member() is actor:
            cs._do_action("attack")
        elif getattr(actor, "_coop_owner", None):
            if g and g.turn and g.sent != g.turn["turn"] and cs2.combat_engine is g.mirror:
                frame(2)
                cs2._do_action("attack")
                if cs2.targeting_mode:
                    cs2._execute_ability(cs2._acting_member(), cs2.targeting_mode[0],
                                         cs2.targeting_valid_targets[0])
                frame(3)
    frame(30)
    check(seen.get("host") == {"Kyle": 20, "Selene": 20, "Marco": 20, "Brakka": 20},
          f"on Kyle's game everyone above 20 fights at 20 ({seen.get('host')})")
    check(seen.get("host_gear", 99) <= 20, f"Marco's gear is worn at the leader's level (item level "
                                           f"{seen.get('host_gear')})")
    check(seen.get("selene_scaled"), "Kyle's own recruit wears scaled copies of her gear")
    check(seen.get("host_log") and "Selene and Marco" in seen["host_log"][0] and "level 20" in seen["host_log"][0],
          f"the log says who's synced ({(seen.get('host_log') or ['none'])[0]})")
    check(seen.get("kyle_save") == {"Selene": 30}, f"a save mid-fight writes Selene's real level ({seen.get('kyle_save')})")
    check(seen.get("guest") == {"Kyle": 20, "Selene": 20, "Marco": 20, "Brakka": 20},
          f"Marco's own screen shows the same ({seen.get('guest')})")
    check(seen.get("guest_log"), "and the same log line")
    check(seen.get("marco_save") == 26, "a save in Marco's game mid-fight writes him at 26")
    check(seen.get("marco_learned_high") == [], "nothing learned above 20 is in reach while synced")
    check(cs.combat_engine is not None and cs.combat_engine.victory, "the group won")
    g = mf.guest
    paid = getattr(getattr(g, "paid_engine", None), "exp_earned", None)
    space = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0)
    cs2.handle_event(space)
    frame(3)
    cs.handle_event(space)
    frame(3)
    after = {c.name: {"lv": c.level, "gear": gear_ids(c), "bar": bar(c), "hp": c.health}
             for c in (selene, marco, brakka)}
    for n in ("Selene", "Marco", "Brakka"):
        check(after[n] == before[n], f"{n} is back exactly as before (level {after[n]['lv']}, the same gear and bar)")
    check(not any(getattr(c, "_coop_synced", False) or getattr(c, "tw_saved", None)
                  for c in (selene, marco, brakka, sm.player)), "nobody is left scaled")

    # what a solo level 26 Marco gets for the same kills
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.combat_engine import CombatEngine
        ref = Character.from_dict(marco_save)
        ref.experience = 0
        from entities.party import Party
        foes2 = [cm.spawn_creature(n, level=lv, zone_name=None) for n, lv in foe_names]
        rp = Party(ref)
        rp.add_member(Character.from_dict(brakka_save))
        e2 = CombatEngine(ref, foes2[0], party=rp, enemies=foes2, zone=None)
        for f in foes2:
            f.current_health = 0
        e2._resolve_victory()
    check(paid is not None and paid > 0 and paid == e2.exp_earned,
          f"Marco's game paid him what his own party solo gets for those kills ({paid}, solo {e2.exp_earned})")

    # timewalking already on: level sync leaves it alone
    from coop.levelsync import sync, unsync
    from world import timewalking as TW
    tw = Character(name="Tess", char_class="Mage", level=40)
    TW.apply(tw, 30)
    check(sync([tw], 20) == 0 and tw.level == 30, "a timewalking character isn't synced again")
    unsync([tw])
    check(tw.level == 30 and tw.tw_saved, "and level sync never undoes a timewalk")
    ms.stop(quiet=True)
    co.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
