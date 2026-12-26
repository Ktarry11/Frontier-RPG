"""
Hand-built: the Old Light's mythic wing (docs/mythic_design.md, 26 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE SLOW ROOM (184x172), the Cut. A cave of crystals as long as trees, like the one under Naica. The salt's been closing over things for as long as people have been crossing it, and this is where it's put them.
    The Clear Wall    The First Crossing (1 the Runner)    The Caravan    The Road That Was Here    The Long Crystals    The Slow Room (2 what's kept them)
"""
from tools.cave_kit import lobes, poly, room

SLOW = "The Cut: The Slow Room"
FLOORS = (SLOW,)
OUTSIDE = {"The Cut": ("The Cut", (50, 109), (50, 114))}
SLUG = {SLOW: "slowroom"}
SIZE = {SLOW: (184, 172)}
DOOR = {SLOW: (44, 171)}
START = {SLOW: (44, 163)}
DESC = {SLOW: "It's hot, and it's white, and it's full of beams. They go from the floor to the roof, and from one wall to the other, and they're as thick as a tree and as clear as a window. You go in under the first of them, and you put your hand on it, and there's a hand on the inside."}
SF, SK, SN, OL = "shimmering_flats/materials/", "sky/ground/", "southern_needles/materials/", "old_light/ground/"
_bare = dict(edge=[], bits=[])
_X = [("ds_salt_pinnacles", 6), ("ds_salt_pinnacles", 4)]


def build(ring, grid, each):
    return {SLOW: dict(
        seed=1401,
        rooms={"The Clear Wall": room(lobes((44, 152, 15, 12)), "white", edge=_X), "The First Crossing": room(poly((22, 96), (40, 88), (70, 92), (78, 108), (64, 122), (34, 124), (20, 112)), "plates", edge=_X), "The Caravan": room(lobes((128, 138, 24, 14)), "white", edge=_X),
               "The Road That Was Here": room(poly((140, 74), (158, 66), (172, 78), (172, 106), (156, 114), (142, 102)), "track", edge=_X), "The Long Crystals": room(lobes((36, 46, 19, 16)), "plates", edge=_X), "The Slow Room": room(lobes((102, 44, 36, 27)), "white", edge=[("ds_salt_pinnacles", 7)]), "_still": room(lobes((102, 46, 22, 15)), "glaze", **_bare)},
        links=[([(44, 158), (44, 168)], 13, "white"), ([(44, 146), (46, 116)], 13, "white"), ([(68, 112), (90, 126), (112, 136)], 11, "white"), ([(146, 132), (158, 120), (158, 104)], 11, "track"), ([(40, 96), (36, 56)], 11, "plates"), ([(50, 44), (74, 44)], 11, "white"), ([(150, 78), (138, 62), (126, 52)], 11, "track")],
        pools=[(130, 146, 7, 4, 0)], water=(OL + "ol_mirror_edge", .95, OL + "ol_mirror_edge", .7), solid_pools=0.6,
        floors={"white": (SF + "sf_salt_white", .84), "plates": (SF + "sf_salt_plates", .82), "track": (SF + "sf_track_rut", .98), "glaze": (SF + "sf_salt_glazed", .76)}, walls={"wall": (SK + "sk_white_stone", .46)}, glows=[("glaze", (255, 236, 200), 5.0, .09), ("white", (214, 230, 255), 2.4, .12), ("track", (255, 214, 160), 2.4, .12)],
        dressing=[*each(18, ("ds_salt_pinnacles", 102, 40)), *each(12, ("ds_salt_pinnacles", 82, 36), ("ds_salt_pinnacles", 122, 38)), *each(9, ("ds_salt_pinnacles", 90, 62), ("ds_salt_pinnacles", 118, 60)), *each(13, ("ds_salt_pinnacles", 34, 42)), *each(8, ("ds_salt_pinnacles", 30, 100), ("ds_salt_pinnacles", 66, 98)),
                  *each(5, ("ash_travel_trunks", 118, 132), ("ash_travel_trunks", 140, 134), ("si_salt_sledge", 126, 130), ("si_salt_sledge", 158, 92)), *each(4, ("si_salt_stack", 148, 84), ("si_salt_stack", 166, 88), ("sn_cairn", 48, 110)), *each(4, ("sn_rib_bones", 112, 144))], chests=[(168, 74), (24, 36), (146, 146)],
        bosses=[(46, 128, "The Runner, Nearly There"), (102, 52, "What the Salt Has Kept")], final="What the Salt Has Kept", bits=[],
    )}


KA, KB, KC = "Traveler, Kept", "Crystal, Nearly Finished", "Deer in the Clear Part"
TRASH = {SLOW: [(44, 148, (KA, KB, KA, KC)), (50, 104, (KB, KA, KC, KB)), (92, 128, (KC, KA, KB, KA)), (128, 134, (KA, KA, KB, KC)), (158, 98, (KA, KB, KA, KB)), (36, 50, (KB, KC, KB, KA)), (130, 56, (KA, KB, KC, KA, KB))]}
SHADES = {SLOW: 0.02}
