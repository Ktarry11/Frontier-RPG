"""Shared dungeon runs (coop/dungeon.py), the door into the leader's run, and waking together after a world wipe.

Two real co-op sessions on localhost, each game with its own small world (a real spawn manager and real packs,
portals and the two parts of Uldaman). Checks:
  - the leader walking into a dungeon starts the run, and the group hears about it;
  - the door into that dungeon takes a follower into the run, the way the leader went in (normal or heroic), and
    doors to other dungeons, or between parts of the run, are left alone;
  - inside, the follower sees the leader's packs, not their own; a part the follower reaches first is laid out by
    their game and becomes the run's, and the leader walking in later sees that same layout;
  - a follower walking into a pack starts the fight in the leader's game, with that pack; the pack dies for
    everyone; a busy leader says so and the pack waits; everyone in the run is called to the fight, wherever they
    stand, and a follower in another part of the run can join it;
  - the leader walking out ends the run and puts the follower outside the door; passing the lead on lets them carry
    on where they are; a leader whose game drops is waited for, then the follower is put outside the door;
  - a wipe out in the world wakes the group at the fight host's spirit healer.

Run: python tools/qa_coop_dungeon.py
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
PART1, PART2, OUTSIDE = "Uldaman", "Uldaman: The Hall of Records", "Badlands"


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


class _Map:
    def __init__(self, name, w=60, h=60):
        self.name, self.width, self.height = name, w, h

    def is_walkable(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height


class _ZM:
    """A world: the parts it's in, its own spawn manager, and doors between them."""

    def __init__(self, cm, seed):
        from world.cave_spawns import CaveSpawnManager
        self.cave_spawns = CaveSpawnManager(cm)
        self.creature_manager = cm
        self.zones = {n: _Map(n) for n in (PART1, PART2, OUTSIDE, "Ragefire Chasm")}
        self.cave_names = {PART1, PART2, "Ragefire Chasm"}
        self.portal_manager = types.SimpleNamespace(_lookup={(OUTSIDE, 30, 40): (PART1, 5, 5),
                                                             (PART1, 50, 50): (PART2, 3, 3)})
        self.current_zone = self.zones[OUTSIDE]
        self.player_x, self.player_y = 30, 41
        self.pending_spawn = None
        self.seed = seed
        self.names = None

    def is_in_cave(self):
        return self.current_zone.name in self.cave_names

    def get_player_pos(self):
        return self.player_x, self.player_y

    def transition_to_zone(self, name, x, y, via_portal=True):
        """Lay out a part as the game does on entry (its own random packs), then the co-op hook."""
        import random
        from world.cave_spawns import SpawnPoint
        self.current_zone = self.zones[name]
        self.player_x, self.player_y = x, y
        self.cave_spawns.cave_name = name
        if name in self.cave_names:
            rnd = random.Random(f"{self.seed}:{name}")
            self.cave_spawns.spawns = []
            for i in range(6):
                x0, y0 = rnd.randint(8, 50), rnd.randint(8, 50)
                pack = [(x0 + k, y0, rnd.choice(self.names), 40) for k in range(3)]
                self.cave_spawns.spawns.append(SpawnPoint(x0, y0, pack[0][2], level=40, members=pack))
        else:
            self.cave_spawns.spawns = []
        from coop.dungeon import get_runs
        runs = self.runs if hasattr(self, "runs") else get_runs()
        runs.on_zone(self)
        self.pending_spawn = None


class _SM:
    def __init__(self, zm, name, level=40):
        from core.game_states import GameState
        self.player = types.SimpleNamespace(name=name, level=level)
        self.current_state = GameState.OVERWORLD
        self.states = {GameState.OVERWORLD: types.SimpleNamespace(zone_manager=zm)}
        self.current_enemy, self.current_enemies = None, []

    def transition_to(self, state, **_k):
        self.current_state = state


def main():
    pygame.init()
    pygame.display.set_mode((320, 200))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    from core.game_states import GameState
    from coop import dungeon as D
    from coop.fight import Fights, get_fights
    from coop.group import Groups, get_groups
    from coop.session import Session, get_session
    from world.creature_manager import CreatureManager
    with contextlib.redirect_stdout(io.StringIO()):
        cm = CreatureManager()
    names = sorted(n for n, d in cm.creatures.items() if not d.get("is_boss") and
                   35 <= (d.get("level_range") or [0, 0])[0] <= 45)[:8]
    kzm, mzm = _ZM(cm, "kyle"), _ZM(cm, "marco")
    kzm.names = mzm.names = names
    ksm, msm = _SM(kzm, "Kyle"), _SM(mzm, "Marco")

    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47671, bind="127.0.0.1") is None, "host starts")
    kr = D.get_runs()
    kr.bind(ksm)
    kzm.runs = kr
    ms = Session()
    ms._name = "Marco"
    mg = Groups(ms)
    mr = D.Runs(ms, mg)
    mr.bind(msm)
    mzm.runs = mr
    mf = Fights(ms, mg)
    mf.runs = mr
    mf.bind(msm)
    ms.join("127.0.0.1:47671")

    def pump(secs=0.4):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            for s, zm in ((co, kzm), (ms, mzm)):
                s.tick(1 / 30, {"name": s._name, "level": 40, "cls": "Warrior", "race": "orc", "gender": "male",
                                "variant": 1, "zone": zm.current_zone.name, "x": zm.player_x, "y": zm.player_y,
                                "f": "down", "busy": None})
            get_groups().tick()
            mg.tick()
            kr.tick()
            mr.tick()
            time.sleep(0.01)

    def toast():
        return ms.toasts[-1][0] if ms.toasts else ""

    pump(0.8)
    get_groups().invite(co.peer_named("Marco"))
    pump(0.3)
    mg.answer(True)
    pump(0.5)

    # --- the leader goes in
    kzm.transition_to_zone(PART1, 5, 5)
    pump(0.5)
    check(kr.leading(PART1) and mr.theirs and mr.theirs["run"] == PART1 and PART1 in mr.theirs["parts"],
          "Kyle walking into Uldaman starts his run, and Marco's game hears of it")
    check(mr.run_at_door(PART1) == (PART1, "normal", "Kyle"), "the Uldaman door is Kyle's run for Marco")
    check(mr.run_at_door("Ragefire Chasm") is None, "another dungeon's door isn't")

    # --- the follower walks in: the leader's packs, not his own
    mzm.transition_to_zone(PART1, 5, 5)
    pump(0.2)
    lay = lambda zm: [tuple(m[:3]) for sp in zm.cave_spawns.spawns for m in sp.members]   # noqa: E731
    check(lay(mzm) == lay(kzm) and lay(mzm), "inside, Marco sees exactly Kyle's packs")

    # --- a part the follower reaches first
    mzm.transition_to_zone(PART2, 3, 3)
    pump(0.5)
    seeded = lay(mzm)
    check(PART2 in kr.points and [tuple(m[:3]) for sp in kr.points[PART2] for m in sp.members] == seeded,
          "Marco reaching the Hall of Records first lays it out for the run")
    kzm.transition_to_zone(PART2, 3, 3)
    pump(0.3)
    check(lay(kzm) == seeded, "and Kyle walking in later finds that same layout")
    kzm.transition_to_zone(PART1, 5, 5)
    pump(0.4)

    # --- everyone in the run is called, wherever they stand; a follower elsewhere in the run can join
    mates = get_fights().mates_nearby(PART1, 5, 5)
    check([p.name for p in mates] == ["Marco"], f"Kyle's fights call Marco from the other part ({[p.name for p in mates]})")
    peer_k = next(p for p in ms.peers.values() if p.name == "Kyle")
    check(mf._guest_ok(peer_k, {"zone": PART1}), "and Marco's game will join a fight there")
    check(not mf._guest_ok(peer_k, {"zone": OUTSIDE}), "but not one outside the run")

    # --- a follower's pull is the leader's fight
    mzm.transition_to_zone(PART1, 5, 5)
    pump(0.3)
    sp = mzm.cave_spawns.spawns[2]
    want = [m[2] for m in sp.members]
    ksm.current_state = GameState.COMBAT                    # busy first
    mr.pull(PART1, sp)
    pump(0.4)
    check("can't start that fight right now" in toast() and not kzm.cave_spawns.spawns[2].defeated,
          f"a busy leader says so, and the pack waits ({toast()})")
    ksm.current_state = GameState.OVERWORLD
    sp.lurking = False
    mr.pull(PART1, sp)
    pump(0.4)
    got = [m.name for m in (ksm.current_enemies or [])]
    check(ksm.current_state == GameState.COMBAT and got == want and kzm.pending_spawn is kzm.cave_spawns.spawns[2],
          f"Marco walking into a pack starts that fight in Kyle's game ({got})")
    check(getattr(ksm, "coop_fight_zone", None) == PART1, "and the fight counts in the part the pack stood in")
    ksm.current_state = GameState.OVERWORLD                 # won
    pump(0.5)
    mzm.transition_to_zone(PART2, 3, 3)                     # a pack in the part Kyle isn't in
    pump(0.3)
    sp2 = next(p for p in mzm.cave_spawns.spawns if not p.defeated)
    ksm.__dict__.pop("coop_fight_zone", None)
    mr.pull(PART2, sp2)
    pump(0.4)
    check(ksm.current_state == GameState.COMBAT and ksm.coop_fight_zone == PART2 and kzm.current_zone.name == PART1,
          "a pull in the other part is fought in Kyle's game and counts in that part")
    ksm.current_state = GameState.OVERWORLD
    pump(0.3)
    mzm.transition_to_zone(PART1, 5, 5)
    pump(0.3)
    check(mzm.cave_spawns.spawns[2].defeated and kzm.cave_spawns.spawns[2].defeated,
          "the pack is dead in both games")
    mzm.transition_to_zone(PART2, 3, 3)
    mzm.transition_to_zone(PART1, 5, 5)
    pump(0.2)
    check(mzm.cave_spawns.spawns[2].defeated, "and stays dead walking back in")

    # --- the leader walks out: the run's over, the follower is put outside the door
    kzm.transition_to_zone(OUTSIDE, 30, 41)
    pump(0.5)
    check(mr.theirs is None and mzm.current_zone.name == OUTSIDE and
          max(abs(mzm.player_x - 30), abs(mzm.player_y - 40)) <= 1 and (mzm.player_x, mzm.player_y) != (30, 40),
          f"Kyle walking out puts Marco outside the door ({mzm.current_zone.name} {mzm.get_player_pos()})")
    check("so the run's over" in toast(), f"and says why ({toast()})")

    # --- passing the lead on: the follower carries on where they are
    kzm.transition_to_zone(PART1, 5, 5)
    pump(0.4)
    mzm.transition_to_zone(PART1, 5, 5)
    pump(0.3)
    get_groups().promote(co.peer_named("Marco"))
    pump(0.6)
    check(kr.run is None and mzm.current_zone.name == PART1 and "carry on in your own" in toast(),
          f"passing the lead on leaves Marco where he is ({toast()})")

    # --- the heroic door: in the way the leader went in
    from ui.screens.overworld_screen import OverworldScreen
    mr.theirs = {"run": "Ragefire Chasm", "mode": "heroic", "parts": {}, "leader": "x", "name": "Kyle"}
    tm = types.SimpleNamespace(heroic_locks={}, heroic_run=None, heroic_outer=None, timewalk_run=None,
                               timewalk_locks={})
    seen = []
    fake = types.SimpleNamespace(
        zone_manager=types.SimpleNamespace(current_zone=_Map(OUTSIDE),
                                           transition_to_zone=lambda *a, **k: seen.append(a)),
        state_manager=types.SimpleNamespace(get_party=lambda: None), _travel_manager=lambda: tm,
        _notify=lambda text, *a, **k: seen.append(text))
    import coop.dungeon as Dmod
    real_get = Dmod.get_runs
    Dmod.get_runs = lambda: mr
    try:
        used = OverworldScreen._coop_run_door(fake, ("Ragefire Chasm", 4, 4))
    finally:
        Dmod.get_runs = real_get
    check(used and tm.heroic_run == "Ragefire Chasm" and ("Ragefire Chasm", 4, 4) in seen and
          "You join Kyle's heroic run of Ragefire Chasm." in seen,
          "Kyle's heroic run's door takes Marco in heroic, with the day's lockout")
    mr.theirs = None

    # --- a leader whose game drops: waited for, then out the door
    D.WAIT_FOR = 0.6
    kzm.transition_to_zone(OUTSIDE, 30, 41)
    mzm.transition_to_zone(PART1, 5, 5)                     # Marco leads now; Kyle follows him in
    pump(0.5)
    kzm.transition_to_zone(PART1, 5, 5)
    pump(0.5)
    check(kr.theirs is not None and kr.theirs["name"] == "Marco", "Kyle follows Marco's run")
    ms.stop(quiet=True)
    pump(0.4)
    co_toasts = [t for t, _c in co.toasts]
    check(any("Waiting up to two minutes" in t for t in co_toasts) and kzm.current_zone.name == PART1,
          "Marco's game dropping: Kyle waits in the run")
    pump(0.8)
    co_toasts = [t for t, _c in co.toasts]
    check(kr.theirs is None and kzm.current_zone.name == OUTSIDE and any("didn't come back" in t for t in co_toasts),
          "then he's put outside the door")
    co.stop(quiet=True)

    # --- a world wipe wakes at the fight host's spirit healer
    from world.zone_manager import ZoneManager
    wz = types.SimpleNamespace(current_zone=_Map("Durotar"), player_x=10, player_y=10, zones={"Durotar": 1},
                               is_in_cave=lambda: False)
    wz.coop_wake = ["Durotar", 77, 88, "Razor Hill"]
    try:
        where = ZoneManager.respawn_point(wz)
    except Exception as exc:                                # noqa: BLE001
        where = repr(exc)
    check(where == ("Durotar", 77, 88, "Razor Hill") and "coop_wake" not in wz.__dict__,
          f"a world wipe wakes where the fight's host wakes, once ({where})")

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
