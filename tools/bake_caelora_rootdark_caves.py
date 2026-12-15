"""
Bake the Rootdark's underground (tools/handbuilt_caelora_rootdark_caves.py). Each cave has a part that doesn't look like
the rest (Kyle, 14 Dec 2026: "zones in zones").

    PYTHONPATH=. python3 tools/bake_caelora_rootdark_caves.py [spore_gallery chain_socket wardens_deep] [--preview DIR]

  THE SPORE GALLERY  fungal mat and spore moss down the branches, glow lichen in the Weeping Gallery, the fruiting
                     chambers thick with spore moss; the Black Bloom in dark cavern floor with the bloom's black walls
  THE CHAIN SOCKET   worn cut stone round the keepers' galleries, gravity paving in the socket; the Gnawers' breach in
                     chewed crystal and slime with bored rock round it; cut-face walls
  THE WARDENS' DEEP  carved stone in the alcoves, vault floor down the Processional, travertine in the Oath Chamber; the
                     Breach in chewed crystal and bored rock with raw rock walls, where the carving stops
"""
import sys
import types

from tools import bake_durotar_caves as BD
from tools import handbuilt_caelora_rootdark_caves as CC
from tools.bake_durotar_caves import M, dim

CS = "caelora/ground/"
UD = "underdark/materials/"
SK = "sky/ground/"


def _room(rooms, rname, pad=0):
    x, y, w, h = rooms[rname]
    return (x + w // 2, y + h // 2, w // 2 + pad, h // 2 + pad)


def spec_spore():
    CC.build_spore_full()
    R = CC.SPORE_ROOMS
    return dict(
        build="build_spore_full", seed=911, slug="spore_gallery",
        materials={"floor": M(dim(UD + "ud_fungal_mat", 0.7), dim(UD + "ud_myc_threads", 0.7)),
                   "caps": M(dim(UD + "ud_spore_moss", 0.75)),
                   "weep": M(dim(UD + "ud_glow_lichen", 0.8)),
                   "bloom": M(dim(UD + "ud_cavern_dark", 0.6), dim(UD + "ud_bloom_dark", 0.6)),
                   "wall": M(dim(UD + "ud_shelf_wall", 0.5)),
                   "bloom_w": M(dim(UD + "ud_bloom_wall", 0.45))},
        floor_keys=["floor", "caps", "weep", "bloom"],
        wall_keys=["wall", "bloom_w"],
        floors={"caps": [_room(R, n, 0) for n in CC.FRUIT],
                "weep": [_room(R, "The Weeping Gallery", 0)],
                "bloom": [_room(R, "The Black Bloom", 1)]},
        walls={"bloom_w": [_room(R, "The Black Bloom", 5)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.80, 0.95, 1.0), deep_dark=0.38,
                 foam_col=(200, 235, 240), glows=[]),
    )


def spec_socket():
    CC.build_socket_full()
    R = CC.SOCKET_ROOMS
    return dict(
        build="build_socket_full", seed=913, slug="chain_socket",
        materials={"floor": M(dim(CS + "cs_tooth_etched_stone", 0.66), dim(CS + "cs_vault_floor", 0.66)),
                   "socket": M(dim(SK + "kh_gravity_paving_clean", 0.75)),
                   "breach": M(dim(CS + "cs_chewed_crystal", 0.72), dim(CS + "cs_gnawer_slime", 0.72)),
                   "wall": M(dim(CS + "cs_wall_cut_face", 0.5)),
                   "bored_w": M(dim(CS + "cs_bored_rock", 0.55))},
        floor_keys=["floor", "socket", "breach"],
        wall_keys=["wall", "bored_w"],
        floors={"socket": [_room(R, "The Socket", 1)], "breach": [_room(R, "The Breach", 0)]},
        walls={"bored_w": [_room(R, "The Breach", 4)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(0.85, 0.92, 1.0), deep_dark=0.38,
                 foam_col=(220, 230, 240), glows=[]),
    )


def spec_deep():
    CC.build_deep_full()
    R = CC.DEEP_ROOMS
    return dict(
        build="build_deep_full", seed=915, slug="wardens_deep",
        materials={"floor": M(dim(CS + "cs_tooth_etched_stone", 0.68)),
                   "proc": M(dim(CS + "cs_vault_floor", 0.7)),
                   "oath": M(dim(CS + "cs_travertine", 0.56)),
                   "breach": M(dim(CS + "cs_chewed_crystal", 0.72), dim(CS + "cs_bored_rock", 0.7)),
                   "wall": M(dim(CS + "cs_wall_vault", 0.5)),
                   "raw_w": M(dim(UD + "ud_rock_wall", 0.55))},
        floor_keys=["floor", "proc", "oath", "breach"],
        wall_keys=["wall", "raw_w"],
        floors={"proc": [_room(R, "The Processional", 0)], "oath": [_room(R, "The Oath Chamber", 0)],
                "breach": [_room(R, "The Breach", 1)]},
        walls={"raw_w": [_room(R, "The Breach", 6)]},
        pools=[],
        cfg=dict(ao=0.46, depth=0.74, lip=12, lip_col=(1.0, 0.92, 0.80), deep_dark=0.38,
                 foam_col=(230, 220, 205), glows=[]),
    )


SPECS = {"spore_gallery": (CC.SPORE, spec_spore, CC.SPORE_BAKED),
         "chain_socket": (CC.SOCKET, spec_socket, CC.SOCKET_BAKED),
         "wardens_deep": (CC.DEEP, spec_deep, CC.DEEP_BAKED)}

if __name__ == "__main__":
    pv = sys.argv[sys.argv.index("--preview") + 1] if "--preview" in sys.argv else None
    keys = [a for a in sys.argv[1:] if a in SPECS] or list(SPECS)
    for k in keys:
        _name, fn, baked = SPECS[k]
        spec = fn()
        BD.SPECS = {k: spec}
        BD.C = types.SimpleNamespace(BAKED=baked, **{spec["build"]: getattr(CC, spec["build"])})
        BD.bake_spec(k, pv)
