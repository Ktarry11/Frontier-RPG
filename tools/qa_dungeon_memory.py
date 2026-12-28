#!/usr/bin/env python3
"""A mythic wing's way out doesn't make you miss the last boss, and what's dead stays dead until you're outside (world/dungeon_memory.py).

    PYTHONPATH=.:tools python3 tools/qa_dungeon_memory.py [--all]

Every wing (a sample of twelve without --all): go into the dungeon, kill something, go in at the wing, and take the way out past the wing's last boss. With the dungeon's own last boss still up it must
put you back in the dungeon, at a spot you can walk on, with the dead still dead. With him down it must take you outside, and a new visit must be a full one.
"""
import contextlib
import io
import os
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        import pygame
        pygame.init()
        pygame.display.set_mode((1280, 720))
        from entities.character import Character
        from world.zone_manager import ZoneManager
        from world import mythic
        from world.hidden_zones import fast_exits
        from world.zone_classification import is_dungeon
        from world.travel_manager import get_travel_manager
        from tools.handbuilt_mythic_wings import OUTSIDE
        zm = ZoneManager()
    outs = {e[0]: e for e in fast_exits()}
    runs = sorted(mythic.WINGS)
    if "--all" not in sys.argv:
        runs = runs[::max(1, len(runs) // 12)]
    bad = []
    tm = get_travel_manager()
    for run in runs:
        wing, (where, _door, back) = mythic.WINGS[run]["zone"], OUTSIDE[run]
        last = mythic.final_boss(run)
        fx = outs.get(wing)
        if fx is None:
            bad.append(f"{run}: the wing has no way out")
            continue
        for down in (False, True):
            with contextlib.redirect_stdout(io.StringIO()):
                zm.transition_to_zone("Durotar", 60, 60)
                zm.transition_to_zone(where, *back)
                if not zm.cave_spawns.spawns:
                    continue
                dead = next((s for s in zm.cave_spawns.spawns if not s.is_boss), None)
                if dead:
                    dead.defeated = True
                if down:
                    boss = next((s for s in zm.cave_spawns.spawns if any(m[2] == last for m in s.members)), None)
                    if boss is None:
                        continue                            # he's on another floor of it: the first half covers this one
                    boss.defeated = True
                zm.transition_to_zone(wing, fx[1], fx[2])
                zm.player_x, zm.player_y = fx[1], fx[2]
                went = zm.try_use_portal()
            here = zm.current_zone.name
            if not went:
                bad.append(f"{run}: the way out does nothing")
            elif down and is_dungeon(here):
                bad.append(f"{run}: finished, and the way out still leads inside")
            elif not down:
                if here != where:
                    bad.append(f"{run}: it put you out in {here} with the last boss still up")
                elif not zm.current_zone.is_walkable(zm.player_x, zm.player_y):
                    bad.append(f"{run}: it put you in a wall")
                elif dead and not any(s.defeated for s in zm.cave_spawns.spawns):
                    bad.append(f"{run}: everything got up again")
                elif not zm.portal_said:
                    bad.append(f"{run}: it doesn't say why")
    with contextlib.redirect_stdout(io.StringIO()):
        zm.transition_to_zone("Durotar", 60, 60)
        zm.transition_to_zone(where, *back)
    if any(s.defeated for s in zm.cave_spawns.spawns):
        bad.append("a new visit isn't a full one")
    for b in bad:
        print("  -", b)
    print("dungeon memory:", "FAILED" if bad else f"OK ({len(runs)} wings)")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
