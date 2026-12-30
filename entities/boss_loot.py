"""
Fixed/curated boss loot tables - a boss listed here drops ONE item drawn
from its own hand-authored pool instead of combat/combat_engine.py's
normal generate_boss_loot() fully-procedural roll.

Kyle's ask (2026-09-06): design real loot for Sunken Grotto of the Deep's
three bosses (Old Ironshell, Captain Silas Blackwake, Ves'thalla the Shrinekeeper),
with specific stat combos per item ("crab will have int/sp shield, str/sp
boots, and tank trinket", etc). That's an entirely new capability, not a
tweak - previously EVERY boss in the game, dungeon or otherwise, only
ever dropped a fully-random item from generate_boss_loot(), with no way
to say "this exact boss drops this exact themed item." This module adds
that without touching the existing procedural path at all - a boss not
listed in BOSS_LOOT_TABLES (i.e. every boss except these three, for now)
falls through to generate_boss_loot() exactly as before. See
combat/combat_engine.py's post-victory loot roll for the actual call
site and fallback order.

Data lives in data/loot/*.json (currently just
sunken_grotto_boss_loot.json), one file per dungeon/zone so a future
dungeon's fixed loot doesn't turn this into one giant file. All files
matching data/loot/*.json are auto-loaded and merged by boss name at
import time.
"""
import json
import random
import uuid
from pathlib import Path

from entities.item import Item
from gear_icons import resolve_icon


_LOOT_DIR = Path(__file__).parent.parent / "data" / "loot"
_boss_loot_cache = None


def _load_boss_loot_tables():
    """Merge every data/loot/*.json file into one {boss_name: [item_def,
    ...]} dict, cached after first read. A boss name colliding across two
    files (shouldn't happen - each dungeon's bosses are unique) would
    have the later file win; not worth guarding against for a fixed,
    hand-authored data set this small."""
    global _boss_loot_cache
    if _boss_loot_cache is not None:
        return _boss_loot_cache

    tables = {}
    if _LOOT_DIR.exists():
        for path in sorted(_LOOT_DIR.glob("*.json")):
            # The named epics are keyed by bucket ("world", "dungeon", "final_bosses"), not by boss, and are
            # rolled by entities/epic_drops.py. Read as boss tables they made bosses called "world" and "dungeon".
            if path.name == "epic_drops.json":
                continue
            try:
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
            except (json.JSONDecodeError, OSError):
                continue
            for boss_name, item_defs in data.items():
                if boss_name.startswith("_"):  # "_notes" etc - not a boss
                    continue
                tables[boss_name] = item_defs
    _boss_loot_cache = tables
    return tables


def _item_from_def(item_def):
    """Build a real Item from one hand-authored JSON entry. Mirrors the
    id/icon conventions the procedural generator and starting-gear system
    both already use (entities/loot_generator.py, entities/
    starting_gear.py) so a fixed boss drop is indistinguishable in the UI
    from a procedural one - same item_id slug shape (never displayed),
    same icon-picking calls."""
    weapon_type = item_def.get("weapon_type")
    armor_type = item_def.get("armor_type")
    slug = weapon_type or armor_type or item_def["slot"]
    item_id = f"fixedboss_{slug}_{uuid.uuid4().hex[:6]}"

    # SEEDED ON THE ITEM'S NAME, not rolled. Kyle, 7 Nov: "hand crafted boss
    # items don't always link to the same gear icon. This should be fixed as
    # they're hand crafted. Right now I can have 1 unique shield with 3
    # icons."
    #
    # He is right and the comment above this function was the tell - it says
    # these use "the same icon-picking calls" as the procedural generator,
    # and that was exactly the bug. A procedural drop SHOULD roll its icon:
    # it is a random item and no two copies are the same object. A fixed boss
    # drop is one authored object with one name, so rolling meant the item
    # had no stable identity - kill the boss three times and Stormbreak Aegis
    # came back as three different shields.
    #
    # An explicit icon_id in the JSON wins over both, so a drop that wants a
    # specific picture can simply say so.
    icon_id = resolve_icon(
        slot=item_def["slot"], armor_type=armor_type, weapon_type=weapon_type,
        rarity=item_def.get("rarity"), seed=f"fixedboss:{item_def['name']}",
        explicit=item_def.get("icon_id"))

    from world.jewelcrafting import socket_authored
    out = socket_authored(Item(
        item_id=item_id,
        name=item_def["name"],
        slot=item_def["slot"],
        item_level=item_def["item_level"],
        rarity=item_def["rarity"],
        armor_type=armor_type,
        weapon_type=weapon_type,
        stat_template=item_def.get("stat_template"),
        primary_stats=dict(item_def.get("primary_stats") or {}),
        secondary_stats=dict(item_def.get("secondary_stats") or {}),      # null in a few authored rows
        armor_value=item_def.get("armor_value", 0),
        required_level=item_def.get("required_level", max(1, item_def["item_level"] - 2)),
        sell_price=item_def.get("sell_price", max(1, int(item_def["item_level"] * 1.7))),
        flavor_text=item_def.get("flavor_text", ""),
        weapon_damage_min=item_def.get("weapon_damage_min", 0),
        weapon_damage_max=item_def.get("weapon_damage_max", 0),
        attack_speed=item_def.get("attack_speed", 0.0),
        block_value=item_def.get("block_value", 0),
        icon_id=icon_id,
        # A trinket that does something (see Item.proc). Dropping this here would be the
        # project's oldest bug again: authored in the JSON, read by nothing.
        proc=item_def.get("proc"),
        # and an on-use (Item.use): the Frontier trinkets carry theirs in the item itself (4 Dec 2026)
        use=item_def.get("use"),
        set_id=item_def.get("set_id"),
    ))
    out.raid_tier = item_def.get("raid_tier")
    if out.raid_tier:
        from world.jewelcrafting import one_more
        one_more(out)
        from world.raid_tiers import grow_effects
        grow_effects(out)
    out.heroic = item_def.get("heroic") or False          # True, or "mythic" (world/mythic.py)
    return out


def has_fixed_boss_loot(boss_name):
    """True if this boss has a hand-authored drop pool - lets
    combat_engine check without paying for a full Item build just to
    decide which branch to take."""
    return boss_name in _load_boss_loot_tables()


def get_fixed_boss_loot(boss_name):
    """One randomly-chosen Item from boss_name's fixed drop pool, or None
    if this boss isn't in any data/loot/*.json table (caller falls back
    to the normal procedural generate_boss_loot() roll)."""
    tables = _load_boss_loot_tables()
    pool = tables.get(boss_name)
    if not pool:
        return None
    return _item_from_def(random.choice(pool))


#: Bosses that drop more than one item at once. Kyle, on the Return Voyage's
#: finale: "a double boss fight of BOTH bloodsail leaders at once (they can
#: drop 3 pieces of loot at once from a pool of 10)."
MULTI_DROP = {
    "Admiral Hedessa Crane": 3,
    # The Royal Hive's queen and her Consort, one fight (Kyle, 14 Nov: "another 2 for 1 boss
    # fight. Drops 3 pieces of loot").
    "Hive-Mother Ahn'thera": 3,
    # Jaedenar's 2-for-1: the Duskwhisper Sisters and Zeth'rak, their pact demon.
    "The Duskwhisper Sisters": 3,
    # The Scarlet Monastery's Cathedral: High Inquisitor Whitemane and Scarlet Commander Mograine, one fight.
    "High Inquisitor Whitemane": 3,
    # Scholomance's Barov Family Vault: Lord Alexei and Lady Illucia, one fight
    # (tools/build_plaguelands_dungeons_content.py).
    "Lord Alexei Barov": 3,
}
# THE SEA'S FIVE HEROIC-ONLY DUNGEONS (tools/sea_dungeons_data.py, 10 Dec 2026: "variety of loot for all classes/spec"):
# two of each boss's four, so a party of five sees ten pieces a dungeon.
try:
    import json as _json
    from pathlib import Path as _Path
    _SEA = _json.loads((_Path(__file__).resolve().parent.parent / "data/loot/sea_dungeons_boss_loot.json")
                       .read_text(encoding="utf-8"))
    MULTI_DROP.update({b: 2 for b in _SEA if not b.startswith("_")})
except (OSError, ValueError):
    pass
# THE CAVERNS' FIVE AND THE MYTHIC WINGS (tools/build_caverns_deeps.py, tools/build_mythic.py): two of four as well
for _f in ("caverns_deeps_boss_loot.json", "mythic_wings_boss_loot.json"):
    try:
        _MORE = _json.loads((_Path(__file__).resolve().parent.parent / "data/loot" / _f).read_text(encoding="utf-8"))
        MULTI_DROP.update({b: 2 for b in _MORE if not b.startswith("_") and b not in MULTI_DROP})
    except (OSError, ValueError):
        pass
# THE LEVIATHANS, raid level (tools/build_leviathan_raids.py; Kyle, 11 Dec 2026: "Make leviathan raid level perhaps"):
# three of their eleven a kill (Kyle, 11 Dec: "about 3 items at once from a pool of maybe 10-12"), epic at 75.
try:
    _LEV = _json.loads((_Path(__file__).resolve().parent.parent / "data/loot/sea_leviathan_loot.json")
                       .read_text(encoding="utf-8"))
    MULTI_DROP.update({b: 3 for b in _LEV if not b.startswith("_")})
except (OSError, ValueError):
    pass
# THE CAVERNS OF TIME'S SEVEN (tools/build_caverns_bosses.py, 24 Dec 2026): the same, three of eleven at 75
try:
    _CVB = _json.loads((_Path(__file__).resolve().parent.parent / "data/loot/caverns_boss_loot.json")
                       .read_text(encoding="utf-8"))
    MULTI_DROP.update({b: 3 for b in _CVB if not b.startswith("_")})
except (OSError, ValueError):
    pass

# THE NINE OF THUNVALD (tools/build_t2_hunts.py): tier 2's nine out in the open, three of nine at 86
try:
    _T2H = _json.loads((_Path(__file__).resolve().parent.parent / "data/loot/t2_hunts_loot.json").read_text(encoding="utf-8"))
    MULTI_DROP.update({b: 3 for b in _T2H if not b.startswith("_")})
except (OSError, ValueError):
    pass

#: Bosses whose loot IS another boss's loot. The Admiral and the
#: Fleet-Captain are one encounter standing in one cabin, so they share one
#: hoard: three items off her table, and nothing of his own. Without this he
#: would fall through to the procedural roll and add a fourth drop to a
#: fight Kyle specified as three.
SHARED_HOARD = {
    "Fleet-Captain Orin Dace": "Admiral Hedessa Crane",
    "Royal Consort Zhir'ak": "Hive-Mother Ahn'thera",
    "Zeth'rak the Pactbound": "The Duskwhisper Sisters",
    "Scarlet Commander Mograine": "High Inquisitor Whitemane",
    "Lady Illucia Barov": "Lord Alexei Barov",
}


# RAIDS (world/raid.py; Kyle, 13 Dec 2026: "3 items a boss"): every raid boss drops three from its pool of about twelve,
# except the last, which drops two and the raid's one T1 set token (world/set_tokens.py)
try:
    _RAIDS = _json.loads((_Path(__file__).resolve().parent.parent / "data/raids/raids.json").read_text(encoding="utf-8"))
    # Three items a kill (Kyle, 11 Dec 2026: "about 3 items a kill"). The raid's last boss drops two of its own and
    # the raid's one T1 token (Kyle, 13 Dec 2026: only the last boss of each T1 raid drops a token), every other
    # boss three of its own.
    for _r in (_RAIDS.get("raids") or {}).values():
        _bs = list(_r.get("bosses") or [])
        # a raid with several tokens (the Fallen Bluff) names who carries them
        _tok = _r.get("token_bosses") or _bs[-1:]
        MULTI_DROP.update({b: (2 if b in _tok else 3) for b in _bs})
except (OSError, ValueError):
    pass


def _hidden_multi_drop():
    """Bosses of the hidden zones drop more than one piece (world/hidden_zones.py, "multi_drop").
    Kyle, 14 Nov 2026: "I WANT to be rewarded for exploring." """
    from world.hidden_zones import registry
    out = {}
    for z in registry().values():
        for b in z.get("bosses") or []:
            out[b] = int(z.get("multi_drop", 1))
    return out


def _hidden_epic_chance():
    from world.hidden_zones import registry
    out = {}
    for z in registry().values():
        for b in z.get("bosses") or []:
            if "epic_chance" in z:
                out[b] = float(z["epic_chance"])
    return out


def shares_hoard(boss_name):
    """True if this boss's drops come from another boss's table, so the
    caller must not roll anything for him at all."""
    return boss_name in SHARED_HOARD


def get_fixed_boss_loot_all(boss_name, heroic_ilvl=None, raid_tier=None):
    """Every Item this boss drops, as a list - one for an ordinary boss,
    MULTI_DROP[boss_name] for one that drops several, and empty for a boss
    whose hoard belongs to somebody else.

    DISTINCT, via random.sample rather than three independent choices.
    Drawing three times with replacement from a pool of ten collides about
    28% of the time, and "dropped 3 pieces" that turns out to be two of the
    same belt reads as a bug rather than as luck. If the pool is smaller
    than the drop count the sample is capped at the pool size, because
    asking for more distinct items than exist should yield the whole pool
    rather than raise in the middle of a boss kill.
    """
    if shares_hoard(boss_name):
        return []
    pool = _load_boss_loot_tables().get(boss_name)
    if not pool:
        return []
    count = MULTI_DROP.get(boss_name) or _hidden_multi_drop().get(boss_name, 1)
    from world.raid import darkened
    count = min(count + (1 if darkened(boss_name) else 0), len(pool))       # the Fallen Bluff's last rise drops one more
    # A HIDDEN-ZONE BOSS'S EPIC IS A CHANCE, NOT A GIVEN. Kyle, 14 Nov 2026: "Boss can have epic drop
    # anywhere between 5% to 8% for now." The usual drops come from the rest of the pool; then the
    # epic is rolled for on its own and, if it hits, takes one of their places.
    chance = _hidden_epic_chance().get(boss_name)
    if chance is not None:
        plain = [d for d in pool if d.get("rarity") != "epic"]
        epics = [d for d in pool if d.get("rarity") == "epic"]
        picks = random.sample(plain, min(count, len(plain)))
        if epics and random.random() < chance:
            picks = picks[:max(0, count - 1)] + [random.choice(epics)]
        return [_item_from_def(_heroic(d, heroic_ilvl, raid_tier)) for d in picks]
    return [_item_from_def(_heroic(d, heroic_ilvl, raid_tier)) for d in random.sample(pool, count)]


def _heroic(item_def, heroic_ilvl, raid_tier=None):
    """In a heroic (world/heroic.py) a boss drops the same item, rebuilt at the heroic level."""
    if raid_tier and raid_tier != "normal":         # one of a raid's four difficulties (world/raid_tiers.py)
        from world.raid_tiers import tier_def
        return tier_def(item_def, raid_tier)
    if not heroic_ilvl:
        return item_def
    from world.mythic import LEVELS as _MYTHIC, mythic_def        # no heroic pays a mythic's level, so the number says which it was
    if heroic_ilvl in _MYTHIC:
        return mythic_def(item_def, heroic_ilvl)
    from world.heroic import heroic_def
    return heroic_def(item_def, heroic_ilvl)
