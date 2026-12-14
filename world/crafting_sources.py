"""What a player can ever hold: the one answer to "where does this material come from?".

Kyle, 12 Dec 2026: "fix crafting properly". Three places used to work this out on their own (the content validator, the
auction house catalog and the material tooltips), and each had drifted: the validator didn't know creatures drop parts,
the auction house didn't know about the sea or Mulgore, and between them 563 recipes were reported broken that weren't.
This module reads every source the game actually hands materials out from, once, and the others ask it.

    raw_sources(include_hidden)   every material the world gives out without crafting
    obtainable(include_hidden)    that, plus everything a recipe or the smelter makes from it, worked to a fixed point

include_hidden=False leaves out hidden zones' nodes, hidden sellers and secret recipes, for the auction house, which
never lists what a secret gives. The validator asks with include_hidden=True: a recipe whose input only a hidden
place gives is still a recipe a player can make.
"""
import json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: the profession files that hold recipes outside data/crafting/recipes.json
OWN_RECIPE_FILES = ("leatherworking", "blacksmithing", "jewelcrafting", "enchanting", "runecrafting")


def _load(rel):
    try:
        return json.loads((ROOT / rel).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _slug(name):
    import re
    s = re.sub(r"[^a-z0-9]+", "_", str(name).lower()).strip("_")
    return s[4:] if s.startswith("the_") else s


@lru_cache(maxsize=1)
def _hidden_zone_slugs():
    try:
        from world.hidden_zones import registry
        return {_slug(z) for z in registry()}
    except Exception:          # noqa: BLE001
        return set()


@lru_cache(maxsize=1)
def all_recipes():
    """[(profession, recipe_id, recipe)] for every recipe in every file, secret and staged ones included."""
    out = []
    for prof, g in (_load("data/crafting/recipes.json").get("professions") or {}).items():
        for rid, r in (g.get("recipes") or {}).items():
            if isinstance(r, dict):
                out.append((prof, rid, r))
    for prof in OWN_RECIPE_FILES:
        for rid, r in (_load(f"data/{prof}/recipes.json").get("recipes") or {}).items():
            if isinstance(r, dict) and not rid.startswith("_"):
                out.append((prof, rid, r))
    return out


def output_of(r):
    o = r.get("output") or {}
    if isinstance(o, str):
        return o
    if o.get("kind") == "material":
        return o.get("material_id")
    if o.get("kind") == "consumable":
        return o.get("consumable_id")
    return None


def is_secret(rid, r):
    return rid.startswith("secret") or bool(r.get("secret"))


#: the highest level an open creature is (data/creatures/creatures.json tops out at 62 outside hidden places)
TOP_LEVEL = 63


@lru_cache(maxsize=1)
def _dropped_cloth_and_hides():
    """Every cloth and hide the drop code can return, found by asking it at every level a creature can be, heroic and
    not, in the open world and in Mulgore (a pure 60 zone with its own pool). The draws are seeded, so the answer is
    the same every run; 150 a level catches anything weighted down to about one in fifty."""
    import random
    from entities import cloth_drops, skinning_drops, material_tiers as T
    rng = random.Random(1212)
    got = set()
    mulgore = next(iter(getattr(T, "MULGORE_ZONES", ()) or ()), None)
    before = getattr(T, "_ACTIVE_ZONE", None)
    try:
        for zone in (None, mulgore):
            T.set_active_zone(zone)
            for lv in range(1, TOP_LEVEL + 1):
                for heroic in (False, True):
                    for pick in (cloth_drops._pick_material, skinning_drops._pick_material):
                        for _ in range(150):
                            got.add(pick(lv, rng, heroic))
    finally:
        T.set_active_zone(before)
    return got


@lru_cache(maxsize=2)
def raw_sources(include_hidden=True):
    """Every material id the world gives out without crafting."""
    ok = set()
    hidden = _hidden_zone_slugs()
    # gathered and fished from the zones' nodes
    for zone, z in (_load("data/gathering/node_pools.json").get("zones") or {}).items():
        if not include_hidden and _slug(zone) in hidden:
            continue
        ok.update((z.get("table") or {}).keys())
        ok.update(((z.get("fishing") or {}).get("table") or {}).keys())
    # cloth and hides off creatures: what the game's own pickers really hand out, level by level (the bands alone say
    # too much: entities/material_tiers holds everything past skill 300 back from creatures under 60)
    ok.update(_dropped_cloth_and_hides())
    # meat and eggs, by level band
    for mod, attr in (("entities.meat_drops", "BANDS"), ("entities.meat_drops", "EGG_BANDS")):
        try:
            m = __import__(mod, fromlist=[attr])
            for band in getattr(m, attr, []):
                ok.update(band[2].keys())
        except Exception:      # noqa: BLE001
            pass
    # the sea's and Mulgore's own cloth, hides and meat
    try:
        from entities.material_tiers import SEA_POOLS, MULGORE_POOLS
        for pools in list(SEA_POOLS.values()) + [MULGORE_POOLS]:
            for table in pools.values():
                ok.update(table.keys())
    except Exception:          # noqa: BLE001
        pass
    # parts particular creatures drop
    for rel in ("data/creatures/mob_materials.json", "data/creatures/sea_mob_materials.json"):
        ok.update((_load(rel).get("materials") or {}).keys())
    for rows in (_load("data/creatures/quest_drops.json").get("drops") or {}).values():
        for d in rows or []:
            if isinstance(d, dict) and d.get("category") == "material" and d.get("item_id"):
                ok.add(d["item_id"])
    # crystals a vein or an ore gives up as a bonus
    try:
        from world.gathering_manager import GatheringNodeManager as G
        for pool in G.CRYSTAL_FROM_VEIN.values():
            ok.update(pool)
        ok.update(mid for mid, _c in G.CRYSTAL_FROM_MATERIAL.values())
    except Exception:          # noqa: BLE001
        pass
    # disenchanting
    ench = _load("data/enchanting/enchants.json")
    rows = list(ench.get("disenchant") or [])
    if isinstance(ench.get("disenchant_t1"), dict):
        rows.append(ench["disenchant_t1"])
    for row in rows:
        for k in ("dust", "essence", "shard", "crystal"):
            if row.get(k):
                ok.add(row[k])
    if "nexus_crystal" in (_load("data/gathering/materials.json").get("materials") or {}):
        ok.add("nexus_crystal")
    # a raid's own material, off its trash (world/raid.trash_drops: the loot file's "_material")
    for r in ((_load("data/raids/raids.json").get("raids") or {}).values()):
        mat = (_load(r.get("loot") or "").get("_material") or {}) if r.get("loot") else {}
        if mat.get("item_id"):
            ok.add(mat["item_id"])
    # bought, for gold or for barter
    for v in (_load("data/npcs/vendors.json").get("vendors") or []):
        if not include_hidden and (str(v.get("hidden")) == "True" or str(v.get("vendor_id", "")).startswith("secret")):
            continue
        ok.update(i for i in (v.get("sells") or []) if isinstance(i, str))
    return frozenset(ok)


@lru_cache(maxsize=2)
def obtainable(include_hidden=True):
    """raw_sources plus everything made from them: stones from the ore they're mined or prospected out of, bars from
    the smelter, and every recipe's output once all its inputs can be had."""
    ok = set(raw_sources(include_hidden))
    gem_rows = (_load("data/gathering/gem_drops.json").get("drops") or {}).items()
    makes = []
    for bar, r in (_load("data/gathering/smelting_recipes.json").get("recipes") or {}).items():
        makes.append((r.get("inputs") or {}, r.get("output", bar)))
    for _prof, rid, r in all_recipes():
        if not include_hidden and is_secret(rid, r):
            continue
        out = output_of(r)
        if out:
            makes.append((r.get("inputs") or {}, out))
    changed = True
    while changed:
        changed = False
        for ore, rows in gem_rows:
            if ore in ok:
                for gid, _c in rows:
                    if gid not in ok:
                        ok.add(gid)
                        changed = True
        for ins, out in makes:
            if out not in ok and ins and all(i in ok for i in ins):
                ok.add(out)
                changed = True
    return frozenset(ok)


def reset_caches():
    for f in (_hidden_zone_slugs, all_recipes, raw_sources, obtainable, _dropped_cloth_and_hides):
        f.cache_clear()
