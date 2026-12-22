"""
The ones that walk: a creature that moves about the open world where you can see it, and comes for you if it sees you.

Kyle, 21 Dec 2026, on Un'Goro's roaming giant: "Yes, one you can see coming". Everything else out in the open is a dice
roll as you step. A roamer (data/world/roamers.json) has a place: it walks a loop round its map, the ground shakes a
little as it gets close, and it has eyes.

HOW IT BEHAVES
  walks     round its loop, slowly, the long way between the waypoints written down for it.
  sees      a hero inside `sight` tiles with nothing solid in between. Trees and cliffs hide you; water doesn't.
  is felt   from FEEL tiles off, well before you can see it: the ground shakes and a line says which way it is.
  roars     half a second and a bit, with a mark over its head and a line on the screen: that's your warning.
  chases    faster than you run and slower than you ride. It's wide, so it can't follow you between trees or through a
            gap a tile across. It gives up when it's lost you, when it's stuck, or when it's had enough.
  catches   an ordinary fight with one creature in it. Win and it's gone for `back_after` seconds of play. Lose or run
            and it walks off to the far side of its loop and leaves you alone for a while.

It never enters a safe subzone and never starts from within sight of you when you arrive, and with encounters switched
off it takes no notice of anybody. Nothing here ever stops the game: if the data's wrong, there's simply no roamer.
"""
import json
import math
import random
from collections import deque
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "world" / "roamers.json"
_DATA = None

WALK, ROAR, CHASE, LEAVE = "walk", "roar", "chase", "leave"
ROAR_TIME = 0.8
CATCH = 1.7          # tiles between middles: it's a big animal, and it has reach
GRACE = 25.0         # seconds it takes no notice of you after a fight, a lost chase or your arrival
FEEL = 17.0          # tiles away that you start to feel its steps


def data():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(_PATH.read_text(encoding="utf-8")).get("roamers") or {}
        except (OSError, ValueError):
            _DATA = {}
    return _DATA


def names():
    return set(data())


# --------------------------------------------------------------------------------------------------- the ground
def _solid(tm, x, y):
    """Something you can't see past: what stops a walker, except water."""
    if tm.is_walkable(x, y):
        return False
    if not (0 <= x < tm.width and 0 <= y < tm.height):
        return True
    from world.tiles import WATER_BASE_TILES
    return not (tm.base_layer[y][x] in WATER_BASE_TILES and not tm.collision_layer[y][x])


def wide_ground(tm, blocked=()):
    """Every tile a wide creature can stand on: itself and its eight neighbours all open, and not in a safe place."""
    w, h = tm.width, tm.height
    ok = [[tm.is_walkable(x, y) for x in range(w)] for y in range(h)]
    out = set()
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            if ok[y][x] and all(ok[y + j][x + i] for i in (-1, 0, 1) for j in (-1, 0, 1)):
                if not any(bx <= x < bx + bw and by <= y < by + bh for bx, by, bw, bh in blocked):
                    out.add((x, y))
    return out


def _nearest(ground, p, reach=12):
    if p in ground:
        return p
    best = min(((abs(p[0] - x) + abs(p[1] - y), (x, y)) for x in range(p[0] - reach, p[0] + reach + 1)
                for y in range(p[1] - reach, p[1] + reach + 1) if (x, y) in ground), default=None)
    return best[1] if best else None


def route(ground, a, b):
    """The tiles from a to b over `ground`, both ends included, or None."""
    if a is None or b is None:
        return None
    seen, todo = {a: None}, deque([a])
    while todo:
        p = todo.popleft()
        if p == b:
            out = []
            while p is not None:
                out.append(p)
                p = seen[p]
            return out[::-1]
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            q = (p[0] + d[0], p[1] + d[1])
            if q in ground and q not in seen:
                seen[q] = p
                todo.append(q)
    return None


def loop(ground, points):
    """The whole walk round `points` and back to the first, as tiles. None if any leg can't be walked."""
    pts = [_nearest(ground, tuple(p)) for p in points]
    out = []
    for a, b in zip(pts, pts[1:] + pts[:1]):
        leg = route(ground, a, b)
        if leg is None:
            return None
        out += leg[:-1]
    return out


def sees(tm, a, b):
    """Nothing solid between two points."""
    n = int(max(abs(a[0] - b[0]), abs(a[1] - b[1])) * 2) or 1
    return not any(_solid(tm, round(a[0] + (b[0] - a[0]) * i / n), round(a[1] + (b[1] - a[1]) * i / n))
                   for i in range(1, n))


def safe_rects(tm, creature_manager, zone_name):
    return [(s["x"], s["y"], s["w"], s["h"]) for s in getattr(tm, "subzones", None) or []
            if creature_manager is not None and creature_manager.is_safe_subzone(zone_name, s.get("table_key"))]


# --------------------------------------------------------------------------------------------------- one of them
class Roamer:
    def __init__(self, name, zone_name, tm, ground, path, hero):
        d = data()[name]
        self.name, self.zone, self.tm, self.ground, self.path, self.d = name, zone_name, tm, ground, path, d
        far = [i for i, p in enumerate(path) if math.dist(p, hero) > 40] or \
            [max(range(len(path)), key=lambda i: math.dist(path[i], hero))]
        self.i = random.choice(far)
        self.x, self.y = map(float, path[self.i])
        self.state, self.t, self.grace, self.stuck = WALK, 0.0, 4.0, 0.0
        self.left = False                # which way it faces: its picture looks left
        self.step, self.steps, self.shake = 0.0, 0, 0.0
        self.way = None                  # the way back to its loop, after a chase
        self.told = False                # you've been told it's near; again once it's been well away

    def _go(self, tx, ty, dist):
        dx, dy = tx - self.x, ty - self.y
        far = math.hypot(dx, dy)
        if abs(dx) > 0.05:
            self.left = dx < 0
        if far <= dist:
            self.x, self.y = float(tx), float(ty)
            return dist - far
        self.x += dx / far * dist
        self.y += dy / far * dist
        return 0.0

    def way_from(self, hero):
        """Which way it is from the hero, in words."""
        dx, dy = self.x - hero[0], self.y - hero[1]
        ns = "south" if dy > 0 else "north"
        ew = "east" if dx > 0 else "west"
        return ew if abs(dx) > 2.2 * abs(dy) else ns if abs(dy) > 2.2 * abs(dx) else ns + ew

    def _open(self, x, y):
        return (round(x), round(y)) in self.ground

    def _after(self, hero, dist):
        """Straight at the hero, or along whichever way is open. False if nothing is."""
        dx, dy = hero[0] - self.x, hero[1] - self.y
        far = math.hypot(dx, dy) or 1.0
        ux, uy = dx / far * dist, dy / far * dist
        for mx, my in ((ux, uy), (math.copysign(dist, dx), 0.0), (0.0, math.copysign(dist, dy))):
            if self._open(self.x + mx, self.y + my) and (abs(mx) > 1e-6 or abs(my) > 1e-6):
                nx, ny = self.x + mx, self.y + my
                if math.hypot(hero[0] - nx, hero[1] - ny) < far + 1e-6:
                    self._go(nx, ny, dist + 1.0)
                    return True
        return False

    def _footfall(self, dt, every, hero):
        self.step += dt
        if self.step >= every:
            self.step -= every
            self.steps += 1
            near = 1.0 - math.hypot(hero[0] - self.x, hero[1] - self.y) / FEEL
            if near > 0:
                self.shake = max(self.shake, 1.5 + 5.0 * near)

    def leave_alone(self):
        """Back to the loop, at the end of it farthest from here, and no notice taken for a while."""
        self.state, self.t, self.grace, self.stuck, self.way = LEAVE, 0.0, GRACE, 0.0, None

    def tick(self, dt, hero, awake=True):
        """One frame. Returns "near", "seen", "lost" or "caught" when one of those has just happened."""
        self.shake = max(0.0, self.shake - dt * 16)
        self.grace = max(0.0, self.grace - dt)
        away = math.hypot(hero[0] - self.x, hero[1] - self.y)
        if self.state == ROAR:
            self.t += dt
            self.left = hero[0] < self.x
            if self.t >= ROAR_TIME:
                self.state, self.t = CHASE, 0.0
            return None
        if self.state == CHASE:
            self.t += dt
            if away <= CATCH:
                return "caught"
            if not self._after(hero, float(self.d.get("chase", 12.5)) * dt):
                self.stuck += dt
            else:
                self.stuck = max(0.0, self.stuck - dt / 2)
                self._footfall(dt, 0.34, hero)
            if self.stuck > 1.2 or self.t > float(self.d.get("tires", 10)) or \
                    away > float(self.d.get("sight", 7)) * 3.6 or not awake:
                self.leave_alone()
                return "lost"
            return None
        if self.state == LEAVE:
            if self.way is None:
                here = _nearest(self.ground, (round(self.x), round(self.y)))
                goal = min(range(len(self.path)), key=lambda i: math.dist(self.path[i], here or (0, 0)))
                self.i, self.way = goal, (route(self.ground, here, self.path[goal]) or [self.path[goal]])
            dist = float(self.d.get("walk", 2.6)) * 1.3 * dt
            while dist > 0 and self.way:
                dist = self._go(*self.way[0], dist)
                if (self.x, self.y) == tuple(map(float, self.way[0])):
                    self.way.pop(0)
            self._footfall(dt, 0.8, hero)
            if not self.way:
                self.state = WALK
        else:
            dist = float(self.d.get("walk", 2.6)) * dt
            while dist > 0:
                nxt = self.path[(self.i + 1) % len(self.path)]
                dist = self._go(*nxt, dist)
                if (self.x, self.y) == tuple(map(float, nxt)):
                    self.i = (self.i + 1) % len(self.path)
                else:
                    break
            self._footfall(dt, 0.95, hero)
        if away > FEEL * 1.6:
            self.told = False
        elif away <= FEEL and not self.told:
            self.told = True
            return "near"
        if awake and self.grace <= 0 and away <= float(self.d.get("sight", 9)) and sees(self.tm, (self.x, self.y), hero):
            self.state, self.t, self.stuck = ROAR, 0.0, 0.0
            self.shake = 7.0
            return "seen"
        return None


# --------------------------------------------------------------------------------------------------- all of them
def _count(key):
    """For the achievements (world/achievements.py)."""
    try:
        from world.atlas import record
        record().bump(key)
    except Exception:                          # noqa: BLE001
        pass


class Roaming:
    def __init__(self):
        self.clock = 0.0                 # play time out in the world, which decides which of its maps one is on
        self.down = {}                   # name -> seconds until it's back
        self.zone = None
        self.here = []                   # the Roamers on this map
        self.fighting = None
        self._ground = {}                # (zone, size) -> (ground, {name: loop})

    def _which_map(self, name):
        maps = list(data()[name]["maps"])
        return maps[int((self.clock + data()[name].get("offset", 0)) // float(data()[name].get("stays", 900))) % len(maps)]

    def _arrive(self, zone, creature_manager, hero):
        self.zone, self.here = zone.name, []
        mine = [n for n in data() if zone.name in data()[n]["maps"] and self._which_map(n) == zone.name
                and n not in self.down]
        if not mine:
            return
        key = (zone.name, zone.width, zone.height)
        if key not in self._ground:
            self._ground = {key: (wide_ground(zone, safe_rects(zone, creature_manager, zone.name)), {})}
        ground, loops = self._ground[key]
        for n in mine:
            if n not in loops:
                loops[n] = loop(ground, data()[n]["maps"][zone.name])
            if loops[n]:
                self.here.append(Roamer(n, zone.name, zone, ground, loops[n], hero))

    def tick(self, dt, zone, creature_manager, hero, awake=True):
        """(what happened, which roamer) or None. `hero` is where the hero is, in tiles."""
        self.clock += dt
        for n in list(self.down):
            self.down[n] -= dt
            if self.down[n] <= 0:
                del self.down[n]
        if zone is None:
            self.zone, self.here = None, []
            return None
        if zone.name != self.zone:
            self._arrive(zone, creature_manager, hero)
        for r in self.here:
            said = r.tick(min(dt, 0.1), hero, awake)
            if said:
                if said == "lost":
                    _count("giants_lost")
                return said, r
        return None

    def shake(self):
        """How many pixels the screen is off by right now, from whichever one is making the most of it."""
        s = max((r.shake for r in self.here), default=0.0)
        if s < 0.5:
            return 0, 0
        return round(random.uniform(-s, s) * 0.4), round(math.sin(s * 9) * s)

    def fight(self, r, creature_manager):
        """The creature you've been caught by, ready to fight."""
        foe = creature_manager.spawn_creature(r.name, zone_name=r.zone)
        if foe is None:
            r.leave_alone()
            return None
        foe.location_type = "open"
        try:
            from world.difficulty import apply_health
            apply_health(foe)
        except Exception:                      # noqa: BLE001
            pass
        self.fighting = r
        return foe

    def fight_over(self, won):
        r, self.fighting = self.fighting, None
        if r is None:
            return
        if won:
            _count(f"giant:{r.name}")
            self.down[r.name] = float(data()[r.name].get("back_after", 1800))
            self.here = [x for x in self.here if x is not r]
        else:
            r.leave_alone()

    def to_dict(self):
        return {"clock": round(self.clock, 1), "down": {k: round(v, 1) for k, v in self.down.items()}}

    def load_dict(self, d):
        self.__init__()
        d = d or {}
        try:
            self.clock = max(0.0, float(d.get("clock") or 0))
            self.down = {str(k): float(v) for k, v in (d.get("down") or {}).items() if k in data() and float(v) > 0}
        except (TypeError, ValueError, AttributeError):
            self.clock, self.down = 0.0, {}


_ROAMING = Roaming()


def get_roaming():
    return _ROAMING
