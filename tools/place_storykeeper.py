#!/usr/bin/env python3
"""THE STORYKEEPER, in the three capitals and nowhere else (Kyle, 24 Dec 2026: "Make the storykeeper identical across zones. Like a MerchantTusk style").

    PYTHONPATH=.:tools python3 tools/place_storykeeper.py [--dry]

One man, one name, one picture (assets/npcs/leaders/storykeeper_org), bigger than anybody but MerchantTusk (Kyle: "Make him larger. Like not a normal NPC"),
a line of his own in each city. Kyle knows who he is, and the game never says: he's only ever
The Storykeeper, calm, exact and a little cold, and nothing he says may hint that he knows the player or what happened to the world. He stands by the door of
his reading house (world/reading_houses.py).
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
PATH = ROOT / "data/npcs/ambient_npcs.json"
NAME, ART = "The Storykeeper", "storykeeper_org"
#: banker id -> what he says there
SAYS = {
    "org_banker": "You're carrying something that isn't finished. Most things here aren't. Show me, and I'll read you the next part.",
    "uc_banker": "It's quiet down here. People leave a man alone with a book. If you've found something with a story in it, put it where I can see it.",
    "au_banker": "They have eleven libraries here, and I've read them. You may have something that I haven't. Show me.",
}


def main():
    dry = "--dry" in sys.argv
    from build_storied import Ground
    g = Ground()
    doc = json.loads(PATH.read_text(encoding="utf-8"))
    npcs = doc["npcs"]
    folk = npcs if isinstance(npcs, list) else list(npcs.values())
    bankers = {n["npc_id"]: n for n in folk if n["npc_id"] in SAYS}
    from world.zone_keys import zone_key
    names = {zone_key(z): z for z in g.zm.zones}
    out = []
    for bid, b in bankers.items():
        nid = "storykeeper_" + bid.rsplit("_", 1)[0]
        zone = names[zone_key(b["zone"])]
        from world.reading_houses import by_the_door
        _t, reach, _things, _busy = g.zone(zone)
        spot = by_the_door(zone)
        people = [(n["x"], n["y"]) for n in folk if zone_key(n["zone"]) == zone_key(b["zone"]) and n["npc_id"] != nid]
        people += [(v.x, v.y) for v in g.zm.vendor_manager.get_vendors_in_zone(zone)]
        near = min(max(abs(spot[0] - a), abs(spot[1] - c)) for a, c in people)
        if spot not in reach or near < 2:
            raise SystemExit(f"{zone}: he can't stand at {spot}, {near} from the nearest person")
        out.append({"npc_id": nid, "name": NAME, "zone": b["zone"], "x": spot[0], "y": spot[1], "greeting": SAYS[bid], "facing": "down",
                    "race": "human", "gender": "male", "appearance_variant": 0, "sprite_scale": 1.6, **({} if nid == ART else {"art_of": ART})})
        print(f"{zone}: {spot}, {near} from the nearest person")
    if dry:
        return
    if isinstance(npcs, list):
        doc["npcs"] = [n for n in npcs if not n["npc_id"].startswith("storykeeper_")] + out
    else:
        doc["npcs"] = {k: n for k, n in npcs.items() if not n["npc_id"].startswith("storykeeper_")} | {n["npc_id"]: n for n in out}
    PATH.write_text(json.dumps(doc, indent=PATH.read_text(encoding="utf-8").split("\n")[1].count(" ") and 2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(out)} towns")


if __name__ == "__main__":
    main()
