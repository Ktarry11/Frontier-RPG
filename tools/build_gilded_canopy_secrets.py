#!/usr/bin/env python3
"""The Gilded Canopy's caches (docs/gilded_canopy_brief.md). Idempotent; replaces its own entries in
data/world/secrets.json and never touches anyone else's.

    PYTHONPATH=. python3 tools/build_gilded_canopy_secrets.py [--check]

Kyle's Canopy answer was "hint only" for the secrets: the way in is something you can see from the map, nothing more.
The rest is the Shattered Reaches' reasoning, word for word:

Kyle, 28 Nov 2026: "ensuring secrets have some logic to them... like end of a path or something that a player can look
at and they're inclined to explore". As on the White Expanse, a sky map has no rock to cut a glade into, so these are
"behind" secrets (world/secrets.py): a cache in a spot that's already there, hidden by a picture standing in front of
it. Every one sits at the end of a lobe, the bit of island that sticks out past the rim on a thin neck, with one lone
tree or ruin on it (the map's COVERS). The standing
rules hold (docs/secret_rules.md): placed blind, counts only, nothing touches a portal, an NPC, a road or another
secret.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

TAG = "gilded_canopy"
ZONE = "The Gilded Canopy"
PATH = ROOT / "data/world/secrets.json"
LEVEL = 14

#: what you find, one per cover in the map's COVERS, in the same order
TEXTS = [
    "Inside the hollow trunk at the end of the spur, a keeper's cache, the wood grown half over it.",
    "Behind the broken shrine, an offering nobody came back to collect.",
    "Tucked under the rotten stump at the point, a cutter's stash from before the camp came.",
    "In the hollow trunk at the far end, out of sight of the roots, something the Pruners hid.",
]


def _spot(z, x, y):
    """The cache goes just behind the picture: the nearest walkable tile two or three rows north of its base."""
    for dy in (-2, -3, -1, -4):
        for dx in (0, -1, 1, -2, 2):
            if z.is_walkable(x + dx, y + dy):
                return (x + dx, y + dy)
    return None


def build():
    import os
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from tools import handbuilt_caelora_gilded_canopy as M
    L = M.build_layout()
    z = L.z
    npcs = set(M.NPC_POSITIONS.values()) | set(M.RECRUIT_SPOTS.values())
    portals = set(M.PORTALS) | set(M.ARRIVALS) | {M.START} | {p for _k, a, b in M.LINKS for p in (a, b)}
    out, bad = [], []
    assert len(TEXTS) == len(M.COVERS)
    for i, ((_n, cx, cy, _h), text) in enumerate(zip(M.COVERS, TEXTS), 1):
        p = _spot(z, cx, cy)
        if p is None:
            bad.append(f"cache {i} has no walkable ground behind its cover")
            continue
        x, y = p
        area = [[x + dx, y + dy] for dy in (-1, 0, 1) for dx in (-1, 0, 1) if z.is_walkable(x + dx, y + dy)]
        if [q for q in npcs | portals if abs(q[0] - x) <= 4 and abs(q[1] - y) <= 4]:
            bad.append(f"cache {i} is too near a person, a portal or a link")
        if float(M.road_dist(x + 0.5, y + 0.5)) > -2.0:
            bad.append(f"cache {i} is on a road")
        out.append({"id": f"gc_cache_{i}", "zone": ZONE, "kind": "behind", "passage": [], "area": area, "mask": None,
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
