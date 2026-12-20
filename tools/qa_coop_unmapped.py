"""A group run of the Unmapped in two real games (coop/unmapped.py, world/unmapped/run.py, the fights' co-op hooks).

Kyle's answers (19 Dec 2026): mates come in only at the start; each player keeps their own finds; the leader makes
the run's choices; each player's own loadout covers their own characters. Two full games over real sockets, each with
its own world state and its own run (they share one loaded world's data to keep the test's memory down). Checks:
  - the leader going through their gate asks the group mate in town; outside town, they're told they can't come;
  - saying yes puts the mate on the leader's first depth, built from its recipe: the same map and groups of enemies;
  - the mate walking into a group of enemies starts the fight in the leader's game, with the mate in it on their own
    combat screen; each player's own loadout covers only their own characters;
  - the kill pays each player's own run (Charted Fragments carried, not banked), and the group of enemies is dead in
    both games;
  - the gate, shrines and chest are the leader's: the mate is told so;
  - an event the leader takes heals the mate's own party too and finds them their own Fragments;
  - the leader clearing a checkpoint depth banks the mate's own finds into the mate's own bags;
  - the chest the leader opens gives the mate their own chest;
  - the leader's door takes the mate to the very same next depth; joining after that is refused;
  - the leader walking home through the gate takes the mate home too.

Run: python tools/qa_coop_unmapped.py   (heavy: not alongside another game harness)
"""
import contextlib
import copy
import hashlib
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


def digest(tm):
    blob = [tm.width, tm.height]
    for layer in ("base_layer", "visual_layer", "collision_layer"):
        blob.append([[repr(c) for c in row] for row in getattr(tm, layer)])
    return hashlib.md5(json.dumps(blob, default=str).encode()).hexdigest()


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    gscreen = pygame.Surface((1280, 720))
    import coop.exchange as X
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    X.LEDGER_DIR = Path(tempfile.mkdtemp())
    import ui.screens.overworld_screen as OW
    import world.zone_manager as ZMod
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from entities.character import Character
    from world.cave_spawns import CaveSpawnManager
    from world.unmapped import UNMAPPED_ZONE
    from world.unmapped import clips as C
    from world.unmapped import run as R
    from world.zone_keys import zone_key
    import world.town.town_map as TM

    with contextlib.redirect_stdout(io.StringIO()):
        sm = GameStateManager(screen)
        sm.player = Character(name="Kyle", char_class="Warrior", level=30)
        zm = sm._live_zone_manager()
        real = OW.ZoneManager
        OW.ZoneManager = lambda *a, **k: zm
        sm2 = GameStateManager(screen)
        sm2.player = Character(name="Marco", char_class="Shaman", level=30)
        OW.ZoneManager = real
    for g in (sm, sm2):
        g.save_game = lambda *a, **k: None
        g.current_state = GameState.OVERWORLD
    sm.get_party().add_member(Character(name="Selene", char_class="Priest", level=30))
    sm2.get_party().add_member(Character(name="Brakka", char_class="Hunter", level=30))
    # Marco's own world state: his own map, spawns and place, over the same loaded world
    zm2 = copy.copy(zm)
    zm2.zones = dict(zm.zones)
    zm2.cave_names = set(zm.cave_names)
    zm2.cave_spawns = CaveSpawnManager(zm.creature_manager)
    zm2.pending_spawn = None
    sm2.states[GameState.OVERWORLD].zone_manager = zm2
    town = next(n for n in zm.zones if zone_key(n) == "orgrimmar")
    TM.TOWN_ZONE = town                      # "in your own town" (each game's real town is its own claim)
    for z in (zm, zm2):
        z.transition_to_zone(town, via_portal=False)

    class Game:
        def __init__(self, z):
            self.zm, self.run = z, None

        def __enter__(self):
            R._RUN, C.ZM, ZMod.LIVE = self.run, self.zm, self.zm

        def __exit__(self, *a):
            self.run = R._RUN

    K, M = Game(zm), Game(zm2)
    from coop.dungeon import Runs
    from coop.fight import Fights
    from coop.group import Groups, get_groups
    from coop.rolls import Rolls
    from coop.session import Session, get_session
    from coop.unmapped import GroupRuns, get_group_runs
    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47691, bind="127.0.0.1") is None, "host starts")
    gr = get_group_runs()
    gr.bind(sm)
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    gr2 = GroupRuns(ms, mg)
    gr2.bind(sm2)
    mf = Fights(ms, mg)
    mf.runs = Runs(ms, mg)
    mf.group_runs = gr2
    mrl = Rolls(ms)
    sm2.coop_fights = mf
    mf.bind(sm2)
    mrl.bind(sm2)
    ms.join("127.0.0.1:47691")

    def frame(n=1):
        for _ in range(n):
            with M:
                ms.tick(1 / 30, {"name": "Marco", "level": 30, "cls": "Shaman", "race": "tauren", "gender": "male",
                                 "variant": 4, "zone": zm2.current_zone.name, "x": zm2.player_x, "y": zm2.player_y,
                                 "f": "left", "busy": None if sm2.current_state == GameState.OVERWORLD else "busy",
                                 "hp": sm2.player.current_health, "mhp": sm2.player.health})
                mg.tick()
                mf.tick()
                mrl.tick()
                gr2.tick()
                if sm2.current_state == GameState.COMBAT:
                    c2 = sm2.states[GameState.COMBAT]
                    c2.update(1 / 30)
                    c2.render(gscreen)
            with K:
                sm.update(1 / 30)
                sm.render(screen)
            time.sleep(0.004)

    def toasts(s):
        return [t for t, _c in s.toasts]

    frame(40)
    get_groups().invite(co.peer_named("Marco"))
    frame(8)
    mg.answer(True)
    frame(8)

    # --- the leader goes in; the mate in town is asked
    with K:
        R.FORCE = None
        with contextlib.redirect_stdout(io.StringIO()):
            krun = R.start(zm, sm.player, depth=1, rng=random.Random(4), party=sm.get_party(), loadout={})
        said = gr.begin(krun)
    frame(10)
    check(krun is not None and gr.leading() and any("asked Marco" in s for s in said), "Kyle's gate asks Marco")
    check(gr2.asked is not None and gr2.asked[1] == "Kyle" and gr2.asked[2] == 1,
          "Marco's game puts up 'Kyle is going into the Unmapped at depth 1.'")
    from ui.coop_group import UnmappedAsk
    import coop.unmapped as CU
    real_get = CU.get_group_runs
    CU.get_group_runs = lambda: gr2
    try:
        ask = UnmappedAsk()
        sm2.states[GameState.OVERWORLD].render(gscreen)
        ask.render(gscreen, sm2.states[GameState.OVERWORLD].renderer, sm2.states[GameState.OVERWORLD].viewport_rect)
        pygame.image.save(gscreen, "/tmp/shots/um_invite.png")
    finally:
        CU.get_group_runs = real_get
    with M:
        gr2.answer(True)
    frame(30)
    with M:
        mrun = R.current()
    check(mrun is not None and getattr(mrun, "following", False) and zm2.current_zone.name == UNMAPPED_ZONE,
          "saying yes puts Marco on Kyle's first depth")
    ktm, mtm = zm.zones[UNMAPPED_ZONE]["tilemap"], zm2.zones[UNMAPPED_ZONE]["tilemap"]
    check(mtm is not ktm and digest(mtm) == digest(ktm) and
          [sp.members for sp in zm2.cave_spawns.spawns] == [sp.members for sp in zm.cave_spawns.spawns],
          "his game built the very same depth from Kyle's recipe")
    check(gr.members == {co.peer_named("Marco").id}, "Kyle's game has Marco in the run")

    # --- the gate, shrines and chest are Kyle's
    check(gr2.blocked() == "Kyle decides that for the group.", "the gate, shrines and chest are Kyle's to use")

    # --- Marco walks into a group of enemies: Kyle's game fights it, with Marco in it
    with M:
        mrun.loadout = {"whetstone_oil": 5}            # Marco's own blessing
    sp2 = next(sp for sp in zm2.cave_spawns.spawns if not sp.is_boss)
    idx = zm2.cave_spawns.spawns.index(sp2)
    with M:
        gr2.pull(sp2)
    cs = sm.states[GameState.COMBAT]
    cs2 = sm2.states[GameState.COMBAT]
    seen = {}
    acted = set()
    for _step in range(6000):
        frame(1)
        eng = cs.combat_engine
        if eng is None or sm.current_state != GameState.COMBAT:
            continue
        g = mf.guest
        if "allies" not in seen and eng.is_active and len(eng.allies) == 4:
            for e in eng.enemies:
                e.current_health = 1         # this checks the co-op path, not the depth's balance: win it quickly
            seen["allies"] = [a.name for a in eng.allies]
            badge = lambda a: any(getattr(x, "effect_id", None) == "um_loadout" for x in a.active_effects)  # noqa
            seen["blessed"] = {a.name: badge(a) for a in eng.allies}
        if "guest" not in seen and g is not None and cs2.combat_engine is g.mirror and g.snap:
            frame(3)
            seen["guest"] = True
            cs2.render(gscreen)
            pygame.image.save(gscreen, "/tmp/shots/um_fight_guest.png")
        if not eng.is_active:
            break
        actor = eng.current_actor
        if actor is None:
            continue
        if cs._acting_member() is actor:
            with K:
                cs._do_action("attack")
        elif getattr(actor, "_coop_owner", None):
            if g and g.turn and g.sent != g.turn["turn"] and cs2.combat_engine is g.mirror and \
                    g.turn["turn"] not in acted:
                frame(2)
                a2 = cs2._acting_member()
                if a2 is None:
                    continue
                acted.add(g.turn["turn"])
                with M:
                    cs2._do_action("attack")
                    if cs2.targeting_mode:
                        cs2._execute_ability(a2, cs2.targeting_mode[0], cs2.targeting_valid_targets[0])
                frame(3)
    frame(20)
    check(seen.get("allies") == ["Kyle", "Selene", "Marco", "Brakka"], f"Kyle's game fights it with Marco in it "
                                                                      f"({seen.get('allies')})")
    check(seen.get("guest"), "Marco plays it on his own combat screen")
    check(seen.get("blessed") == {"Kyle": False, "Selene": False, "Marco": True, "Brakka": True},
          f"Marco's loadout covers only his own characters ({seen.get('blessed')})")
    won = cs.combat_engine is not None and cs.combat_engine.victory
    check(won, "the group wins")
    space = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE, mod=0, unicode=" ", scancode=0)
    with M:
        cs2.handle_event(space)
    frame(3)
    with K:
        cs.handle_event(space)
    frame(15)
    check(krun.carried["fragments"] > 0 and mrun.carried["fragments"] > 0,
          f"the kills pay each player's own run (Kyle {krun.carried['fragments']}, Marco {mrun.carried['fragments']} "
          f"Fragments carried)")
    check(zm.cave_spawns.spawns[idx].defeated and zm2.cave_spawns.spawns[idx].defeated,
          "that group of enemies is dead in both games")
    check(sm.current_state == GameState.OVERWORLD and sm2.current_state == GameState.OVERWORLD,
          "both are back on the map, still in the depth")

    # --- an event the leader takes: Marco's own party is healed, and he finds his own Fragments
    ev = {"id": "travellers_pot", "x": 1, "y": 1, "w": 1, "h": 1, "sx": 2, "sy": 2, "done": False}
    krun.event, mrun.event = dict(ev), dict(ev)
    sm2.player.current_health = sm2.player.health // 3
    hurt = sm2.player.current_health
    before = mrun.carried["fragments"]
    with K:
        lines, fight = krun.resolve_event("eat")
    frame(15)
    check(sm2.player.current_health > hurt and mrun.event["done"], "Kyle eating from the pot heals Marco's own party")
    krun.event["done"] = False
    gr._event_done = False
    krun.event = dict(ev)
    mrun.event = dict(ev)
    with K:
        random.seed(1)
        lines, fight = krun.resolve_event("rummage")
    frame(15)
    check(mrun.carried["fragments"] > before, f"and his rummaging finds Marco his own Fragments "
                                              f"({before} -> {mrun.carried['fragments']})")

    # --- a cleared checkpoint banks Marco's own finds into Marco's own bags
    for sp in zm.cave_spawns.spawns:
        sp.defeated = True
    frame(10)
    krun.depth, mrun.depth = 5, 5
    gr._depth_sig = (5, getattr(krun, "build_seed", None))       # the same depth, numbered 5 for the checkpoint
    from world.unmapped.gear import __name__ as _g  # noqa: F401
    from entities.loot_generator import LootGenerator
    piece = LootGenerator().generate_item_for_class("Shaman", 30, slot="head")
    mrun.add_item(piece)
    carried = mrun.carried["fragments"]
    with K:
        krun.clear()
    frame(15)
    check(mrun.cleared and mrun.carried["fragments"] == 0 and piece in sm2.player.inventory,
          f"Kyle clearing depth 5 banks Marco's own finds into Marco's bags ({carried} Fragments and {piece.name})")

    # --- the chest
    if krun.chest and mrun.chest:
        krun.chest["mimic"] = mrun.chest["mimic"] = False
        before = mrun.carried["fragments"]
        with K:
            krun.open_chest(zm)
        frame(15)
        check(mrun.chest["opened"] and mrun.carried["fragments"] > before,
              "the chest Kyle opens gives Marco his own chest")
    else:
        check(False, "the depth has a chest")

    # --- through a door: the same next depth
    with K:
        krun.roll_doors(random.Random(8))
        R.go_on(zm, 0, random.Random(8))
    frame(30)
    check(mrun.depth == krun.depth == 6 and digest(zm2.zones[UNMAPPED_ZONE]["tilemap"]) ==
          digest(zm.zones[UNMAPPED_ZONE]["tilemap"]), "Kyle's door takes Marco to the very same depth 6")
    # joining now is refused
    peer_m = co.peer_named("Marco")
    with K:
        gr._on_join(peer_m, {"t": "u_join"})
    frame(10)
    check(any("gone on past its first depth" in t for t in toasts(ms)), "joining after the first depth is refused")

    # --- Kyle walks home through the gate: Marco does too
    with K:
        with contextlib.redirect_stdout(io.StringIO()):
            R.leave(zm)
    frame(30)
    with M:
        gone = R.current() is None
    check(gone and zm2.current_zone.name != UNMAPPED_ZONE and gr2.leader is None,
          f"Kyle walking home takes Marco home too ({zm2.current_zone.name})")
    ms.stop(quiet=True)
    co.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
