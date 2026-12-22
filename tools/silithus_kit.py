"""
What Silithus's outside maps share (docs/silithus_brief.md, 22 Dec 2026): desert scrub in place of trees, ground clutter,
and the pieces that turn up on every map. The layout steps are Un'Goro's (tools/ungoro_kit.build).

ART: old art first (Kyle, 21 Dec 2026). The ground and props are Tanaris's, the Shimmering Flats', the Needles' and
Feralas's hive. Sheets SI1-SI3 (docs/silithus_art_prompts.md) add the caravan, the new hive and the people.
"""
from tools import ungoro_kit as K

T = K.T
SF = T + "shimmering_flats/props/"
SI = T + "silithus/props/"               # sheet SI2 (docs/silithus_art_prompts.md)
SN = K.SN
FE = K.FE
REGION = "Kalimdor - Silithus"

#: what grows out here, by the engine's three sizes
SCRUB = {
    "big":   [(SI + "si_acacia.png", 7), (SN + "sn_layered_stack.png", 6), (SI + "si_acacia.png", 6)],
    "mid":   [(SN + "sn_barrel_cactus.png", 3), (SN + "sn_dead_shrub.png", 4), (SF + "tan_thorn_scrub.png", 3)],
    "small": [(SN + "sn_desert_sage.png", 3), (SF + "tan_dune_grass.png", 3), (SF + "tan_thorn_scrub.png", 2)],
    "woods": [(SN + "sn_layered_stack.png", 7), (SN + "sn_rock_spire.png", 8)],
}
CLUTTER = [
    (0.016, 60, "tan_dune_grass", 2, SF), (0.032, 58, "tan_thorn_scrub", 2, SF), (0.046, 46, "sn_desert_sage", 2, SN),
    (0.052, 22, "sn_boulder_red", 3, SN), (0.055, 9, "tan_skeleton", 3, SF), (0.063, 26, "sn_barrel_cactus", 2, SN),
    (0.069, 20, "si_acacia", 6, SI), (0.073, 14, "sn_dead_shrub", 3, SN), (0.076, 9, "sn_layered_stack", 5, SN),
]


def props(L):
    P = K.props(L)
    P["si"] = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SI, **kw)
    P["sf"] = lambda n, x, y, h, **kw: L.prop(n, x, y, h, path_dir=SF, **kw)
    return P


def hive(P, spots):
    """(prop, x, y, height) for the hives: SI2's black resin and amber, with the Flats' chitin and Feralas's mounds."""
    for (n, x, y, h) in spots:
        P[{"sf_": "sf", "si_": "si"}.get(n[:3], "fe")](n, x, y, h, solid="core", nudge=6)


def build(M, desc, seed, spacing=9.5, grove_keep=0.5, clutter=CLUTTER):
    return K.build(M, desc, seed, spacing=spacing, grove_keep=grove_keep, trees=SCRUB, clutter=clutter, region=REGION)


generate = K.generate
ell = K.ell
