"""
Bake Gallery Zero, the Underdark raid (tools/handbuilt_gallery_zero.py).

    PYTHONPATH=. python3 tools/bake_gallery_zero.py [--preview DIR]

Painted from what the Underdark already has (Kyle: "Use what we have before adding more art"), and older the deeper it
goes:
  THE DIG        dark cavern ground, shard gravel in the workings, the Codex's boards at the Shaft Foot; plain rock walls
                 and the geode's own; the Cave-In's floor violet crystal, and its sump a dark pool
  THE BREACH     wet rock, with the first seams where the dig came through the floor
  THE HALLS      laid tile in the Mosaic Hall, the circled violet flags in the Mirror Hall and the Antechamber, lattice in
                 the Lattice Gallery; lattice walls
  THE THRESHOLD  rune floor, and the seam floor round the Inner Door with veined walls
"""
import sys

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M
from tools import handbuilt_gallery_zero as GZ

UD = "underdark/materials/ud_"


def _room(name, pad=2):
    spec = GZ.SPEC["rooms"][name]
    if spec[0] == "rect":
        _k, x0, y0, x1, y1 = spec[:5]
        return [((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad)]
    return [(cx, cy, rx + pad, ry + pad) for (cx, cy, rx, ry) in spec[1]]


def spec():
    R = _room
    return dict(
        build="build_baked", seed=671, slug="gallery_zero", lava=True,
        materials={"floor": M(UD + "dim_ground", UD + "cavern_dark"),
                   "camp_f": M(UD + "camp_boards", UD + "dim_ground"),
                   "grav_f": M(UD + "shard_gravel", UD + "dim_ground"),
                   "crys_f": M(UD + "crystal_floor_v", UD + "geode_floor"),
                   "flag_f": M(UD + "wet_rock", UD + "seam_floor"),
                   "tile_f": M(UD + "bastion_floor"),
                   "hall_f": M(UD + "dalaran_floor"),
                   "latt_f": M(UD + "lattice_floor", UD + "dalaran_floor"),
                   "rune_f": M(UD + "rune_floor", UD + "wet_rock"),
                   "seam_f": M(UD + "seam_floor", UD + "rune_floor"),
                   "wall": M(UD + "rock_wall", UD + "geode_wall"),
                   "latt_w": M(UD + "lattice_wall", UD + "dalaran_wall"),
                   "vein_w": M(UD + "vein_wall", UD + "crystal_wall_v"),
                   "lava": M(UD + "pool_deep")},
        floor_keys=["floor", "camp_f", "grav_f", "crys_f", "flag_f", "tile_f", "hall_f", "latt_f", "rune_f", "seam_f"],
        wall_keys=["wall", "latt_w", "vein_w"],
        floors={"camp_f": R("The Shaft Foot", 0),
                "grav_f": R("The Lower Workings", 0) + R("The Survey Cut", 0),
                "crys_f": R("The Cave-In", 0),
                "flag_f": R("The Breach", 1),
                "tile_f": R("The Mosaic Hall", 0),
                "hall_f": R("The Mirror Hall", 0) + R("The Keeper's Antechamber", 0),
                "latt_f": R("The Lattice Gallery", 0),
                "rune_f": R("The Kept Rooms", 0),
                "seam_f": R("The Inner Door", 0)},
        walls={"latt_w": R("The Mosaic Hall", 6) + R("The Lattice Gallery", 6) + R("The Mirror Hall", 6)
               + R("The Keeper's Antechamber", 5),
               "vein_w": R("The Kept Rooms", 6) + R("The Inner Door", 6)},
        pools=[],
        cfg=dict(ao=0.48, depth=0.88, lip=16, lip_col=(0.75, 0.60, 1.0), deep_dark=0.42,
                 foam_col=(215, 190, 255), glows=[("d_lava", (150, 90, 230), 2.2, 0.55)]),
    )


class _Shim:
    BAKED = GZ.BAKED
    build_baked = staticmethod(GZ.build_baked)


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    s = spec()
    BD.SPECS = {s["slug"]: s}
    BD.C = _Shim
    BD.bake_spec(s["slug"], preview=(f"{pv}/{s['slug']}.png" if pv else None))
