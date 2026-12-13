"""A run through the Unmapped (claude/unmapped_town_design.md 5 and 6, claude/unmapped_build_plan.md U1).

THE TRACKS. Below 60 you're on the levelling track; at 60, the level-60 track, which starts again from depth 1. Each
keeps its own deepest depth for the character.

A RUN starts at the gate in town, at depth 1 or any checkpoint you've reached (5, 10, 15 and on, up to your best).
Each depth is a clip of a real place (world/unmapped/clips.py): 3 or 4 pulls of its own zone's trash, scaled to the
party's level and POWER_PER_DEPTH stronger for every depth (flat, so depth 100 is twice as strong), with elites coming
in from one pull in four to three in four. Every depth ends in a boss from anywhere in the game (bosses.py), standing
before the gate. Beat it and the gate is the way on: two or three doors, each showing the place and the boss beyond it,
or leave.

BANKING. What a run finds (gear, Charted Fragments, town goods) is carried, not kept, until a checkpoint: every 5th
depth cleared banks it all into your bags, or your cellar at home when they're full, or the gate keeps it for you to
collect. A wipe, or walking out of the Unmapped any way but through a cleared gate, loses what isn't banked.

LOOT, on the level-60 track: gear sits on the ladder (ilvl_at: 63 at depth 1, one item level every 15 depths, 75 from
depth 180, worn at 60). While levelling it's at the party's level, blue with now and then a purple. A boss drops gear
BOSS_GEAR of the time, three times that on a depth deeper than your best; an elite ELITE_GEAR; trash none. Fragments
come from everything, half while levelling.
"""
import random

from world.unmapped import UNMAPPED_ZONE

POWER_PER_DEPTH = 0.01
ELITE_FROM, ELITE_TO, ELITE_FULL_AT = 0.25, 0.75, 100
ELITE_POWER = 1.35
BOSS_GEAR = 0.15
NEW_DEPTH_GEAR = 3
ELITE_GEAR = 0.08
EPIC_WHILE_LEVELLING = 0.1
EPIC_AT_60 = 0.2
CHECKPOINT = 5
DOORS = (2, 3)
FRAGMENTS = {"trash": 1, "elite": 3, "boss": 6}
LADDER_FROM, LADDER_TO, LADDER_STEP = 63, 75, 15
#: THE CHEST at the end of every depth (Kyle, 13 Dec 2026, "option 1 for chests"): it opens once the boss is down.
#: With Hollow Chests on, MIMIC_CHANCE of them are mimics, an elite fight that pays double.
CHEST_ART = "assets/tiles/stranglethorn/props/stv_strongbox.png"
CHEST_FRAGMENTS = 2
CHEST_GEAR = 0.05
MIMIC_CHANCE = 0.35
MIMIC = "Hollow Chest"
#: what looking a chest over tells you, real or not: nothing you can trust
CHEST_LOOKS = (
    "You crouch and look it over. Old wood, black iron, a lock somebody's already worked at. It could be anything.",
    "The lid sits a finger's width open. Whether that's from the last hand to try it or something else, you can't "
    "say.",
    "You knock on the side. It knocks back, or the echo does. Out here you honestly can't tell which.",
    "There's a smell off it like old coins and wet leather. That's what chests smell like, probably.",
    "You stare at the keyhole for a long while. Nothing in it stares back, as far as you can see.",
    "The iron bands are warm where your hand rests. The sun's been on it, you tell yourself. There's no sun here.",
    "It looks exactly like a chest. In the Unmapped, that's either very good news or very bad news.",
    "A scrape on the ground runs from where it sits to somewhere else. Someone dragged it here. Or it walked.",
)
#: Fortified (trash) and Tyrannical (bosses and elites)
HARDER_HEALTH, HARDER_DAMAGE = 1.30, 1.15

_RUN = None
_NOTICES = []


# ---------------------------------------------------------------------- records (kept with the town, per character)
def records(state=None):
    from world.town.state import get_town
    t = state or get_town()
    if not isinstance(getattr(t, "unmapped", None), dict):
        t.unmapped = {}
    r = t.unmapped
    r.setdefault("best", {"levelling": 0, "60": 0})
    r.setdefault("runs", 0)
    r.setdefault("waiting", [])
    r.setdefault("recent", [])
    return r


def track_for(level):
    return "60" if int(level or 1) >= 60 else "levelling"


def starts(track, state=None):
    """Depths a run can start at: 1, then every checkpoint you've reached on this track."""
    best = records(state)["best"].get(track, 0)
    return [1] + [d for d in range(CHECKPOINT, best + 1, CHECKPOINT)]


def ilvl_at(depth):
    return min(LADDER_TO, LADDER_FROM + int(depth) // LADDER_STEP)


def power_at(depth):
    return 1.0 + POWER_PER_DEPTH * (max(1, int(depth)) - 1)


def elite_chance(depth):
    k = min(1.0, max(0, int(depth) - 1) / float(ELITE_FULL_AT))
    return ELITE_FROM + (ELITE_TO - ELITE_FROM) * k


# ---------------------------------------------------------------------- the run
class Run:
    def __init__(self, track, depth, level, hero=None):
        self.hero = hero
        self.track = track
        self.depth = int(depth)
        self.start_depth = int(depth)
        self.level = int(level)
        self.clip = None
        self.boss = None
        self.cleared = False
        self.doors = []
        self.carried = {"items": [], "fragments": 0, "goods": {}}
        self.banked_count = 0
        self.moving = False
        self.way_on = None
        self.affixes = []               # world/unmapped/affixes.py: rolled for this run, kept to the end
        self.chest = None               # {"x", "y", "mimic", "looked", "opened"}

    # ------------------------------------------------------------------ doors
    def roll_doors(self, rng=random):
        from world.unmapped import clips as C, bosses as B
        n = rng.randint(*DOORS)
        here = [self.clip["zone"]] if self.clip else []
        out = []
        for clip in C.pick(n, rng, avoid=here):
            boss = B.pick(rng, avoid=[d["boss"] for d in out] + ([self.boss] if self.boss else []))
            if boss:
                out.append({"clip": clip, "boss": boss})
        # A SLOT OPENS behind these doors: each one offers a different affix for it
        from world.unmapped import affixes as A
        slot = A.slot_opening_at(self.track, self.depth + 1)
        if slot is not None and slot >= len(self.affixes):
            offers = A.roll(self.track, slot, self.affixes, rng, n=len(out))
            for door, aid in zip(out, offers):
                door["affix"] = aid
        self.doors = out
        return out

    # ------------------------------------------------------------------ a depth
    def enter(self, zm, door, rng=random):
        """Build the depth behind this door and walk the party into it."""
        from world.unmapped import clips as C
        from world.cave_spawns import SpawnPoint
        clip, boss = door["clip"], door["boss"]
        tm = C.build(clip, zm, self.depth)
        if tm is None:
            return False
        # THE ARENA is 5 by 5 of open ground round (ax, ay): the gate stands on its middle row with its top against
        # whatever's behind, the boss two rows in front of it, and the chest beside the boss. The gate used to stand
        # three rows above the arena, and two clips in three have their arena near the top edge, so it was cut off.
        ax, ay = clip["arena"]
        self.way_on = C.add_gate(tm, ax, ay)
        ay = ay + 2
        level = self.level
        power = power_at(self.depth)
        trash = clip["trash"]
        names, weights = zip(*trash.items())
        spawns = []
        for px, py in clip["pulls"]:
            elite = rng.random() < elite_chance(self.depth)
            size = rng.choice((3, 3, 4))
            spots = [(px, py)] + [(px + dx, py + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1),
                                                                     (-1, -1), (1, -1), (-1, 1))
                                  if tm.is_walkable(px + dx, py + dy)]
            members = []
            for i, (mx, my) in enumerate(spots[:size]):
                members.append((mx, my, rng.choices(names, weights=weights, k=1)[0], level))
            sp = SpawnPoint(px, py, members[0][2], False, level, members)
            sp.unmapped = {"power": power, "elite": 0 if not elite else 1}
            spawns.append(sp)
        bp = SpawnPoint(ax, ay, boss, True, level, [(ax, ay, boss, level)])
        bp.unmapped = {"power": power, "elite": 0}
        spawns.append(bp)
        tm.unmapped_spawns = spawns
        self.chest = self._place_chest(tm, ax, ay, rng)
        self.clip, self.boss, self.cleared, self.doors = clip, boss, False, []
        zm.zones[UNMAPPED_ZONE] = {"tilemap": tm}
        zm.cave_names.add(UNMAPPED_ZONE)
        sx, sy = clip["start"]
        self.moving = True
        try:
            zm.transition_to_zone(UNMAPPED_ZONE, sx, sy, via_portal=False)
        finally:
            self.moving = False
        return True

    def _place_chest(self, tm, ax, ay, rng):
        """The chest beside where the boss stands, two tiles to one side, and a tile beside it to use it from."""
        for dx, dy in ((2, 0), (-2, 0), (2, -1), (-2, -1), (1, -1), (-1, -1)):
            x, y = ax + dx, ay + dy
            if not (0 < x < tm.width - 1 and 0 < y < tm.height - 1 and tm.is_walkable(x, y)):
                continue
            side = 1 if dx > 0 else -1
            for sx, sy in ((x, y + 1), (x - side, y), (x + side, y), (x, y - 1)):
                if (sx, sy) != (ax, ay) and tm.is_walkable(sx, sy):
                    tm.add_landmark(CHEST_ART, x, y, 1, 1, solid=True)
                    mimic = "hollow_chests" in self.affixes and rng.random() < MIMIC_CHANCE
                    return {"x": x, "y": y, "sx": sx, "sy": sy, "mimic": mimic, "looked": False, "opened": False}
        return None

    def chest_spot(self):
        """Where you stand to use the chest."""
        return None if not self.chest else (self.chest["sx"], self.chest["sy"])

    def look_at_chest(self, rng=random):
        """Look the chest over first. It never tells you (Kyle, 13 Dec 2026: "state you can't tell in some manner.
        Just fuck with people"): a real chest and a mimic draw from the same lines, so looking settles nothing."""
        c = self.chest
        if not c or c["opened"]:
            return ""
        if not c.get("look"):
            c["look"] = rng.choice(CHEST_LOOKS)
        c["looked"] = True
        return c["look"]

    def open_chest(self, zm, rng=random):
        """Open it. Returns ("loot", lines) or ("mimic", [monster]) for a fight."""
        c = self.chest
        if not c or c["opened"]:
            return "none", []
        c["opened"] = True
        _drop_landmark(zm, CHEST_ART, c["x"], c["y"])
        if c["mimic"]:
            m = zm.creature_manager.spawn_creature(MIMIC, self.level)
            if m is None:
                return "loot", self._chest_loot(rng)
            dress(m, {"power": power_at(self.depth), "elite": 1})
            m._unmapped_mimic = True
            from world.difficulty import apply_health
            apply_health(m)
            return "mimic", [m]
        return "loot", self._chest_loot(rng)

    def _chest_loot(self, rng, times=1):
        frag = (CHEST_FRAGMENTS + self.depth // 10) * times
        if self.track == "levelling":
            frag = (frag + 1) // 2
        self.add_fragments(frag)
        from world.town.economy import GOODS
        g = rng.choice([k for k in GOODS if k.startswith("town_")] or ["town_timber"])
        n = rng.randint(2, 4) * times
        self.add_goods(g, n)
        lines = [f"Inside: {frag} Charted Fragments and {n} {_good_name(g)}."]
        for _ in range(times):
            if rng.random() < CHEST_GEAR:
                item = _gear_plain(self, rng)
                if item is not None:
                    self.add_item(item)
                    lines.append(f"Under them, {item.name}. It's yours if you reach a checkpoint.")
        return lines

    def boss_alive(self, zm):
        try:
            return zm.cave_spawns.boss_alive()
        except Exception:                   # noqa: BLE001
            return False

    def clear(self, state=None):
        """The boss is down and the party's at the gate: record it, bank at a checkpoint. Returns lines to say."""
        if self.cleared:
            return []
        self.cleared = True
        r = records(state)
        said = []
        if self.depth > r["best"].get(self.track, 0):
            r["best"][self.track] = self.depth
            said.append(f"That's the deepest you've been on this track: depth {self.depth}.")
        if self.depth % CHECKPOINT == 0:
            said += self.bank(state)
        return said

    # ------------------------------------------------------------------ loot
    def add_item(self, item):
        self.carried["items"].append(item)

    def add_fragments(self, n):
        self.carried["fragments"] += int(n)

    def add_goods(self, good, n):
        self.carried["goods"][good] = self.carried["goods"].get(good, 0) + int(n)

    def carried_count(self):
        return len(self.carried["items"]) + (1 if self.carried["fragments"] else 0) + len(self.carried["goods"])

    def bank(self, state=None):
        """Everything carried goes home: bags first, then your cellar, then the gate holds it."""
        from world.town.state import get_town
        t = state or get_town()
        hero = self.hero
        n_items = len(self.carried["items"])
        to_cellar, waiting = 0, 0
        cellar = None
        for it in self.carried["items"]:
            if hero is not None and hero.add_to_inventory(it):
                continue
            try:
                from world.town import house as Hs
                cellar = cellar or Hs.cellar(t)
                if cellar.deposit(it):
                    to_cellar += 1
                    continue
            except Exception:               # noqa: BLE001
                pass
            records(t)["waiting"].append(it.to_dict() if hasattr(it, "to_dict") else None)
            waiting += 1
        if cellar is not None:
            from world.town import house as Hs
            Hs.save_cellar(cellar, t)
        goods = dict(self.carried["goods"])
        if self.carried["fragments"]:
            goods["charted_fragment"] = goods.get("charted_fragment", 0) + self.carried["fragments"]
        _give(hero, goods)
        frag = self.carried["fragments"]
        self.banked_count += n_items
        self.carried = {"items": [], "fragments": 0, "goods": {}}
        bits = [f"Checkpoint. Everything you've found is safe now: {n_items} piece{'s' if n_items != 1 else ''} of "
                f"gear and {frag} Charted Fragments."]
        if to_cellar:
            bits.append(f"Your bags were full, so {to_cellar} went down to your cellar.")
        if waiting:
            bits.append(f"{waiting} more are waiting at the gate in town for you to collect.")
        return [" ".join(bits)]

    def end(self, why, state=None):
        """The run's over: what's carried and not banked is lost."""
        global _RUN
        r = records(state)
        lost = self.carried_count()
        r["runs"] = int(r.get("runs", 0)) + 1
        r["recent"] = (list(r.get("recent", [])) + [{"track": self.track, "from": self.start_depth,
                                                      "reached": self.depth if self.cleared else self.depth - 1,
                                                      "why": why}])[-10:]
        if why == "left":
            line = "You step back through the gate into your town."
        else:
            line = "The Unmapped lets go of you, and you wake at your town's waystone."
        if lost:
            line += " Everything you were carrying since the last checkpoint stayed behind."
        _NOTICES.append(line)
        _RUN = None


def _hero():
    return getattr(_RUN, "hero", None)


def _give(hero, goods):
    if hero is None or not goods:
        return
    from world.gathering_manager import get_gathering_node_manager
    gm = get_gathering_node_manager()
    for g, n in goods.items():
        if n <= 0:
            continue
        mat = gm.make_material_instance(g)
        if mat is not None:
            mat.quantity = n
            hero.add_material(mat)


# ---------------------------------------------------------------------- the module's face
def current():
    return _RUN


def start(zm, hero, depth=1, rng=random, state=None, affixes=None):
    """Start a run at `depth` and walk in through the first door. Returns the Run, or None."""
    from world.unmapped import clips as _C
    _C.ZM = zm
    global _RUN
    level = int(getattr(hero, "level", 1) or 1)
    track = track_for(level)
    if depth not in starts(track, state):
        depth = 1
    run = Run(track, depth, level, hero)
    from world.unmapped import affixes as _A
    run.affixes = list(affixes) if affixes is not None else _A.roll_open(track, depth, rng)
    _RUN = run
    doors = run.roll_doors(rng)
    if not doors or not run.enter(zm, doors[0], rng):
        _RUN = None
        return None
    return run


def go_on(zm, door_index, rng=random):
    """Through one of the gate's doors, to the next depth."""
    run = _RUN
    if run is None or not run.cleared or not (0 <= door_index < len(run.doors)):
        return False
    door = run.doors[door_index]
    run.depth += 1
    run.level = _hero_level(run.level)
    if door.get("affix") and door["affix"] not in run.affixes:
        from world.unmapped import affixes as _A
        run.affixes.append(door["affix"])
        _NOTICES.append(f"A new affix holds from here on: {_A.name(door['affix'])}. {_A.text(door['affix'])}")
    return run.enter(zm, door, rng)


def leave(zm, state=None):
    """Walk back out to town through a cleared gate (what's carried since the last checkpoint is lost)."""
    run = _RUN
    if run is None:
        return False
    run.end("left", state)
    from world.town import arrival_tile
    from world.town.town_map import TOWN_ZONE
    x, y = arrival_tile()
    zm.transition_to_zone(TOWN_ZONE, x, y, via_portal=False)
    return True


def _hero_level(default):
    h = _hero()
    return int(getattr(h, "level", default) or default)


def on_zone_change(leaving, arriving):
    """Called by the zone manager: leaving the Unmapped any way but a door ends the run."""
    run = _RUN
    if run is None or run.moving:
        return
    if leaving == UNMAPPED_ZONE and arriving != UNMAPPED_ZONE:
        run.end("wiped")


def pop_notice():
    return _NOTICES.pop(0) if _NOTICES else None


def respawn():
    """Where a party that falls in the Unmapped wakes: your town's waystone."""
    from world.town import arrival_tile
    from world.town.town_map import TOWN_ZONE
    x, y = arrival_tile()
    return TOWN_ZONE, x, y, "your town's waystone"


# ---------------------------------------------------------------------- monsters and their loot
def dress(monster, info):
    """A monster made for a depth: the depth's power, an elite's on top, its kit moved to the level it's fought at."""
    from world.unmapped import bosses as B
    if getattr(monster, "is_boss", False):
        from world.creature_manager import rescale_kit
        if not getattr(monster, "_kit_rescaled", False):
            rescale_kit(monster, B.native_level(monster.name))
            monster._kit_rescaled = True
    else:
        from world.creature_manager import rescale_kit
        from world.unmapped.bosses import native_level
        rescale_kit(monster, native_level(monster.name))
    p = float(info.get("power", 1.0))
    if info.get("elite"):
        p *= ELITE_POWER
        monster.unmapped_elite = True
    monster._unmapped = p
    # FORTIFIED and TYRANNICAL (world/unmapped/affixes.py): read by world/difficulty.factor
    on = set(info.get("affixes") if info.get("affixes") is not None else (_RUN.affixes if _RUN else []))
    big = getattr(monster, "is_boss", False) or getattr(monster, "unmapped_elite", False)
    if ("tyrannical" in on and big) or ("fortified" in on and not big):
        monster._unmapped_health = HARDER_HEALTH
        monster._unmapped_damage = HARDER_DAMAGE
    return monster


def loot(enemy, engine, rng=random):
    """What an Unmapped kill leaves: carried, not kept, until a checkpoint. Returns log lines."""
    run = _RUN
    if run is None:
        return []
    kind = "boss" if getattr(enemy, "is_boss", False) else "elite" if getattr(enemy, "unmapped_elite", False) \
        else "trash"
    lines = []
    if getattr(enemy, "_unmapped_mimic", False):
        # a mimic pays double: twice an elite's share, and the chest it was pretending to be, twice over
        lines += run._chest_loot(rng, times=2)
        for _ in range(2):
            lines += _kill_loot(enemy, engine, run, "elite", rng)
        return lines
    return lines + _kill_loot(enemy, engine, run, kind, rng)


def _kill_loot(enemy, engine, run, kind, rng):
    lines = []
    frag = FRAGMENTS[kind] + (run.depth // 10 if kind == "boss" else 0)
    if run.track == "levelling":
        frag = (frag + 1) // 2
    run.add_fragments(frag)
    gear = {"boss": BOSS_GEAR, "elite": ELITE_GEAR}.get(kind, 0.0)
    best = records()["best"].get(run.track, 0)
    if kind == "boss" and run.depth > best:
        gear *= NEW_DEPTH_GEAR
    if gear and rng.random() < gear:
        item = _gear(engine, run, rng)
        if item is not None:
            run.add_item(item)
            lines.append(f"{enemy.name} left something behind: {item.name}. It's yours if you reach a checkpoint.")
    if kind == "boss":
        from world.town.economy import GOODS
        g = rng.choice([k for k in GOODS if k.startswith("town_")] or ["town_timber"])
        n = rng.randint(3, 6)
        run.add_goods(g, n)
    return lines


def _gear_plain(run, rng):
    """Gear with no fight behind it (a chest): the same rules, for the run's own hero."""
    from entities.loot_generator import LootGenerator

    class _E:
        loot_generator = LootGenerator()
        player = run.hero
    if run.hero is None:
        return None
    return _gear(_E, run, rng)


def _good_name(g):
    try:
        from world.town.economy import GOODS
        n = GOODS[g]
        return (n.get("name") if isinstance(n, dict) else str(n)).lower()
    except Exception:                       # noqa: BLE001
        return g.replace("town_", "").replace("_", " ")


def _drop_landmark(zm, art, x, y):
    try:
        tm = zm.zones[UNMAPPED_ZONE]["tilemap"]
    except Exception:                       # noqa: BLE001
        return
    tm.landmarks = [lm for lm in tm.landmarks if not (lm.get("sprite_key") == art and lm.get("anchor_x") == x
                                                      and lm.get("anchor_y") == y)]
    if 0 <= y < tm.height and 0 <= x < tm.width and tm.collision_layer[y][x] == "landmark":
        tm.collision_layer[y][x] = None


def _gear(engine, run, rng):
    lg = engine.loot_generator
    cls = lg._roll_target_class(engine.player.char_class)
    if run.track == "60":
        rarity = "epic" if rng.random() < EPIC_AT_60 else "rare"
        it = lg.generate_item_for_class(cls, ilvl_at(run.depth), rarity=rarity, player_level=60)
        if it is not None and (getattr(it, "required_level", 0) or 0) > 60:
            it.required_level = 60
        return it
    rarity = "epic" if rng.random() < EPIC_WHILE_LEVELLING else "rare"
    return lg.generate_item_for_class(cls, run.level, rarity=rarity, player_level=run.level)


# ---------------------------------------------------------------------- the gate in town and the way on
def way_on_npc(zone):
    run = _RUN
    if run is None or zone != UNMAPPED_ZONE or run.way_on is None:
        return []
    x, y = run.way_on
    out = [{"npc_id": "unmapped_way_on", "name": "The Way On", "zone": UNMAPPED_ZONE, "x": x, "y": y,
            "greeting": "The gate stands open onto somewhere else.", "unmapped_way": True, "invisible": True}]
    spot = run.chest_spot()
    if spot and not run.chest["opened"]:
        out.append({"npc_id": "unmapped_chest", "name": "A Chest", "zone": UNMAPPED_ZONE, "x": spot[0],
                    "y": spot[1], "greeting": "A chest.", "unmapped_chest": True, "invisible": True})
    return out
