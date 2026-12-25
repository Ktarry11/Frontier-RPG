#!/usr/bin/env python3
"""Bake what the world maps need, so opening one never has to build a zone. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/bake_world_maps.py

From data/world/world_maps.json (the placements Kyle signed off, 2 Dec 2026: "these look fine. EK we keep empty for
now") this writes:
  assets/ui/zone_maps/<slug>.webp         every zone's picture that's out of date (tools/bake_zone_maps.py), with the
                                          map's lies (world/secrets) left in, so a secret stays secret
  data/world/world_map_baked.json         every placed zone's size and levels, and its ways in: towns, dungeons,
                                          caves, and crossings to another continent, at their tile; plus, for every
                                          town, cave and dungeon, which placed zone it opens off (the "you are here"
                                          marker for a player inside one); and each zone's "next": its open-world
                                          neighbours (roads, gates, boats into another placed zone), so the zone map
                                          can step from VoT to Durotar (Kyle, 2 Dec 2026)
Hidden zones are never written, as places or as ways in. Re-run it after a zone is rebuilt or a new one is placed;
the QA gate checks the baked file covers every placed zone.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

PLACES = ROOT / "data/world/world_maps.json"
BAKED = ROOT / "data/world/world_map_baked.json"


def slug(name):
    return "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")


def main():
    import pygame
    pygame.init()
    from world.portal_manager import PortalManager
    from world.zone_manager import ZoneManager
    from world.zone_classification import is_dungeon
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    pm = PortalManager()
    hidden = set(json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    levels = json.loads((ROOT / "data/zones/zone_levels.json").read_text(encoding="utf-8"))["zones"]
    doc = json.loads(PLACES.read_text(encoding="utf-8"))

    maps = {}

    def tm_of(name):
        if name not in maps:
            with contextlib.redirect_stdout(io.StringIO()):
                z = zm.get_zone_by_name(name)
            maps[name] = getattr(z, "tilemap", z)
        return maps[name]

    def kind(name):
        tm = tm_of(name)
        if getattr(tm, "is_town", False):
            return "town"
        if is_dungeon(name):
            return "dungeon"
        if getattr(tm, "is_cave", False):
            return "cave"
        return "open"

    placed = {}            # zone -> continent
    for cid, c in doc["continents"].items():
        for name in list(c["zones"]) + list((c.get("below") or {})):
            assert name not in hidden, f"{name} is hidden and can't be on a world map"
            placed.setdefault(name, cid)
    # a town, cave or dungeon belongs to the continent of the placed zone it opens off; one opening off two
    # continents (Zoram Strand's boat) belongs to the one sharing its region name
    suffix = {}
    for name, cid in placed.items():
        reg = (getattr(tm_of(name), "region", "") or "").split(" - ")[-1]
        if reg:
            suffix.setdefault(reg, cid)

    out = {"_about": __doc__.split("\n\n")[0].strip(), "continents": {}, "opens_off": {}}
    for cid, c in doc["continents"].items():
        zones = {}
        for name in list(c["zones"]) + list((c.get("below") or {})):
            tm = tm_of(name)
            lo, hi = levels.get(name, [1, 1])
            zones[name] = {"w": tm.width, "h": tm.height, "levels": [lo, hi], "thumb": f"{slug(name)}.png",
                           "ways": []}
        out["continents"][cid] = {"zones": zones}

    from world.secrets import get_secrets
    sec = get_secrets()
    # never pointed to from a neighbour's map: the Crossing is an ambush you only find by sailing north out of Booty Bay
    # (portal_manager's "THE ASYMMETRY"), and the Anchorage opens off it
    SURPRISE = {"The Crossing", "The Bloodsail Anchorage"}
    for (z, x, y), (dest, _dx, _dy) in sorted(pm._lookup.items()):
        if z not in placed or z in hidden or dest in hidden:
            continue
        if dest in placed:
            # a neighbour on the zone map; never through a secret's ground, and one arrow per neighbour
            if dest == z or sec.is_secret_tile(z, x, y) or (dest in SURPRISE and z not in SURPRISE):
                continue
            nxt = out["continents"][placed[z]]["zones"][z].setdefault("next", [])
            if all(n["to"] != dest for n in nxt):
                nxt.append({"to": dest, "x": x, "y": y, "continent": placed[dest]})
            continue
        cid = placed[z]
        k = kind(dest)
        if k == "open":
            continue
        reg = (getattr(tm_of(dest), "region", "") or "").split(" - ")[-1]
        home = suffix.get(reg, cid)
        way = {"to": dest, "x": x, "y": y, "kind": k}
        if home != cid:
            way["kind"] = "crossing"
            way["continent"] = home
        out["continents"][cid]["zones"][z]["ways"].append(way)
        if way["kind"] != "crossing" or dest not in out["opens_off"]:
            out["opens_off"].setdefault(dest, {"zone": z, "x": x, "y": y, "continent": cid})
    # a road that runs THROUGH a town (Camp Taurajo, Booty Bay, the Great Settlement) still joins the zones either side
    out_of = {}
    for (z, x, y), (dest, _a, _b) in pm._lookup.items():
        out_of.setdefault(z, []).append(dest)
    for (z, x, y), (town, _a, _b) in sorted(pm._lookup.items()):
        if z not in placed or z in hidden or town in placed or town in hidden or kind(town) not in ("town", "open"):
            continue
        if sec.is_secret_tile(z, x, y):
            continue
        nxt = out["continents"][placed[z]]["zones"][z].setdefault("next", [])
        # through a town, or a camp of towns (Eclipsed Taurajo -> Camp Taurajo), never through a cave or dungeon
        seen, frontier = {z, town}, [town]
        for _hop in range(3):
            step = []
            for t in frontier:
                for far in sorted(set(out_of.get(t, []))):
                    if far in seen or far in hidden:
                        continue
                    seen.add(far)
                    if far in placed:
                        if far in SURPRISE:
                            continue
                        if all(n["to"] != far for n in nxt):
                            nxt.append({"to": far, "x": x, "y": y, "continent": placed[far], "via": town})
                    elif kind(far) in ("town", "open"):
                        step.append(far)
            frontier = step
    # open country that nobody's put on a map. Four of Mulgore's went missing like this for three weeks, and it was Kyle who saw it (25 Dec 2026)
    out["not_placed"] = sorted({z for (z, _x, _y) in pm._lookup if z not in placed and z not in hidden and kind(z) == "open" and not getattr(tm_of(z), "underwater", False) and tm_of(z).width * tm_of(z).height >= 15000})
    # deeper places (a dungeon's second wing, a cave inside a cave) take the entrance of the place they open off
    nbrs = {}
    for (z, _x, _y), (dest, _a, _b) in pm._lookup.items():
        nbrs.setdefault(z, set()).add(dest)
        nbrs.setdefault(dest, set()).add(z)
    changed = True
    while changed:
        changed = False
        for z, ns in nbrs.items():
            if z in placed or z in hidden or z in out["opens_off"]:
                continue
            for n in sorted(ns):
                if n in out["opens_off"] and n not in hidden:
                    out["opens_off"][z] = dict(out["opens_off"][n])
                    changed = True
                    break
    BAKED.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(len(c["zones"]) for c in out["continents"].values())
    w = sum(len(z["ways"]) for c in out["continents"].values() for z in c["zones"].values())
    print(f"{n} zones baked with {w} ways in; {len(out['opens_off'])} towns, caves and dungeons placed")
    from tools import bake_zone_maps
    return bake_zone_maps.main()


if __name__ == "__main__":
    sys.exit(main())
