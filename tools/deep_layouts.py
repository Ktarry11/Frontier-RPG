"""
The shapes of Thunvald's dungeons and caves (Kyle, 28 Dec 2026: "Have dungeon and map variety bro..you're getting boring again", "Dungeons can be multiple levels and larger
as they're end game. Same with larger caves").

From Regndal on, nine dungeons had been drawn on one skeleton (a hub with six arms) and about twenty caves on another (a diamond). Every one of them has a shape of its own here,
and nothing else in this file may look like it. `PYTHONPATH=. python3 tools/deep_layouts.py plans OUT.png` draws all of them side by side: look at that before adding one.

A zone's *_deeps.py still says what's in each room: its floor, what's painted on it, its props, its packs and its boss. This moves the rooms (and everything in them) to new places,
gives them new walls, joins them up in another way, and can put some of them on another floor. relay(globals()) does it, before the CaveKit's made.

    LAYOUTS[floor] = [Level(...), ...]      the first is the floor itself, and each one after that is under (or over) the one before
    Level(size, door, start, rooms, links, packs, name, desc, stair, floors, walls)
        rooms    {old room: (shape, (x, y) its middle)}, or {new room: (shape, None, floor key[, edge])}
        packs    [(x, y)] more trash, for the new ground; it's made up of the same people as the rest
        stair    ((x, y) the hole in the floor above, (x, y) where you stand when you come back out of it)
"""
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.cave_kit import lobes, poly, rect, room  # noqa: E402


class Level:
    def __init__(self, size, door, start, rooms, links, packs=(), name=None, desc=None, stair=None, floors=None, walls=None, who=None):
        self.size, self.door, self.start, self.rooms, self.links, self.packs = size, door, start, rooms, links, packs
        self.name, self.desc, self.stair, self.floors, self.walls, self.who = name, desc, stair, floors, walls, who


def ring(cx, cy, rx, ry, a0=0, a1=360, n=28):
    """Points round an ellipse, clockwise from the right, for a link that goes round."""
    return [(int(round(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)))), int(round(cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))))) for i in range(n + 1)]


def _box(shape):
    if shape[0] == "rect":
        return shape[1:5]
    e = shape[1]
    return (min(q[0] - q[2] for q in e), min(q[1] - q[3] for q in e), max(q[0] + q[2] for q in e), max(q[1] + q[3] for q in e))


def _mid(shape):
    x0, y0, x1, y1 = _box(shape)
    return ((x0 + x1) / 2, (y0 + y1) / 2)


def _far(box, x, y):
    x0, y0, x1, y1 = box
    return ((x - (x0 + x1) / 2) / max(1, (x1 - x0) / 2)) ** 2 + ((y - (y0 + y1) / 2) / max(1, (y1 - y0) / 2)) ** 2


def _moved_shape(fn, moves):
    """What was painted on the floor of each room, on the floor of that room where it is now. moves: [(old box, new box, dx, dy)]"""
    import numpy as np

    def f(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float)
        x, y = np.broadcast_arrays(x, y)
        d = np.stack([_far(nb, x, y) for _ob, nb, _dx, _dy in moves])
        own = d.argmin(axis=0)
        out = np.full(x.shape, -9.0)
        for i, (ob, _nb, dx, dy) in enumerate(moves):
            here = (own == i) & (d[i] < 2.2)
            ox, oy = x - dx, y - dy
            inside = here & (_far(ob, ox, oy) < 1.7)
            v = np.broadcast_to(np.asarray(fn(ox, oy), float), x.shape)
            out = np.where(inside, v, out)
        return out
    return f


def relay(ns):
    """Rewrite a *_deeps module's tables (FLOORS, SIZE, DOOR, START, DESC, REGION, PLANS, TRASH, BELOW, _SLUG, _AIR) to the layouts here."""
    floors, below = [], dict(ns.get("BELOW", {}))
    trash = ns.setdefault("TRASH", {})
    for f in ns["FLOORS"]:
        floors.append(f)
        levels = LAYOUTS.get(f)
        if not levels:
            continue
        P = ns["PLANS"][f]
        for L in levels:
            L.rooms = {n: (P["rooms"][n]["shape"], _mid(P["rooms"][n]["shape"])) if spec == SAME else spec for n, spec in L.rooms.items()}
            L.links = [P["links"][ln] if isinstance(ln, int) else ln for ln in L.links]
        old = {n: _box(r["shape"]) for n, r in P["rooms"].items()}
        put = {n: (i, spec) for i, L in enumerate(levels) for n, spec in L.rooms.items() if n in old}
        lost = set(old) - set(put)
        assert not lost, (f, "rooms with nowhere to go", lost)

        def home(x, y):
            return min(old, key=lambda n: _far(old[n], x, y))

        def go(x, y):
            n = home(x, y)
            i, spec = put[n]
            mx, my = _mid(P["rooms"][n]["shape"])
            return i, int(round(x - mx + spec[1][0])), int(round(y - my + spec[1][1]))
        packs = trash.get(f, [])
        above = f
        for i, L in enumerate(levels):
            name = f if i == 0 else L.name
            if i:
                floors.append(name)
            q = {k: v for k, v in P.items() if k not in ("rooms", "links", "pools", "bosses", "dressing", "chests", "final", "floor_shapes", "more_doors")}
            q["rooms"], moves = {}, []
            for n, spec in L.rooms.items():
                if n in old:
                    r = dict(P["rooms"][n], shape=spec[0])
                    mx, my = _mid(P["rooms"][n]["shape"])
                    moves.append((old[n], _box(spec[0]), spec[1][0] - mx, spec[1][1] - my))
                else:
                    edge = spec[3] if len(spec) > 3 else next(iter(P["rooms"].values())).get("edge")
                    r = room(spec[0], spec[2], edge=[] if n.startswith("_") else edge)
                q["rooms"][n] = r
            q["links"] = list(L.links)
            q["pools"] = [(*go(p[0], p[1])[1:], *p[2:]) for p in P.get("pools", ()) if go(p[0], p[1])[0] == i]
            if not q["pools"]:
                q["pools"] = []
            q["bosses"] = [(*go(b[0], b[1])[1:], b[2]) for b in P["bosses"] if go(b[0], b[1])[0] == i]
            q["dressing"] = [(d[0], *go(d[1], d[2])[1:], *d[3:]) for d in P["dressing"] if go(d[1], d[2])[0] == i]
            q["chests"] = [go(*c)[1:] for c in P.get("chests", ()) if go(*c)[0] == i]
            q["final"] = P["final"] if any(b[2] == P["final"] for b in q["bosses"]) else (q["bosses"][-1][2] if q["bosses"] else None)
            q["floor_shapes"] = {k: (key, _moved_shape(fn, moves)) for k, (key, fn) in P.get("floor_shapes", {}).items()} if moves else {}
            if L.floors:
                q["floors"] = {**q["floors"], **L.floors}
            if L.walls:
                q["walls"] = {**q["walls"], **L.walls}
            q["seed"] = P["seed"] + 700 + i
            here = {r["floor"] for r in q["rooms"].values()} | {ln[2] for ln in q["links"]} | ({"pool"} if q["pools"] else set())
            if "solid_floors" in q:                         # only what this floor's got
                q["solid_floors"] = tuple(k for k in q["solid_floors"] if k in here)
                if not q["solid_floors"]:
                    del q["solid_floors"]
            q["glows"] = [g for g in P.get("glows", ()) if g[0] in here]
            nxt = levels[i + 1] if i + 1 < len(levels) else None
            if nxt:
                q["more_doors"] = [nxt.stair[0]]
                below[nxt.name] = (name, *nxt.stair)
            ns["PLANS"][name] = q
            ns["SIZE"][name], ns["DOOR"][name], ns["START"][name] = L.size, L.door, L.start
            ns["REGION"][name] = ns["REGION"][f]
            ns["_AIR"][name] = ns["_AIR"][f]
            if i:
                ns["DESC"][name] = L.desc
                ns["_SLUG"][name] = f"{ns['_SLUG'][f]}{i + 1}"
            mine = []
            for (x, y, who) in packs:
                far = math.sqrt(_far(old[home(x, y)], x, y))
                if far > .74:                               # it stood in a passage that isn't there any more: bring it in
                    mx, my = _mid(P["rooms"][home(x, y)]["shape"])
                    x, y = mx + (x - mx) * .74 / far, my + (y - my) * .74 / far
                j, nx, ny = go(x, y)
                if j == i:
                    mine.append((nx, ny, who))
            crews = L.who or [w for _x, _y, w in packs]
            mine += [(x, y, crews[(k * 5 + 2) % len(crews)]) for k, (x, y) in enumerate(L.packs)] if crews else []
            if mine:
                trash[name] = mine
                q.pop("fixed_spawns", None)
            above = name
    ns["FLOORS"] = tuple(floors)
    if below:
        ns["BELOW"] = below


R = ring
LAYOUTS = {}
SAME = "same"           # a room that stays where it was drawn; and a number in a level's links is that link of the old plan
# ============================================================================== the seven older dungeons, 29 Dec 2026: the ground floors stay as they were, and what's at the end of each has gone up (or down)
# a leaf: a hull seen from above, with the keel down the middle of it
LAYOUTS["The Upturned Keel"] = [
    Level((244, 150), (36, 149), (36, 141), {
        **{n: SAME for n in ("_under hatch a", "_under hatch b", "The Steering Hold", "The Rowing Deck", "_ua", "_ub", "The Mast-Step", "_ms", "The Bare Sea Bed")},
        "The Stove-In Planks": (lobes((212, 74, 17, 14)), None, "frost", [("ashx_ice_stalagmites", 5), ("th_tarred_logs", 5), ("shipwreck_fragment", 5)])},
        [0, 1, 2, 3, 4, 5, 7, ([(182, 74), (204, 74)], 13, "frost"), ([(212, 68), (212, 48)], 9, "frost")], packs=[(214, 78)]),
    Level((240, 130), (26, 129), (26, 121), {
        "The Stern-Post": (lobes((26, 66, 17, 15)), None, "frost", [("ashx_ice_stalagmites", 5), ("th_tarred_logs", 5), ("shipwreck_fragment", 5)]),
        "The Prow": (poly((191, 38), (207, 42), (223, 54), (233, 66), (223, 78), (207, 90), (191, 94)), (212, 66))},
        [([(26, 74), (26, 128)], 11, "deck"), ([(34, 58), (62, 36), (108, 24), (160, 28), (200, 52)], 11, "deck"), ([(34, 74), (62, 96), (108, 108), (160, 104), (200, 80)], 11, "deck"),
         ([(36, 66), (198, 66)], 8, "frost"), ([(84, 32), (84, 66)], 8, "deck"), ([(146, 66), (146, 104)], 8, "deck")],
        packs=[(26, 98), (58, 38), (108, 26), (160, 30), (60, 94), (108, 106), (160, 102), (84, 66), (128, 66), (168, 66)],
        name="The Upturned Keel: Under the Shelf", stair=((212, 47), (212, 54)),
        desc="There's a hole in her side, and you climb up through it, and you're standing on the bottom of the ship. It's all green and barnacled. The keel goes off in front of you like a road. You could reach up and touch the rock that she's caught on, and it's got ice hanging from it, and it creaks. Somebody's standing at the far end with his arms folded. He's got his back to you, and he's still looking ahead."),
]
# one enormous room with next to nothing in it, and two windows
LAYOUTS["The Hollow Reeve"] = [
    Level((172, 250), (52, 249), (52, 241), {
        **{n: SAME for n in ("The Left Boot", "The Right Boot", "The Knee", "The Other Knee", "The Belt", "The Chest", "His Open Hand", "The Hand on the Staff")},
        "Under His Collar": (lobes((86, 46, 24, 11)), None, "marble")},
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, ([(86, 44), (86, 26)], 9, "marble")], packs=[(94, 48)]),
    Level((204, 162), (102, 161), (102, 153), {
        "Inside His Head": (lobes((102, 80, 60, 46)), None, "pale"),
        "Behind the Mouth": (lobes((102, 50, 28, 18)), (102, 50)), "_mouth": (lobes((102, 40, 14, 4)), (102, 40)),
        "The Left Eye": (lobes((174, 34, 20, 14)), (174, 34)),
        "The Eye He Kept an Eye On": (lobes((30, 34, 20, 14)), None, "marble"), "His Good Ear": (lobes((22, 94, 14, 17)), None, "stone"), "His Bad Ear": (lobes((182, 94, 14, 17)), None, "stone")},
        [([(102, 120), (102, 160)], 12, "marble"), ([(144, 54), (166, 42)], 11, "marble"), ([(60, 54), (38, 42)], 11, "marble"), ([(48, 90), (26, 94)], 10, "stone"), ([(156, 90), (178, 94)], 10, "stone")],
        packs=[(102, 138), (74, 98), (130, 98), (62, 74), (142, 74), (30, 36), (22, 94), (182, 94)],
        name="The Hollow Reeve: Inside His Head", stair=((86, 25), (86, 32)),
        desc="It's empty. You could get the whole of Langskygge in here, and there'd be room over for the horses. There are two windows, a long way apart, and the light comes in and lies on the floor in two big rounds. When you cough it goes all the way round, and it comes back to you sounding like somebody older. There's some writing on the far wall, just behind the mouth. It's quite small, and it's low down, and you'd have to go right up to it."),
]
# a waffle: the beams of a roof, with a great deal of nothing in between
LAYOUTS["The Tithe Barn"] = [
    Level((210, 196), (30, 195), (30, 187), {
        **{n: SAME for n in ("The Cat-Door", "Under the Boards", "The Good Sacks", "The Threshing Floor", "The Winnowing Door", "By the Stove")},
        "The Foot of the Ladder": (lobes((46, 32, 26, 13)), None, "hay")},
        [0, 1, 2, 5, 6, ([(36, 64), (40, 40)], 10, "sack"), ([(66, 36), (92, 48), (106, 80)], 12, "board"), ([(138, 84), (160, 60), (172, 38)], 11, "board"), ([(46, 26), (46, 11)], 9, "hay")], packs=[(52, 34), (156, 62)]),
    Level((240, 176), (30, 175), (30, 167), {
        "The Top of the Ladder": (lobes((30, 146, 14, 10)), None, "board"),         # the first room's the one that the door leads to (cave_kit)
        "The Loft": (lobes((62, 32, 40, 17)), (62, 32)),
        "The Last Bay": (lobes((206, 84, 26, 40)), (206, 84)),
        "The Swallows' End": (lobes((186, 146, 20, 13)), None, "board")},
        [([(30, 146), (30, 174)], 11, "board"), ([(30, 146), (176, 146)], 9, "board"), ([(30, 98), (186, 98)], 9, "board"), ([(80, 50), (186, 62)], 9, "board"),
         ([(30, 146), (30, 40)], 9, "board"), ([(84, 146), (84, 44)], 9, "board"), ([(138, 146), (138, 56)], 9, "board")],
        packs=[(30, 122), (30, 72), (84, 146), (138, 146), (84, 98), (138, 98), (56, 98), (112, 54), (138, 76), (188, 146), (164, 98)],
        name="The Tithe Barn: The Rafters", stair=((46, 10), (46, 17)),
        desc="It's all beams up here, and each one's as wide as a cart road, and in between them there isn't anything. You look over the edge. There's the threshing floor, and it's the size of a tablecloth. There's a cloud, a small one, and it's got its own swallows. Something's plaited a ribbon round every beam, all the way along to the end. They're tied in very neat bows."),
]
# a pair of antlers, and he's sitting in between them
_L = [(104, 158), (72, 150), (50, 126), (46, 94), (58, 62), (92, 42)]
LAYOUTS["The Night Hall"] = [
    Level((196, 178), (28, 177), (28, 169), {
        **{n: SAME for n in ("The Tracks in the Snow", "The Porch", "Long Table Feast", "The Dancing Floor", "The Cloakroom", "Past the Last Lamp")},
        "The Back Door": (rect(140, 108, 176, 134, 3), None, "plank")},
        [0, 1, 2, 3, 5, 6, ([(108, 118), (146, 120)], 13, "plank"), ([(158, 112), (158, 92)], 9, "snow")], packs=[(164, 122)]),
    Level((224, 206), (112, 205), (112, 197), {
        "The Edge of the Trees": (lobes((112, 166, 22, 15)), None, "snow"),
        "The High Seat": (lobes((112, 40, 29, 26)), (112, 40)),
        **{n: (lobes((x, y, 14, 11)), None, "snow") for n, x, y in (("The Wrong Turning", 20, 112), ("The Lamp That's Out", 17, 68), ("Somebody's Mitten", 32, 24),
                                                                   ("The Other Wrong Turning", 204, 112), ("The Snowed-Up Cart", 207, 68), ("The Owl's Tree", 192, 24))}},
        [([(112, 170), (112, 204)], 12, "snow"), (_L, 11, "snow"), ([(224 - x, y) for x, y in _L], 11, "snow")] +
        [([(a if s else 224 - a, b), (c if s else 224 - c, d)], 8, "snow") for s in (1, 0) for a, b, c, d in ((62, 140, 18, 112), (46, 100, 12, 68), (54, 70, 30, 22))],
        packs=[(112, 186), (72, 150), (152, 150), (48, 112), (176, 112), (52, 78), (172, 78), (74, 52), (150, 52), (20, 112), (210, 70), (32, 26), (204, 112)],
        walls={"wall": ("thunvald/th_pine_needles", .36)}, name="The Night Hall: The Ride", stair=((158, 91), (158, 98)),
        desc="It's the wood again, and it's the same snow, but there's a road cut through it, and it's been ridden on every night for a very long time. It goes two ways, and they both bend round, and they've got little paths coming off them that don't go anywhere. There's a lamp in every tree. You can hear somebody reading out names, up ahead. He gets to the end of them, and he stops, and he waits to see if anybody answers."),
]
# a cog: a wheel with its teeth on the outside, and the stone in the middle
_T = [math.radians(a) for a in (0, 32, 64, 116, 148, 180, 212, 244, 270)]
LAYOUTS["The Ninth Mill"] = [
    Level((204, 220), (102, 219), (102, 211), {
        **{n: SAME for n in ("The Tail-Water", "The Wheel-Pit", "The Pit Floor", "The Great Spur", "The Hopper Room", "The Bolting Loft")},
        "The Sack Hoist": (rect(106, 32, 146, 60, 3), None, "plank")},
        [0, 1, 2, 3, 4, 5, 6, ([(70, 40), (112, 45)], 12, "flour"), ([(116, 92), (126, 54)], 11, "plank"), ([(126, 38), (126, 16)], 9, "plank")], packs=[(130, 48)]),
    Level((240, 214), (118, 213), (118, 205), {
        "_axle": (lobes((118, 170, 15, 10)), None, "plank"),
        "The Stone Floor": (lobes((118, 104, 42, 30)), (118, 104)),
        "The Attic": (lobes((212, 36, 22, 17)), (212, 36))},
        [([(118, 164), (118, 212)], 12, "plank"), (R(118, 104, 80, 64, n=40), 12, "plank"), ([(118, 42), (118, 82)], 12, "plank"), ([(178, 62), (204, 42)], 10, "plank")] +
        [([(round(118 + 80 * math.cos(t)), round(104 + 64 * math.sin(t))), (round(118 + 101 * math.cos(t)), round(104 + 82 * math.sin(t)))], 14, "plank") for t in _T],
        packs=[(118, 184), (56, 144), (180, 144), (38, 104), (198, 104), (56, 64), (118, 40), (22, 104), (214, 104), (82, 46), (150, 46)],
        name="The Ninth Mill: The Wheel's Back", stair=((126, 15), (126, 22)),
        desc="You're on the wheel. It's lying flat, and it's as big as a village, and it's got teeth all round the edge that you could build a house on. It's moving. You don't see it, but you look at the wall, and then you look at it again, and it's a different bit of wall. The stone's in the middle, and there's one way across to it. It's gone round so often that it's worn a path in the air, and you can feel the edge of it as you walk by."),
]
# a parliament: three benches bent round one chair
LAYOUTS["The Long Barrow"] = [
    Level((204, 172), (102, 171), (102, 163), {
        **{n: SAME for n in ("The Passage", "The Doorkeeper's Lodge", "The Double Bed", "The Counting Room", "The Grave Goods")},
        "The Robing Room": (rect(70, 36, 112, 62, 3), None, "flag")},
        [0, 1, 2, 3, 4, ([(130, 54), (106, 49)], 11, "flag"), ([(91, 42), (91, 20)], 9, "flag")], packs=[(84, 50)]),
    Level((228, 178), (176, 177), (176, 169), {
        "The Clerk's Table": (lobes((172, 146, 24, 14)), None, "slab"),
        "The End of the Passage": (lobes((114, 38, 30, 25)), (114, 38)),
        "The Back Room": (lobes((24, 34, 18, 14)), (24, 34)),
        "The Obliging Side": (lobes((56, 112, 22, 15)), None, "slab"), "The Other Side": (lobes((194, 84, 18, 20)), None, "slab")},
        # closed at both ends and cut through by aisles, like the seats of a theater. (It mustn't look like a candlestick: it did, the first time)
        [(R(114, 38, r, q, 14, 166), 9, "slab") for r, q in ((52, 46), (76, 72), (100, 98))] +
        [([(round(114 + 52 * math.cos(t)), round(38 + 46 * math.sin(t))), (round(114 + 100 * math.cos(t)), round(38 + 98 * math.sin(t)))], 10, "flag") for t in map(math.radians, (14, 62, 118, 166))] +
        [([(172, 148), (160, 120)], 12, "slab"), ([(24, 38), (20, 60)], 9, "dark"), ([(114, 84), (114, 58)], 12, "flag")],
        packs=[(176, 158), (150, 128), (112, 134), (58, 114), (22, 74), (196, 84), (114, 110), (62, 88), (166, 88), (40, 64), (90, 78), (140, 78)],
        name="The Long Barrow: The House of Kings", stair=((91, 19), (91, 26)),
        desc="It's a big half-round room, and it's all benches, and they go down in steps to one chair. Every place has got a name on it, and a cushion, and a little bell. Most of them are full. They're very old kings, and some of them are asleep, and one of them's brought his own sandwiches. They all look round when you come in. There's a bit of whispering, and somebody writes something down. You've got a feeling that you've just been counted."),
]
# a cup with two handles: up the stem, and the king's in the bowl of it
_H = [(72, 58), (34, 44), (18, 72), (32, 104), (78, 96)]
LAYOUTS["The Long Feast"] = [
    Level((212, 180), (106, 179), (106, 171), {
        **{n: SAME for n in ("The Little Door", "The Long Board", "The Spit", "The Dish", "The Corner Table", "The Verse")},
        "Below the Salt": (lobes((106, 46, 28, 15)), None, "cloth")},
        [0, 1, 2, 3, 4, 5, ([(106, 78), (106, 50)], 15, "cloth"), ([(106, 40), (106, 20)], 9, "cloth")], packs=[(116, 48)]),
    Level((220, 200), (110, 199), (110, 191), {
        "The Children's Table": (rect(58, 166, 162, 186, 3), None, "board"),
        "_knot": (lobes((110, 142, 20, 12)), None, "board"),
        "The Top of the Table": (lobes((110, 72, 48, 38)), (110, 72)),
        "The Next Morning": (lobes((24, 74, 18, 16)), (24, 74))},
        [([(110, 180), (110, 198)], 12, "board"), ([(110, 172), (110, 102)], 13, "cloth"), (_H, 10, "board"), ([(220 - x, y) for x, y in _H], 10, "board")],
        packs=[(76, 176), (144, 176), (110, 142), (110, 122), (186, 44), (202, 72), (188, 102), (34, 100)],
        name="The Long Feast: The King's End", stair=((106, 19), (106, 26)),
        desc="It's quieter at this end. The cloth's better, and so are the forks, and nobody's singing. There's a way round behind the chairs on both sides, for whoever's bringing the gravy, and it's worn right down into the stone. The king's got a carving knife in his hand. He's got a boar in front of him with an apple in its mouth, and it's still steaming. He's looking at his cup. Everybody's looking at him, and they've all got their plates held out."),
]


# ============================================================================== Sotviken
# a warehouse: five long aisles between the racks, and a road across each end of them. Then up the stair to the offices, which look out over the harbor and go round with it
LAYOUTS["The Long Store"] = [
    Level((244, 190), (26, 189), (26, 181), {
        "The Weighing Floor": (rect(6, 154, 60, 184, 3), (33, 169)),
        "The Long Aisle": (rect(72, 34, 106, 150, 2), (89, 92)),
        "The First Aisle": (rect(30, 34, 48, 134, 2), None, "brick"),
        "The Third Aisle": (rect(130, 34, 148, 150, 2), None, "brick"),
        "The Fourth Aisle": (rect(166, 34, 184, 150, 2), None, "brick"),
        "The East Racks": (rect(196, 64, 240, 156, 3), (218, 112)),
        "The Loading Doors": (rect(110, 6, 170, 22, 2), None, "board"),
        "_top": (rect(30, 24, 226, 38, 1), None, "brick"), "_foot": (rect(56, 144, 226, 158, 1), None, "brick"), "_east": (rect(210, 30, 226, 70, 1), None, "brick")},
        [([(33, 160), (39, 130)], 10, "brick"), ([(140, 30), (140, 14)], 12, "board"), ([(166, 14), (222, 14)], 7, "board")],
        packs=[(39, 112), (39, 78), (39, 46), (64, 30), (139, 60), (139, 96), (139, 130), (175, 48), (175, 84), (175, 120), (120, 31), (118, 151), (156, 151), (196, 31), (126, 14)]),
    Level((226, 176), (16, 175), (16, 167), {
        "The Head of the Stair": (rect(6, 154, 40, 171, 3), None, "board"),
        "The Rope Loft": (lobes((36, 118, 29, 22)), (36, 118)),
        "The Counting Room": (rect(28, 38, 82, 80, 4), (55, 59)),
        "The Mantel Room": (rect(100, 8, 152, 50, 4), (126, 29)),
        "The Long Window": (poly((110, 74), (140, 74), (160, 92), (164, 118), (150, 118), (144, 100), (130, 88), (110, 88)), None, "mat"),
        "The Harbormaster's Office": (rect(140, 116, 218, 166, 4), (179, 141))},
        [([(22, 158), (28, 130)], 11, "board"), ([(38, 104), (48, 74)], 11, "board"), ([(76, 58), (104, 40)], 11, "mat"), ([(78, 70), (116, 80)], 11, "mat"), ([(156, 112), (166, 126)], 13, "mat")],
        packs=[(24, 160), (92, 74), (128, 81), (152, 102), (90, 50), (212, 124)],
        name="The Long Store: The Offices", stair=((222, 14), (214, 14)),
        desc="It's quiet up here, and there's carpet. The offices go round in a curve, the way that the harbor does, and there's a great long window, and you can see all of the ships. Somebody's put roses in a vase on every sill. Nobody's changed the water. There's one door at the far end with a light under it, and there's a voice, and it's wishing somebody good night, over and over, as if it was practicing."),
]
# brick pipes, laid square, the way that you'd really build a drain; and what they run down to
LAYOUTS["Down the Runs"] = [
    Level((156, 150), (30, 149), (30, 141), {
        "The Grating": (rect(12, 120, 48, 142, 3), (30, 131)),
        "The Left-Hand Run": (rect(12, 40, 34, 84, 3), (23, 62)),
        "The Right-Hand Run": (rect(118, 58, 142, 104, 3), (130, 81)),
        "The Crossing": (lobes((78, 84, 15, 12)), None, "brick"), "The Outfall": (rect(96, 8, 146, 30, 3), None, "tile")},
        [([(30, 124), (30, 104), (78, 104), (78, 40), (23, 40), (23, 56)], 8, "brick"), ([(23, 80), (23, 104), (32, 104)], 8, "brick"), ([(78, 84), (130, 84)], 8, "brick"), ([(78, 104), (78, 128), (130, 128), (130, 98)], 8, "brick"), ([(130, 62), (130, 20)], 9, "tile"), ([(78, 40), (78, 18), (104, 18)], 8, "tile"), ([(112, 24), (112, 7)], 9, "tile")]),
    Level((150, 126), (20, 125), (20, 117), {
        "The Last Step": (lobes((22, 104, 15, 11)), None, "brick"),
        "Where It All Ends Up": (lobes((94, 54, 46, 38)), (94, 48))},
        [([(24, 100), (24, 78), (56, 66)], 11, "brick")],
        packs=[(24, 86), (70, 78), (120, 68), (112, 28), (66, 34)], who=[("Runs Eel",) * 3, ("Runs Eel",) * 2],
        name="Down the Runs: The Cistern", stair=((112, 6), (112, 13)), walls={"wall": ("frontier_town/roads/road_brick", .34)},
        desc="There aren't any more pipes. It's one room, as big as the harbor, and somebody built it with a great deal of care, with a brick roof like the inside of a barrel. There's nobody left who knows that it's here. All the gutters in Lysby come out in the walls, round the edge, and they drip. The floor's red from the one side to the other, and it's going up and down."),
]
# a street, with the lamps hung up in houses along it, and it turns a corner at the end
LAYOUTS["The Lamp Cellar"] = [
    Level((176, 112), (20, 111), (20, 103), {
        "The Filling Bench": (rect(4, 78, 40, 106, 3), (22, 92)),
        "Lampside Street": (rect(56, 84, 92, 108, 2), (74, 93)),
        "Ropewalk Row": (rect(60, 40, 98, 68, 2), (79, 54)),
        "Harbor Row": (rect(108, 86, 138, 106, 2), None, "board"), "Chandler's Yard": (rect(108, 46, 134, 66, 2), None, "board"),
        "The One at the Back": (lobes((142, 26, 26, 19)), (142, 26)), "_street": (rect(36, 70, 166, 82, 1), None, "board"), "_up": (rect(152, 40, 166, 80, 1), None, "brick")},
        [([(74, 88), (74, 76)], 9, "board"), ([(79, 62), (79, 74)], 9, "board"), ([(122, 90), (122, 78)], 9, "board"), ([(121, 62), (121, 74)], 9, "board")]),
]
# ============================================================================== Hjarteslag
# it's a drum. There's a passage right round the outside, and another one inside that, and there's somebody sitting in the middle, counting. The skin's underneath
LAYOUTS["The Drumhold"] = [
    Level((236, 220), (118, 219), (118, 211), {
        "The Muster of the Storm": (lobes((118, 194, 30, 16)), (118, 194)),
        "The Twin Anvils": (lobes((34, 108, 26, 24)), (34, 108)),
        "The Cage": (lobes((202, 108, 26, 24)), (202, 108)),
        "The Red Chapel": (rect(92, 8, 144, 46, 4), (118, 27)),
        "The Long Count": (lobes((118, 108, 27, 21)), (118, 108))},
        [(R(118, 108, 82, 74), 12, "iron"), (R(118, 108, 47, 40), 10, "slab"), ([(48, 156), (84, 134)], 10, "iron"), ([(188, 156), (152, 134)], 10, "iron"), ([(118, 68), (118, 34)], 11, "iron"), ([(118, 104), (118, 84)], 9, "slab"), ([(72, 108), (96, 108)], 9, "slab"), ([(164, 108), (140, 108)], 9, "slab")],
        packs=[(60, 160), (176, 160), (58, 56), (178, 56), (84, 134), (152, 134), (71, 108), (165, 108), (118, 148), (118, 68), (92, 76), (144, 76)]),
    Level((200, 168), (30, 167), (30, 159), {
        "The Foot of the Drum": (lobes((32, 146, 20, 12)), None, "slab"),
        "The Drumskin": (lobes((104, 74, 58, 45)), (104, 74)),
        "The Pause": (lobes((174, 28, 20, 18)), (174, 28))},
        [([(38, 142), (52, 124), (70, 104)], 13, "slab"), ([(142, 46), (164, 34)], 10, "void")],
        packs=[(40, 144), (56, 120), (66, 48), (146, 100), (104, 114), (62, 92)],
        name="The Drumhold: The Drumskin", stair=((118, 84), (118, 92)),
        desc="You come out underneath, and there's a drum. It's the whole of the floor. It's one skin, as pale as the moon, and it's stretched from wall to wall, and it's as big as a field. There's a mark burned into the middle where the hammer comes down. You take a step, and it gives, just a little, and it says something back to you, and it's so low that you only feel it in your teeth."),
]
# four long slits, side by side, and they're all open at the one end
LAYOUTS["Behind the Gills"] = [
    Level((176, 136), (24, 135), (24, 127), {
        "The First Fold": (lobes((24, 114, 17, 13), (24, 78, 9, 34), (24, 40, 8, 26)), (24, 114)),
        "The Left-Hand Fold": (lobes((62, 78, 10, 44)), (62, 78)),
        "The Right-Hand Fold": (lobes((100, 78, 10, 44)), (100, 78)),
        "The Last Fold": (lobes((138, 84, 10, 40)), None, "soft"),
        "Where the Wind Turns Round": (lobes((120, 26, 46, 19)), (120, 27))},
        [([(24, 26), (62, 20), (90, 22)], 11, "soft"), ([(62, 40), (62, 22)], 11, "soft"), ([(100, 42), (102, 28)], 11, "soft"), ([(138, 50), (136, 32)], 11, "soft")]),
]
# it's a hook. You go down the chain, and you come out in the bend of it
LAYOUTS["The First Hook"] = [
    Level((92, 190), (46, 189), (46, 181), {
        "The Lip of It": (lobes((46, 170, 19, 13)), (46, 170)),
        "The Old Iron": (lobes((26, 86, 17, 15)), (26, 86)),
        "The Healed Side": (lobes((68, 60, 17, 14)), (68, 60)),
        "The Long Hang": (lobes((46, 22, 20, 14)), None, "scar")},
        [(R(46, 142, 13, 15), 8, "scar"), (R(46, 108, 12, 14), 8, "scar"), (R(46, 74, 13, 15), 8, "scar"), (R(46, 44, 11, 12), 8, "scar"), ([(46, 164), (46, 154)], 9, "scar"), ([(46, 130), (46, 118)], 9, "scar"), ([(46, 96), (46, 86)], 9, "scar"), ([(46, 62), (46, 54)], 9, "scar"), ([(46, 34), (46, 24)], 9, "scar"), ([(46, 20), (46, 10)], 8, "scar")]),
    Level((156, 160), (118, 159), (118, 151), {
        "The Shank": (lobes((118, 134, 14, 14), (118, 96, 11, 40)), None, "scar"),
        "The Barb": (lobes((44, 62, 34, 26)), (44, 60))},
        [([(118, 100), (118, 62), (112, 40), (96, 24), (74, 20), (54, 28), (46, 44)], 15, "raw"), ([(44, 78), (44, 104), (58, 116)], 11, "raw")],
        packs=[(118, 120), (118, 86), (112, 46), (86, 24), (50, 106)], who=[("Rust Barb",) * 3, ("Rust Barb",) * 2],
        name="The First Hook: The Barb", stair=((46, 6), (46, 13)), floors={"scar": ("thunvald/th_red_clay", .84)},
        desc="This is where it went in. It curves away from you, down and round and back up, as wide as a road, and you're standing on the inside of the bend. It isn't cold down here. There's a slow red light, and it comes, and it goes. All the way along the wall, at about the height of a giant's shoulder, there's a row of small, careful scars. It's where something's tried to push it out."),
]

# ============================================================================== Kongsfall
# it's a key. You come in at the bow, and you go up the shaft, and there are two teeth, and there's a door at the end that it doesn't fit. Upstairs it's a flower, and every petal's got its own weather
LAYOUTS["The Long Audience"] = [
    Level((196, 244), (76, 243), (76, 235), {
        "The Bow": (lobes((76, 198, 48, 34)), (76, 198)),
        "The Petition Room": (rect(112, 60, 172, 94, 3), (142, 77)),
        "The Strings": (rect(112, 114, 164, 148, 3), (138, 131)),
        "The Doors": (lobes((76, 28, 34, 21)), (76, 28)),
        "_shaft": (rect(66, 34, 86, 172, 1), None, "night")},
        [([(76, 226), (76, 243)], 13, "night"), ([(80, 77), (120, 77)], 11, "night"), ([(80, 131), (120, 131)], 11, "night"), ([(140, 90), (140, 120)], 9, "night")],
        packs=[(76, 150), (76, 112), (76, 60), (140, 104), (52, 30), (100, 30), (44, 208), (108, 208)]),
    Level((230, 214), (115, 213), (115, 205), {
        "The Cloakroom": (lobes((115, 112, 30, 24)), (115, 112)),
        "The Hook for the Snow": (lobes((42, 108, 25, 20)), None, "snow"),
        "The Hook for the Thunder": (lobes((62, 48, 25, 20)), None, "storm"),
        "The Sunset": (lobes((132, 36, 31, 23)), (132, 36)),
        "The Skylight": (lobes((200, 66, 25, 21)), (200, 66)),
        "The Hook for the Rain": (lobes((186, 140, 25, 20)), None, "rain"),
        "The Hook for the Fog": (lobes((115, 182, 27, 18)), None, "fog")},
        [([(115, 190), (115, 213)], 12, "fog"), ([(115, 170), (115, 130)], 12, "marble"), ([(94, 110), (60, 108)], 11, "marble"), ([(98, 98), (74, 60)], 11, "marble"), ([(118, 96), (128, 54)], 12, "marble"), ([(138, 120), (170, 134)], 11, "marble"), ([(46, 94), (56, 62)], 9, "snow"), ([(156, 42), (182, 58)], 10, "sky")],
        packs=[(115, 178), (42, 110), (62, 48), (186, 142), (100, 124), (52, 78)],
        name="The Long Audience: The Cloakroom", stair=((94, 24), (94, 31)),
        desc="It's a cloakroom. There are gold hooks all the way up the walls, and there's a brass number over every one. They got here, all of those kings, and there wasn't any weather, so they took theirs off and they handed it in. You can hear it before you see it. There's a snowstorm hanging up by its collar. There's a thunderhead with a ticket pinned on it, and somebody's folded a fog. A very old lady looks at you over a counter. 'Have you got your stub, dear?' she says."),
]
# three coins, and the purse that they fell out of
LAYOUTS["Under the Gold"] = [
    Level((166, 176), (40, 175), (40, 167), {
        "The First Coin": (lobes((40, 146, 25, 19)), (40, 146)),
        "The Second Coin": (lobes((66, 104, 24, 19)), (66, 104)),
        "The Third Coin": (lobes((40, 62, 25, 20)), (40, 62)),
        "The Purse": (lobes((116, 46, 34, 30), (116, 88, 24, 16)), (116, 44))},
        [([(40, 158), (40, 175)], 12, "gold"), ([(48, 132), (58, 118)], 13, "gold"), ([(58, 90), (48, 76)], 13, "gold"), ([(60, 56), (88, 50)], 12, "honey"), ([(86, 102), (104, 96)], 11, "honey")]),
]
# it's a constellation: seven stars, and the lines between them
LAYOUTS["The Cave With No Rock in It"] = [
    Level((214, 170), (24, 169), (24, 161), {
        "The First Star": (lobes((24, 144, 15, 11)), (24, 144)),
        "The Second Star": (lobes((60, 104, 13, 10)), (60, 104)),
        "The Third Star": (lobes((38, 52, 13, 10)), (38, 52)),
        "The Fourth Star": (lobes((104, 128, 14, 11)), (104, 128)),
        "The Fifth Star": (lobes((92, 72, 13, 10)), None, "light"),
        "The Sixth Star": (lobes((86, 24, 13, 10)), None, "light"),
        "The Bright One": (lobes((172, 60, 34, 26)), (172, 60))},
        [([(24, 150), (24, 169)], 10, "light"), ([(24, 144), (60, 104)], 8, "beam"), ([(60, 104), (104, 128)], 8, "beam"), ([(60, 104), (92, 72)], 8, "beam"), ([(92, 72), (38, 52)], 8, "beam"), ([(38, 52), (86, 24)], 8, "beam"), ([(86, 24), (148, 48)], 8, "beam"), ([(104, 128), (156, 80)], 8, "beam")]),
]

# ============================================================================== Regndal
# lily pads: the hall's hung over the gorge, and you go from one round floor to the next one along, in a long S. The rain comes down through the middle, and so do you
LAYOUTS["The Rain-Wives' Hall"] = [
    Level((240, 206), (32, 205), (32, 197), {
        "The Wet Porch": (rect(14, 180, 50, 200, 3), (32, 190)),
        "The Threshold": (lobes((46, 144, 36, 17)), (46, 144)),
        "The Font": (lobes((122, 166, 28, 22)), (122, 166)),
        "The Stalls": (lobes((202, 148, 28, 22)), (202, 148)),
        "The Rain Stair": (lobes((186, 78, 24, 29)), (186, 78)),
        "The Bowl Room": (lobes((38, 64, 26, 20)), (38, 64)),
        "The Drying Floor": (lobes((112, 98, 30, 17)), None, "plank"), "The Little Pad": (lobes((112, 40, 20, 13)), None, "moss")},
        [([(32, 184), (38, 156)], 11, "slab"), ([(76, 152), (100, 162)], 9, "plank"), ([(146, 162), (178, 152)], 9, "plank"), ([(200, 130), (192, 102)], 10, "plank"), ([(168, 88), (138, 96)], 9, "plank"), ([(88, 90), (58, 72)], 9, "plank"), ([(60, 54), (94, 42)], 9, "moss"), ([(130, 42), (166, 62)], 9, "plank"), ([(186, 54), (186, 38)], 10, "stone")],
        packs=[(86, 156), (162, 156), (196, 116), (152, 92), (110, 92), (74, 82), (110, 38), (148, 50), (28, 56)]),
    Level((212, 176), (24, 175), (24, 167), {
        "Where the Rain Lands": (lobes((26, 154, 18, 13)), None, "moss"),
        "What Was Handed In": (lobes((178, 128, 25, 22)), (178, 128)),
        "The Listening Room": (lobes((106, 48, 48, 30)), (106, 50))},
        [(R(106, 88, 74, 58, 128, 412), 13, "moss"), ([(30, 150), (56, 136)], 12, "moss"), ([(106, 146), (106, 128)], 9, "moss")],
        packs=[(34, 152), (60, 134), (96, 145), (136, 142), (34, 96), (44, 62), (180, 88), (168, 60)],
        name="The Rain-Wives' Hall: The Low Water", stair=((186, 32), (186, 40)), walls={"wall": ("feralas/ground/fe_moss_stones.png".replace(".png", ""), .44)},
        desc="It's all coming down here, everything that falls on Regndal, and it goes round. There's a great dark pool with no bottom to it, and there's a walk right the way round the edge, and the moss on it is as deep as your ankle. It isn't loud, not down here. It's one long breath. On the far side there's a room with a lamp in it, and there's somebody sitting with her back to you, and she's listening for one drop."),
]
# a whirl: it goes round and in, and you can't tell which half of it's falling
LAYOUTS["Where It Turns Round"] = [
    Level((168, 150), (20, 149), (20, 141), {
        "The Way In": (lobes((22, 128, 17, 12)), (22, 128)),
        "Coming Down": (lobes((146, 84, 17, 22)), (146, 82)),
        "Going Up": (lobes((38, 58, 18, 21)), (38, 60)),
        "The Middle of It": (lobes((92, 80, 30, 23)), (92, 80))},
        [([(32, 126), (64, 130)] + R(92, 78, 54, 50, 100, -160, 20) + [(44, 66)], 12, "stone"), ([(46, 72), (58, 88), (72, 88)], 11, "wet")]),
]
# ============================================================================== Holmgang
# you go in round the outside, past everything that anybody ever lost with, and it winds in to the ring
LAYOUTS["The Losers' Hall"] = [
    Level((232, 216), (206, 215), (206, 207), {
        "The Foot of the Ladder": (rect(190, 194, 222, 210, 3), (206, 202)),
        "The Cloakroom": (rect(160, 126, 226, 156, 3), (193, 141)),
        "The Kitchen": (poly((172, 18), (210, 14), (220, 30), (214, 48), (176, 50), (168, 36)), (194, 32)),
        "The Drift": (lobes((38, 36, 28, 23)), (38, 36)),
        "Long Table Feast": (rect(10, 160, 100, 200, 4), (55, 180)),
        "The Practice Ring": (lobes((108, 104, 30, 25)), (108, 104)), "The Trophy Wall": (rect(20, 78, 40, 142, 2), None, "glass"), "The Other Trophy Wall": (rect(84, 24, 146, 42, 2), None, "glass")},
        [([(206, 198), (206, 150)], 13, "glass"), ([(196, 130), (196, 44)], 13, "glass"), ([(176, 33), (56, 33)], 11, "glass"), ([(30, 52), (30, 166)], 12, "glass"), ([(94, 180), (126, 180), (126, 156), (114, 124)], 12, "sand"), ([(108, 84), (108, 68)], 10, "sand")],
        packs=[(196, 110), (196, 76), (150, 33), (114, 33), (80, 33), (30, 68), (30, 100), (30, 132), (116, 178), (120, 146), (206, 176)]),
    Level((206, 170), (22, 169), (22, 161), {
        "The Last Rung": (rect(8, 148, 38, 165, 3), None, "glass"),
        "Where It's Coming In": (lobes((48, 96, 25, 22)), (48, 96)),
        "The Window": (lobes((142, 58, 54, 40)), (142, 60)), "The Crack": (lobes((106, 134, 34, 11)), None, "wet")},
        [([(24, 152), (38, 116)], 12, "glass"), ([(32, 156), (76, 138)], 11, "wet"), ([(136, 130), (150, 114), (146, 92)], 12, "glass"), ([(68, 86), (96, 70)], 11, "wet")],
        packs=[(50, 148), (90, 134), (124, 134), (150, 112), (30, 130), (106, 46), (178, 74)],
        name="The Losers' Hall: Under the Lake", stair=((108, 62), (108, 72)),
        desc="The floor's glass, and the ceiling's glass, and there's a whole lake lying on top of it, and it's green. It's very quiet. There's a crack that goes all the way across, and it's dripping. You can see fish. Down at the end there's one big round window, and it isn't looking at the water, it's looking out of the bottom, and there's a man standing on it with his feet apart. He's got a sword in his hand, and it's clean."),
]
# an hourglass: what they said they'd do, and what they did, and there's hardly room to get from one to the other
LAYOUTS["What Was Sworn"] = [
    Level((144, 176), (72, 175), (72, 167), {
        "Under the Stone": (lobes((72, 154, 22, 13)), (72, 154)),
        "The Small Promises": (lobes((40, 134, 26, 19)), (40, 134)),
        "The Big Ones": (lobes((104, 134, 26, 19)), (104, 134)),
        "What Was Meant": (lobes((72, 40, 50, 30)), (72, 42)), "The Narrow Place": (lobes((72, 94, 9, 16)), None, "dark")},
        [([(50, 150), (94, 150)], 14, "rock"), ([(56, 126), (72, 110), (88, 126)], 13, "rock"), ([(72, 106), (72, 62)], 9, "dark")]),
]
# it's a shield. There's the rim of it, and there's a cross, and there's a boss in the middle
LAYOUTS["The Shield Cellar"] = [
    Level((164, 152), (82, 151), (82, 143), {
        "The Front Shelves": (rect(62, 118, 102, 142, 4), (82, 130)),
        "The Long Shelves": (rect(4, 62, 42, 92, 4), (23, 77)),
        "The Mending Bench": (rect(122, 62, 160, 92, 4), (141, 77)),
        "The Bottom Row": (lobes((82, 76, 27, 20)), (82, 76)), "The High Shelf": (rect(62, 8, 102, 26, 4), None, "plank")},
        [(R(82, 76, 60, 56), 11, "plank"), ([(82, 122), (82, 92)], 10, "stone"), ([(82, 24), (82, 60)], 10, "stone"), ([(38, 77), (60, 77)], 10, "stone"), ([(126, 77), (104, 77)], 10, "stone")]),
]
# ============================================================================== Stenmel
# it's a face. You go in at the mouth, and you can go up by either cheek, and the eyes are where you'd look for them. What's behind it is up the stair
LAYOUTS["Behind the Face"] = [
    Level((232, 236), (116, 235), (116, 227), {
        "The Mouth": (poly((70, 184), (162, 184), (178, 194), (154, 214), (78, 214), (54, 194)), (116, 199)),
        "The Left Cheek": (lobes((40, 146, 27, 23)), (40, 146)),
        "The Right Cheek": (lobes((192, 146, 27, 23)), (192, 146)),
        "The Bridge of the Nose": (poly((106, 84), (126, 84), (138, 148), (130, 160), (102, 160), (94, 148)), (116, 126)),
        "The Left Eye": (lobes((62, 84, 28, 17)), (62, 84)),
        "The Right Eye": (lobes((170, 84, 28, 17)), (170, 84)), "The Brow": (lobes((116, 34, 60, 13)), None, "stone")},
        [([(66, 192), (44, 164)], 13, "chip"), ([(166, 192), (188, 164)], 13, "plaster"), ([(116, 188), (116, 154)], 12, "tongue"), ([(26, 130), (20, 96), (32, 58), (64, 38)], 11, "chip"), ([(206, 130), (212, 96), (200, 58), (168, 38)], 11, "plaster"), ([(108, 98), (84, 88)], 11, "stone"), ([(124, 98), (148, 88)], 11, "stone"), ([(116, 88), (116, 38)], 11, "stone"), ([(116, 32), (116, 16)], 10, "stone")],
        packs=[(22, 104), (30, 66), (210, 104), (202, 66), (86, 34), (146, 34), (116, 62), (116, 172), (60, 176), (172, 176)]),
    Level((196, 150), (26, 149), (26, 141), {
        "The Back of the Eyes": (lobes((28, 128, 20, 13)), None, "stone"),
        "The Gallery": (rect(74, 14, 184, 72, 6), (129, 44)), "The First Attempt": (lobes((36, 78, 17, 14)), None, "plaster"), "The Second Attempt": (lobes((36, 32, 17, 14)), None, "chip")},
        [([(28, 122), (36, 86)], 12, "stone"), ([(36, 70), (36, 38)], 12, "plaster"), ([(46, 32), (80, 36)], 12, "stone"), ([(40, 126), (92, 112), (128, 104), (128, 66)], 12, "stone")],
        packs=[(34, 104), (36, 56), (60, 34), (68, 120), (104, 108), (128, 88), (96, 60), (164, 60)],
        name="Behind the Face: The Gallery", stair=((116, 12), (116, 20)),
        desc="It's dark, and it's dry, and there are people all round you, and none of them's moving. They're in plaster, and they're in clay, and there's one that's only wire. They're all the same woman. He never got her right. You can follow it along, one after another, and they get better, and they get older, and there's a sheet over the one at the end."),
]
# a sidewinder's track: it goes from side to side, and it's always the wind that's gone that way before you
LAYOUTS["Under the Dune"] = [
    Level((212, 124), (190, 123), (190, 115), {
        "The Way Down": (lobes((190, 102, 17, 12)), (190, 102)),
        "The Outside Turn": (lobes((156, 34, 20, 16)), (156, 34)),
        "The Far Turn": (lobes((112, 92, 20, 16)), (112, 92)),
        "The Middle of the Wind": (lobes((40, 48, 34, 26)), (40, 48))},
        [([(186, 96), (184, 66), (170, 40)], 13, "sand"), ([(146, 42), (136, 66), (122, 84)], 13, "sand"), ([(100, 92), (84, 80), (78, 56), (62, 48)], 13, "sand")]),
]
# steps, cut down into the hill one under another, each as wide as a street
LAYOUTS["The Reject Pile"] = [
    Level((188, 142), (22, 141), (22, 133), {
        "The Tipping Floor": (rect(6, 106, 84, 130, 2), (32, 118)),
        "Between the Blocks": (rect(48, 74, 134, 98, 2), (80, 86)),
        "The Cracked Ones": (rect(84, 42, 164, 66, 2), (126, 54)),
        "The Perfect Block": (rect(122, 8, 182, 34, 2), (152, 22))},
        [([(68, 112), (68, 90)], 12, "scree"), ([(112, 82), (112, 58)], 12, "scree"), ([(148, 50), (148, 28)], 12, "clean")]),
]
# ============================================================================== Tordenvik
# jars, all stood together on a shelf: every room's round, and they touch. The lid's off the top one
LAYOUTS["The Jar House"] = [
    Level((236, 206), (118, 205), (118, 197), {
        "The Loading Floor": (rect(96, 182, 140, 200, 3), (118, 191)),
        "The Bottling Room": (lobes((44, 146, 25, 21)), (44, 146)),
        "The First Shelves": (lobes((192, 146, 25, 22)), (192, 146)),
        "The Long Shelves": (lobes((118, 94, 34, 28)), (118, 94)),
        "The Empties": (lobes((198, 48, 22, 20)), (198, 48)),
        "The Middle Jar": (lobes((118, 150, 25, 21)), None, "plank"), "The Dark Jar": (lobes((38, 50, 22, 20)), None, "stone"), "The Humming Jar": (lobes((44, 98, 20, 18)), None, "iron"), "The Cracked Jar": (lobes((192, 98, 20, 18)), None, "stone"), "The Jar With Nothing in It": (lobes((92, 34, 22, 18)), None, "stone"), "The Top Jar": (lobes((146, 34, 22, 18)), None, "iron")},
        [([(118, 188), (118, 164)], 11, "plank"), ([(98, 150), (64, 148)], 8, "plank"), ([(138, 150), (172, 148)], 8, "plank"), ([(118, 134), (118, 116)], 9, "plank"), ([(44, 130), (44, 112)], 8, "stone"), ([(192, 130), (192, 112)], 8, "stone"), ([(60, 98), (88, 96)], 8, "iron"), ([(176, 98), (148, 96)], 8, "stone"), ([(42, 84), (40, 66)], 8, "stone"), ([(194, 84), (196, 64)], 8, "stone"), ([(56, 46), (74, 38)], 8, "stone"), ([(108, 34), (130, 34)], 8, "stone"), ([(180, 44), (164, 38)], 8, "iron"), ([(146, 26), (146, 14)], 9, "iron")],
        packs=[(118, 150), (106, 158), (130, 142), (44, 98), (38, 50), (192, 98), (92, 34), (146, 38), (52, 104), (30, 44)]),
    Level((206, 164), (24, 163), (24, 155), {
        "The Trapdoor": (rect(10, 142, 40, 159, 3), None, "iron"),
        "The Mast Room": (lobes((44, 92, 25, 23)), (44, 92)),
        "The Cloud Door": (lobes((144, 56, 50, 34)), (144, 56)), "_walk": (rect(84, 116, 170, 126, 1), None, "iron")},
        [([(26, 146), (36, 110)], 11, "iron"), ([(60, 104), (90, 120)], 8, "iron"), ([(164, 120), (172, 104), (166, 82)], 9, "iron"), ([(58, 76), (76, 48), (100, 48)], 8, "iron"), ([(112, 120), (112, 142), (140, 142)], 7, "iron")],
        packs=[(30, 126), (74, 112), (110, 121), (148, 121), (170, 98), (76, 54), (116, 40), (138, 142)],
        name="The Jar House: The Roof", stair=((146, 10), (146, 18)),
        desc="You put your shoulder to the trapdoor, and the wind takes it out of your hands. You're on the roof. There's a mast, with rods on it as thick as your body, and there are iron catwalks going off over nothing at all, and they're wet. The storm's come right down to have a look. There's somebody up at the far end, out past the last of the railings. She isn't holding on to anything. Her hair's going the wrong way."),
]
# a bolt of lightning, and it's all glass where it went
LAYOUTS["Where It Went In"] = [
    Level((160, 186), (120, 185), (120, 177), {
        "The Way It Went": (lobes((120, 164, 17, 12)), (120, 164)),
        "The Left Root": (lobes((24, 96, 15, 14)), (24, 96)),
        "The Right Root": (lobes((140, 78, 15, 14)), (140, 78)),
        "Under the Oak": (lobes((66, 34, 36, 24)), (66, 36))},
        [([(120, 160), (84, 136), (112, 114), (66, 96), (96, 74), (70, 48)], 11, "glass"), ([(84, 136), (48, 144), (34, 134)], 8, "dirt"), ([(66, 96), (32, 98)], 9, "dirt"), ([(96, 74), (130, 78)], 9, "dirt"), ([(112, 114), (142, 122)], 8, "dirt")]),
]
# a shell. Every room's bigger than the one before, and it's all on the one curve
LAYOUTS["Where the Thunder Goes"] = [
    Level((182, 136), (104, 135), (104, 127), {
        "The Front Step": (lobes((104, 114, 16, 11)), (104, 114)),
        "The First Echo": (lobes((58, 104, 20, 16)), (58, 104)),
        "The Second Echo": (lobes((30, 54, 24, 21)), (30, 54)),
        "Where It Lies Down": (lobes((124, 46, 48, 33)), (124, 48))},
        [([(96, 114), (72, 108)], 10, "rock"), ([(46, 94), (34, 70)], 12, "rock"), ([(44, 38), (62, 22), (92, 26)], 14, "rock")]),
]
# ============================================================================== Myrvann
# benches, in rows, and you go along every one of them. The top table's gone down farther than the rest
LAYOUTS["The Sunk Muster"] = [
    Level((232, 206), (204, 205), (204, 197), {
        "The Doormat": (rect(180, 174, 226, 200, 4), (203, 187)),
        "The Larder": (lobes((32, 172, 25, 21)), (32, 172)),
        "The Middle of the Hall": (rect(6, 104, 74, 134, 4), (40, 122)),
        "The Long Benches": (rect(158, 84, 224, 136, 4), (191, 110)),
        "The Armory": (poly((164, 20), (212, 16), (224, 34), (216, 54), (168, 56), (158, 38)), (190, 36)),
        "The First Row": (rect(62, 170, 176, 186, 2), None, "plank"), "The Second Row": (rect(80, 106, 154, 122, 2), None, "plank"), "The Third Row": (rect(48, 40, 156, 56, 2), None, "plank")},
        [([(184, 180), (170, 178)], 12, "plank"), ([(66, 178), (52, 176)], 12, "plank"), ([(32, 154), (32, 128)], 11, "stone"), ([(70, 114), (84, 114)], 12, "plank"), ([(150, 114), (162, 114)], 12, "plank"), ([(192, 90), (192, 48)], 12, "stone"), ([(162, 44), (150, 48)], 12, "plank"), ([(54, 48), (30, 46), (30, 26)], 11, "stone")],
        packs=[(160, 178), (130, 178), (100, 178), (74, 178), (32, 142), (100, 114), (130, 114), (192, 70), (134, 48), (104, 48), (70, 48), (32, 42)]),
    Level((212, 150), (188, 149), (188, 141), {
        "The Wet Stair": (rect(172, 128, 204, 145, 3), None, "stone"),
        "The Low Window": (lobes((180, 64, 24, 21)), (180, 64)),
        "The High Table": (poly((14, 34), (110, 26), (122, 44), (112, 72), (20, 82), (8, 58)), (66, 54))},
        [([(186, 132), (182, 82)], 12, "mud"), ([(160, 62), (114, 52)], 12, "mud"), ([(178, 138), (124, 132), (70, 118), (56, 76)], 12, "plank")],
        packs=[(184, 104), (150, 135), (110, 128), (78, 118), (62, 94), (138, 56), (28, 64), (94, 38)],
        name="The Sunk Muster: The Officers' End", stair=((30, 22), (30, 30)),
        desc="It's gone down at this end. The whole floor's on a slope, and everything that wasn't nailed has slid to the bottom of it, the chairs, and the candlesticks, and a goose. It's brown, and it's warm, and there's mud up to the windowsills. There's a long table, right at the top, and it's laid. They're all in their places. They've been holding their glasses up for four hundred years, and they're waiting for somebody to finish the toast."),
]
# rust grows in spikes, out from the middle. You come in along one of them
LAYOUTS["Where It Grows Back"] = [
    Level((172, 150), (22, 149), (22, 141), {
        "Monday's": (poly((8, 134), (30, 138), (74, 92), (62, 80), (14, 118)), (34, 114)),
        "Tuesday's": (poly((12, 16), (28, 8), (78, 60), (66, 74), (30, 52)), (44, 40)),
        "Wednesday's": (poly((160, 138), (142, 144), (94, 92), (106, 80), (152, 112)), (128, 112)),
        "What Hasn't Been Scraped": (lobes((86, 74, 27, 21)), (86, 74)), "Thursday's": (poly((162, 20), (148, 8), (94, 58), (106, 72), (142, 52)), None, "red")},
        [([(22, 128), (22, 140)], 11, "red"), ([(56, 98), (72, 84)], 12, "crust"), ([(62, 56), (74, 64)], 12, "crust"), ([(114, 96), (100, 84)], 12, "crust"), ([(112, 56), (100, 64)], 12, "crust")]),
]
# a river that's gone: one long wriggle, and it's got pockets in the bank
LAYOUTS["The Hollow Bank"] = [
    Level((236, 104), (16, 103), (16, 95), {
        "Under the Roots": (lobes((18, 82, 14, 11)), (18, 82)),
        "The Long Bend": (lobes((66, 28, 22, 15)), (66, 28)),
        "The Other Bend": (lobes((132, 76, 20, 14)), (132, 76)),
        "Where It Turns Over": (lobes((200, 40, 32, 24)), (200, 42)), "A Pocket": (lobes((92, 76, 9, 8)), None, "mud"), "Another Pocket": (lobes((160, 22, 10, 9)), None, "mud")},
        [([(22, 76), (30, 50), (48, 34)], 11, "mud"), ([(84, 32), (100, 50), (116, 68)], 11, "mud"), ([(148, 70), (160, 50), (176, 42)], 11, "clay"), ([(92, 70), (98, 52)], 7, "mud"), ([(160, 28), (162, 46)], 7, "mud")]),
]
# ============================================================================== Glodmark
# it's a chain: three links, one through another, and you go right round each of them. What they pour's underneath
LAYOUTS["The Linkworks"] = [
    Level((248, 206), (44, 205), (44, 197), {
        "The Clocking-On": (rect(18, 172, 72, 199, 4), (44, 185)),
        "The Long Shift": (rect(6, 92, 56, 136, 4), (31, 114)),
        "The Rolling Floor": (rect(96, 70, 150, 110, 4), (123, 90)),
        "The Middle of the Floor": (poly((178, 44), (232, 44), (240, 66), (232, 92), (178, 92), (170, 66)), (205, 68))},
        [([(44, 176), (44, 160)], 13, "plate"), (R(66, 134, 44, 30), 12, "plate"), (R(140, 118, 28, 54), 12, "plate"), (R(196, 96, 40, 32), 12, "slab"), ([(205, 48), (205, 26)], 12, "slab")],
        packs=[(100, 114), (108, 144), (66, 164), (34, 152), (124, 166), (156, 166), (168, 130), (114, 126), (140, 64), (160, 78), (170, 118), (196, 128), (232, 112)]),
    Level((236, 176), (22, 175), (22, 167), {
        "The Hot Stair": (rect(6, 152, 40, 171, 3), None, "plate"),
        "The Casting Pit": (lobes((52, 100, 27, 23)), (52, 100)),
        "The Taproot": (lobes((206, 128, 23, 21)), (206, 128)),
        "The Gantry": (poly((96, 30), (208, 30), (214, 54), (198, 74), (108, 74), (90, 54)), (152, 51)), "_lake": (lobes((132, 128, 44, 24)), None, "hot")},
        [([(24, 156), (36, 118)], 12, "slag"), ([(74, 92), (92, 76), (108, 64)], 12, "slag"), ([(62, 118), (86, 156), (140, 162), (184, 144)], 11, "slag"), ([(202, 112), (196, 68)], 11, "slab")],
        packs=[(30, 138), (82, 84), (72, 138), (108, 160), (152, 160), (200, 94), (116, 62), (184, 62), (130, 40)],
        name="The Linkworks: The Casting Floor", stair=((205, 22), (205, 30)),
        desc="It's the heat that stops you. There's a lake down here, and it's orange, and it's got a skin on it, and every so often it turns over in its sleep. They lower the molds down into it on chains. The gantry goes across over the top of the whole thing, from the one wall to the other, and it's as wide as a road, and there's a man up there with his back to you. He's got a plate in his hand that he's forgotten to eat."),
]
# it's a chimney, so it goes up, and there's a ledge on this side, and there's a ledge on that side
LAYOUTS["Inside the Chimney"] = [
    Level((104, 216), (52, 215), (52, 207), {
        "The Grate": (lobes((52, 192, 26, 14)), (52, 192)),
        "The Left Bend": (lobes((24, 148, 17, 14)), (24, 148)),
        "The Right Bend": (lobes((80, 116, 17, 14)), (80, 116)),
        "Where You Can See the Top": (lobes((52, 36, 36, 26)), (52, 38)), "The Next Ledge": (lobes((24, 84, 17, 12)), None, "soot")},
        [([(44, 184), (28, 160)], 10, "soot"), ([(38, 144), (68, 124)], 9, "soot"), ([(66, 108), (38, 90)], 9, "soot"), ([(32, 76), (48, 58)], 10, "clink")]),
]
# a cellar with a nave, like a church: barrels down both sides, year after year, and the oldest is where you'd put an altar
LAYOUTS["The Cider Vault"] = [
    Level((132, 196), (66, 195), (66, 187), {
        "This Year's": (rect(48, 160, 84, 186, 3), (66, 173)),
        "Last Year's": (rect(6, 122, 42, 146, 3), (24, 134)),
        "The Good Ones": (rect(90, 122, 126, 146, 3), (108, 134)),
        "The Six-Hundredth Row": (lobes((66, 30, 34, 22)), (66, 30)),
        "The Dry Years": (rect(6, 84, 42, 108, 3), None, "flag"), "The Wet Years": (rect(90, 84, 126, 108, 3), None, "flag"), "_nave": (rect(56, 40, 76, 170, 1), None, "flag")},
        [([(38, 134), (60, 134)], 10, "flag"), ([(94, 134), (72, 134)], 10, "flag"), ([(38, 96), (60, 96)], 10, "flag"), ([(94, 96), (72, 96)], 10, "flag")]),
]
# ============================================================================== Nordglim
# there aren't any rooms. It's one enormous dark, and you find out how big it is by walking into the side of it
LAYOUTS["The Unlit"] = [
    Level((236, 196), (208, 195), (208, 187), {
        "The Last Lamp": (lobes((204, 170, 28, 18)), (204, 170)),
        "The Candle Room": (lobes((190, 112, 36, 30)), (190, 112)),
        "The Long Dark": (lobes((120, 96, 48, 40), (130, 138, 40, 26)), (122, 100)),
        "The Draft": (lobes((52, 132, 38, 30)), (52, 132)),
        "The End of the Line": (lobes((44, 64, 34, 28)), (44, 64)), "The Far Side": (lobes((116, 40, 44, 22)), None, "deep")},
        [([(200, 156), (194, 136)], 16, "ice"), ([(66, 52), (88, 44)], 16, "deep"), ([(116, 24), (116, 10)], 11, "deep")],
        packs=[(206, 142), (212, 100), (168, 92), (158, 132), (130, 150), (100, 116), (96, 80), (140, 70), (70, 150), (30, 128), (66, 96), (30, 52), (92, 38), (140, 36), (182, 128)]),
    Level((196, 164), (98, 163), (98, 155), {
        "The Bottom of the Dark": (lobes((98, 144, 20, 11)), None, "deep"),
        "Where It's Sat Down": (lobes((98, 74, 46, 32)), (98, 74)),
        "The Glimmer": (lobes((172, 26, 20, 17)), (172, 26))},
        [(R(98, 74, 78, 56, 90, 380), 11, "deep"), ([(98, 140), (98, 126)], 12, "deep"), ([(170, 58), (172, 38)], 10, "glim"), ([(30, 48), (58, 62)], 11, "deep")],
        packs=[(70, 126), (34, 108), (22, 74), (40, 38), (74, 22), (112, 20), (148, 32), (138, 122), (166, 100)],
        name="The Unlit: Where It Sat Down", stair=((116, 6), (116, 14)),
        desc="You'd thought that it was dark before. You've got a light, and it's working, you can feel that it's hot, and it doesn't show you your own hand. There's a wall on your left, so you follow it. It goes round. There's something in the middle, and it's as big as a hill, and it's breathing, and you're walking round and round it. You think that it knows. You think that it's trying to keep its elbows in."),
]
# a half moon: it's what you can see of the skin, and there's the lacing all along the edge
LAYOUTS["Under the Drum"] = [
    Level((188, 122), (94, 121), (94, 113), {
        "The Rim": (lobes((94, 102, 26, 11)), (94, 102)),
        "The Left Lacing": (lobes((26, 84, 17, 14)), (26, 84)),
        "The Right Lacing": (lobes((162, 84, 17, 14)), (162, 84)),
        "The Middle of the Skin": (poly((38, 58), (46, 34), (68, 18), (94, 12), (120, 18), (142, 34), (150, 58)), (94, 38))},
        [([(74, 102), (38, 90)], 11, "skin"), ([(114, 102), (150, 90)], 11, "skin"), ([(20, 74), (18, 46), (44, 14), (94, 6), (144, 14), (170, 46), (168, 74)], 7, "skin"), ([(32, 74), (52, 54)], 10, "skin"), ([(156, 74), (136, 54)], 10, "skin")]),
]
# he's curled up. That's his back, and those are his feet, and you've come in by his nose
LAYOUTS["Old Hibbe's Sleep"] = [
    Level((180, 142), (34, 141), (34, 133), {
        "The Doormat of Leaves": (lobes((34, 120, 17, 12)), (34, 120)),
        "The Warm Bit": (lobes((36, 72, 24, 20), (18, 54, 9, 8), (50, 52, 9, 8)), (36, 72)),
        "The Larder of Berries": (lobes((146, 104, 24, 15)), (146, 104)),
        "Between the Paws": (lobes((88, 88, 26, 18)), (88, 88))},
        [([(34, 112), (36, 88)], 11, "leaf"), ([(40, 56), (62, 28), (102, 18), (140, 30), (160, 60), (154, 92)], 24, "fur"), ([(126, 100), (110, 92)], 12, "fur")]),
]
# ============================================================================== Isbrodd
# it's a hut, with a hall and doors off it, square, and it's lovely and warm. The rest of it's outside, and that goes back and forth up a mountain
LAYOUTS["The Last Hut"] = [
    Level((212, 158), (106, 157), (106, 149), {
        "The Porch": (rect(82, 130, 130, 152, 2), (106, 141)),
        "The Boot Room": (rect(8, 84, 60, 122, 2), (34, 103)),
        "The Bunks": (rect(152, 84, 204, 122, 2), (178, 103)),
        "The Dining Room": (rect(74, 20, 138, 64, 2), (106, 42)),
        "The Kitchen": (rect(8, 22, 58, 58, 2), None, "board"), "The Drying Room": (rect(154, 22, 204, 58, 2), None, "board"), "_hall": (rect(16, 68, 196, 80, 1), None, "board")},
        [([(106, 134), (106, 74)], 12, "board"), ([(34, 90), (34, 74)], 10, "board"), ([(178, 90), (178, 74)], 10, "board"), ([(106, 70), (106, 58)], 12, "board"), ([(33, 54), (33, 72)], 9, "board"), ([(179, 54), (179, 72)], 9, "board"), ([(54, 40), (78, 40)], 9, "board"), ([(180, 28), (180, 16)], 9, "board")],
        packs=[(106, 110), (40, 74), (76, 74), (138, 74), (170, 74), (24, 34), (46, 48), (190, 44), (168, 34), (106, 90)]),
    Level((204, 208), (24, 207), (24, 199), {
        "The Back Door": (rect(8, 184, 42, 203, 3), None, "snow"),
        "The Back Wall": (rect(140, 130, 192, 168, 4), (166, 149)),
        "The Balcony": (poly((8, 34), (44, 28), (54, 46), (46, 66), (12, 68), (4, 50)), (28, 48)),
        "The Room With the Book": (rect(84, 10, 172, 58, 4), (128, 34))},
        [([(32, 192), (96, 184), (164, 178), (166, 160)], 13, "snow"), ([(150, 138), (90, 128), (32, 122)], 12, "snow"), ([(32, 122), (28, 98), (60, 92), (120, 88), (164, 82)], 12, "snow"), ([(164, 82), (160, 50)], 12, "ledge"), ([(90, 36), (48, 46)], 10, "ledge")],
        packs=[(64, 188), (100, 183), (138, 180), (118, 132), (80, 126), (44, 122), (34, 104), (78, 90), (118, 88), (156, 82), (100, 50)],
        name="The Last Hut: The Path Outside", stair=((180, 12), (180, 20)),
        desc="You open the back door, and it takes your breath, and it doesn't give it back. It's all white, and it's all noise. There's a path, and there's a rope to hold on to, and there's nothing on the other side of the rope. It goes off to the right, and it turns round and comes back again higher up, and then it does the same thing the other way. There's a cabin at the top with one window lit. There's a sign. It says that there's nothing to see."),
]
# it's a crack, from one corner to the other, and it's blue all the way in
LAYOUTS["The Ice Chimney"] = [
    Level((188, 152), (20, 151), (20, 143), {
        "The Foot of It": (lobes((22, 130, 18, 12)), (22, 130)),
        "The Left Shelf": (lobes((62, 58, 16, 13)), (62, 58)),
        "The Right Shelf": (lobes((126, 112, 16, 13)), (126, 112)),
        "Where It Comes Back": (lobes((152, 34, 32, 23)), (152, 36))},
        [([(30, 124), (60, 104), (84, 82), (112, 66), (134, 46)], 16, "blue"), ([(84, 82), (68, 66)], 9, "ice"), ([(104, 72), (120, 102)], 9, "ice")]),
]
# it's a nest, so it's round, with a wall all the way round it, and you've got to climb in from along the ledge
LAYOUTS["The Nest Under the Ledge"] = [
    Level((184, 132), (18, 131), (18, 123), {
        "Under the Ledge": (lobes((20, 110, 16, 12)), (20, 110)),
        "The Larder End": (lobes((78, 96, 16, 14)), (78, 96)),
        "The Fidgety End": (lobes((166, 96, 15, 14)), (166, 96)),
        "The Middle of the Nest": (lobes((122, 60, 34, 24)), (122, 60))},
        [([(16, 102), (16, 24), (60, 16)], 13, "rock"), (R(122, 60, 54, 44, 180, 540), 13, "twig"), ([(58, 16), (80, 28)], 12, "rock"), ([(122, 100), (122, 80)], 11, "twig")]),
]
# ============================================================================== Dypnatt
# it's one thread, and it goes round, and over itself, and round again. And then there's the needle
LAYOUTS["Under the Dropped Stitch"] = [
    Level((244, 206), (30, 205), (30, 197), {
        "The First Web": (lobes((32, 178, 26, 17)), (32, 178)),
        "The Pantry": (lobes((210, 146, 25, 20)), (210, 146)),
        "The Unclaimed": (lobes((36, 60, 26, 20)), (36, 60)),
        "The Big Wrapped Thing": (lobes((122, 98, 32, 23)), (122, 98)),
        "The Soft Room": (lobes((206, 42, 25, 20)), (206, 42))},
        [([(48, 172), (90, 176), (140, 172), (188, 156)], 10, "thread"), ([(216, 128), (214, 98), (184, 84), (150, 92)], 10, "thread"), ([(94, 104), (66, 124), (34, 114), (26, 78)], 10, "thread"), ([(52, 46), (84, 24), (126, 22), (152, 44), (142, 78)], 10, "thread"), ([(110, 78), (92, 56), (108, 40), (150, 34), (184, 36)], 9, "thread2"), ([(110, 118), (100, 150), (92, 174)], 9, "thread2"), ([(206, 28), (206, 12)], 9, "thread")],
        packs=[(72, 174), (114, 174), (160, 166), (214, 112), (178, 86), (74, 120), (34, 98), (70, 32), (110, 22), (152, 54), (96, 60), (166, 34), (102, 140)]),
    Level((252, 132), (18, 131), (18, 123), {
        "The Loose End": (lobes((22, 110, 17, 12)), None, "web"),
        "The Needle Room": (lobes((114, 58, 46, 30)), (114, 60)),
        "The Last Thread": (lobes((226, 20, 21, 16)), (226, 20))},
        [([(32, 106), (56, 98), (76, 84), (94, 72)], 11, "thread"), ([(150, 46), (184, 34), (212, 24)], 9, "gold"), ([(130, 82), (150, 100), (190, 104), (214, 86), (208, 62), (182, 52), (156, 56)], 9, "thread")],
        packs=[(52, 98), (150, 98), (188, 102), (210, 76), (180, 36), (88, 46), (134, 72)],
        name="Under the Dropped Stitch: The Eye of the Needle", stair=((206, 8), (206, 16)),
        desc="It's a needle. It's lying on its side, and it goes from one end of this place to the other, and it shines, and you're walking up it. There's thread through the eye, as thick as a bridge, and somebody's still pulling on it. It goes 'tick,' and it goes 'tick.' There's knitting piled up on both sides of you, and it's gray, and it's very neat, and if you look at it for long enough then you can see that there are people in it."),
]
# a four-poster: his side, and her side, and there's a very long way round between them
LAYOUTS["The King's Side of the Loft"] = [
    Level((168, 140), (30, 139), (30, 131), {
        "The Foot of the Ladder": (rect(12, 116, 48, 134, 3), (30, 125)),
        "Her Side": (rect(12, 14, 48, 72, 4), (30, 44)),
        "The Servants' Row": (rect(62, 14, 100, 34, 3), (81, 25)),
        "His Side": (rect(108, 44, 162, 128, 4), (135, 84))},
        [([(30, 120), (30, 68)], 13, "flag"), ([(44, 24), (68, 24)], 11, "flag"), ([(96, 24), (136, 24), (136, 50)], 12, "flag")]),
]
# a root, and it splits, and it splits again, and it's thinner every time
LAYOUTS["Inside the Hollow Root"] = [
    Level((208, 140), (16, 139), (16, 131), {
        "The Way In, or Out": (lobes((20, 116, 16, 14)), (20, 116)),
        "The Left Fork": (lobes((106, 34, 19, 15)), (106, 34)),
        "The Right Fork": (lobes((122, 104, 19, 14)), (122, 104)),
        "The Top, or the Bottom": (lobes((176, 32, 28, 22)), (176, 34))},
        [([(26, 106), (48, 80), (68, 68)], 20, "wood"), ([(68, 68), (92, 42)], 14, "wood"), ([(68, 68), (108, 98)], 14, "wood"), ([(122, 30), (152, 30)], 11, "wood"), ([(100, 24), (92, 8)], 7, "wood"), ([(138, 100), (170, 84), (196, 90)], 9, "wood"), ([(134, 114), (158, 128), (184, 126)], 8, "wood"), ([(170, 84), (176, 56)], 9, "wood")]),
]
# ============================================================================== Vidmark, Kvernfoss
# a skirt, hanging down: it's narrow at the top, and it's got folds in it
LAYOUTS["Under Her Apron"] = [
    Level((168, 132), (84, 131), (84, 123), {
        "The Low Hooks": (rect(62, 104, 106, 126, 3), (84, 115)),
        "The Kitchen": (rect(6, 88, 42, 116, 3), (24, 102)),
        "The Pantry": (rect(126, 88, 162, 116, 3), (144, 102)),
        "The Big Bed": (rect(48, 10, 120, 48, 4), (84, 28)),
        "_quilt": (rect(62, 16, 106, 42, 4), (84, 29))},
        [([(66, 112), (38, 104)], 10, "wood"), ([(102, 112), (130, 104)], 10, "wood"), ([(24, 92), (40, 56), (58, 40)], 12, "wood"), ([(144, 92), (128, 56), (110, 40)], 12, "wood"), ([(70, 108), (68, 44)], 8, "wood"), ([(98, 108), (100, 44)], 8, "wood")]),
]
# it's an ear. It goes round the outside, and it goes round the inside, and then there's a hole
LAYOUTS["Behind the Last Fall"] = [
    Level((156, 164), (116, 163), (116, 155), {
        "The Dry Ledge": (lobes((112, 144, 25, 12)), (112, 144)),
        "The Whispering Way": (lobes((26, 76, 14, 16)), (26, 76)),
        "The Other Ear": (lobes((130, 66, 13, 14)), (130, 66)),
        "Where It All Goes": (lobes((82, 86, 32, 19)), (82, 86))},
        [([(94, 144), (62, 132), (36, 106), (26, 76), (34, 44), (62, 20), (96, 16), (124, 32), (130, 60)], 14, "stone"), ([(126, 76), (110, 84)], 11, "wet")]),
]


#: what the Atlas says about the second floors (data/atlas/lore.json)
LORE = {
    "The Upturned Keel: Under the Shelf": "It was the last thing that anybody on the pier saw of her, her whole bottom coming up green into the light, with the water running off. She's caught there by the keel. He was thrown clear when she turned over, and he landed on his feet, and he walked up to where the front of his ship ought to be. He's been giving orders from there. They can still hear him, down on the benches.",
    "The Hollow Reeve: Inside His Head": "The carvers asked him what he'd like put in it, and he said that they should leave it. They thought that he was being modest. He came up here every day for fifty years, by himself, with a chair. You can see where the chair was. It's in the one place where you can't see anything of what he did.",
    "The Tithe Barn: The Rafters": "It's a long way up, and nobody goes. There's a beam missing, and there are nine hundred years of swallows. When the last sheaf got up off her chair she didn't go out by the door. She went up the ladder, one rung at a time, with her ribbon trailing. You can see the whole farm from the end bay, and you can see what's on it, and who's had some.",
    "The Night Hall: The Ride": "There's a road through the wood that's only there while there's somebody missing. He rides it every night, both ways round. He'll have gone by the same tree some four hundred thousand times. If you stood on top of the hall and looked down on it, and you had enough lamps, then you'd see what it was that he's been drawing. He's never seen it himself. He's always been on it.",
    "The Ninth Mill: The Wheel's Back": "The millers go up there once a year to grease the teeth, and they hold hands. You've got to walk against it, or you'll end up where you started. Eyvind's grandfather used to do it with a tray. There's only the one way over to the stones, and it comes round every four minutes, and if you miss it then you'll have to wait.",
    "The Long Barrow: The House of Kings": "They never had one when they were alive. A king's a king, and there's only ever the one of him. But there are sixty-one of them on the hill, and they've got all the time in the world, and it was Skuli who thought of chairs. He says that everybody's to have a turn. He's drawn up the list of whose turn it is.",
    "The Long Feast: The King's End": "You could tell how you stood with him by how near you were to the salt. The clever ones got themselves put close, so that they'd be there when he said something. They've been sitting there with their mouths a little bit open for eight hundred and twelve years. Somebody down at the children's table asked what was taking so long, and she was told to hush.",
    "The Rain-Wives' Hall: The Low Water": "Everything that falls on Regndal comes through here in the end. The Rain-Wives built their hall over the top of it, so that they could hear it going by. There's one drop in it that Ragnfrid's been listening for since she was a bride. She'd know it if it came. She's sent away everybody who's told her that it won't.",
    "The Losers' Hall: Under the Lake": "It's the bottom of the lake at Holmgang, and somebody's put a window in it. If you lost a duel then you went down the ladder, and you hung up your coat, and you had your dinner with the rest of them. But there's one man down here who never lost. He came down by himself to see what they were all laughing about, and nobody's ever told him.",
    "Behind the Face: The Gallery": "The carver of Stenmel only ever wanted to make the one face. He got it wrong, and he'd turn it to the wall, and he'd start again. This is where they've ended up. If you walk along it from one end to the other, then you can watch somebody growing old. The last one hasn't got a sheet over it because it's finished. It's got a sheet over it because it's *right*.",
    "The Jar House: The Roof": "There's a mast up there, to call the lightning down, and there's a catwalk so that you can go out and get it. It was the best place in Tordenvik to be on a clear night. There haven't been any for a while. They've got six thousand of her children on the shelves downstairs, with the lids on, and she's found out where they live.",
    "The Sunk Muster: The Officers' End": "The hall went down by the head, like a ship. They'd nearly finished the toast. It was to absent friends, and it was a good one, and the Recruiter didn't like to stop in the middle. He's still got his glass up. He'll be delighted to see you. There are a good many empty chairs.",
    "The Linkworks: The Casting Floor": "It takes four hundred tons of iron to pour a link, and it's got to go in all at once, or it won't hold. The gantry's where the Master stands to say when. He's stood there for so long now that there are two marks worn in the plate, in the shape of his boots. He's got a very good view of everything but the door.",
    "The Unlit: Where It Sat Down": "The Long Night's walked right round the world every winter since there's been one. It's never been asked in. It got as far as Nordglim, and there was a warm place under a window, and it thought that it'd have five minutes. You can walk all the way round it, if you're quiet. It takes about as long as you'd think.",
    "The Last Hut: The Path Outside": "The wardens will tell you that the path's shut. They'll tell you that it's the wind, or that it's the ice, or that there's nothing up there but a view, and that you've seen a view. It isn't shut. There's a rope all the way up it, and it's worn quite smooth, and there's a cabin at the top with a book in it. Somebody's torn out one page.",
    "Under the Dropped Stitch: The Eye of the Needle": "There's one needle, and she's been using it since before there were sheep. She goes along behind everybody, and if there's a thread sticking out then she'll pull it. She can't help herself. She only wants it to be tidy. She's got as far as the edge of the sky, and it's got ever such a long thread hanging out of it.",
    "The Long Store: The Offices": "This is where they keep the books, and the best chairs. You can see the whole harbor from up here, and every lamp in Lysby, and it'd make you proud. Everybody who works up here has been told that they needn't come in this week. There's a light on, all the same. Somebody's burning a great deal of oil, for one man.",
    "The Drumhold: The Drumskin": "Nobody will tell you what the skin's made of, but they'll tell you that there was only ever the one that was big enough. It's struck from above and it's heard from below, and a very long way off to the south there's a white country that jumps. They say that if you stand in the middle when it's quiet, then it isn't the drum that you can hear.",
    "Down the Runs: The Cistern": "Whoever built it didn't write down why. It's got a brick roof, and it's got forty drains, and it's been filling up since the first lamp was lit. Whatever's in it has stopped being something that was spilled. It's had a good long time to think about being poured away.",
    "The Long Audience: The Cloakroom": "Every one of the kings brought his own country's weather with him. It was the first thing that they were asked for at the door. It's all been hung up on a numbered hook, and it's been brushed on Sundays, and it's been eight hundred years. Nobody's ever come back with a stub. Some of it's got restless, and there's one at the end that's never been anything but a sunset.",
    "The First Hook: The Barb": "It's as far in as it ever got. They've hung a wreath on the top end of the chain every year, on the day that it was thrown. Nobody's ever been down to look at this end. It's still pulling.",
}


def settle(D):
    """What a zone's data module says about where things are, put right for the floors they're on now (tools/levelling_zone.py calls it first)."""
    import importlib
    from world.zone_keys import zone_key
    if not getattr(D, "DEEPS", None):
        return
    deep = importlib.import_module("tools." + D.DEEPS)
    here = {b[2]: f for f in deep.FLOORS for b in deep.PLANS[f]["bosses"]}
    for n, f in here.items():
        if n in D.ROSTER and D.ROSTER[n][8] != f:
            D.ROSTER[n] = (*D.ROSTER[n][:8], f)
    for q in D.QUESTS:
        for o in q["objectives"]:
            if o.get("type") == "kill_boss" and o.get("target") in here:
                o["zone"] = zone_key(here[o["target"]])
    for f in deep.FLOORS:
        if f not in D.ZONE_LEVELS:
            D.ZONE_LEVELS[f] = list(D.ZONE_LEVELS[f.split(": ")[0]])
        if f in LORE:
            D.LORE[f] = LORE[f]


def _all():
    import importlib
    from world.homebrew_zones import ZONES
    for z in ZONES.values():
        if z["deeps"] and "thunvald" in str(z["backgrounds"]) + "".join((ROOT / f"tools/{m}.py").read_text(encoding="utf-8")[:3000] for m in z["open"].values()):
            yield importlib.import_module("tools." + z["deeps"])


def plans(out):
    """Every floor's shape, side by side."""
    import numpy as np
    from PIL import Image, ImageDraw
    cells = []
    for m in _all():
        for f in m.FLOORS:
            tm = m.KIT.build(f)[0]
            a = np.array([[200 if tm.is_walkable(x, y) else 0 for x in range(tm.width)] for y in range(tm.height)], np.uint8)
            im = Image.fromarray(a).convert("RGB")
            d = ImageDraw.Draw(im)
            for (x, y), c, r in [(m.DOOR[f], (80, 255, 80), 5)] + [(tuple(h), (90, 160, 255), 5) for h in m.PLANS[f].get("more_doors", ())] + [((b[0], b[1]), (255, 60, 60), 4) for b in m.PLANS[f]["bosses"]]:
                d.ellipse([x - r, y - r, x + r, y + r], fill=c)
            im.thumbnail((190, 180))
            cells.append((f, im))
    n = 8
    W = Image.new("RGB", (n * 200, (len(cells) + n - 1) // n * 205), (40, 40, 70))
    d = ImageDraw.Draw(W)
    for i, (f, im) in enumerate(cells):
        W.paste(im, (i % n * 200 + 4, i // n * 205 + 4))
        d.text((i % n * 200 + 4, i // n * 205 + 188), f[:32], fill="white")
    W.save(out)
    print(len(cells), "floors ->", out)


if __name__ == "__main__":
    if sys.argv[1:2] == ["plans"]:
        from tools import deep_layouts
        deep_layouts.plans(sys.argv[2])
