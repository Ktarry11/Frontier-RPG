#!/usr/bin/env python3
"""Next door on the zone map (2 Dec 2026).

    PYTHONPATH=. python3 tools/qa_map_next_door.py [--shots]

Kyle, 2 Dec 2026: "Maybe if we have some way to just look at adjacent zones on the map. Like we can click out of VoT to
the east and it shows durotar but as a grey map if we havent been there?" He picked the greyed-out real map. The zone
map (ui/screens/map_screen.py) draws an arrow at each open-world exit, from the "next" lists tools/bake_world_maps.py
writes, and clicking one shows that zone's map: grey with no detail until you've stood in it. This checks:
  1  no arrow ever leads into a hidden zone, sits on secret ground, or points at the Crossing or the Anchorage from
     anywhere else (the Crossing is found only by sailing north out of Booty Bay)
  2  every arrow's target is a placed zone, so its map can be shown
  3  the starting chains join up: VoT -> Durotar -> Orgrimmar, Deathknell -> Western Tirisfal, and the Quillboar
     Ground reaches the Barrens through the Taurajo camps
  4  the screen renders VoT with its arrow, Durotar grey and unvisited, and Durotar in colour once visited
     (--shots writes them to /tmp/next_door_*.png)
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

SURPRISE = {"The Crossing", "The Bloodsail Anchorage"}


def main():
    bad = []
    baked = json.loads((ROOT / "data/world/world_map_baked.json").read_text(encoding="utf-8"))["continents"]
    hidden = set(json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    from world.secrets import get_secrets
    sec = get_secrets()
    placed = {n for c in baked.values() for n in c["zones"]}
    links = 0
    for c in baked.values():
        for name, z in c["zones"].items():
            for n in z.get("next", []):
                links += 1
                to = n["to"]
                if to in hidden or n.get("via") in hidden:
                    bad.append(f"{name}: an arrow leads into hidden {to or n.get('via')}")
                if sec.is_secret_tile(name, n["x"], n["y"]):
                    bad.append(f"{name}: the arrow to {to} sits on secret ground")
                if to in SURPRISE and name not in SURPRISE:
                    bad.append(f"{name}: an arrow points at {to}, which is meant to be found by sailing")
                if to not in placed:
                    bad.append(f"{name}: the arrow to {to} goes to a zone with no map to show")

    def nxt(zone):
        for c in baked.values():
            z = c["zones"].get(zone)
            if z and z.get("next"):
                return {n["to"] for n in z["next"]}
        return set()
    for a, b in [("Valley of Trials", "Durotar"), ("Durotar", "Orgrimmar"), ("Durotar", "Valley of Trials"),
                 ("Deathknell", "Western Tirisfal"), ("The Quillboar Ground", "Central Barrens"),
                 ("The White Expanse", "The Shattered Reaches")]:
        if b not in nxt(a):
            bad.append(f"{a}'s map has no arrow to {b}")

    import pygame
    pygame.init()
    screen = pygame.display.set_mode((1, 1))
    from config import SCREEN_WIDTH, SCREEN_HEIGHT
    screen = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    from ui.screens.map_screen import MapScreen
    from world.zone_manager import ZoneManager
    from world.travel_manager import get_travel_manager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
        vot = zm.get_zone_by_name("Valley of Trials")
    zm.current_zone = getattr(vot, "tilemap", vot)

    class _SM:
        zone_manager = zm

        def transition_to(self, *_a):
            pass
    ms = MapScreen(_SM())
    tm = get_travel_manager()
    tm.visited_zones = {"Valley of Trials"}
    shots = "--shots" in sys.argv
    with contextlib.redirect_stdout(io.StringIO()):
        ms.render(screen)
    if not any(z == "Durotar" for _r, z in ms._next_rects):
        bad.append("VoT's map draws no arrow to Durotar")
    if shots:
        pygame.image.save(screen, "/tmp/next_door_vot.png")
    rect = next((r for r, z in ms._next_rects if z == "Durotar"), None)
    if rect:
        ms.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=rect.center))
    if ms.browse != "Durotar":
        bad.append("clicking VoT's arrow doesn't open Durotar's map")
    ms.render(screen)
    if shots:
        pygame.image.save(screen, "/tmp/next_door_durotar_grey.png")
    if not any(z == "Orgrimmar" for _r, z in ms._next_rects):
        bad.append("Durotar's grey map draws no arrow to Orgrimmar")
    tm.visited_zones = {"Valley of Trials", "Durotar"}
    ms.render(screen)
    if shots:
        pygame.image.save(screen, "/tmp/next_door_durotar_seen.png")
    ms.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_BACKSPACE, mod=0, unicode=""))
    if ms.browse is not None:
        bad.append("Backspace doesn't go back to your own zone's map")

    if bad:
        print("FAIL")
        for b in bad:
            print("  -", b)
        return 1
    print(f"next door OK: {links} arrows between zones, none hidden, secret or spoiling; VoT -> Durotar works")
    return 0


if __name__ == "__main__":
    sys.exit(main())
