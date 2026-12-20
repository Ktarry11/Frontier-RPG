"""A group mate's game rebuilds the leader's Unmapped depth exactly (world/unmapped/run.Run.spec and enter_spec).

One real game. For depths from shallow to deep and strange (mirrored, stitched, strays), the leader's game builds a
depth the ordinary way; its recipe goes through JSON as it would over the network; a follower's run builds it from
that. Checks the two maps are the same tile for tile in every layer, with the same landmarks (the gate, the chest, the
event), the same groups of enemies with how the depth dressed them, the same way on and start, the run's shared state
(affixes, curses, blessings found, the boss), and that the follower's own run keeps its own track, level and loadout.
Then through a door: the next depth matches too. Also: a curse arriving takes effect on the follower's own banking.

Run: python tools/qa_coop_unmapped_spec.py   (heavy: one full game)
"""
import contextlib
import hashlib
import io
import json
import os
import random
import sys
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
    for layer in ("base_layer", "visual_layer", "collision_layer", "interaction_layer"):
        blob.append([[repr(c) for c in row] for row in getattr(tm, layer)])
    blob.append(sorted(repr(sorted(lm.items())) for lm in tm.landmarks))
    return hashlib.md5(json.dumps(blob, default=str).encode()).hexdigest()


def packs(tm):
    return [(tuple(map(tuple, sp.members)), sp.is_boss, sp.defeated, json.dumps(getattr(sp, "unmapped", {}),
                                                                                sort_keys=True))
            for sp in tm.unmapped_spawns]


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    from core.game_state import GameStateManager
    from entities.character import Character
    from world.unmapped import UNMAPPED_ZONE
    from world.unmapped import run as R
    with contextlib.redirect_stdout(io.StringIO()):
        g = GameStateManager(screen)
        g.player = Character(name="Kyle", char_class="Warrior", level=60)
        zm = g._live_zone_manager()
    party = g.get_party()
    marco = Character(name="Marco", char_class="Shaman", level=52)

    def tm_now():
        return zm.zones[UNMAPPED_ZONE]["tilemap"]

    events = 0
    for depth, seed in ((1, 11), (35, 7), (90, 3), (150, 5), (200, 9), (12, 21), (60, 22), (120, 23)):
        rng = random.Random(seed)
        with contextlib.redirect_stdout(io.StringIO()):
            lead = R.start(zm, g.player, depth=1, rng=rng, party=party, loadout={})
        if lead is None:
            check(False, f"the leader's run starts (depth {depth})")
            continue
        if depth > 1:
            # walk the leader's run down to this depth the ordinary way, through doors
            lead.depth = depth - 1
            lead.cleared = True
            lead.curses = ["unbanked"] if depth >= 90 else []
            lead.blessings = ["keen_eye"] if depth >= 35 else []
            lead.roll_doors(rng)
            with contextlib.redirect_stdout(io.StringIO()):
                R.go_on(zm, 0, rng)
        want_tm, want_packs = digest(tm_now()), packs(tm_now())
        want_start = (zm.player_x, zm.player_y)
        spec = json.loads(json.dumps(lead.spec(zm)))
        weird = bool((spec["door"] or {}).get("weird"))
        events += 1 if spec.get("event") else 0
        R._RUN = None
        with contextlib.redirect_stdout(io.StringIO()):
            fol = R.start_follow(zm, marco, spec, party=None, loadout={"keen_edge": 3})
        check(fol is not None and fol.following, f"depth {lead.depth}: the follower's run starts from the recipe")
        if fol is None:
            continue
        check(digest(tm_now()) == want_tm, f"depth {lead.depth}{' (strange)' if weird else ''}: the same map, tile for "
                                           f"tile, with the same gate, chest and event")
        check(packs(tm_now()) == want_packs and [tuple(map(tuple, sp.members)) for sp in zm.cave_spawns.spawns] ==
              [p[0] for p in want_packs], f"depth {lead.depth}: the same groups of enemies, dressed the same")
        check((zm.player_x, zm.player_y) == want_start and fol.way_on == lead.way_on and fol.chest == {
            k: v for k, v in (lead.chest or {}).items() if k != "look"} and fol.event == lead.event,
              f"depth {lead.depth}: the same start, way on, chest and event")
        check(fol.boss == lead.boss and fol.affixes == lead.affixes and fol.blessings == lead.blessings and
              fol.curses == lead.curses, f"depth {lead.depth}: the run's shared state ({len(fol.affixes)} affixes)")
        check(fol.track == lead.track and fol.level == 52 and fol.loadout == {"keen_edge": 3} and
              fol.carried == {"items": [], "fragments": 0, "goods": {}},
              f"depth {lead.depth}: the follower's run is their own (level, loadout, nothing carried)")
        if "unbanked" in lead.curses:
            check(fol.skip_bank, "a curse arriving works on the follower's own banking (the Unbanked)")
        # through a door: the leader goes on, the follower follows
        R._RUN = lead
        lead.cleared = True
        lead.roll_doors(rng)
        with contextlib.redirect_stdout(io.StringIO()):
            R.go_on(zm, len(lead.doors) - 1, rng)
        want_tm2, want_packs2 = digest(tm_now()), packs(tm_now())
        spec2 = json.loads(json.dumps(lead.spec(zm)))
        R._RUN = fol
        with contextlib.redirect_stdout(io.StringIO()):
            ok = R.go_follow(zm, spec2)
        check(ok and fol.depth == lead.depth and digest(tm_now()) == want_tm2 and packs(tm_now()) == want_packs2,
              f"through a door to depth {lead.depth}: the follower's next depth matches too")
        events += 1 if spec2.get("event") else 0
        R._RUN = None

    check(events >= 2, f"shrines and events were among them ({events} rebuilt)")
    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
