"""Heroic dungeons (docs/heroic_design.md).

Kyle, 18 Nov 2026: every dungeon gets a level-60 heroic. His answers:
  * you pick Normal or Heroic at the dungeon's door, at level 60;
  * each heroic once per market day;
  * level-60 elites, one heroic-only trick per boss, and now and then a heroic-only boss (stage 3);
  * the same loot as normal with better stats, item level 66 (the level-60 ladder: Revered rep 66, Exalted 68,
    T1 75 since 7 Dec 2026, Cairne above it), plus a heroic-only item per dungeon and badges for a vendor (stage 2);
  * rep past Revered, and a faction's tabard takes the kill rep (world/faction_manager.award_for_kill).
  * The two special kinds of place get their own, higher heroics: skull zones 68 and frontier zones 69 (Kyle: "skull
    zones and frontier zones can be 68 and 69 heroics...so different"). Not built yet; SPECIAL_ITEM_LEVEL holds the
    numbers so they're here when they are.

A heroic RUN starts at a dungeon's door and lasts until the party walks back out of the dungeons: the floors and
wings reached from inside are the same run. The run and the day's lockouts ride in the character's TravelManager.
"""
import copy

#: what every heroic monster is, whatever the dungeon's normal level
MONSTER_LEVEL = 60
#: the character level a heroic opens at
OPEN_LEVEL = 60
#: what heroic loot is: the normal drop, rebuilt at this level, worn at 60, on the item curve
ITEM_LEVEL = 66
WORN_AT = 60
#: Kyle, 18 Nov 2026: "Ensure vendor trash Is also appropriately improved in heroics as are chests drops."
#: A heroic's trash gear and side chests roll at this level (above a normal level-60 dungeon's 60-63), its boss
#: chests at ITEM_LEVEL, and its coin and vendor trash pay this much more than a normal level-60 kill.
TRASH_ITEM_LEVEL = 63
COIN_MULT = 1.5
#: the heroics of the two special kinds of place (Kyle, 18 Nov 2026; built 4 Dec 2026, see hidden_place below)
SPECIAL_ITEM_LEVEL = {"skull": 68, "frontier": 69}
#: HEROIC-ONLY DUNGEONS (Kyle, 9 Dec 2026, on the sea: "Two dungeons, heroic only" at "Item level 69, no set"; then 10
#: Dec 2026: "5 unique Dungeons each with 7+ bosses"). No Normal: the door starts the heroic run itself, at level 60.
#: Their bosses drop at this level and their trash three under, like the hidden places. A party that leaves and comes
#: back the same market day picks its run up again rather than being turned away.
HEROIC_ONLY = {"The Drowned Fleet": 69, "The Tide-Spire": 69, "The Coral Throne": 69, "The Black Chimneys": 69,
               "The Drowned Lantern": 69,
               # the Unwound Hours' five (Kyle, 23 Dec 2026: "Ilvl 69 Dungeons")
               "The Makers' Yard": 69, "The Hour That Stuck": 69, "The Hour That Stuck: Half Past": 69, "The Hour That Stuck: One Minute To": 69,
               "The Festival House": 69, "The Ninth Generation": 69, "The Old Drag": 69, "The Old Drag: The First Camp": 69,
               # the Hollow Below, under Desolace's Bone Fields: three layers, one dungeon (20 Dec 2026)
               "The Hollow Below: The Ancient Burial Grounds": 69, "The Hollow Below: The Hidden Depths": 69, "The Hollow Below: The Forgotten Sanctuary": 69}
#: ordinary dungeons (a Normal and a Heroic) whose heroic pays more than ITEM_LEVEL. Kyle, 22 Dec 2026, on Silithus:
#: "Heroic Ilvl 69 to match water zone"
HEROIC_PAYS = {"The Upturned Keel": 79, "The Hollow Reeve": 79, "The Tithe Barn": 79, "The Night Hall": 79, "The Ninth Mill": 79, "The Long Barrow": 79, "The Long Feast": 79, "The Rain-Wives' Hall": 81, "The Losers' Hall": 81, "Behind the Face": 81, "The Jar House": 81, "The Sunk Muster": 81, "The Long Store": 85, "The Drumhold": 85, "The Long Audience": 85, "Under the Dropped Stitch": 83, "The Last Hut": 83, "The Unlit": 83, "The Linkworks": 83, "The Barrow Dens": 69, "The Empty Glade": 69, "The Drowned Moon": 69, "The Drowned Moon: The Full": 69,       # Moonglade's three
               "Tin Tamat": 69, "The Hive's Throat": 69, "The Hive's Throat: The Hundred Mouths": 69}
#: A DUNGEON BEHIND A PRESTIGE (world/zone_gates.ZONE_MIN_PRESTIGE) has a heroic a step above the Far Shores', and it pays for it. Kyle, 26 Dec 2026:
#: "for heroics and mythics in P1 and P5 zones these will be tuned to a higher level than the farshore. No reason to have these as regular heroics".
#: {the prestige it opens at: the item level its bosses drop}; how hard it is, is data/balance/monster_difficulty.json's "prestige" row
PRESTIGE_PAYS = {1: 72, 5: 74}
#: a market day is 24 market hours (world/market/market.py's clock)
DAY_HOURS = 24.0


def _tm():
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


def is_heroic_dungeon(zone_name):
    """A real dungeon that has a heroic: every dungeon in world/zone_classification.DUNGEONS. The hidden places have
    their own heroics (hidden_place below), asked at their secret doors."""
    if not zone_name:
        return False
    from world.zone_classification import dungeon_name
    return dungeon_name(zone_name) is not None        # a display name, or the key combat uses


def day_of(clock):
    return int(float(clock or 0.0) // DAY_HOURS)


def market_clock(party=None):
    try:
        from world.market.market import market_of
        return market_of(party).clock
    except Exception:
        return 0.0


# ------------------------------------------------------------------------------- the hidden places' heroics
# Kyle, 4 Dec 2026: every one of the 39 hidden places gets a heroic, "Skull zones and hidden dungeon levels at 68,
# frontier zones at 69"; asked at the secret door the way a dungeon asks, once per market day; "Level 60, elite, on
# top" of the place's own hidden multipliers; and its normal drops rebuilt at 68 or 69, Frontier Marks from every boss,
# the top-tier materials, and one heroic-only epic per place from its last boss (tools/hidden_heroic_only.py).
# A hidden place is its own run: walking out of it ends that run (and a dungeon's heroic run you found it from picks
# up again when you step back into that dungeon).
def hidden_place(zone_name):
    """The hidden place's own name for a display name or a combat key, or None."""
    if not zone_name:
        return None
    from world.hidden_zones import registry
    reg = registry()
    if zone_name in reg:
        return zone_name
    from world.zone_classification import _key
    k = _key(zone_name)
    return next((n for n in reg if _key(n) == k), None)


def special_kind(zone_name):
    """"frontier" for a frontier zone, "skull" for any other hidden place (a skull zone or a hidden level), else None."""
    place = hidden_place(zone_name)
    if not place:
        return None
    from world.hidden_zones import kind
    return "frontier" if kind(place) == "frontier" else "skull"


def heroic_only(zone_name):
    """The heroic-only dungeon this zone is (a display name or a combat key), or None."""
    if not zone_name:
        return None
    if zone_name in HEROIC_ONLY:
        return zone_name
    from world.zone_classification import dungeon_name
    name = dungeon_name(zone_name)
    return name if name in HEROIC_ONLY else None


def prestige_of(zone_name):
    """How many prestiges the dungeon this is waits for (1 or 5), or 0. A display name or a combat key, and a wing counts as its dungeon."""
    from world.mythic import run_of_wing
    from world.zone_classification import dungeon_name
    from world.zone_gates import min_prestige
    n = min_prestige(zone_name) or min_prestige(dungeon_name(zone_name) or "") or min_prestige(run_of_wing(zone_name) or "")
    return max((k for k in PRESTIGE_PAYS if k <= n), default=0)


def item_level_for(zone_name):
    """What a heroic boss drops here: 66 in a dungeon, 68 in a skull zone or hidden level, 69 in a frontier zone, a
    heroic-only dungeon's own level, and 69 in Silithus's two."""
    only = heroic_only(zone_name)
    if only:
        return HEROIC_ONLY[only]
    if zone_name:
        from world.zone_classification import dungeon_name, run_name
        times = prestige_of(zone_name)
        if times:
            return PRESTIGE_PAYS[times]
        pays = HEROIC_PAYS.get(zone_name) or HEROIC_PAYS.get(dungeon_name(zone_name)) or HEROIC_PAYS.get(run_name(zone_name))
        if pays:
            return pays
    return SPECIAL_ITEM_LEVEL.get(special_kind(zone_name), ITEM_LEVEL)


def trash_item_level_for(zone_name):
    """A heroic's trash and side chests: three under its bosses (63 in a dungeon, 65 and 66 in the hidden places)."""
    return item_level_for(zone_name) - (ITEM_LEVEL - TRASH_ITEM_LEVEL)


def offers_choice(dest_zone, from_zone, leader):
    """True when walking from `from_zone` into `dest_zone` should ask Normal or Heroic, with a level-60 leader: into a
    dungeon from outside the dungeons, or through the door of any hidden place from anywhere else."""
    from world.zone_classification import is_dungeon
    if (getattr(leader, "level", 0) or 0) < OPEN_LEVEL:
        return False
    place = hidden_place(dest_zone)
    if place:
        return place != hidden_place(from_zone)
    if heroic_only(dest_zone):
        return False                    # no choice to make: walk_in_heroic_only starts it
    return is_heroic_dungeon(dest_zone) and not is_dungeon(from_zone or "")


def walks_in_heroic_only(dest_zone, from_zone, leader):
    """True when this door leads into a heroic-only dungeon from outside it, with a level-60 leader."""
    from world.zone_classification import is_dungeon
    if (getattr(leader, "level", 0) or 0) < OPEN_LEVEL:
        return False
    return bool(heroic_only(dest_zone)) and not is_dungeon(from_zone or "")


def walk_in_heroic_only(run, clock, tm=None):
    """The heroic-only door: start the run, or pick it back up if it was started today. -> (ok, message)."""
    tm = tm or _tm()
    if locked_today(run, clock, tm):
        tm.heroic_run = run
        return True, f"Heroic {run}: you pick up where you left off today."
    tm.heroic_locks[run] = day_of(clock)
    tm.heroic_run = run
    return True, (f"Heroic {run}: there's no other way in. Everything inside is level 60 and elite, and its bosses "
                  f"drop item level {item_level_for(run)}. Good luck.")


def locked_today(run, clock, tm=None):
    tm = tm or _tm()
    return tm.heroic_locks.get(run) == day_of(clock)


def start(run, clock, tm=None):
    """Begin a heroic run of `run` (the dungeon or hidden place entered). -> (ok, message). Locks it for the day."""
    tm = tm or _tm()
    if locked_today(run, clock, tm):
        return False, f"You've already run heroic {run} today. It opens again at the next market day."
    tm.heroic_locks[run] = day_of(clock)
    if not hidden_place(run):
        tm.mythic_run = None
    if hidden_place(run):
        # a dungeon's heroic run you found this place from waits for you to step back into it
        outer = tm.heroic_run if tm.heroic_run and not hidden_place(tm.heroic_run) else getattr(tm, "heroic_outer", None)
        tm.heroic_outer = outer
        tm.heroic_run = run
        return True, (f"Heroic {run}: everything inside is level 60 and elite, and its bosses drop item level "
                      f"{item_level_for(run)}. Good luck.")
    tm.heroic_run = run
    return True, f"Heroic {run}: everything inside is level 60 and elite. Good luck."


def hidden_run(tm=None):
    """The hidden place whose heroic run is in progress, or None."""
    try:
        run = getattr(tm or _tm(), "heroic_run", None)
    except Exception:                                   # noqa: BLE001
        return None
    return run if run and hidden_place(run) else None


def leave(tm=None):
    tm = tm or _tm()
    tm.heroic_run = None
    tm.heroic_outer = None
    tm.mythic_run = None


def enter_hidden_normally(tm=None):
    """The hidden place's door, answered Normal: a hidden heroic run in progress ends, a dungeon's waits outside."""
    tm = tm or _tm()
    if tm.heroic_run and hidden_place(tm.heroic_run):
        tm.heroic_run = getattr(tm, "heroic_outer", None)
        tm.heroic_outer = None


def on_zone_change(from_zone, to_zone, tm=None):
    """Called on every zone change (world/zone_manager.transition_to_zone). A dungeon's run ends walking out of the
    dungeons (a hidden place found inside one doesn't end it); a hidden place's run ends walking out of that place,
    and the dungeon's run it was found from picks up again in that dungeon. The day's lockouts stay."""
    from world.zone_classification import is_dungeon
    tm = tm or _tm()
    run = tm.heroic_run
    if not run:
        return
    if hidden_place(run):
        if hidden_place(to_zone) == run:
            return
        outer = getattr(tm, "heroic_outer", None)
        tm.heroic_run = outer if (outer and is_dungeon(to_zone or "") and not hidden_place(to_zone)) else None
        if tm.heroic_run is None:
            tm.heroic_outer = None
        return
    if not is_dungeon(to_zone or "") and not hidden_place(to_zone):
        tm.heroic_run = None


def active(zone_name=None):
    """True when the party is on a heroic run and standing where it counts: one of its dungeons for a dungeon's run
    (never a hidden place inside one), or the hidden place itself for a hidden place's run."""
    try:
        tm = _tm()
    except Exception:
        return False
    run = getattr(tm, "heroic_run", None)
    if not run:
        return False
    if zone_name is None:
        try:
            from world.zone_manager import LIVE
            zone_name = LIVE.current_zone.name
        except Exception:
            return False
    place = hidden_place(zone_name)
    if hidden_place(run):
        return place == run
    return place is None and is_heroic_dungeon(zone_name)


# ----------------------------------------------------------------------------------------------- materials
#: Kyle, 18 Nov 2026: the two lowest top-tier ores, woods and gems come from "Heroic bosses, chests and eventually the
#: lvl 60 zones" (entities/material_tiers.LEVEL60_TOP). (kind, weight, quantity range) for one find.
MATERIAL_FINDS = (("ore", 2, (2, 4)), ("wood", 2, (2, 4)), ("gem", 1, (1, 1)))
#: a heroic side chest holds one of these finds instead of gear this often
CHEST_MATERIAL_CHANCE = 0.4


def roll_materials(rng=None):
    """One find of the first top-tier ore, wood or gem: [(material_id, quantity)]."""
    import random as _r
    from entities.material_tiers import LEVEL60_TOP, HEROIC_TOP_WEIGHTS
    rng = rng or _r
    kind, _w, (lo, hi) = rng.choices(MATERIAL_FINDS, weights=[w for _k, w, _q in MATERIAL_FINDS], k=1)[0]
    mats = LEVEL60_TOP[kind]
    mid = rng.choices(mats, weights=list(HEROIC_TOP_WEIGHTS[:len(mats)]), k=1)[0]
    return [(mid, rng.randint(lo, hi))]


#: a heroic boss drops one of the Master epic patterns this often (tools/build_master_crafting.py, source "heroic")
PATTERN_CHANCE = 0.15


def roll_pattern(rng=None):
    """A Master epic pattern's recipe id for a heroic boss to drop, or None."""
    import random as _r
    rng = rng or _r
    if rng.random() >= PATTERN_CHANCE:
        return None
    from world.recipe_manager import all_recipes_by_source
    pool = sorted(all_recipes_by_source("heroic"))
    return rng.choice(pool) if pool else None


# ------------------------------------------------------------------------------------------- stage 2: marks
#: Kyle, 21 Nov 2026: "Yeah build stage 2". tools/build_heroic_rewards.py writes data/items/heroic_rewards.json: the
#: Frontier Mark every heroic boss drops, the Frontier Quartermasters' gear it buys, and each dungeon's heroic-only item.
_REWARDS = None


def rewards():
    global _REWARDS
    if _REWARDS is None:
        import json
        from pathlib import Path
        try:
            _REWARDS = json.loads((Path(__file__).resolve().parent.parent / "data/items/heroic_rewards.json")
                                  .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _REWARDS = {}
    return _REWARDS


#: marks from every heroic boss (Kyle, 4 Dec 2026: "make 1 heroic boss drop 5 marks as well. Since we need to gear 5+
#: people"): one a head for a full party, so the shelf's prices are what one person pays
MARKS_PER_BOSS = 5


def frontier_mark(count=1):
    """One Frontier Mark, as a material ready for Character.add_material, or None."""
    mid = rewards().get("mark")
    if not mid:
        return None
    from world.gathering_manager import get_gathering_node_manager
    mat = get_gathering_node_manager().make_material_instance(mid)
    if mat is not None:
        mat.quantity = count
    return mat


def roll_heroic_only(boss_name, rng=None):
    """The heroic-only item a dungeon's last boss drops on a heroic run, at its chance; else None."""
    import random as _r
    iid = (rewards().get("heroic_only") or {}).get(boss_name)
    if not iid or (rng or _r).random() >= float(rewards().get("heroic_only_chance", 0.2)):
        return None
    from world.vendor_stock import make_unique
    return make_unique(iid)


# ---------------------------------------------------------------------------------------------------------- loot
def _weapon_hit(level):
    """The generator's average weapon hit for an item level (entities/loot_generator: item_level * 1.1 + 6.4)."""
    return level * 1.1 + 6.4


def heroic_def(item_def, item_level=ITEM_LEVEL):
    """The heroic version of one authored drop: the same item, rebuilt at `item_level`, worn at 60, with its stat mix
    kept and its stats put on the item curve. Its weapon damage and armour grow with the level as the loot
    generator's do. Already at or above the level (a hidden boss's epic), it's left alone."""
    from entities.item_budget import fit_to_curve
    d = copy.deepcopy(item_def)
    old = d.get("item_level") or 1
    if old >= item_level:
        return d
    d["item_level"] = item_level
    d["required_level"] = WORN_AT
    if d.get("rarity") in (None, "common", "uncommon"):
        d["rarity"] = "rare"                 # heroic loot is blue at the least
    fit_to_curve(d, target=1.0)
    # weapon damage and armour grow as the generator's do, bending past 60 with the stats (item_budget.gear_level)
    from entities.item_budget import gear_level
    k = _weapon_hit(gear_level(item_level, d["rarity"])) / _weapon_hit(gear_level(old, item_def.get("rarity")))
    for key in ("weapon_damage_min", "weapon_damage_max"):
        if d.get(key):
            d[key] = max(1, int(round(d[key] * k)))
    if d.get("armor_value"):
        d["armor_value"] = max(1, int(round(d["armor_value"] * gear_level(item_level, d["rarity"])
                                            / gear_level(old, item_def.get("rarity")))))
    if d.get("sell_price"):
        d["sell_price"] = max(d["sell_price"], int(item_level * 1.7 * 30))
    d["heroic"] = True
    return d
