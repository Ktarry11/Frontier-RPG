"""
Bake Scholomance's two floors (tools/handbuilt_scholomance.py). Hearthglen and Stratholme have their own (tools/bake_hearthglen.py,
tools/bake_stratholme.py). Since the rebuild of 22 Dec 2026 the painting is tools/cave_kit.py's; the stone is still Kyle's own Scholomance
sheet (16 Nov 2026), its rims already cropped (assets/tiles/durotar_caves/materials/scholo_*_dgsl.png).

    PYTHONPATH=. python3 tools/bake_plaguelands_dungeons.py [upper lower] [--preview DIR]

NO REPEATING MOTIFS (Kyle on the Monastery's first Cathedral: "having a repeating pattern like that looks weird"). The sheet's patterned
floors (the mosaic, the diamond square, the chapel tiles, the throne carpet, the ritual circles, the bastion's red bars, the Baron's
diamonds) tile into wallpaper over a room, so none of them is used.
"""
import sys

from tools.handbuilt_scholomance import KIT

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    want = [a for a in sys.argv[1:] if a in {p["slug"] for p in KIT.plans.values()}]
    for n, p in KIT.plans.items():
        if not want or p["slug"] in want:
            KIT.bake(n, pv)
