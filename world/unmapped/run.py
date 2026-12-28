"""A run through the Unmapped (claude/unmapped_town_design.md 5 and 6, claude/unmapped_build_plan.md U1).

THE TRACKS. Below 60 you're on the levelling track; at 60, the level-60 track, which starts again from depth 1. Each
keeps its own deepest depth for the character.

A RUN starts at the gate in town, at depth 1 or any checkpoint you've reached (5, 10, 15 and on, up to your best).
Each depth is a clip of a real place (world/unmapped/clips.py): 2 to 5 groups of its own zone's trash (_group_spots), scaled to the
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
#: A GILDED DOOR (the Hidden Passage blessing, Kyle 13 Dec 2026 "Gilded doors sound great!"): every pull behind it is
#: elite, the depth pays double Charted Fragments, and its chest has a much better chance of gear
GILDED_FRAGMENTS = 2.0
CHARM_DAYS = 3                      # Settler's Charm: market days the happiness lasts
DEPTH_TRUST = 2                     # trust each recruit gains for a cleared depth (a dungeon is 8)
GILDED_CHEST_GEAR = 0.35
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
#: EXP FOR A CLEARED DEPTH, on top of the kills (Kyle, 13 Dec 2026: a viable way to level, "SLIGHT SLOWER SPEED TO OPEN
#: WORLD QUESTS... Open world + dungeons should still be faster"). Measured by tools/measure_unmapped_pace.py, which
#: puts the Unmapped at about 85% of questing's exp for the time spent at every level band, with this.
DEPTH_EXP_KILLS, DEPTH_EXP_FROM, DEPTH_EXP_STEP = 2.0, 35, 0.18
ECHO_HEALTH = 0.5                   # Curse of Echoes: the last boss comes back at half health

_RUN = None
_NOTICES = []


# ---------------------------------------------------------------------- records (kept with the town, per character)
GROUPS_MIN, GROUPS_MAX = 2, 5


def _open_near(tm, x, y, reach=6):
    """(x, y) if you can stand there, else the nearest tile you can (spiralling out), else (x, y)."""
    if tm.is_walkable(x, y):
        return x, y
    for r in range(1, reach + 1):
        ring = [(x + dx, y + dy) for dy in range(-r, r + 1) for dx in range(-r, r + 1) if max(abs(dx), abs(dy)) == r]
        ring.sort(key=lambda p: (abs(p[0] - x) + abs(p[1] - y), p[1], p[0]))
        for p in ring:
            if 0 <= p[0] < tm.width and 0 <= p[1] < tm.height and tm.is_walkable(*p):
                return p
    return x, y


def _reachable(tm, start):
    from collections import deque
    seen, q = {start}, deque([start])
    while q:
        cx, cy = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (cx + dx, cy + dy)
            if n not in seen and 0 <= n[0] < tm.width and 0 <= n[1] < tm.height and tm.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


def _group_spots(tm, clip, n, rng):
    """Where a depth's n groups stand: some of the clip's own pull spots (shuffled), and when it wants more than the
    clip has, open ground you can walk to that's well away from the start, the boss's arena and the other groups."""
    own = [tuple(p) for p in clip["pulls"]]
    rng.shuffle(own)
    spots = [_open_near(tm, *p) for p in own[:n]]
    if len(spots) < n:
        start = _open_near(tm, *clip.get("start", own[0] if own else (1, 1)))
        open_ = _reachable(tm, start)
        far = [p for p in sorted(open_) if 1 <= p[0] < tm.width - 1 and 1 <= p[1] < tm.height - 1]
        ax, ay = clip["arena"]
        avoid = [start, (ax, ay + 2)] + spots
        rng.shuffle(far)
        for p in far:
            if all(abs(p[0] - a[0]) + abs(p[1] - a[1]) >= 8 for a in avoid) \
                    and sum(tm.is_walkable(p[0] + dx, p[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)) >= 7:
                spots.append(p)
                avoid.append(p)
                if len(spots) >= n:
                    break
    return spots


def depth_exp(level, kill):
    """The exp a cleared depth pays at this level: some kills' worth of a same-level kill (`kill`)."""
    if int(level) >= 60:
        return 0
    return int(kill * (DEPTH_EXP_KILLS + max(0, int(level) - DEPTH_EXP_FROM) * DEPTH_EXP_STEP))


def records(state=None):
    from world.town.state import own_town as get_town      # always your own town (a friend's is only ever looked at)
    t = state or get_town()
    if not isinstance(getattr(t, "unmapped", None), dict):
        t.unmapped = {}
    r = t.unmapped
    r.setdefault("best", {"levelling": 0, "60": 0})
    r.setdefault("runs", 0)
    r.setdefault("waiting", [])
    r.setdefault("recent", [])
    return r


# WARPED BOSSES (the design's "echoes of world bosses, warped versions with a twist"; called Warped because the Curse
# of Echoes already has the name). From depth WARP_FROM a world boss behind a door can come warped: one twist, said
# plainly on the door and when the fight starts. The Unmapped's own originals are never warped.
WARP_FROM = 10
WARP_BASE, WARP_STEP, WARP_CAP = 0.15, 0.01, 0.45
WARP_FRAGMENTS = 1.5            # a warped boss's Fragments
WARP_GEAR = 0.05                # and a little more gear chance
#: id -> (name, plain text)
WARPS = {
    "doubled": ("Doubled", "A second one stands beside it at half health."),
    "hollowed": ("Hollowed", "It has half its health and deals 50% more damage."),
    "swollen": ("Swollen", "It has 50% more health and deals 10% less damage."),
    "mirrored": ("Mirrored", "Spells that hit it hurt the caster too."),
    "restless": ("Restless", "It heals 3% of its health at the end of each of its turns."),
    "quickened": ("Quickened", "It takes its turns faster."),
}
WARP_HEALTH = {"hollowed": 0.5, "swollen": 1.5}
WARP_DAMAGE = {"hollowed": 1.5, "swollen": 0.9}
# THE NEMESIS (design D): at each checkpoint depth, one of the doors leads to a boss you've already beaten on this run,
# back for more. It's tougher, carries a grudge (combat/encounters/unmapped.py) and pays double.
NEMESIS_HEALTH = 1.25
NEMESIS_DAMAGE = 1.15


CONVERGE_EVERY = 50
#: affixes that can converge: the ones the fight rule scales (combat/encounters/unmapped.py k()), and the two made at
#: the depth
CONVERGEABLE = {"blood_price", "bursting", "collector", "desperate_measures", "dread", "gravebound", "last_laugh",
                "mimicry", "overgrowth", "parasites", "predators_instinct", "reprisal", "sanguine_rot", "sea_pressure",
                "soulbound", "unending", "witness", "fortified", "tyrannical"}


def converge_pair(affixes, depth, rng=random):
    """The two affixes that converge at this depth, or [] (not a Convergence depth, or fewer than two can)."""
    if depth <= 0 or depth % CONVERGE_EVERY:
        return []
    pool = sorted(a for a in affixes if a in CONVERGEABLE)
    return rng.sample(pool, 2) if len(pool) >= 2 else []


# STANDING GROUPS (Kyle, 13 Dec 2026: "To prevent people from zooming to the boss... the boss gets bonus hp and power
# based on number of enemies left alive", "elites count for more"): the boss is this much stronger, in health and in
# damage, for each of its depth's own groups of enemies still standing when the fight starts. Groups from shrines and
# events, and the elite the Curse of the Unwelcome Guest brings, don't count; a group fought and run from still does.
STANDING_GROUP, STANDING_ELITE = 0.10, 0.15


# STRANGER ENEMIES DEEPER DOWN (the design: "corrupted, mixed-up mobs from other zones"): from STRANGE_FROM a pull
# can carry one creature from another place, more often the deeper you go
STRANGE_FROM, STRANGE_STEP, STRANGE_CAP = 25, 0.005, 0.5


def strange_chance(depth):
    if depth < STRANGE_FROM:
        return 0.0
    return min(STRANGE_CAP, 0.1 + STRANGE_STEP * (depth - STRANGE_FROM))


def warp_chance(depth):
    if depth < WARP_FROM:
        return 0.0
    return min(WARP_CAP, WARP_BASE + WARP_STEP * (depth - WARP_FROM))


def stats(state=None):
    """Lifetime counts for the Unmapped's achievements (world/achievements.py, "The Unmapped"). Sets are kept as
    sorted lists so they save as plain JSON."""
    r = records(state)
    st = r.setdefault("stats", {})
    for k in ("depths", "checkpoints", "chests", "mimics", "gilded", "fragments", "most_affixes", "most_curses",
              "merchants", "events", "warped", "nemeses"):
        st.setdefault(k, 0)
    for k in ("affixes", "curses", "event_kinds", "originals"):
        st.setdefault(k, [])
    return st


def _note(key, value, state=None):
    """Add value to a counted set in stats()."""
    st = stats(state)
    if value not in st[key]:
        st[key] = sorted(st[key] + [value])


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
        self.curses = []                # world/unmapped/curses.py: taken between depths, kept to the end
        self.curse_offer = None         # the curses on offer after this depth, or None
        self.taken_at = {}              # curse -> the depth it was taken at (Withering counts from there)
        self.blessings = []             # world/unmapped/blessings.py: found on this run
        self.frayed = None              # the blessing the Curse of Fraying has switched off this depth
        self.event = None               # {"id", "x", "y", "sx", "sy", "done"}: this depth's shrine or event
        self.events_seen = []
        self.extra_frag = 0.0           # the Green Spire's bonus
        self.extra_door = False         # the Runed Block's extra door
        self.skip_bank = False          # the Curse of the Unbanked, armed for the next checkpoint
        self.owed_gear = False          # the Curse of Inheritance: a guaranteed piece at the next checkpoint
        self.prev_boss_kit = None       # an ability the last boss had (Inheritance), and the last boss (Echoes)
        self.prev_boss = None
        self.beaten = []                # bosses beaten on this run, for the Nemesis
        self.converged = []             # this depth's Convergence pair, if it's a Convergence depth
        self.warp = None                # this depth's boss twist (WARPS), if any
        self.nemesis = False            # this depth's boss is a Nemesis
        self.party = None
        self.loadout = {}               # world/unmapped/loadout.py: {id: rank}, frozen when the run starts
        self.gilded = False             # this depth is behind a gilded door (Hidden Passage)
        self.merchants = 0              # Merchant's Whistle: merchants met so far this run
        self.wind_window = None         # Second Wind: the 5-depth stretch it was last used in

    # ------------------------------------------------------------------ doors
    def roll_doors(self, rng=random):
        from world.unmapped import clips as C, bosses as B
        n = rng.randint(*DOORS) + (1 if self.extra_door else 0)
        self.extra_door = False
        here = [self.clip["zone"]] if self.clip else []
        out = []
        for clip in C.pick(n, rng, avoid=here):
            boss = B.pick(rng, avoid=[d["boss"] for d in out] + ([self.boss] if self.boss else []), depth=self.depth + 1)
            if boss:
                out.append({"clip": clip, "boss": boss})
        # THE NEMESIS: at a checkpoint depth, one door leads back to a boss already beaten on this run
        beaten = [b for b in dict.fromkeys(getattr(self, "beaten", [])) if b != self.boss]
        if (self.depth + 1) % CHECKPOINT == 0 and beaten and out:
            out[rng.randrange(len(out))].update(boss=rng.choice(beaten), nemesis=True)
        # WARPED: a world boss behind a door can come with a twist
        from world.unmapped.bosses import candidates as _cands
        originals = {n for n, _h, o in _cands() if o}
        for d in out:
            if d["boss"] not in originals and rng.random() < warp_chance(self.depth + 1):
                d["warp"] = rng.choice(sorted(WARPS))
        # HIDDEN PASSAGE: now and then, one more door, gilded
        if self.lval("hidden_passage") and rng.random() < self.lval("hidden_passage") / 100:
            extra = C.pick(1, rng, avoid=here + [d["clip"]["zone"] for d in out])
            boss = B.pick(rng, avoid=[d["boss"] for d in out], depth=self.depth + 1)
            if extra and boss:
                out.append({"clip": extra[0], "boss": boss, "gilded": True})
        # what's behind each door is decided now, so Pathfinder's Knot can show it truthfully
        for d in out:
            d["plan"] = self._plan(d, rng)
        # THE DEEPER, THE WEIRDER (world/unmapped/weird.py): what's strange about each depth, decided here too
        from world.unmapped import weird as W
        for d in out:
            d["weird"] = W.plan(d["clip"], self.depth + 1, rng, pick=C.pick)
        # A SLOT OPENS behind these doors: each one offers a different affix for it
        from world.unmapped import affixes as A
        slot = A.slot_opening_at(self.track, self.depth + 1)
        if slot is not None and slot >= len(self.affixes):
            offers = A.roll(self.track, slot, self.affixes, rng, n=len(out))
            for door, aid in zip(out, offers):
                door["affix"] = aid
        self.doors = out
        return out

    def _plan(self, door, rng):
        """The depth behind a door, decided when the door appears: which pulls are elite, and its shrine or event."""
        from world.unmapped import events as E
        # 2 to 5 groups a depth, not always the clip's 3 or 4 (Kyle, 18 Dec 2026: "not every single unmapped zone
        # NEEDS 4 groups....randomize it...like 2-5 maybe")
        n = rng.randint(GROUPS_MIN, GROUPS_MAX)
        elites = [True] * n if door.get("gilded") else [rng.random() < elite_chance(self.depth + 1) for _ in range(n)]
        event = None
        if rng.random() < E.EVENT_CHANCE + self.lval("shrine_sense") / 100:
            event = E.pick(rng, avoid=self.events_seen[-4:])
        if (self.depth + 1) % CHECKPOINT == 0 and self.merchants < round(self.lval("merchants_whistle")):
            event = "merchant"
        return {"elites": elites, "event": event}

    # ------------------------------------------------------------------ a depth
    def enter(self, zm, door, rng=random):
        """Build the depth behind this door and walk the party into it."""
        from world.unmapped import clips as C
        from world.cave_spawns import SpawnPoint
        clip, boss = door["clip"], door["boss"]
        # THE MAP has its own seed, so a co-op group mate's game rebuilds this very depth from it (co-op/unmapped.py;
        # tools/qa_coop_unmapped_spec.py checks the two maps are the same)
        self.build_seed = rng.randrange(1 << 30)
        self.door_now = door
        tm = C.build(clip, zm, self.depth, weird=door.get("weird"), rng=random.Random(self.build_seed))
        if tm is None:
            return False
        clip = tm.clip_used            # a mirrored depth's start, pulls and arena are flipped with it
        # THE ARENA is 5 by 5 of open ground round (ax, ay): the gate stands on its middle row with its top against
        # whatever's behind, the boss two rows in front of it, and the chest beside the boss. The gate used to stand
        # three rows above the arena, and two clips in three have their arena near the top edge, so it was cut off.
        ax, ay = clip["arena"]
        self.way_on = C.add_gate(tm, ax, ay)
        ay = ay + 2
        level = self.level + (1 if "old_blood" in self.curses else 0)
        power = power_at(self.depth)
        trash = clip["trash"]
        if "strangers_face" in self.curses:
            # the pulls come from somewhere else in the world
            from world.unmapped import clips as _C
            other = _C.pick(1, rng, avoid=[clip["zone"]])
            if other:
                trash = other[0]["trash"]
        names, weights = zip(*trash.items())
        spawns = []
        plan_e = (door.get("plan") or {}).get("elites")
        want = len(plan_e) if plan_e else rng.randint(GROUPS_MIN, GROUPS_MAX)
        for idx, (px, py) in enumerate(_group_spots(tm, clip, want, rng)):
            elite = plan_e[idx] if plan_e and idx < len(plan_e) else rng.random() < elite_chance(self.depth)
            size = rng.choice((3, 3, 4))
            spots = [(px, py)] + [(px + dx, py + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1),
                                                                     (-1, -1), (1, -1), (-1, 1))
                                  if tm.is_walkable(px + dx, py + dy)]
            members = []
            for i, (mx, my) in enumerate(spots[:size]):
                members.append((mx, my, rng.choices(names, weights=weights, k=1)[0], level))
            # STRANGER DEEPER DOWN: a pull can carry a creature torn loose from somewhere else entirely
            if len(members) > 1 and rng.random() < strange_chance(self.depth):
                far = C.pick(1, rng, avoid=[clip["zone"]])
                if far and far[0].get("trash"):
                    fn, fw = zip(*far[0]["trash"].items())
                    mx_, my_, _n, lv = members[-1]
                    members[-1] = (mx_, my_, rng.choices(fn, weights=fw, k=1)[0], lv)
            sp = SpawnPoint(px, py, members[0][2], False, level, members)
            sp.unmapped = {"power": power, "elite": 0 if not elite else 1}
            spawns.append(sp)
        # never inside a wall (Kyle, 18 Dec 2026: "boss stuck in wall"): the nearest open ground to the arena's spot
        ax, ay = _open_near(tm, ax, ay)
        members = [(ax, ay, boss, level)]
        # CURSE OF ECHOES: the last boss stands beside this one at half health
        # (on whichever tile beside the boss is open: with a wall or a prop on the one tile it used to try, the curse did nothing)
        beside = [(ax + dx, ay + dy) for dx, dy in ((-1, 0), (1, 0), (0, 1), (0, -1), (-1, 1), (1, 1), (-1, -1), (1, -1),
                                                    (-2, 0), (2, 0), (0, 2), (0, -2)) if tm.is_walkable(ax + dx, ay + dy)]
        if "echoes" in self.curses and self.prev_boss and self.prev_boss != boss and beside:
            members.append((*beside.pop(0), self.prev_boss, level))
        # CURSE OF THE UNWELCOME GUEST: an elite from the pulls joins the boss
        if "unwelcome_guest" in self.curses and beside:
            east = (ax + 1, ay) if (ax + 1, ay) in beside else beside[0]
            members.append((*east, rng.choices(names, weights=weights, k=1)[0], level))
        bp = SpawnPoint(ax, ay, boss, True, level, members)
        self.warp, self.nemesis = door.get("warp"), bool(door.get("nemesis"))
        bp.unmapped = {"power": power, "elite": 0, "echo": self.prev_boss if "echoes" in self.curses else None,
                       "guest": "unwelcome_guest" in self.curses, "boss": boss, "warp": self.warp,
                       "nemesis": self.nemesis}
        self.groups = list(spawns)              # the depth's own groups of enemies, before the boss joins them
        spawns.append(bp)
        tm.unmapped_spawns = spawns
        self.chest = self._place_chest(tm, ax, ay, rng)
        self.gilded = bool(door.get("gilded"))
        plan = door.get("plan")
        self.event = self._place_event(tm, clip, rng, eid=(plan or {}).get("event") if plan else "roll")
        if self.event and self.event["id"] == "merchant":
            self.merchants += 1
        # CURSE OF FRAYING: one blessing found on this run is switched off for this depth
        self.frayed = rng.choice(self.blessings) if ("fraying" in self.curses and self.blessings) else None
        if self.frayed:
            from world.unmapped import blessings as _B
            _NOTICES.append(f"Curse of Fraying: {_B.name(self.frayed)} is switched off for this depth.")
        self._reset_cooldowns()
        # CONVERGENCE at depths 50, 100, 150 and on
        self.converged = converge_pair(self.affixes, self.depth, rng)
        if self.converged:
            from world.unmapped import affixes as _A
            a, b = (_A.name(x) for x in self.converged)
            _NOTICES.append(f"Convergence. On this depth {a} and {b} run together, and both hit 75% harder.")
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

    # ------------------------------------------------------------------ a depth shared with a co-op group
    #: what a group run's leader shares of their run with the group (coop/unmapped.py): what changes the fights and
    #: the depth, never what each player keeps for themselves (what they carry, their loadout, their records)
    SHARED = ("affixes", "curses", "taken_at", "blessings", "converged", "frayed", "warp", "nemesis", "gilded",
              "extra_frag", "boss", "prev_boss", "beaten", "cleared")

    def shared(self):
        return {k: (list(v) if isinstance(v, (list, tuple)) else dict(v) if isinstance(v, dict) else v)
                for k, v in ((k, getattr(self, k, None)) for k in self.SHARED)}

    def spec(self, zm):
        """The depth as a recipe a group mate's game builds it from: the door, the map's seed, every group of enemies
        (with how the depth dressed it), the chest and the event, and the run's shared state."""
        tm = (zm.zones.get(UNMAPPED_ZONE) or {}).get("tilemap") if zm is not None else None
        packs = []
        for sp in (getattr(tm, "unmapped_spawns", None) or []):
            packs.append({"m": [[int(x), int(y), str(n), lv] for (x, y, n, lv) in sp.members], "n": sp.creature_name,
                          "l": sp.level, "b": bool(sp.is_boss), "d": bool(sp.defeated),
                          "u": dict(getattr(sp, "unmapped", None) or {})})
        chest = dict(self.chest) if self.chest else None
        if chest is not None:
            chest.pop("look", None)
        return {"depth": self.depth, "track": self.track, "level": self.level, "seed": getattr(self, "build_seed", 0),
                "door": getattr(self, "door_now", None), "packs": packs, "chest": chest,
                "event": dict(self.event) if self.event else None, "shared": self.shared()}

    def take_shared(self, shared):
        """The leader's run state, as a group mate's run follows it. A curse arriving is taken the ordinary way, so
        what it does to banking (the Unbanked, Inheritance) is done to this player's own run too."""
        if not isinstance(shared, dict):
            return
        for cid in shared.get("curses") or []:
            if cid not in self.curses:
                self.take_curse(cid)
        for cid in [c for c in self.curses if c not in (shared.get("curses") or [])]:
            self.curses.remove(cid)
            self.taken_at.pop(cid, None)
            if cid == "unbanked":
                self.skip_bank = False
            if cid == "inheritance":
                self.owed_gear = False
        for k in self.SHARED:
            if k in ("curses", "cleared") or k not in shared:
                continue
            setattr(self, k, shared[k])

    def enter_spec(self, zm, spec):
        """Build the leader's depth from its recipe (spec above) and walk in: the same map, the same groups of enemies,
        the same chest and event. Nothing is rolled here."""
        from world.unmapped import clips as C
        from world.cave_spawns import SpawnPoint
        door = spec.get("door") or {}
        if not door.get("clip"):
            return False
        self.depth = int(spec.get("depth") or self.depth)
        tm = C.build(door["clip"], zm, self.depth, weird=door.get("weird"), rng=random.Random(int(spec.get("seed") or 0)))
        if tm is None:
            return False
        clip = tm.clip_used
        ax, ay = clip["arena"]
        self.way_on = C.add_gate(tm, ax, ay)
        spawns = []
        for d in spec.get("packs") or []:
            members = [(int(m[0]), int(m[1]), str(m[2]), m[3]) for m in d.get("m") or []]
            if not members:
                continue
            sp = SpawnPoint(members[0][0], members[0][1], str(d.get("n") or members[0][2]), bool(d.get("b")),
                            d.get("l"), members)
            sp.defeated = bool(d.get("d"))
            sp.unmapped = dict(d.get("u") or {})
            spawns.append(sp)
        self.groups = [sp for sp in spawns if not sp.is_boss]
        tm.unmapped_spawns = spawns
        self.chest = dict(spec["chest"]) if spec.get("chest") else None
        if self.chest and not self.chest.get("opened"):
            tm.add_landmark(CHEST_ART, self.chest["x"], self.chest["y"], 1, 1, solid=True)
        self.event = dict(spec["event"]) if spec.get("event") else None
        if self.event:
            from world.unmapped import events as E
            ev = self.event
            tm.add_landmark(E.EVENTS[ev["id"]]["art"], ev["x"], ev["y"], ev["w"], ev["h"], solid=False)
            for i in range(ev["w"]):
                tm.collision_layer[ev["sy"] - 1][ev["x"] + i] = "landmark"
        self.take_shared(spec.get("shared"))
        self.clip, self.cleared, self.doors = clip, False, []
        self.door_now, self.build_seed = door, int(spec.get("seed") or 0)
        self._reset_cooldowns()
        zm.zones[UNMAPPED_ZONE] = {"tilemap": tm}
        zm.cave_names.add(UNMAPPED_ZONE)
        sx, sy = clip["start"]
        self.moving = True
        try:
            zm.transition_to_zone(UNMAPPED_ZONE, sx, sy, via_portal=False)
        finally:
            self.moving = False
        return True

    def standing(self):
        """(groups still standing, elite groups among them, the boss's bonus as a fraction)."""
        left = [sp for sp in getattr(self, "groups", []) if not sp.defeated and sp.members]
        elites = sum(1 for sp in left if (getattr(sp, "unmapped", None) or {}).get("elite"))
        bonus = STANDING_ELITE * elites + STANDING_GROUP * (len(left) - elites)
        return len(left), elites, round(bonus, 4)

    def _reset_cooldowns(self):
        """Every cooldown, recruits' included, comes back at the start of each depth (the design, section 5)."""
        party = self.party
        members = list(getattr(party, "members", []) or []) if party is not None else ([self.hero] if self.hero
                                                                                       else [])
        for m in members:
            book = getattr(m, "ability_book", None)
            for ab in (getattr(book, "abilities", {}) or {}).values():
                ab.turns_remaining = 0
                ab._cooldown_seconds = 0.0

    def _place_event(self, tm, clip, rng, eid="roll"):
        """About two depths in five, a shrine or event partway along the walk to the boss. `eid`: what the door's
        plan says (None for nothing), or "roll" to roll here."""
        from world.unmapped import events as E
        from world.town.town_map import footprint
        if eid == "roll":
            if rng.random() >= E.EVENT_CHANCE + self.lval("shrine_sense") / 100:
                return None
            eid = E.pick(rng, avoid=self.events_seen[-4:])
        if eid is None:
            return None
        art = E.EVENTS[eid]["art"]
        w, h = footprint(art, E.ART_HEIGHT)
        sx0, sy0 = clip["start"]
        ax, ay = clip["arena"]
        taken = {(p[0], p[1]) for p in clip["pulls"]}
        # try spots from the middle of the walk outward
        for t in (0.5, 0.4, 0.6, 0.3, 0.7, 0.45, 0.55):
            cx, cy = int(sx0 + (ax - sx0) * t), int(sy0 + (ay - sy0) * t)
            for r in range(0, 6):
                for dx in range(-r, r + 1):
                    for dy in (-r, r) if r else (0,):
                        x, y = cx + dx, cy + dy
                        left, top = x - w // 2, y - h + 1
                        foot = [(left + i, y) for i in range(w)]
                        if top < 0 or left < 0 or left + w > tm.width or y + 1 >= tm.height:
                            continue
                        if not all(tm.is_walkable(a, b) for a, b in foot) or not tm.is_walkable(x, y + 1):
                            continue
                        if any(abs(a - px) + abs(b - py) < 3 for a, b in foot for px, py in taken):
                            continue
                        tm.add_landmark(art, left, top, w, h, solid=False)
                        for a, b in foot:
                            tm.collision_layer[b][a] = "landmark"
                        self.events_seen.append(eid)
                        return {"id": eid, "x": left, "y": top, "w": w, "h": h, "sx": x, "sy": y + 1,
                                "done": False}
        return None

    def event_spot(self):
        return None if not self.event or self.event["done"] else (self.event["sx"], self.event["sy"])

    # ------------------------------------------------------------------ shrines and events
    def resolve_event(self, choice, rng=random):
        """Do what the chosen option says. Returns (lines to show, monsters for a fight or None)."""
        from world.unmapped import blessings as B, curses as K
        ev = self.event
        if not ev or ev["done"] or choice == "leave":
            return [], None
        self.effects = []       # what it did to the party and the run's finds, for a co-op group run to pass on
        self.effects_on = True
        try:
            return self._resolve_event(choice, rng)
        finally:
            self.effects_on = False

    def _resolve_event(self, choice, rng=random):
        from world.unmapped import blessings as B, curses as K
        ev = self.event
        eid = ev["id"]
        st = stats()
        st["merchants" if eid == "merchant" else "events"] += 1
        if eid != "merchant":
            _note("event_kinds", eid)
        lines, fight = [], None

        def bless(bid=None):
            bid = bid or B.pick(self.blessings, rng)
            if bid and bid not in self.blessings:
                self.blessings.append(bid)
                lines.append(f"You gain {B.name(bid)}: {B.text(bid)}")
            elif not bid:
                lines.append("You already carry every blessing there is.")

        def curse():
            got = K.offer(self.curses, rng, n=1)
            if got:
                self.take_curse(got[0])
                lines.append(f"You take the {K.name(got[0])}: {K.text(got[0])}")

        def pay(n):
            if self.carried["fragments"] < n:
                return False
            self.carried["fragments"] -= n
            return True

        if eid == "black_well" and choice == "throw":
            if not pay(20):
                return ["You aren't carrying 20 Charted Fragments."], None
            bless()
        elif eid == "black_well" and choice == "drink":
            if rng.random() < 0.5:
                self._heal_party(1.0)
                lines.append("The water is cold and sweet. Your party is fully healed.")
                bless()
            else:
                self._hurt_party(0.20)
                lines.append("The water is cold and wrong. Each of you loses 20% of your health.")
                curse()
        elif eid == "moon_well" and choice == "drink":
            self._heal_party(1.0, mana=True)
            lines.append("Your party is fully healed and its mana restored.")
        elif eid == "moon_well" and choice == "flask":
            bless("quiet_mending")
        elif eid == "echo_wagon" and choice == "buy":
            if not pay(25):
                return ["You aren't carrying 25 Charted Fragments."], None
            bless()
        elif eid == "echo_wagon" and choice == "sell":
            got = self.add_fragments(self._generous(30))
            lines.append(f"You take {got} Charted Fragments.")
            curse()
        elif eid == "skull_totem" and choice == "bleed":
            self._hurt_party(0.15)
            lines.append("Each of you loses 15% of your health.")
            bless("borrowed_edge")
        elif eid == "skull_totem" and choice == "smash":
            fight = self._event_fight(rng, pays=2)
            lines.append("The totem comes down, and its keepers come for you.")
        elif eid == "green_cauldron" and choice == "ladle":
            roll = rng.randrange(4)
            if roll == 0:
                bless()
            elif roll == 1:
                self._heal_party(1.0, mana=True)
                lines.append("It burns going down, then it doesn't. Your party is fully healed.")
            elif roll == 2:
                lines.append("It tastes like rust and regret.")
                curse()
            else:
                lines.append("It tastes like pennies. Nothing else happens.")
        elif eid == "antlered_altar" and choice == "pray":
            if self.curses:
                gone = self.curses.pop()
                self.taken_at.pop(gone, None)
                if gone == "unbanked":
                    self.skip_bank = False
                if gone == "inheritance":
                    self.owed_gear = False
                lines.append(f"The {K.name(gone)} is lifted.")
            else:
                bless()
        elif eid == "hungry_brazier" and choice == "feed":
            if not self.carried["items"]:
                return ["You aren't carrying any gear you haven't banked."], None
            if not self.affixes:
                return ["This run has no affixes for it to take."], None
            item = self.carried["items"].pop(rng.randrange(len(self.carried["items"])))
            from world.unmapped import affixes as A
            gone = self.affixes.pop(rng.randrange(len(self.affixes)))
            lines.append(f"The fire takes {item.name}, and {A.name(gone)} is gone for the rest of the run.")
        elif eid == "green_spire" and choice == "touch":
            from world.unmapped import affixes as A
            slot = min(len(self.affixes) + 1, len(A.SLOTS.get(self.track, A.SLOTS["60"])) - 1)
            got = A.roll(self.track, slot, self.affixes, rng)
            if got:
                self.affixes.append(got[0])
                lines.append(f"A new affix holds from here on: {A.name(got[0])}. {A.text(got[0])}")
            self.extra_frag += 0.25
            lines.append("The run pays 25% more Charted Fragments.")
        elif eid == "grinning_idol" and choice == "reach":
            if rng.random() < 0.6:
                got = self.add_fragments(self._generous(rng.randint(10, 20)))
                lines.append(f"You pull out {got} Charted Fragments.")
            else:
                who = self._random_member(rng)
                if who is not None:
                    who.current_health = min(who.current_health, max(1, _full(who) // 2))
                    lines.append(f"It bites. {who.name} drops to half health.")
        elif eid == "runed_block" and choice == "strike":
            self.extra_door = True
            lines.append("The runes flare. The next set of doors has one more door.")
        elif eid == "travellers_pot" and choice == "eat":
            self._heal_party(1.0)
            lines.append("It's good stew. Your party is fully healed.")
        elif eid == "travellers_pot" and choice == "rummage":
            got = self.add_fragments(self._generous(rng.randint(8, 15)))
            lines.append(f"You find {got} Charted Fragments.")
            if rng.random() < 1 / 3:
                fight = self._event_fight(rng)
                lines.append("Its owner wants it back.")
        elif eid == "merchant" and choice == "blessing":
            if not pay(30):
                return ["You aren't carrying 30 Charted Fragments."], None
            bless()
        elif eid == "merchant" and choice == "patch":
            if not pay(15):
                return ["You aren't carrying 15 Charted Fragments."], None
            self._heal_party(1.0, mana=True)
            lines.append("Your party is fully healed and its mana restored.")
        elif eid == "merchant" and choice == "sell":
            if not self.carried["items"]:
                return ["You aren't carrying any gear you haven't banked."], None
            item = self.carried["items"].pop(rng.randrange(len(self.carried["items"])))
            got = self.add_fragments(40)
            lines.append(f"She takes {item.name} and pays you {got} Charted Fragments.")
        elif eid == "painted_totem" and choice == "offer":
            if not pay(10):
                return ["You aren't carrying 10 Charted Fragments."], None
            bless("running_start")
        else:
            return [], None
        ev["done"] = True
        return lines, fight

    def _generous(self, n):
        return int(round(n * (1 + self.lval("generous_shrines") / 100)))

    def _members(self):
        party = self.party
        if party is not None:
            return [m for m in getattr(party, "members", []) or [] if m is not None]
        return [self.hero] if self.hero is not None else []

    def _random_member(self, rng):
        live = [m for m in self._members() if m.current_health > 0]
        return rng.choice(live) if live else None

    def _fx(self, *what):
        if getattr(self, "effects_on", False):
            self.effects.append(list(what))

    def apply_effects(self, effects):
        """A co-op group leader's event, done to this player's own party and finds: the same heals and hurts, and
        the same Charted Fragments found (each player finds their own)."""
        for e in effects or []:
            try:
                kind = e[0]
                if kind == "heal":
                    self._heal_party(float(e[1]), mana=bool(e[2]))
                elif kind == "hurt":
                    self._hurt_party(float(e[1]))
                elif kind == "frag" and int(e[1]) > 0:
                    self.add_fragments(int(e[1]))
            except (IndexError, TypeError, ValueError):
                continue

    def _heal_party(self, frac, mana=False):
        self._fx("heal", frac, mana)
        for m in self._members():
            if m.current_health > 0:
                m.current_health = min(_full(m), m.current_health + int(_full(m) * frac))
                if mana and getattr(m, "mana", 0):
                    m.current_mana = m.mana

    def _hurt_party(self, frac):
        self._fx("hurt", frac)
        for m in self._members():
            if m.current_health > 0:
                m.current_health = max(1, m.current_health - int(_full(m) * frac))

    def _event_fight(self, rng, pays=1):
        """An elite pull from this depth's own creatures, for an event that turns into a fight."""
        try:
            from world.creature_manager import CreatureManager  # noqa: F401
            names, weights = zip(*self.clip["trash"].items())
            cm = _CM()
            out = []
            for _ in range(rng.choice((2, 3))):
                m = cm.spawn_creature(rng.choices(names, weights=weights, k=1)[0], self.level)
                if m is None:
                    continue
                dress(m, {"power": power_at(self.depth), "elite": 1})
                m._unmapped_event = True
                m._unmapped_pays = pays
                from world.difficulty import apply_health
                apply_health(m)
                out.append(m)
            return out or None
        except Exception:                   # noqa: BLE001
            return None

    # ------------------------------------------------------------------ curses
    def take_curse(self, cid):
        from world.unmapped import affixes as A
        if cid in self.curses:
            return
        self.curses.append(cid)
        self.taken_at[cid] = self.depth
        _note("curses", cid)
        if cid == "unbanked":
            self.skip_bank = True
        if cid == "inheritance":
            self.owed_gear = True
        if cid == "twin_affix":
            slots = A.SLOTS.get(self.track, A.SLOTS["60"])
            slot = len(self.affixes)
            if slot < len(slots):
                got = A.roll(self.track, min(slot + 1, len(slots) - 1), self.affixes)
                if got:
                    self.affixes.append(got[0])
                    _NOTICES.append(f"A new affix holds from here on: {A.name(got[0])}. {A.text(got[0])}")

    def health_cut(self):
        """How much maximum health the curses take, as a fraction."""
        from world.unmapped import curses as K
        cut = K.THIN_AIR if "thin_air" in self.curses else 0.0
        if "withering" in self.curses:
            cut += min(K.WITHERING_CAP, K.WITHERING_STEP * max(0, self.depth - self.taken_at.get("withering",
                                                                                               self.depth)))
        return cut

    def lv(self, bid):
        """A loadout blessing's rank on this run, or 0."""
        return int(self.loadout.get(bid, 0) or 0)

    def lval(self, bid):
        """A loadout blessing's value on this run (its number at its rank), or 0."""
        r = self.lv(bid)
        if not r:
            return 0.0
        from world.unmapped import loadout as L
        return L.value(bid, r)

    def blessing_on(self, bid):
        return bid in self.blessings and bid != self.frayed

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
        stats()["chests"] += 1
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
        nose = 1 + self.lval("treasure_nose") / 100
        frag = (CHEST_FRAGMENTS + self.depth // 10) * times
        if self.track == "levelling":
            frag = (frag + 1) // 2
        frag = self.add_fragments(int(round(frag * nose)))
        from world.town.economy import GOODS
        g = rng.choice([k for k in GOODS if k.startswith("town_")] or ["town_timber"])
        n = self.add_goods(g, int(round(rng.randint(2, 4) * times * nose)))
        lines = [f"Inside: {frag} Charted Fragments and {n} {_good_name(g)}."]
        chance = (GILDED_CHEST_GEAR if self.gilded else CHEST_GEAR) + self.gear_bonus()
        for _ in range(times):
            if rng.random() < chance:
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
        st = stats(state)
        st["depths"] += 1
        st["most_affixes"] = max(st["most_affixes"], len(self.affixes))
        st["most_curses"] = max(st["most_curses"], len(self.curses))
        st["gilded"] += 1 if self.gilded else 0
        for a in self.affixes:
            _note("affixes", a, state)
        said = []
        if self.depth > r["best"].get(self.track, 0):
            r["best"][self.track] = self.depth
            said.append(f"That's the deepest you've been on this track: depth {self.depth}.")
            from world.unmapped import voices as _V
            _V.on_deepest(self.party)
        if self.depth % CHECKPOINT == 0:
            if self.skip_bank:
                self.skip_bank = False
                said.append("Curse of the Unbanked: this checkpoint doesn't bank. The next one will.")
            else:
                if self.owed_gear:
                    self.owed_gear = False
                    item = _gear_plain(self, random)
                    if item is not None:
                        self.add_item(item)
                        said.append(f"Curse of Inheritance pays out: {item.name}.")
                said += self.bank(state)
        said += self._depth_exp()
        self._depth_bond()
        try:                                       # five depths against the clock (world/speedruns.py)
            from world import speedruns as _speed
            said += _speed.on_unmapped_depth(self)
        except Exception as exc:                   # noqa: BLE001
            print(f"speed runs: {exc}")
        from world.unmapped import curses as K
        self.curse_offer = K.offer(self.curses) if K.offer_due(self.depth, CHECKPOINT) else None
        return said

    def _depth_bond(self):
        """A cleared depth is an outing for the recruits with you; Campfire Stories adds to it."""
        if self.party is None:
            return
        try:
            from world.bond_manager import get_bond_manager
            bm = get_bond_manager()
            here = bm._in(self.party)
            extra = self.lval("campfire_stories") / 100
            for b in here:
                bm._trust(b, DEPTH_TRUST * (1 + extra))
        except Exception:                   # noqa: BLE001
            pass

    def _depth_exp(self):
        """A cleared depth pays exp to a party still levelling."""
        party = self.party
        if party is None or self.level >= 60 or not self.clip:
            return []
        try:
            from config import KILL_EXP_MULTIPLIER
            from world.xp_rate import current as xp_rate
            name = next(iter(self.clip["trash"]))
            m = _CM().spawn_creature(name, self.level)
            kill = m.get_exp_reward() * KILL_EXP_MULTIPLIER * xp_rate() if m is not None else 0
            from world.world_buff import times as this_week
            n = int(depth_exp(self.level, kill) * this_week("unmapped"))
            if n <= 0:
                return []
            party.award_experience(n)
            return [f"Depth {self.depth} cleared: {n} experience."]
        except Exception:                   # noqa: BLE001
            return []

    # ------------------------------------------------------------------ loot
    def add_item(self, item):
        self.carried["items"].append(item)

    def add_fragments(self, n):
        """Charted Fragments found, with what curses, blessings and the Green Spire add. Returns how many."""
        from world.unmapped import blessings as B, curses as K
        mult = 1.0 + K.fragment_bonus(self.curses) * (1 + self.lval("curse_eater") / 100) + self.extra_frag
        if self.blessing_on("lucky_find"):
            mult += B.LUCKY_FIND
        mult += self.lval("surveyors_satchel") / 100
        if self.gilded:
            mult *= GILDED_FRAGMENTS
        self._fx("frag", int(n))
        got = int(round(int(n) * mult))
        self.carried["fragments"] += got
        return got

    def gear_bonus(self):
        from world.unmapped import blessings as B, curses as K
        return (K.gear_bonus(self.curses) * (1 + self.lval("curse_eater") / 100)
                + (B.KEEN_EYE if self.blessing_on("keen_eye") else 0.0) + self.lval("lucky_pin") / 100
                + (WARP_GEAR if getattr(self, "warp", None) else 0.0))

    def add_goods(self, good, n):
        n = int(round(int(n) * (1 + self.lval("scavengers_eye") / 100)))
        self.carried["goods"][good] = self.carried["goods"].get(good, 0) + n
        return n

    def carried_count(self):
        return len(self.carried["items"]) + (1 if self.carried["fragments"] else 0) + len(self.carried["goods"])

    def bank(self, state=None):
        """Everything carried goes home: bags first, then your cellar, then the gate holds it."""
        from world.town.state import own_town as get_town      # always your own town (a friend's is only ever looked at)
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
        st = stats(t)
        st["fragments"] += int(frag)
        st["checkpoints"] += 1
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
        reached = self.depth if self.cleared else self.depth - 1
        who = self._who()
        entry = {"track": self.track, "from": self.start_depth, "reached": reached, "why": why, "run": r["runs"],
                 "with": [n for _rid, n in who]}
        r["recent"] = (list(r.get("recent", [])) + [entry])[-10:]
        # THE WALL OF RUNS (ui/unmapped_panel.WallPanel): the deepest runs on each track, and each settler's deepest
        # run with you
        deep = [e for e in r.setdefault("deepest", []) if e.get("track") != self.track] + \
            sorted([e for e in r["deepest"] if e.get("track") == self.track] + [entry],
                   key=lambda e: -int(e.get("reached", 0)))[:5]
        r["deepest"] = deep
        best_with = r.setdefault("with", {})
        for rid, name in who:
            old = best_with.get(rid) or {}
            if reached > int(old.get("reached", 0)):
                best_with[rid] = {"name": name, "reached": reached, "track": self.track}
        if why == "left":
            line = "You step back through the gate into your town."
        else:
            line = "The Unmapped lets go of you, and you wake at your town's waystone."
        saved = self._use_seal(state) if lost and why != "cleared" else None
        if saved:
            line += (f" Your Waymaker's Seal crumbles, and {saved} comes through with you. The gate is holding it for "
                     f"you. Everything else you were carrying since the last checkpoint stayed behind.")
        elif lost:
            line += " Everything you were carrying since the last checkpoint stayed behind."
        _NOTICES.append(line)
        self._settlers_charm(state)
        _RUN = None

    def _who(self):
        """[(recruit id, name)] for the recruits on this run."""
        party = self.party
        out = []
        for m in (list(getattr(party, "members", []) or []) if party is not None else []):
            rid = getattr(m, "recruit_id", None)
            if rid:
                out.append((rid, getattr(m, "name", rid)))
        return out

    def _use_seal(self, state=None):
        """THE WAYMAKER'S SEAL (world/unmapped/curios.py): the best piece you were carrying is saved, once."""
        items = list(self.carried["items"])
        if not items:
            return None
        from world.unmapped import curios as CU
        if not CU.use_seal(state):
            return None
        best = max(items, key=lambda it: (getattr(it, "item_level", 0) or 0,
                                          {"epic": 3, "rare": 2}.get(getattr(it, "rarity", ""), 1)))
        self.carried["items"].remove(best)
        r = records(state)
        r["waiting"].append(best.to_dict() if hasattr(best, "to_dict") else best)
        return getattr(best, "name", "a piece of gear")

    def _settlers_charm(self, state=None):
        """SETTLER'S CHARM: settlers who came on the run are happier for a few market days."""
        pts = int(round(self.lval("settlers_charm")))
        if not pts:
            return
        try:
            from world.town.state import own_town as get_town      # always your own town (a friend's is only ever looked at)
            from world.town.settlers import home_of
            from world.town.works import now as _now
            t = state or get_town()
            until = int(float(_now()) // 24) + CHARM_DAYS
            lifts = t.__dict__.setdefault("mood_lifts", {})
            for m in self._members():
                rid = getattr(m, "recruit_id", None)
                if rid and home_of(rid, t) is not None:
                    lifts[rid] = {"points": pts, "until": until}
        except Exception:                   # noqa: BLE001
            pass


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


def start(zm, hero, depth=1, rng=random, state=None, affixes=None, party=None, loadout=None):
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
    run.party = party
    from world.unmapped import loadout as _L
    run.loadout = dict(loadout) if loadout is not None else _L.ranks_for_run(state)
    _RUN = run
    doors = run.roll_doors(rng)
    if not doors or not run.enter(zm, doors[0], rng):
        _RUN = None
        return None
    from world.unmapped import voices as _V
    _V.on_start(party, records(state), rng)
    return run


def start_follow(zm, hero, spec, party=None, state=None, loadout=None):
    """Go into a co-op group leader's run (coop/unmapped.py): this player's own run, on the leader's track, built from
    the leader's depth. What's carried, banked, recorded and paid for clearing a depth is this player's own; their own
    loadout blessings cover their own characters."""
    from world.unmapped import clips as _C
    _C.ZM = zm
    global _RUN
    level = int(getattr(hero, "level", 1) or 1)
    run = Run(str(spec.get("track") or track_for(level)), int(spec.get("depth") or 1), level, hero)
    run.party = party
    from world.unmapped import loadout as _L
    run.loadout = dict(loadout) if loadout is not None else _L.ranks_for_run(state)
    run.following = True
    _RUN = run
    if not run.enter_spec(zm, spec):
        _RUN = None
        return None
    return run


def go_follow(zm, spec):
    """The leader went through a door: the next depth, built from their recipe."""
    run = _RUN
    if run is None:
        return False
    run.level = _hero_level(run.level)
    return run.enter_spec(zm, spec)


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
    # an Echo (Curse of Echoes) and the Unwelcome Guest ride on the boss's spawn
    if info.get("echo") and monster.name == info["echo"] and not getattr(monster, "_unmapped_echo_done", False):
        monster._unmapped_echo = True
        monster._unmapped_echo_done = True
    if info.get("guest") and not getattr(monster, "is_boss", False) and not getattr(monster, "_unmapped_echo", False):
        monster.unmapped_elite = True
        monster._unmapped = p * ELITE_POWER
        p = monster._unmapped
    # Inheritance: the boss takes one ability from the boss before it
    if getattr(monster, "is_boss", False) and _RUN is not None and "inheritance" in _RUN.curses \
            and _RUN.prev_boss_kit is not None and monster.name == _RUN.boss \
            and not getattr(monster, "_inherited", False):
        import copy
        monster.abilities = list(monster.abilities) + [copy.copy(_RUN.prev_boss_kit)]
        monster._inherited = _RUN.prev_boss_kit.name
    big = getattr(monster, "is_boss", False) or getattr(monster, "unmapped_elite", False)
    hp, dmg = 1.0, 1.0
    if ("tyrannical" in on and big) or ("fortified" in on and not big):
        hp, dmg = HARDER_HEALTH, HARDER_DAMAGE
        conv = set(getattr(_RUN, "converged", None) or []) if _RUN is not None else set()
        if ("tyrannical" in conv and big) or ("fortified" in conv and not big):
            from combat.encounters.unmapped import CONVERGE
            hp, dmg = 1 + (hp - 1) * CONVERGE, 1 + (dmg - 1) * CONVERGE
    if getattr(monster, "_unmapped_echo", False):
        hp *= ECHO_HEALTH
    # WARPED and the NEMESIS ride on the depth's own boss (a Doubled boss's second self comes at half health)
    if getattr(monster, "is_boss", False) and info.get("boss") == monster.name \
            and not getattr(monster, "_unmapped_echo", False):
        w = info.get("warp")
        if w:
            monster._warp = w
        hp *= WARP_HEALTH.get(w, 1.0)
        dmg *= WARP_DAMAGE.get(w, 1.0)
        if info.get("nemesis") and not getattr(monster, "_warp_copy", False):
            monster._nemesis = True
            hp *= NEMESIS_HEALTH
            dmg *= NEMESIS_DAMAGE
        # STANDING GROUPS: stronger for each of the depth's groups of enemies still standing
        if _RUN is not None and not getattr(monster, "_warp_copy", False):
            n, elites, bonus = _RUN.standing()
            if bonus > 0:
                hp *= 1 + bonus
                dmg *= 1 + bonus
                monster._um_standing = (n, elites, bonus)
    if hp != 1.0 or dmg != 1.0:
        monster._unmapped_health = hp
        monster._unmapped_damage = dmg
    return monster


def ORIGINALS():
    """The Unmapped's own originals, by creature name (world/unmapped/bosses.py)."""
    try:
        from world.unmapped.bosses import candidates
        return {n for n, _h, o in candidates() if o}
    except Exception:                       # noqa: BLE001
        return set()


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
        stats()["mimics"] += 1
        lines += run._chest_loot(rng, times=2)
        for _ in range(2):
            lines += _kill_loot(enemy, engine, run, "elite", rng)
        return lines
    if getattr(enemy, "_unmapped_pays", 1) > 1:
        lines += _kill_loot(enemy, engine, run, kind, rng)          # the Skull Totem's keepers pay double
    if kind == "boss" and getattr(enemy, "name", None) in ORIGINALS():
        _note("originals", enemy.name)
    if kind == "boss" and getattr(enemy, "name", None) == run.boss and not getattr(enemy, "_warp_copy", False):
        if enemy.name not in run.beaten:
            run.beaten.append(enemy.name)
        st = stats()
        if getattr(enemy, "_warp", None):
            st["warped"] = st.get("warped", 0) + 1
            run.add_fragments(int(FRAGMENTS["boss"] * (WARP_FRAGMENTS - 1)) + 1)
        if getattr(enemy, "_nemesis", False):
            st["nemeses"] = st.get("nemeses", 0) + 1
            lines += _kill_loot(enemy, engine, run, "boss", rng)       # a Nemesis pays double
            lines.append(f"The Nemesis falls. {enemy.name} won't be back this run.")
            if enemy.name in run.beaten:
                run.beaten.remove(enemy.name)
    if kind == "boss" and getattr(enemy, "name", None) == run.boss:
        # remembered for Echoes and Inheritance
        run.prev_boss = enemy.name
        kit = [a for a in (getattr(enemy, "abilities", None) or [])[1:] if getattr(a, "kind", "") != "summon"]
        run.prev_boss_kit = rng.choice(kit) if kit else None
        if "echoes" in run.curses:
            lines += _kill_loot(enemy, engine, run, kind, rng)      # Echoes: bosses roll their loot twice
    if getattr(enemy, "_unmapped_echo", False):
        return lines                                                 # an echo pays nothing of its own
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
    if gear:
        gear += run.gear_bonus()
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


def _full(c):
    v = getattr(c, "max_health", None)
    return v if v is not None else (getattr(c, "health", 1) or 1)


_CM_ONE = None


def _CM():
    global _CM_ONE
    if _CM_ONE is None:
        from world.creature_manager import CreatureManager
        _CM_ONE = CreatureManager()
    return _CM_ONE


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
    """A piece of gear from the game itself (world/unmapped/gear.py): a real item, rebuilt at the depth's item level
    on the level-60 track, near the party's level while levelling. The generator's random roll is only a fallback for
    a level the world's own items don't reach."""
    from world.unmapped import gear as _G
    lg = engine.loot_generator
    cls = lg._roll_target_class(engine.player.char_class)
    if run.track == "60":
        rarity = "epic" if rng.random() < EPIC_AT_60 else "rare"
        it = _G.pick(cls, ilvl_at(run.depth), rarity, rng=rng)
        if it is not None:
            return it
        it = lg.generate_item_for_class(cls, ilvl_at(run.depth), rarity=rarity, player_level=60)
        if it is not None and (getattr(it, "required_level", 0) or 0) > 60:
            it.required_level = 60
        return it
    rarity = "epic" if rng.random() < EPIC_WHILE_LEVELLING else "rare"
    it = _G.pick(cls, run.level, rarity, levelling=True, rng=rng)
    if it is not None:
        return it
    return lg.generate_item_for_class(cls, run.level, rarity=rarity, player_level=run.level)


# ---------------------------------------------------------------------- the gate in town and the way on
def way_on_npc(zone):
    run = _RUN
    if run is None or zone != UNMAPPED_ZONE or run.way_on is None:
        return []
    x, y = run.way_on
    out = [{"npc_id": "unmapped_way_on", "name": "The Gate", "zone": UNMAPPED_ZONE, "x": x, "y": y,
            "greeting": "The gate stands open onto somewhere else.", "unmapped_way": True, "invisible": True}]
    ev = run.event_spot()
    if ev:
        out.append({"npc_id": "unmapped_event", "name": "Something", "zone": UNMAPPED_ZONE, "x": ev[0], "y": ev[1],
                    "greeting": "Something here.", "unmapped_event": True, "invisible": True})
    spot = run.chest_spot()
    if spot and not run.chest["opened"]:
        out.append({"npc_id": "unmapped_chest", "name": "A Chest", "zone": UNMAPPED_ZONE, "x": spot[0],
                    "y": spot[1], "greeting": "A chest.", "unmapped_chest": True, "invisible": True})
    return out
