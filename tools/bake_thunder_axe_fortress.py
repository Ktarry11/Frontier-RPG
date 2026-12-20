"""
Bake Thunder Axe Fortress (tools/handbuilt_thunder_axe_fortress.py).

    PYTHONPATH=. python3 tools/bake_thunder_axe_fortress.py [--preview DIR]

  the built rooms  the Highborne's paving, cracked, under ruined marble walls
  the Burned Gate  scorched stone where the doors burned
  the Outer Yard   the Blade's camp: ash and churned mud over the old flags
  the Kennel Cut   grey ash and pebbles in the burrows, grey cliff walls
  the Moonwell     mossy flags in the court, the moon mosaic only in a ring round the well, fouled green water
  the Hall         marble terrace, cracked
  the Library      the library's wood floor over old flags
  the Fel Pit      fel basin and fel-rotted soil, the fel lake, ridge stone walls
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools.bake_durotar_caves import M, dim
from tools import handbuilt_thunder_axe_fortress as T

AZ = "azshara/ground/az_"
DS = "desolace/ground/ds_"


def _cover(x0, y0, x1, y1, pad=3):
    """A rect covered end to end (the Sundered Bastion's helper), so a material fills the whole room."""
    w, h = x1 - x0, y1 - y0
    r = min(w, h) / 2 + pad
    n = max(1, int(2.5 * max(w, h) / max(1.0, r)))
    return [(x0 + w * i / n if w >= h else (x0 + x1) / 2, (y0 + y1) / 2 if w >= h else y0 + h * i / n, r, r)
            for i in range(n + 1)]


def _room(name, pad=3):
    _k, x0, y0, x1, y1 = T.SPEC["rooms"][name][:5]
    return _cover(x0, y0, x1, y1, pad)


def _sub(name, pad=0):
    x0, y0, w, h = T.SPEC["subzones"][name]
    return _cover(x0, y0, x0 + w, y0 + h, pad)


def spec():
    T.build()
    return dict(
        build="build_baked", seed=1034, slug="thunder_axe_fortress",
        materials={"floor": M(dim(AZ + "highborne_paving", 0.6), dim("dawnhaven/ground/dh_paving_cracked", 0.6)),
                   "gate_f": M(dim(AZ + "scorched", 0.62)),
                   "yard_f": M(dim(DS + "ash_dirt", 0.62), dim("deadwind/ground/dw_camp_mud", 0.6)),
                   "kennel_f": M(dim(DS + "ash_cracked", 0.58), dim(DS + "grey_pebbles", 0.58)),
                   "well_f": M(dim(AZ + "mossy_flag", 0.6), dim(AZ + "marble_terrace", 0.58)),
                   "ring_f": M(dim(AZ + "moon_mosaic", 0.56)),
                   "hall_f": M(dim(AZ + "marble_terrace", 0.6), dim("sky/ground/ae_cracked_paving", 0.6)),
                   "library_f": M(dim("caelora/ground/cs_library_wood", 0.6), dim(AZ + "mossy_flag", 0.58)),
                   "pit_f": M(dim(DS + "fel_basin", 0.62), dim(AZ + "felrot_soil", 0.6)),
                   "water_s": M(DS + "fel_salt"), "water_d": M(DS + "fel_basin"),
                   "wall": M(dim("caelora/ground/cs_wall_ruined_marble", 0.42)),
                   "rock_w": M(dim(DS + "grey_cliff", 0.55)),
                   "pit_w": M(dim(DS + "ridge_stone", 0.5))},
        floor_keys=["floor", "gate_f", "yard_f", "kennel_f", "well_f", "ring_f", "hall_f", "library_f", "pit_f"],
        wall_keys=["wall", "rock_w", "pit_w"],
        floors={"gate_f": _room("The Burned Gate"),
                "yard_f": _room("The Outer Yard"),
                "kennel_f": _sub("The Kennel Cut", 2),
                "well_f": _room("The Fouled Moonwell"),
                "ring_f": [(T.WELL[0], T.WELL[1] + 2, 8, 7)],
                "hall_f": _room("The Hall of Axes"),
                "library_f": _room("The Sunken Library"),
                "pit_f": _sub("The Fel Pit", 2)},
        walls={"rock_w": _sub("The Kennel Cut", 4), "pit_w": _sub("The Fel Pit", 4)},
        pools=[T.POOLS],
        cfg=dict(ao=0.46, depth=0.86, lip=16, lip_col=(0.55, 0.85, 0.40), deep_dark=0.36,
                 foam_col=(170, 240, 120), glows=[]),
    )


if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    sp = spec()
    BD.SPECS = {sp["slug"]: sp}
    BD.C = types.SimpleNamespace(BAKED=T.BAKED, build_baked=T.build_baked)
    BD.bake_spec(sp["slug"], pv)
