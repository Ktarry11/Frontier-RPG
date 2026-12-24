#!/usr/bin/env python3
"""The painting guides: each continent at 1024x1536 built from the zones' own maps, for ChatGPT to paint over.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/world_map_guides.py

Kyle, 2 Dec 2026, on the first Kalimdor painting from the block guide: "We need to better explain where mountains are,
walls, how echo isles looks etc....so more detail." A block says nothing about a zone's shape, so these guides lay
every built zone's real map in its place (tools/bake_world_maps.py thumbnails: the zone map's colours, cliffs and
mountains dark brown, forest dark green, water blue, roads and open ground lighter), and every planned zone
(Mulgore's, "Also include ALL of mulgore please") as a labelled block. Two versions each:
  <continent>_guide.png          the zones' maps, nothing else (the shapes to follow)
  <continent>_guide_named.png    the same with each zone's name, for telling the regions apart in the prompt
Hidden zones are in neither data file, so never here.
"""
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/ui/world_map/guides"


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((1, 1))
    places = json.loads((ROOT / "data/world/world_maps.json").read_text(encoding="utf-8"))["continents"]
    baked = json.loads((ROOT / "data/world/world_map_baked.json").read_text(encoding="utf-8"))["continents"]
    font = pygame.font.SysFont(None, 20)
    OUT.mkdir(parents=True, exist_ok=True)
    for cid, c in places.items():
        W, H = c["size"]
        s = 1024 / W
        sea = (70, 100, 140) if cid == "caelora" else (20, 40, 70)
        surf = pygame.Surface((1024, 1536))
        surf.fill(sea)
        labels = []
        zones = baked.get(cid, {}).get("zones", {})
        entries = [(n, xy, None) for n, xy in (c.get("zones") or {}).items()]
        entries += [(n, info["at"], info["under"]) for n, info in (c.get("below") or {}).items()]
        for name, (x, y), under in entries:
            b = zones.get(name)
            if not b:
                continue
            r = pygame.Rect(int(x * s), int(y * s), max(2, int(b["w"] * s)), max(2, int(b["h"] * s)))
            try:
                t = pygame.image.load(str(ROOT / "assets/ui/zone_maps" / (Path(b["thumb"]).stem + ".webp")))
                surf.blit(pygame.transform.smoothscale(t, r.size), r.topleft)
            except Exception:
                pygame.draw.rect(surf, (90, 90, 90), r)
            if under:
                pygame.draw.rect(surf, (200, 180, 230), r, 2)
            labels.append((name, r))
        for name, info in (c.get("planned") or {}).items():
            (x, y), (w, h) = info["at"], info["size"]
            r = pygame.Rect(int(x * s), int(y * s), int(w * s), int(h * s))
            pygame.draw.rect(surf, (96, 44, 44), r)
            pygame.draw.rect(surf, (200, 120, 110), r, 2)
            labels.append((name + " (planned)", r))
        pygame.image.save(surf, str(OUT / f"{cid}_guide.png"))
        named = surf.copy()
        for name, r in labels:
            t = font.render(name, True, (255, 255, 255))
            sh = font.render(name, True, (0, 0, 0))
            x = r.centerx - t.get_width() // 2
            named.blit(sh, (x + 1, r.centery - 7))
            named.blit(t, (x, r.centery - 8))
        pygame.image.save(named, str(OUT / f"{cid}_guide_named.png"))
        print(f"{cid}: {len(labels)} zones -> {OUT / (cid + '_guide.png')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
