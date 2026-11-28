#!/usr/bin/env python3
"""The White Expanse's caches (claude/white_expanse_brief.md: "5-6 readable caches"). Idempotent; replaces its own
entries in data/world/secrets.json and never touches anyone else's.

    PYTHONPATH=. python3 tools/build_white_expanse_secrets.py [--check]

Kyle, 28 Nov 2026: "we should be able to look at a map and be like 'there's probably a secret there' like, end of a
cove or an outcrop into the water". On a sky map there's no rock to cut a glade into, and nothing may hang over the
drop, so these are "behind" secrets (world/secrets.py): a cache in a spot that's already there, hidden by a picture
standing in front of it. The map's own shape is the hint; the picture is the hiding. The standing rules hold
(docs/secret_rules.md): placed blind, counts only, nothing touches a portal, an NPC, a road or another secret.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

TAG = "white_expanse"
ZONE = "The White Expanse"
PATH = ROOT / "data/world/secrets.json"
LEVEL = 6

#: (chest x, chest y, what you find when you get there); the pictures in front of them are the map's COVERS
CACHES = [
    (13, 14, "Someone left something out here, where nobody walks."),
    (181, 107, "The tree's been hiding this for a while."),
    (39, 156, "There's a little hollow behind the trunk, and something tucked into it."),
    (177, 156, "Wedged in behind the pine, out of the wind."),
    (159, 21, "Whoever hid this knew nobody looks behind a tree at the end of the world."),
    (22, 23, "Tucked away on the far side of the water."),
]


def build():
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from tools import handbuilt_caelora_white_expanse as M
    L = M.build_layout()
    z = L.z
    npcs = set(M.NPC_POSITIONS.values()) | set(M.RECRUIT_SPOTS.values())
    portals = set(M.PORTALS) | set(M.ARRIVALS) | {M.START}
    out, bad = [], []
    for i, (x, y, text) in enumerate(CACHES, 1):
        if not z.is_walkable(x, y):
            bad.append(f"cache {i} is not on walkable ground")
            continue
        area = [[x + dx, y + dy] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if z.is_walkable(x + dx, y + dy)]
        near = [p for p in npcs | portals if abs(p[0] - x) <= 4 and abs(p[1] - y) <= 4]
        if near:
            bad.append(f"cache {i} is too near a person or a portal")
        if float(M.road_dist(x + 0.5, y + 0.5)) > -2.0:       # the field is positive on a road, falling off away from it
            bad.append(f"cache {i} is on a road")
        out.append({"id": f"we_cache_{i}", "zone": ZONE, "kind": "behind", "passage": [], "area": area, "mask": None,
                    "cache": {"x": x, "y": y, "level": LEVEL}, "vendor": None, "found_text": text, TAG: True})
    return out, bad


def main():
    secrets, bad = build()
    doc = json.loads(PATH.read_text(encoding="utf-8"))
    others = [s for s in doc["secrets"] if not s.get(TAG)]
    mine = {(a, b) for s in secrets for a, b in s["area"]}
    for s in others:
        if s["zone"] == ZONE and mine & {(a, b) for a, b in (s.get("passage") or []) + (s.get("area") or [])}:
            bad.append("a cache overlaps an older secret")
    if bad:
        print("FAILED:\n  " + "\n  ".join(bad))
        return 1
    if "--check" in sys.argv:
        print(f"{ZONE}: {len(secrets)} caches, clean")
        return 0
    doc["secrets"] = others + secrets
    PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")       # one line, as build_secrets.py writes it
    print(f"{ZONE}: {len(secrets)} caches written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
