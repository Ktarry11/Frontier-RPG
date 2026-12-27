"""
Hand-built: the Warmworks' mythic wing (docs/mythic_design.md, 27 Dec 2026). Read by tools/handbuilt_mythic_wings.py, which has the contracts, the helpers and the machinery.

THE HOLD (200x176). There's an iron stair up the back of the works, and it comes out on top, in the middle of a Hold. The snow's stopped where it was. You can walk about in between it.
    The Iron Stair    The Roof of the Works    What Hasn't Landed (1 The Flake That Didn't Land)    Somebody's Washing (off to the side)    Between Two Beats (2 The Quiet Before the Knock)
"""
import math

from tools.cave_kit import lobes, poly, rect, room

HOLD = "The Warmworks: The Hold"
FLOORS = (HOLD,)
OUTSIDE = {"The Warmworks": ("The Warmworks", (190, 90), (184, 94))}
SLUG = {HOLD: "hold"}
SIZE = {HOLD: (200, 176)}
DOOR = {HOLD: (176, 175)}
START = {HOLD: (176, 167)}
DESC = {HOLD: "You come out on the roof, and it's stopped. It's the first thing that you notice. The snow's there, all round you, right up as far as you can see, and it's hanging. You put out a finger and you push a flake, and it moves over, and it stays where you've put it. There isn't a sound anywhere. You find that you're counting."}
EY = "erythra/ground/ey_"
_bare = dict(edge=[], bits=[])
_ROOF = [("ey_chimney", 5), ("ey_boulder", 4), ("ey_chimney_stone", 5)]
_STILL = [("ey_drift", 5), ("ey_boulder", 5), ("ey_dead", 7)]


def _flake(cx, cy, r, floor, thick, squash=.82, side=.0):
    """A snowflake as big as a square: six arms, and two pairs of barbs on every one of them."""
    out = {}

    def bar(key, x0, y0, x1, y1, w):
        n = math.hypot(x1 - x0, y1 - y0) or 1
        ox, oy = -(y1 - y0) / n * w / 2, (x1 - x0) / n * w / 2
        out[key] = room(poly(*[(cx + x, cy + y * squash) for x, y in ((x0 + ox, y0 + oy), (x1 + ox, y1 + oy), (x1 - ox, y1 - oy), (x0 - ox, y0 - oy))]), floor, **_bare)
    for k in range(6):
        a = math.pi / 3 * k + math.pi / 6 + side
        ux, uy = math.cos(a), math.sin(a)
        bar(f"_fl{int(cx)}_{k}", 0, 0, ux * r, uy * r, thick)
        for j, (at, ln) in enumerate(((.45, .30), (.72, .24))):
            for s in (-1, 1):
                b = a + s * math.pi / 3
                bar(f"_fb{int(cx)}_{k}_{j}_{s}", ux * r * at, uy * r * at, ux * r * at + math.cos(b) * r * ln, uy * r * at + math.sin(b) * r * ln, thick * .8)
    return out


def build(ring, grid, each):
    return {HOLD: dict(
        seed=2201,
        rooms={"The Iron Stair": room(rect(164, 150, 188, 172, 3), "iron", edge=[("ey_chain", 5)]), "The Roof of the Works": room(poly((108, 112), (128, 104), (164, 106), (186, 114), (186, 134), (160, 142), (124, 140), (108, 130)), "packed", edge=_ROOF),
               **{f"_seam{k}": room(rect(120 + k * 15, 108, 121.6 + k * 15, 138, .3), "iron", **_bare) for k in range(4)},
               "What Hasn't Landed": room(lobes((52, 124, 30, 24)), "deep", edge=_STILL), **_flake(52, 124, 22, "rose", 2.8), "Somebody's Washing": room(poly((132, 60), (152, 52), (176, 58), (180, 74), (158, 84), (134, 78)), "soft", edge=[("cs_washing_line", 5), ("ey_chimney", 5)]),
               "Between Two Beats": room(lobes((64, 42, 48, 31)), "white", edge=[("ey_dead", 7), ("ps_ice_boulder_frozen", 7), ("ps_snow_boulder", 5)]), "_ring3": room(lobes((64, 42, 38, 24)), "frost", **_bare), "_ring2": room(lobes((64, 42, 30, 19)), "pale", **_bare), **_flake(64, 42, 21, "red", 2.6, side=math.pi / 6)},
        links=[([(176, 160), (176, 174)], 13, "iron"), ([(176, 154), (170, 134)], 13, "packed"), ([(114, 122), (78, 124)], 14, "deep"), ([(152, 108), (154, 80)], 10, "soft"), ([(52, 102), (58, 70)], 14, "frost"), ([(138, 68), (108, 50)], 9, "soft")],
        pools=[], water=(EY + "deep", 1.0, EY + "deep", .7),
        floors={"iron": (EY + "iron", 1.5), "packed": (EY + "soft", .66), "deep": (EY + "deep", .72), "rose": (EY + "soft", .98), "soft": (EY + "soft", .8), "white": (EY + "white", .82), "frost": (EY + "frost", .8), "pale": (EY + "white", .86), "red": (EY + "deep", 1.0)}, walls={"wall": (EY + "deep", .28)},
        glows=[("rose", (255, 180, 170), 4.0, .22), ("pale", (190, 220, 255), 6.0, .06), ("red", (255, 90, 90), 4.0, .3), ("soft", (255, 170, 150), 5.0, .12)],
        dressing=[*each(6, ("ey_cabin", 142, 62)), *each(5, ("ey_chimney", 116, 116), ("ey_chimney", 146, 116), ("ey_chimney_stone", 176, 126))],
        chests=[(170, 64), (124, 134), (28, 116)], bosses=[(52, 124, "The Flake That Didn't Land"), (64, 42, "The Quiet Before the Knock")], final="The Quiet Before the Knock", bits=[],
        effects=dict(particles={"sprites": ["p_snow_red", "p_snow_rose"], "count": 70, "size": 0.34, "fall": 0, "wind": 0, "sway": 1.5, "spin": 0}),
    )}


GU, NU, WH = "Breath Somebody Held", "Number Nobody Said", "White, Coming Over the Roof"
TRASH = {HOLD: [(168, 140, (WH, GU, WH, GU)), (150, 122, (GU, GU, NU, GU)), (126, 126, (NU, GU, NU, WH)), (156, 72, (GU, NU, GU)), (92, 124, (WH, WH, GU, WH)), (54, 90, (NU, WH, NU, GU)), (96, 56, (WH, NU, WH, NU)), (36, 62, (WH, NU, WH, GU, NU))]}
SHADES = {HOLD: 0.04}
