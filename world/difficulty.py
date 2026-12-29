"""Global monster difficulty: one table, three kinds of place (data/balance/monster_difficulty.json).

Kyle, 14 Nov 2026: "I want Dungeons to NEED a group of 5 and open world should still have danger to
it.....not tank and spanking Everything mindlessly."

WHY ONE TABLE AND NOT 1,200 KITS. Measured with tools/sim_difficulty.py the same evening: a geared
player lost about a fifth of their health to a same-level creature in every band from 10 to 54,
and a party of three beat most dungeon bosses with nobody dying. That is not one creature tuned
wrong, it is the whole curve sitting low, so it is corrected where the curve is applied rather
than in every kit, and it can be turned back by editing three pairs of numbers.

  open   anything met in the open world
  cave   trash in a cave or dungeon (cave_spawns tags it)
  boss   a boss of a real five-player dungeon (world/zone_classification.DUNGEONS)
  field_boss  every other boss: the named one at the back of a small cave. Kyle, 14 Nov, after a friend at level 17 met Tidelord Gharesh in the Echo Isles grotto
         with 5,700 health: "it shouldn't be that high." Then: "keep Dungeons around 3x health and
         3x damage... He did it with 2 people. So why the fuck not." Both kinds are 3x/3x today;
         they are separate keys so they can be split again.
  tuned_boss  a boss whose kit was already tuned by hand against the sim (the Tempest Isle
         dungeons and the Royal Hive), named in the table's "tuned_bosses" list
  hidden_layer / skull_zone  every monster, trash and boss alike, in a hidden level under a dungeon
         or a hidden open-world map (world/hidden_zones.py). These rows also carry
         loot_ilvl_bonus: what they drop sits that many item levels above them.

  rare        a named creature in the open world, not in a cave (Kyle, 19 Nov 2026: "split the rares from boss and
         tune the difficulty", "rares should be around 75-90% win rate"). Its own row, with by_level steps, tuned with
         tools/sim_campaign.py's rare census. It replaced the early_rare damper, which softened field bosses outside
         caves under 45 but left them on the dungeon-boss 3x row.

  low_level  not a kind: a multiplier on top of whichever row applies, for every creature under
         level 10 (Kyle, 16 Nov 2026: 20% less damage, 15% less health).

Damage is a multiplier on what the monster deals (Monster.damage_output_multiplier); health is
applied once, when the creature is made.
"""
import json
from functools import lru_cache
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "balance" / "monster_difficulty.json"


@lru_cache(maxsize=1)
def table():
    try:
        return json.loads(_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


@lru_cache(maxsize=1)
def _tuned():
    return frozenset(table().get("tuned_bosses") or ())


@lru_cache(maxsize=1)
def dungeon_bosses():
    """The bosses that appear in a real dungeon's encounter table (data/creatures/encounters.json)."""
    from world.zone_classification import DUNGEONS
    root = Path(__file__).resolve().parent.parent / "data" / "creatures"
    try:
        enc = json.loads((root / "encounters.json").read_text(encoding="utf-8"))
        cre = json.loads((root / "creatures.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return frozenset()
    cre = cre.get("creatures", cre)
    found = {}

    def walk(node, key):
        if isinstance(node, dict):
            if isinstance(node.get("creatures"), dict):
                found.setdefault(node.get("name") or key, set()).update(node["creatures"])
            for k, v in node.items():
                walk(v, k)
    walk(enc, None)
    wanted = set(DUNGEONS)
    return frozenset(c for zone, names in found.items() if zone in wanted
                     for c in names if (cre.get(c) or {}).get("is_boss"))


def kind_of(monster):
    # THE UNMAPPED (world/unmapped/run.py): a creature pulled out of its place is a dungeon's trash or boss there,
    # whatever it is at home
    if getattr(monster, "_unmapped", None) is not None:
        return "boss" if getattr(monster, "is_boss", False) else "cave"
    from world.hidden_zones import creature_kinds
    hidden = creature_kinds().get(getattr(monster, "name", None))
    if hidden:
        return hidden
    if getattr(monster, "is_boss", False):
        name = getattr(monster, "name", None)
        if name in _tuned():
            return "tuned_boss"
        if name in dungeon_bosses():
            return "boss"
        # AN OPEN-WORLD RARE is its own kind (Kyle, 19 Nov 2026: "split the rares from boss and tune the difficulty",
        # "rares should be around 75-90% win rate... Some rares would fucking clap you so hard.... but most were
        # soloable"). The same creature standing in a cave is still a field boss.
        return "field_boss" if getattr(monster, "location_type", None) == "cave" else "rare"
    return "cave" if getattr(monster, "location_type", None) == "cave" else "open"


_TUNES = None


def creature_tune(name, what):
    """A creature's own hand-fitted factor from creatures.json ("tune"), 1.0 for any creature without one."""
    global _TUNES
    if _TUNES is None:
        try:
            data = json.loads((_PATH.parent.parent / "creatures" / "creatures.json").read_text(encoding="utf-8"))
            _TUNES = {n: d["tune"] for n, d in (data.get("creatures") or {}).items() if d.get("tune")}
            # a raid's ordinary creatures share a scale on top of their own (data/raids/scale.json, tools/fit_raids.py)
            raids = json.loads((_PATH.parent.parent / "raids" / "scale.json").read_text(encoding="utf-8"))
            for n, d in (data.get("creatures") or {}).items():
                t = (raids.get("trash") or {}).get(d.get("raid"))
                if t and not d.get("is_boss") and n not in raids["bosses"]:
                    _TUNES[n] = {k: v * t.get(k, 1.0) for k, v in d["tune"].items()}
        except (OSError, ValueError):
            _TUNES = {}
    return float((_TUNES.get(name) or {}).get(what, 1.0))


_BOSS_DAMAGE = None
BOSS_DAMAGE_KINDS = ("boss", "tuned_boss", "field_boss", "rare")


def boss_damage(name):
    """A boss's own damage factor, putting its average action on the healing formula's reference
    (data/balance/boss_damage.json, tools/calibrate_boss_damage.py; Kyle 16 Nov 2026: "Yes that's fine to drop
    bosses a bit to account for it"). 1.0 for a boss it hasn't measured, or with FRONTIER_BOSS_DAMAGE=off."""
    global _BOSS_DAMAGE
    if _BOSS_DAMAGE is None:
        import os
        if os.environ.get("FRONTIER_BOSS_DAMAGE", "").lower() == "off":
            _BOSS_DAMAGE = {}
        else:
            try:
                _BOSS_DAMAGE = json.loads((_PATH.parent / "boss_damage.json").read_text(encoding="utf-8")).get(
                    "bosses") or {}
            except (OSError, ValueError):
                _BOSS_DAMAGE = {}
    return float(_BOSS_DAMAGE.get(name, 1.0))


@lru_cache(maxsize=1)
def _dungeon_names():
    from world.zone_classification import DUNGEONS
    return frozenset(DUNGEONS)


def in_normal_dungeon(monster):
    """A monster standing in a five-player dungeon (not a hidden place). Dungeon spawns carry the dungeon as their
    spawn_zone (world/cave_spawns.py); a dungeon boss counts by name too."""
    from world.hidden_zones import creature_kinds
    name = getattr(monster, "name", None)
    if name in creature_kinds():
        return False
    if getattr(monster, "spawn_zone", None) in _dungeon_names():
        return True
    return bool(getattr(monster, "is_boss", False)) and name in dungeon_bosses()


def _ramp_at(points, level):
    """Piecewise-linear over [[level, value], ...]; flat outside the ends."""
    pts = sorted((float(p[0]), float(p[1])) for p in points or [])
    if not pts:
        return 1.0
    if level <= pts[0][0]:
        return pts[0][1]
    for (l0, v0), (l1, v1) in zip(pts, pts[1:]):
        if level <= l1:
            return v0 + (v1 - v0) * (level - l0) / max(1e-9, l1 - l0)
    return pts[-1][1]


def dungeon_ramp(monster, what):
    """The normal-dungeon ramp's factor for this monster: monster_difficulty.json dungeon_ramp -> boss or trash ->
    health or damage, a list of [level, factor] points."""
    import os
    if os.environ.get("FRONTIER_DUNGEON_RAMP", "").lower() == "off":
        return 1.0      # tools/calibrate_boss_damage.py measures under this, or it would fit the ramp back out
    row = table().get("dungeon_ramp") or {}
    part = row.get("boss" if getattr(monster, "is_boss", False) else "trash") or {}
    return _ramp_at(part.get(what), getattr(monster, "level", 1) or 1)


_HEROIC_NORM = None


def heroic_norm(name, what):
    """A heroic boss's own health or damage factor, pulling every dungeon's heroic bosses onto the same footing
    (data/balance/heroic_bosses.json, tools/calibrate_heroic_bosses.py). 1.0 for a boss it hasn't measured, or with
    FRONTIER_HEROIC_NORM=off (which the calibrator measures under)."""
    global _HEROIC_NORM
    if _HEROIC_NORM is None:
        import os
        if os.environ.get("FRONTIER_HEROIC_NORM", "").lower() == "off":
            _HEROIC_NORM = {}
        else:
            try:
                _HEROIC_NORM = json.loads((_PATH.parent / "heroic_bosses.json").read_text(encoding="utf-8")).get(
                    "bosses") or {}
            except (OSError, ValueError):
                _HEROIC_NORM = {}
    return float((_HEROIC_NORM.get(name) or {}).get(what, 1.0))


_RARE_TUNE = None


def rare_tune(name):
    """An open-world rare's own damage factor, on top of the rare row and its boss_damage factor
    (data/balance/rare_tune.json, tools/tune_rares.py). Kyle, 19 Nov 2026: "rares should be around 75-90% win rate...
    Some rares would fucking clap you so hard.... but most were soloable"; 20 Nov: "Fix that next", the census's rares
    that one class couldn't beat. Fitted per rare against a Protection Warrior, a Holy Priest and a Fire Mage at the
    rare's level, so no class is hard-countered and none walks through it. 1.0 for an unfitted rare, or with
    FRONTIER_RARE_TUNE=off (what the tool measures under)."""
    global _RARE_TUNE
    if _RARE_TUNE is None:
        import os
        if os.environ.get("FRONTIER_RARE_TUNE", "").lower() == "off":
            _RARE_TUNE = {}
        else:
            try:
                _RARE_TUNE = json.loads((_PATH.parent / "rare_tune.json").read_text(encoding="utf-8")).get(
                    "rares") or {}
            except (OSError, ValueError):
                _RARE_TUNE = {}
    return float(_RARE_TUNE.get(name, 1.0))


def _curve(points, level):
    """[[level, value], ...] read straight between its points, flat past either end."""
    pts = sorted((float(a), float(b)) for a, b in points)
    if level <= pts[0][0]:
        return pts[0][1]
    for (l0, v0), (l1, v1) in zip(pts, pts[1:]):
        if level <= l1:
            return v0 + (v1 - v0) * (level - l0) / (l1 - l0)
    return pts[-1][1]


def factor(monster, what):
    f = float((table().get(kind_of(monster)) or {}).get(what, 1.0))
    # a depth of the Unmapped: 1% stronger a depth, more for an elite (world/unmapped/run.dress)
    f *= float(getattr(monster, "_unmapped", None) or 1.0)
    f *= float(getattr(monster, f"_unmapped_{what}", None) or 1.0)       # Fortified, Tyrannical
    f *= float(getattr(monster, f"_fight_{what}", None) or 1.0)          # a scripted fight's own fit (world/quest_fights.py)
    if what == "damage" and kind_of(monster) == "rare":
        f *= rare_tune(getattr(monster, "name", None))
    # Hidden places keep their own rows (qa_hidden_zones holds them to it): they are brutal on purpose, so only the
    # dungeon and field bosses come onto the healing formula's reference.
    if what == "damage" and getattr(monster, "is_boss", False) and kind_of(monster) in BOSS_DAMAGE_KINDS:
        f *= boss_damage(getattr(monster, "name", None))
    # THE FIRST TEN LEVELS (Kyle, 16 Nov 2026: "tone down the difficulty before lvl 10 by about 20% overall.
    # Any enemies below lvl 10 should deal 20% less damage and have 15% less HP"): on top of the row above,
    # whatever kind of creature it is.
    # A HEROIC (world/heroic.py, Kyle 18 Nov 2026: "Level 60 elites"): every monster in a heroic run is level 60, and
    # elite on top of whatever row it already has.
    # THE NORMAL DUNGEON RAMP (29 Nov 2026, Kyle: "a bit of a steady ramp in normals too. Lvl 60 Dungeons should
    # still be a bit of a challenge, less than heroic but not a loot bag"): a normal dungeon's monsters get harder as
    # its level climbs, on top of their row (dungeon_ramp below; tools/sim_endgame.py --content normal,normal_trash).
    if not getattr(monster, "_heroic", False) and in_normal_dungeon(monster):
        f *= dungeon_ramp(monster, what)
    # THUNVALD (28 Dec 2026; tools/fit_expansion.py): its dungeons pay item level 76 to 85, so whoever's in there is wearing nearly that. On top of the
    # normal or the heroic row, by what the dungeon pays. Its mythics are on the key ladder instead, like everybody's
    if getattr(monster, "_mythic", None) is None:
        f *= expansion(getattr(monster, "spawn_zone", None), getattr(monster, "_heroic", False), getattr(monster, "is_boss", False), what, getattr(monster, "name", None))
    # TIMEWALKING (world/timewalking.py): the dungeon's own level, a little harder for a full kit at the old numbers
    if getattr(monster, "_timewalk", False):
        from world.timewalking import monster_factor
        f *= monster_factor(monster, what)
    # HEROIC BOSSES (29 Nov 2026) have their own sub-row ("boss") and a per-boss normaliser (heroic_norm below): a
    # heroic Ragefire boss lifted to 60 hit half as hard as a native level-60 one, so one multiplier made the low
    # dungeons' heroics pushovers and the high ones walls (tools/sim_endgame.py).
    if getattr(monster, "_heroic", False):
        row = table().get("heroic") or {}
        if getattr(monster, "is_boss", False):
            f *= float((row.get("boss") or row).get(what, 1.0)) * heroic_norm(getattr(monster, "name", None), what)
        else:
            f *= float(row.get(what, 1.0))
        # THE HIDDEN PLACES' HEROICS (Kyle, 4 Dec 2026: "Level 60, elite, on top" of their own hidden rows): one more
        # factor per kind of place, so a skull zone's heroic sits a step above a dungeon's (68) and a frontier's
        # above that (69) instead of wherever their old rows land at level 60 (tools/sim in docs/heroic_design.md)
        hk = (table().get("heroic_hidden") or {}).get(kind_of(monster))
        if hk:
            f *= float(hk.get(what, 1.0))
        # A DUNGEON BEHIND A PRESTIGE (Kyle, 26 Dec 2026: "tuned to a higher level than the farshore"): its heroic. Its mythic is a +1
        # instead (world/mythic.key_level), so that a +1 is the same thing in every dungeon
        from world.heroic import prestige_of
        times = prestige_of(getattr(monster, "spawn_zone", None))
        if times and getattr(monster, "_mythic", None) is None:
            row = (table().get("prestige") or {}).get(str(times)) or {}
            f *= float((row.get("boss" if getattr(monster, "is_boss", False) else "trash") or {}).get(what, 1.0))
        # MYTHIC (world/mythic.py): stronger again, and stronger still under Tyrannical or Fortified
        if getattr(monster, "_mythic", None) is not None:
            from world.mythic import factor as _mythic
            f *= _mythic(monster, what)
    # THE 10-25 BAND (Kyle, 26 Nov 2026: "the 10-25 band can be boosted 1.75x hp and 1.75x damage. Party of 5 stomps
    # it"): every creature in it, on top of its row, easing back to 1x between to_level and fade_to.
    # THE CURVE BY LEVEL (Kyle, 14 Dec 2026: "Difficulty should slowly ramp"): the gentle first levels and the 10-25 band
    # as one curve read between its points, so no single level doubles a creature (the two rows below met at a cliff
    # between 9 and 10). When it's there, it replaces them.
    curve = (table().get("level_curve") or {}).get(what)
    if curve:
        f *= _curve(curve, getattr(monster, "level", 1) or 1)
    band = {} if curve else (table().get("level_band") or {})
    if what in band:
        lv = getattr(monster, "level", 1) or 1
        lo, hi = int(band.get("from_level", 10)), int(band.get("to_level", 25))
        fade = int(band.get("fade_to", hi))
        full = float(band[what])
        if lo <= lv <= hi:
            f *= full
        elif hi < lv < fade:
            f *= full + (1.0 - full) * (lv - hi) / float(fade - hi)
    low = {} if curve else (table().get("low_level") or {})
    if (getattr(monster, "level", 99) or 99) < int(low.get("below_level", 0)):
        f *= float(low.get(what, 1.0))
    # A WHOLE ZONE TUNED (Kyle, 23 Nov 2026: "Deathknell is overtuned, drop whole zone damage by 15% and HP by 10%"):
    # the table's "zones" rows, on top of everything above, for every creature that spawns in the zone or in one of
    # the caves its row "includes".
    f *= zone_factor(getattr(monster, "spawn_zone", None), what)
    # A ROW THAT CHANGES WITH LEVEL: "by_level" is [[level, health, damage], ...], read straight between its points
    # and flat past either end, on top of the row's own numbers (the rare row, tuned with tools/sim_campaign.py's
    # rare census so every level band lands in Kyle's 75-90%).
    steps = (table().get(kind_of(monster)) or {}).get("by_level")
    if steps:
        f *= _by_level(steps, getattr(monster, "level", 1) or 1, 1 if what == "health" else 2)
    # LATE DUNGEON BOSSES HIT HARDER (Kyle, 16 Nov 2026: "i can 2 man dungeons without any issues"; "Both, a little
    # each"). On top of the boss row, a dungeon boss's damage climbs from its from_level to full_level, so the big
    # dungeons near 60 need the group they're built for and the early ones stay as they were.
    late = table().get("endgame_boss") or {}
    if what in late and kind_of(monster) in (late.get("kinds") or ()) \
            and getattr(monster, "name", None) not in (late.get("except") or ()):
        lv = getattr(monster, "level", 1) or 1
        lo, hi = int(late.get("from_level", 30)), int(late.get("full_level", 50))
        k = min(1.0, max(0.0, (lv - lo) / max(1, hi - lo)))
        f *= 1.0 + (float(late[what]) - 1.0) * k
    # ONE CREATURE'S OWN FIT (Kyle, 30 Nov 2026, on Mulgore: "We won't use a flat multiplier... each mob will be hand
    # crafted"): creatures.json "tune" {"health", "damage"}, fitted per creature with tools/sim_mulgore.py.
    f *= creature_tune(getattr(monster, "name", None), what)
    # A HARDER RAID'S ORDINARY CREATURES (world/raid_tiers.py). Its bosses have rows of their own, read by combat/encounters/raid.py
    if getattr(monster, "_raid_tier", "normal") != "normal" and not getattr(monster, "is_boss", False) and not getattr(monster, "is_summoned", False):
        from world.raid_tiers import factor as _raid
        from world.raid import raid_of_zone
        f *= _raid(monster._raid_tier, what, trash=raid_of_zone(getattr(monster, "spawn_zone", None)) or True)
    # THE PLAYER'S OWN SETTING (world/player_difficulty.py; Kyle, 25 Nov 2026: "A way for my friend, or myself, to test
    # some things out"): last, on top of everything the game itself does, 1x unless they changed it in the Difficulty menu.
    from world.player_difficulty import multiplier as _player
    f *= _player(monster, what)
    return f


@lru_cache(maxsize=1)
def _zone_rows():
    out = {}
    for name, row in (table().get("zones") or {}).items():
        if name.startswith("_") or not isinstance(row, dict):
            continue
        for z in [name] + list(row.get("includes") or ()):
            out[z] = row
    return out


@lru_cache(maxsize=None)
def expansion(zone, heroic, boss, what, name=None):
    """The "expansion" row's multiplier for a creature in one of Thunvald's dungeons, by what its heroic pays; 1.0 everywhere else. A boss that came
    out a wall or a pushover beside the rest has numbers of its own in "bosses": "heroic" and "normal" are for its ordinary blows, and "hits_heroic" and
    "hits_normal" are for the set damage of its mechanics (combat/windup._worn)."""
    rows = table().get("expansion") or {}
    if not zone or not rows:
        return 1.0
    from world.heroic import HEROIC_PAYS
    from world.zone_classification import run_name
    row = (rows.get(str(HEROIC_PAYS.get(run_name(zone)))) or {}).get("heroic" if heroic else "normal") or {}
    own = ((rows.get("bosses") or {}).get(name) or {}) if boss and row and what in ("damage", "hits") else {}
    key = ("hits_" if what == "hits" else "") + ("heroic" if heroic else "normal")
    return float((row.get("boss" if boss else "trash") or {}).get(what, 1.0)) * float(own.get(key, 1.0))


def zone_factor(zone, what):
    """The "zones" row's multiplier for a creature that spawned in this zone (or one of its caves), 1.0 elsewhere."""
    if not zone:
        return 1.0
    rows = _zone_rows()
    if zone not in rows and ":" in str(zone):         # a dungeon's second floor
        from world.zone_classification import run_name
        zone = run_name(zone)
    return float((rows.get(zone) or {}).get(what, 1.0))


def _by_level(steps, level, col):
    pts = sorted(steps)
    if level <= pts[0][0]:
        return float(pts[0][col])
    for a, b in zip(pts, pts[1:]):
        if level <= b[0]:
            k = (level - a[0]) / max(1, b[0] - a[0])
            return float(a[col]) + (float(b[col]) - float(a[col])) * k
    return float(pts[-1][col])


def refresh_health(monster):
    """A creature that was made before the player changed their Difficulty setting (a cave pack already standing)
    takes the new health at the start of its fight, keeping how hurt it already was. Nothing happens if the
    factor hasn't changed, or for a creature apply_health never touched."""
    if getattr(monster, "_difficulty_kind", None) is None:
        return
    old = getattr(monster, "_difficulty_health", 1.0)
    new = factor(monster, "health")
    if abs(new - old) < 1e-9 or old <= 0:
        return
    frac = monster.current_health / max(1, monster.max_health)
    monster.max_health = max(1, int(monster.max_health / old * new))
    monster.current_health = max(1, int(round(monster.max_health * frac))) if monster.current_health > 0 else 0
    monster._difficulty_health = new


def apply_health(monster):
    """Scale a freshly made monster's health for where it stands. Idempotent per monster."""
    old = getattr(monster, "_difficulty_health", 1.0)
    new = factor(monster, "health")
    # Idempotent on the factor itself, not just the kind: a cave's own zone row (spawn_zone, set after the
    # creature is made) changes the factor without changing the kind.
    if getattr(monster, "_difficulty_kind", None) == kind_of(monster) and abs(new - old) < 1e-9:
        return
    monster.max_health = max(1, int(monster.max_health / old * new))
    monster.current_health = monster.max_health
    monster._difficulty_health = new
    monster._difficulty_kind = kind_of(monster)
    row = table().get(monster._difficulty_kind) or {}
    monster.loot_ilvl_bonus = int(row.get("loot_ilvl_bonus", 0))
    monster.loot_epic_chance = float(row.get("trash_epic_chance", 0.0))
