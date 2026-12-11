#!/usr/bin/env python3
"""Secrets for the newest maps: hidden hollows with a cache in each, placed blind. Idempotent; ADDS to
data/world/secrets.json and never touches an older secret.

    PYTHONPATH=. python3 tools/build_new_zone_secrets.py [--check]

Kyle, 19 Nov 2026: "Dont forget we need complete zones, so include secrets, gatherables etc." Rootwater Isle gets its
secrets, and so do Feralas's three open maps, which went in without any, and every tier of the tree after it. The standing rules hold: hidden is truly
hidden (world/secrets.py: the way in still looks like the rock or trees it's cut from), nothing touches a portal, an
NPC, a road or an older secret, and Kyle is never told where. This prints counts only.

Glades come from tools/find_secret_pockets.candidates() on the live maps (the same as tools/build_secrets_pass3.py);
a map whose walls are too thin for a glade gets a nook, a small room in the wall.
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_secrets_pass3 as P3  # noqa: E402

TAG = "new_zones"
#: map -> how many secrets it should hold
WANT = {"Rootwater Isle": 2, "The Lower Boughs": 2, "The Middle Boughs": 2, "The Upper Boughs": 2, "The Sunward Crown": 3, "The Celestial Expanse": 3, "The Anchorfields": 3, "The Ascendant Bastions": 3, "The Fading Firmament": 3, "The High Wilderness": 2, "The Forgotten Coast": 2, "The Twin Colossals": 2,
        # Caelora's hidden maps (21 Nov 2026): a cache or two where there's rock thick enough to hide one (two of the
        # four are all open ground and the drop, with no rock to hide a room in)
        "The Cloudwreck": 1, "The Lost Tepui": 2,
        # a cave under a sky map: no caches of its own wanted here, but a hidden way can be cut into its rock
        "The Storm-Well": 0,
        # Dawnhaven, the blood elves' isle (21 Nov 2026)
        "Amberleaf Glade": 2, "Duskfall Woods": 2,
        # the Shattered Reaches (28 Nov 2026): its caches are its own builder's; listed so the Lowfold's door is cut
        "The Shattered Reaches": 0,
        # the 1-24 sky's hidden maps (29 Nov 2026): a cache where there's rock thick enough, and the parents listed so
        # their doors are cut
        "The Amber Run": 2, "The Salar": 1, "The Hedgewild": 1, "The Coil": 0, "The Splitlight": 0,
        "The Gilded Canopy": 0, "The South Shardcut": 0, "The Lenswold": 0, "The Crownlands": 0,
        # the sea (10 Dec 2026, the finishing list's step 7): two caches a map, cut into rock, never into the open blue
        "The Pearl Lagoon": 2, "The Outer Reef": 2, "The Sunlit Canopy": 2, "The Kelp Halls": 2, "The Holdfasts": 2, "The Reef Wall": 2, "The Coral Gardens": 2, "The Brine Marches": 2, "The Glow Plains": 2, "The Lantern Trench": 2}


#: maps that stand over a drop (a module with DROP): their collision is mostly the void, and a hidden place cut into
#: that would be a room of open air. On these a secret has to be cut into the tree itself.
OVER_THE_DROP = {
    # the sea's maps are built like sky maps (claude/underwater_zone_brief.md): sea() > 0 is the open blue
    "The Pearl Lagoon": "tools.handbuilt_sea_pearl_lagoon",
    "The Outer Reef": "tools.handbuilt_sea_outer_reef",
    "The Sunlit Canopy": "tools.handbuilt_sea_sunlit_canopy",
    "The Kelp Halls": "tools.handbuilt_sea_kelp_halls",
    "The Holdfasts": "tools.handbuilt_sea_holdfasts",
    "The Reef Wall": "tools.handbuilt_sea_reef_wall",
    "The Coral Gardens": "tools.handbuilt_sea_coral_gardens",
    "The Brine Marches": "tools.handbuilt_sea_brine_marches",
    "The Glow Plains": "tools.handbuilt_sea_glow_plains",
    "The Lantern Trench": "tools.handbuilt_sea_lantern_trench","The Lower Boughs": "tools.handbuilt_worldtree_lower_boughs",
                 "The Middle Boughs": "tools.handbuilt_worldtree_middle_boughs",
                 "The Upper Boughs": "tools.handbuilt_worldtree_upper_boughs",
                 "The Sunward Crown": "tools.handbuilt_worldtree_sunward_crown",
                 "The Celestial Expanse": "tools.handbuilt_worldtree_celestial_expanse",
                 "The Anchorfields": "tools.handbuilt_worldtree_anchorfields",
                 "The Ascendant Bastions": "tools.handbuilt_worldtree_ascendant_bastions",
                 "The Fading Firmament": "tools.handbuilt_worldtree_fading_firmament"}


def _tiles(c):
    out = []
    for key in ("passage", "area", "mask"):
        for t in c.get(key) or []:
            if isinstance(t, (list, tuple)) and len(t) >= 2 and all(isinstance(a, int) for a in t[:2]):
                out.append((t[0], t[1]))
    return out


def solid_ground(zone, c):
    """False when any tile of the candidate hangs over the drop."""
    from tools import handbuilt_skull_zones as Z
    spec = Z.SPECS.get(zone)
    if spec and spec.get("sky"):
        # a hidden sky map: its walls are either rock or the drop, and only the rock can hide a room
        return all(int(Z.tile_kind(spec, x + 0.5, y + 0.5)) == 3 for (x, y) in _tiles(c))
    mod = OVER_THE_DROP.get(zone)
    if not mod:
        return True
    import importlib
    m = importlib.import_module(mod)
    return all(m.sea(x + 0.5, y + 0.5) <= 0 for (x, y) in _tiles(c))


def cut_doors(secrets, zones, have):
    """The secret doors to hidden zones on these maps (world/hidden_zones.py): a room in the wall of the parent, cut the
    way tools/build_secrets.py cuts them, and kept off the drop like every other secret here. A hidden zone reached
    from inside another (behind a great tree) gets its door from that zone's layout. Counts only, never where."""
    from tools.build_secrets import _hidden_doors, _placed_door_secrets, _is_frontier
    n = 0
    for zname, (parent, tx, ty) in _hidden_doors():
        sid = "door_" + "".join(ch for ch in zname.lower().replace(" ", "_") if ch.isalnum() or ch == "_")
        if parent not in WANT or sid in have or zones.get(parent) is None:
            continue
        tm = zones[parent]
        taken = P3.taken_tiles(secrets, parent)
        cands = [c for c in (P3.glades(tm, taken) or []) if solid_ground(parent, c)] or \
            [c for c in (P3.nooks(tm, taken) or []) if solid_ground(parent, c)]
        if not cands:
            continue
        c = max(cands, key=lambda c: c["depth"])
        sx, sy = c["spot"]
        secrets.append({"id": sid, "zone": parent, "kind": "glade", "passage": c["passage"], "area": c["area"],
                        "mask": c.get("mask"), "cache": None, "vendor": None,
                        "door": {"x": sx, "y": sy + 1, "to": zname, "tx": tx, "ty": ty},
                        "found_text": ("The air changes. Nobody has ever stood where you're standing, and the way on "
                                       "goes deeper than anything you know." if _is_frontier(zname) else
                                       "There's a way down here. It goes a long way down."), TAG: True})
        have.add(sid)
        n += 1
    for sec in _placed_door_secrets():
        if sec["id"] not in have:
            sec[TAG] = True
            secrets.append(sec)
            have.add(sec["id"])
            n += 1
    return n


def main():
    check = "--check" in sys.argv
    rnd = random.Random(19)
    doc = json.loads(P3.SECRETS.read_text(encoding="utf-8"))
    secrets = doc["secrets"]
    levels = json.loads(P3.LEVELS.read_text(encoding="utf-8"))["zones"]
    zones = P3.load_world()
    have = {s["id"] for s in secrets}
    added, short = 0, []
    for zone, n in WANT.items():
        tm = zones.get(zone)
        if tm is None:
            short.append(zone)
            continue
        for i in range(sum(1 for s in secrets if s["zone"] == zone), n):
            taken = P3.taken_tiles(secrets, zone)
            cands = [c for c in (P3.glades(tm, taken) or []) if solid_ground(zone, c)] or \
                [c for c in (P3.nooks(tm, taken) or []) if solid_ground(zone, c)]
            if not cands:
                short.append(zone)
                break
            c = max(cands, key=lambda c: c["depth"])
            # the first free name: a secret re-placed after a layout change keeps the numbering whole
            stem = f"secret_nz_{zone.lower().replace(' ', '_').replace(chr(39), '')}_"
            sid = next(f"{stem}{j}" for j in range(1, 99) if f"{stem}{j}" not in have)
            spot = c["spot"]
            secrets.append({"id": sid, "zone": zone, "kind": "glade", "passage": c["passage"], "area": c["area"],
                            "mask": c["mask"], "ground": c["ground"], "vendor": None, "door": None,
                            "cache": {"x": spot[0], "y": spot[1], "level": P3.zone_level(levels, zone)},
                            "found_text": rnd.choice(P3.FOUND), TAG: True})
            have.add(sid)
            added += 1
    doors = cut_doors(secrets, zones, have)
    if not check:
        P3.SECRETS.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{doors} hidden door(s) cut")
    print(f"{added} secrets added over {len(WANT)} maps{' (check only)' if check else ''}"
          + (f"; no room on {len(short)} map(s)" if short else "") + f"; {len(secrets)} secrets in all")
    if short:
        print("  short:", ", ".join(sorted(set(short))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
