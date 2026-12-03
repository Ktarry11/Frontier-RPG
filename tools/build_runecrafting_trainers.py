#!/usr/bin/env python3
"""Two more runecrafting trainers, so the trade's quests can catch up with the others. Idempotent.

    PYTHONPATH=. python3 tools/build_runecrafting_trainers.py

Kyle, 2 Dec 2026: "Yeah we can let runecrafting catch up." Runecrafting was taught in three places (Orgrimmar,
Undercity and Kael's Bastion), and all three teachers already give Kyle's four quests. These two stand beside their
town's other trainers, teach runecrafting, and give its level 35, 50 and 52 jobs (tools/profession_quests.py):
  - Freewind Post: Runecarver Sakima Stonehollow, a tauren who carves runes into totem stone;
  - Aurelion: Runewright Teodra Halvane, an Aetherian who draws the wards on the city's crystals.
Each must stand on a free walkable tile (tools/build_specialisation_quests.free_tile) with a surname nobody else has.
"""
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_specialisation_quests import free_tile  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

AMBIENT = ROOT / "data/npcs/ambient_npcs.json"

#: npc_id -> (name, zone, x, y, race, gender, variant, greeting)
TRAINERS = {
    "pt_freewind_runes": ("Runecarver Sakima Stonehollow", "Freewind Post", 75, 96, "tauren", "male", 31,
                          "Runes are older than writing, and the earth remembers every one we've ever carved. I'll "
                          "teach you to carve them so it remembers yours kindly."),
    "pt_au_runes": ("Runewright Teodra Halvane", "Aurelion", 54, 182, "aetherian", "female", 14,
                    "Every crystal in this city carries a ward, and somebody had to draw it. These days that's "
                    "mostly me, so sit down and learn before my hand gives out."),
}


def main():
    from world.zone_manager import ZoneManager
    from world.portal_manager import PortalManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
        pm = PortalManager()
    doc = json.loads(AMBIENT.read_text(encoding="utf-8"))
    vendors = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    taken = {r["name"].split()[-1] for r in doc["npcs"] if r["npc_id"] not in TRAINERS}
    bad = []
    for nid, (name, zone, x, y, *_r) in TRAINERS.items():
        if name.split()[-1] in taken:
            bad.append(f"{name}: the surname's taken")
        with contextlib.redirect_stdout(io.StringIO()):
            t = zm.get_zone_by_name(zone)
        t = getattr(t, "tilemap", t)
        k = zone_key(zone)
        occ = {(r["x"], r["y"]) for r in doc["npcs"] if zone_key(str(r.get("zone", ""))) == k and r["npc_id"] != nid}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        why = free_tile(t, x, y, occ, portals)
        if why:
            bad.append(f"{name} at {zone} ({x},{y}): {why}")
    if bad:
        print("FAILED:")
        for b in bad:
            print("  -", b)
        return 1
    have = {r["npc_id"]: r for r in doc["npcs"]}
    for nid, (name, zone, x, y, race, gender, variant, greeting) in TRAINERS.items():
        rec = {"npc_id": nid, "name": name, "zone": zone, "x": x, "y": y, "greeting": greeting, "gender": gender,
               "race": race, "appearance_variant": variant, "facing": "down", "trains_profession": ["runecrafting"]}
        if nid in have:
            safe_update(have[nid], rec)
            have[nid].update({kk: rec[kk] for kk in ("name", "greeting", "trains_profession")})
        else:
            doc["npcs"].append(rec)
    AMBIENT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(TRAINERS)} runecrafting trainers placed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
