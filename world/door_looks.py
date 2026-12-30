"""What each gate, cave and way out looks like (Kyle, 30 Dec 2026: "We should improve our cave / gate / transition things. I notice a lot of redundancy").

One picture did 411 of the game's 2,064 doors. tools/build_door_looks.py works out a better one for each door that had one of the tired ones, by the country it's in, and spreads them so that nothing
turns up twice on a map when there's a choice. It writes data/world/door_looks.json, {map: {"x,y": picture}}, by the spot that the picture stands on, and this puts them on when the maps are ready.
Only the picture changes: where it stands, how big it is and what it blocks stay as they were. "shore" does the same for boats, bells and wrecks, which get a footprint in their own proportions. A door that isn't in the file keeps what it had. Doors to hidden places are never in it.
"""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "world" / "door_looks.json"
ART = "assets/tiles/cave_entrances/"


def dress(zones):
    """zones: {name: tilemap}. Returns how many doors were given their own look."""
    try:
        looks = json.loads(PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    n = 0
    for name, table in looks.pop("shore", {}).items():
        for lm in getattr(zones.get(name), "landmarks", None) or []:
            new = table.get(f"{lm['anchor_x']},{lm['anchor_y']}")
            if new and str(lm["sprite_key"]).endswith(new[0] + ".png") and not lm.get("solid"):
                foot = lm["anchor_y"] + lm["height_tiles"]
                lm.update(sprite_key=f"assets/tiles/{new[1]}.png", anchor_x=new[2], width_tiles=new[3], height_tiles=new[4], anchor_y=foot - new[4])
                n += 1
    for name, table in looks.items():
        tm = zones.get(name)
        for lm in getattr(tm, "landmarks", None) or []:
            new = table.get(f"{lm['anchor_x']},{lm['anchor_y']}")
            if new and str(lm["sprite_key"]).startswith(ART):
                lm["sprite_key"] = f"{ART}{new}.png"
                n += 1
    return n
