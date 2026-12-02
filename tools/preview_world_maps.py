#!/usr/bin/env python3
"""Draw the three world-map layouts (data/world/world_maps.json) as plain blocks, for Kyle to sign off the geography.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/preview_world_maps.py [out_dir]

Each zone is a block at its real size (one unit is one tile of its map), coloured by level, named with its levels.
Towns are gold dots, dungeons red, caves grey, each where its way in sits on its parent zone. Hidden zones are never
drawn and never listed. Overlaps between blocks are reported, since a world map can't have two zones on one spot.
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

DATA = ROOT / "data/world/world_maps.json"


def band_colour(lo):
    stops = [(1, (70, 120, 70)), (20, (110, 130, 60)), (35, (140, 120, 55)), (50, (140, 85, 50)), (60, (120, 40, 50))]
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if lo <= b:
            t = (lo - a) / max(1, b - a)
            return tuple(int(ca[i] + (cb[i] - ca[i]) * t) for i in range(3))
    return stops[-1][1]


def load_world():
    from world.portal_manager import PortalManager
    from world.zone_manager import ZoneManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    pm = PortalManager()
    hidden = set(json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    levels = json.loads((ROOT / "data/zones/zone_levels.json").read_text(encoding="utf-8"))["zones"]
    return zm, pm, hidden, levels


def kind_of(zm, name, cache={}):
    if name in cache:
        return cache[name]
    with contextlib.redirect_stdout(io.StringIO()):
        z = zm.get_zone_by_name(name)
    tm = getattr(z, "tilemap", z)
    k = ("town" if getattr(tm, "is_town", False) else
         "dungeon" if getattr(tm, "is_dungeon", False) or getattr(z, "is_dungeon", False) or
         getattr(tm, "is_instance", False) else
         "cave" if getattr(tm, "is_cave", False) or getattr(tm, "cave", False) else "open")
    cache[name] = (k, tm.width, tm.height)
    return cache[name]


def dungeon_names():
    names = set()
    for f in (ROOT / "data/dungeons").glob("*.json"):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        for v in (d.values() if isinstance(d, dict) else d):
            if isinstance(v, dict):
                for key in ("zone", "name", "map"):
                    if isinstance(v.get(key), str):
                        names.add(v[key])
    return names


def main():
    import pygame
    guide = "--guide" in sys.argv      # exactly 1024x1536, the canvas edge to edge: the painting's reference image
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = Path(args[0]) if args else Path("/tmp/world_maps")
    out.mkdir(parents=True, exist_ok=True)
    pygame.init()
    font = pygame.font.SysFont(None, 18)
    small = pygame.font.SysFont(None, 15)
    big = pygame.font.SysFont(None, 40)
    zm, pm, hidden, levels = load_world()
    dungeons = dungeon_names()
    doc = json.loads(DATA.read_text(encoding="utf-8"))
    # which continent every place belongs to: a placed zone's own, or for a town the continent of the placed zones
    # sharing its region name ("Kalimdor - Western Forest" makes Zoram Strand Kalimdor's)
    elsewhere, suffix = {}, {}
    for cid, c in doc["continents"].items():
        for name in c["zones"]:
            elsewhere.setdefault(name, cid)
            with contextlib.redirect_stdout(io.StringIO()):
                tm = getattr(zm.get_zone_by_name(name), "tilemap", None)
            reg = (getattr(tm, "region", "") or "").split(" - ")[-1]
            if reg:
                suffix.setdefault(reg, cid)
    for (_z, _x, _y), (dest, _a, _b) in pm._lookup.items():
        if dest in elsewhere or dest in hidden:
            continue
        with contextlib.redirect_stdout(io.StringIO()):
            tm = getattr(zm.get_zone_by_name(dest), "tilemap", None)
        reg = (getattr(tm, "region", "") or "").split(" - ")[-1]
        if reg in suffix:
            elsewhere[dest] = suffix[reg]
    for cid, c in doc["continents"].items():
        W, H = c["size"]
        s = min(1500 / W, 1500 / H)
        ox, oy = 20, 60
        if guide:
            s, ox, oy = 1024 / W, 0, 0
            surf = pygame.Surface((1024, 1536))
        else:
            surf = pygame.Surface((int(W * s) + 40, int(H * s) + 80))
        surf.fill((22, 34, 52) if cid != "caelora" else (70, 96, 130))
        rects = {}
        for name, (x, y) in c["zones"].items():
            assert name not in hidden, name
            k, w, h = kind_of(zm, name)
            r = pygame.Rect(ox + int(x * s), oy + int(y * s), max(4, int(w * s)), max(4, int(h * s)))
            rects[name] = (r, w, h)
        for (n1, (r1, *_)) in rects.items():
            for (n2, (r2, *_)) in rects.items():
                if n1 < n2 and r1.inflate(-2, -2).colliderect(r2.inflate(-2, -2)):
                    print(f"  {cid}: {n1} overlaps {n2}")
        for name, (r, w, h) in rects.items():
            lo, hi = levels.get(name, [1, 1])
            pygame.draw.rect(surf, band_colour(lo), r)
            pygame.draw.rect(surf, (230, 220, 190), r, 1)
            t1 = font.render(name, True, (245, 240, 225))
            t2 = small.render(f"{lo}-{hi}" if lo != hi else f"{lo}", True, (235, 225, 190))
            surf.blit(t1, (r.centerx - t1.get_width() // 2, r.centery - 12))
            surf.blit(t2, (r.centerx - t2.get_width() // 2, r.centery + 4))
        # ways in: towns, dungeons, caves, where their portal sits on a drawn zone. A town that belongs to another
        # continent (Zoram Strand's boat on Rootwater Isle, Aurelion's airships) is a crossing, not a dot.
        for (z, px, py), (dest, _dx, _dy) in pm._lookup.items():
            if z not in rects or dest in hidden or dest in rects:
                continue
            k, _w, _h = kind_of(zm, dest)
            r, w, h = rects[z]
            cx, cy = r.x + int(px / w * r.w), r.y + int(py / h * r.h)
            away = elsewhere.get(dest)
            if away and away != cid:
                t = small.render(f"-> {dest}", True, (170, 220, 255))
                pygame.draw.circle(surf, (120, 190, 255), (cx, cy), 4)
                surf.blit(t, (cx + 6, cy - 6))
                continue
            if k == "open":
                continue
            if k == "town":
                pygame.draw.circle(surf, (240, 200, 80), (cx, cy), 5)
                pygame.draw.circle(surf, (30, 20, 10), (cx, cy), 5, 1)
                t = small.render(dest, True, (250, 225, 140))
                surf.blit(t, (cx + 6, cy - 6))
            else:
                col = (210, 60, 60) if dest in dungeons else (170, 170, 170)
                pygame.draw.circle(surf, col, (cx, cy), 3)
        for name, b in (c.get("below") or {}).items():
            k, w, h = kind_of(zm, name)
            x, y = b["at"]
            r = pygame.Rect(ox + int(x * s), oy + int(y * s), int(w * s), int(h * s))
            pygame.draw.rect(surf, (45, 40, 55), r)
            pygame.draw.rect(surf, (200, 180, 230), r, 1)
            lo, hi = levels.get(name, [1, 1])
            for i, line in enumerate([name, f"{lo}-{hi}", f"Below {b['under']}"]):
                t = small.render(line, True, (220, 210, 240))
                surf.blit(t, (r.centerx - t.get_width() // 2, r.y + 6 + 14 * i))
        for key in ("to_sky", "to_ground"):
            if c.get(key):
                r = rects[c[key]["from"]][0]
                t = font.render(c[key]["label"], True, (255, 255, 255))
                surf.blit(t, (r.right + 6, r.y))
        if not guide:
            surf.blit(big.render(c["title"], True, (240, 220, 160)), (20, 14))
        pygame.image.save(surf, str(out / (f"{cid}_guide.png" if guide else f"{cid}.png")))
        print(f"{c['title']}: {len(rects)} zones -> {out / (cid + '.png')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
