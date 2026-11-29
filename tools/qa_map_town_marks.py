#!/usr/bin/env python3
"""The map's town mark (29 Nov 2026).

    PYTHONPATH=. python3 tools/qa_map_town_marks.py

Kyle, 29 Nov 2026: "This will prevent players from entering the area and not knowing where town is. Better yet, do we
have a unique minimap icon showing towns on the map yet". The map screen (ui/screens/map_screen.py) now marks every
portal into a town map (tilemap.is_town) and the middle of every settlement subzone flagged safe in encounters.json
with the town mark. This checks:
  1  the Lenswold's gate into Lowstair gets the town mark
  2  no portal into a hidden zone, and no door on secret ground, ever gets it
  3  Farbeacon (a town on the Coffer Ring's open map) is flagged safe, so it gets the mark and nothing spawns in it
"""
import contextlib
import io
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    bad = []
    from ui.screens.map_screen import MapScreen
    from world.hidden_zones import is_hidden
    from world.portal_manager import PortalManager
    from world.secrets import get_secrets
    from world.zone_generator import create_all_zones
    from world.creature_manager import CreatureManager
    with contextlib.redirect_stdout(io.StringIO()):
        built = create_all_zones()

    class _ZM:
        portal_manager = PortalManager()
        zones = {k: {"tilemap": v} for k, v in built.items()}

    zm = _ZM()
    secrets = get_secrets()
    marked = 0
    for (zone, x, y), dest in zm.portal_manager._lookup.items():
        if not MapScreen._leads_to_town(zm, zone, x, y):
            continue
        marked += 1
        if is_hidden(dest[0]):
            bad.append(f"{zone} ({x},{y}) leads into a hidden zone and would show as a town")
        if secrets.is_hidden_tile(zone, x, y):
            bad.append(f"{zone} ({x},{y}) stands on secret ground and would show as a town")
    if not MapScreen._leads_to_town(zm, "The Lenswold", 66, 27):
        bad.append("the Lenswold's gate into Lowstair doesn't get the town mark")
    with contextlib.redirect_stdout(io.StringIO()):
        cm = CreatureManager()
    if not cm.is_safe_subzone("The Coffer Ring", "Farbeacon"):
        bad.append("Farbeacon isn't flagged safe, so it gets no town mark and the open zone spawns in it")
    if bad:
        print("FAIL")
        for b in bad:
            print("  -", b)
        return 1
    print(f"town marks OK: {marked} portals into towns marked, Farbeacon marked on its open map")
    return 0


if __name__ == "__main__":
    sys.exit(main())
