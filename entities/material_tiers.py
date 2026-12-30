"""One rule, in one place: high-tier material never appears before level 60.

Kyle, 2026-10-28: "we can have frontier stuff in there. That is 100% fine. But none of the high-tier
stuff will EVER appear before lvl 60!"

THE LINE IS TIER HEIGHT, NOT WHERE THE NAME CAME FROM. An earlier pass got this wrong and held back
four Frontier-invented cloths (Spidersilk, Dusk Velvet, Gossamer, Thistledown) purely for being
Frontier's own. They are mid-ladder fillers slotted between Silk and Mageweave, they drop from level
25-42, and they belong exactly where they are. Origin is not the test. The test is: does this material
sit ABOVE the last rung of the real ladder?

So the boundary is drawn per ladder, at the top Classic rung:

    cloth    -> Runecloth   (Felcloth is a zone-locked side-grade at the same height, not above it)
    leather  -> Rugged Leather
    ore      -> Thorium

Everything above that rung is the endgame ladder, authored years before the zones that will hold it.
Those tiers are FILTERED OUT of any drop roll below level 60 - not deleted, not renumbered. The bands
in each drop module stay as written, because they are the real design; the floor just refuses to serve
them early. When content for 60+ lands, the bands are already correct and nothing here needs touching.

WHAT IS DELIBERATELY NOT HERE. Weakstone, Rough Iron and Coal are Frontier ore BELOW copper - filler at
the bottom of the ladder, not the top - so no ore is listed. Meat has one ladder of five tiers, all of
it in reach, so meat_drops needs no floor.
"""

#: No material listed below may be rolled under this level.
HIGH_TIER_FLOOR = 60

#: THE LINE MOVED ON 13 NOV 2026. It used to sit at the top Classic rung (Runecloth, Rugged Leather),
#: which left 12 cloths and 9 leathers before 60 and about a hundred recipes at skill 300 or under
#: that nobody could make until 60. Kyle: "We will use roughly around 22 or so
#: herbs/leather/cloth/ore/gemstones/trees BEFORE lvl 60. As the rest of them will be basically like
#: 'Raid tiers'" - and, asked whether to move the line to skill 300: "Lets mix in some earlier tiered
#: cloth and leather, yes. We should have around 20 - 22. The crafting 300 gate will still be the
#: original wow stuff. Please move that line, yes."
#:
#: So the test is the material's own gathering skill: 300 or under is the pre-60 ladder (22 cloths,
#: 22 leathers), anything above is a raid tier and held to level 60. Read from the data, so a new
#: material lands on the right side of the line by its number and not by somebody remembering a list.
PRE_60_SKILL_CEILING = 300


def _ladder(kind):
    """[(material_id, skill)] for one material type, lowest skill first."""
    import json
    from pathlib import Path
    mats = json.loads((Path(__file__).resolve().parent.parent / "data/gathering/materials.json").read_text(encoding="utf-8"))
    mats = mats.get("materials", mats)
    # The sea's materials (tools/build_sea_materials.py, "sea": true) are the sea's own, by depth, and stand on no
    # ladder: at skill 302-305 they'd otherwise become the "two lowest top-tier rungs" (LEVEL60_TOP) every heroic and
    # guild contract is built on. They're still post-game by their skill (is_postgame).
    return sorted(((mid, m["skill_range"][0]) for mid, m in mats.items()
                   if m.get("material_type") == kind and m.get("skill_range") and not m.get("sea")),
                  key=lambda t: (t[1], t[0]))


def pre60_ladder(kind):
    """The materials of this kind a player meets before level 60, lowest skill first."""
    return [(mid, s) for mid, s in _ladder(kind) if s <= PRE_60_SKILL_CEILING]


def pre60_bands(kind, backbone, rare=()):
    """Drop bands for levels 1-59, built from each material's skill.

    A material of skill S belongs to level S/5. It starts dropping three levels before that and
    stays for nine after, so neighbours overlap and every level has a few to roll. The Classic
    materials in `backbone` carry weight 3 - they are still what most of the 300 recipes are made
    of - and the Frontier tiers mixed in between them carry 1. Anything in `rare` is left out
    (it has its own hand-written band).
    """
    bands = []
    ladder = [(mid, max(1, round(skill / 5))) for mid, skill in pre60_ladder(kind) if mid not in rare]
    spine = [level for mid, level in ladder if mid in backbone]
    for mid, level in ladder:
        last = level + 9
        if mid in backbone:
            # a Classic material keeps dropping until the next Classic one has taken over, so the
            # recipes written for it are never starved by the tiers mixed in between
            later = [lv for lv in spine if lv > level]
            if later:
                last = max(last, later[0] + 3)
        bands.append((max(1, level - 3), min(HIGH_TIER_FLOOR - 1, last), {mid: 3 if mid in backbone else 1}))
    return bands


HIGH_TIER_CLOTH = {mid for mid, s in _ladder("cloth") if s > PRE_60_SKILL_CEILING}
HIGH_TIER_LEATHER = {mid for mid, s in _ladder("leather") if s > PRE_60_SKILL_CEILING}

HIGH_TIER = HIGH_TIER_CLOTH | HIGH_TIER_LEATHER

#: THE FIRST TOP TIERS: what level 60 gets of the endgame ladders. Kyle, 18 Nov 2026: "Only TWO of the top tier
#: crafting materials each bro. We want to keep a backup for higher tiers", "heroics can get the same 2 crafting
#: materials that We would put in the first few pure 60 zones. Do note which ones they are", and "So only take 2 from
#: the ore/cloth/leather/wood and these will be in heroics and lvl 60 zones to craft gear", then gems too.
#: The two lowest rungs above the pre-60 line, per kind:
#:     cloth    Dreamsilk (310), Chronoweave (320)        monsters in heroics
#:     leather  Manticore (310), Chimera (320)            skinning in heroics
#:     ore      Frostforged Silver (310), Sylvanite (310) heroic bosses and chests
#:     wood     Voidwood (310), Dreamwillow (320)         heroic bosses and chests (Emberwood, Frostheart and
#:              Ebonthorn moved below the line on 18 Nov, tools/fix_pre60_woods.py)
#:     gem      Glacier Sapphire (310), Sylvan Emerald (310)  heroic bosses and chests
#: and, when they're built, the level-60 zones' nodes and drops (Kyle: "Heroic bosses, chests and eventually the lvl 60
#: zones"). Everything above these two on each ladder is held back for higher content. docs/heroic_design.md.
FIRST_TOP_KINDS = ("cloth", "leather", "ore", "wood", "gem")
LEVEL60_TOP = {kind: [mid for mid, _s in _ladder(kind) if _s > PRE_60_SKILL_CEILING][:2] for kind in FIRST_TOP_KINDS}
HEROIC_TOP = LEVEL60_TOP
#: their weight in a pool, the first more common than the second
HEROIC_TOP_WEIGHTS = (3, 2)


#: MULGORE'S T1 (docs/mulgore_t1_tier_plan.md, Kyle 7 Dec 2026): "mulgore's T1 crafting should use the heroic stuff",
#: "have T1 stuff more unique to mulgore", and "it wont go past 325 in T1". Mulgore's monsters roll the heroic two rungs
#: and Mulgore's own material together (tools/build_mulgore_t1.py writes the materials; this is only who drops what).
MULGORE_ZONES = ("the_quillboar_ground", "narache", "the_bloodhoof_approach", "western_mulgore",
                 "the_fallen_bluff_approach", "the_survivors_cave", "the_venture_co._mine", "the_venture_co_mine")
MULGORE_POOLS = {
    "cloth": {"cloth_dreamsilk": 3, "cloth_chronoweave": 2, "cloth_mournweave": 3},
    "leather": {"leather_manticore": 3, "leather_chimera": 2, "leather_gloamhide": 3},
    "meat": {"meat_warped_kodo_flank": 3, "meat_aged": 1, "meat_select": 1},
}


def in_mulgore(zone_name=None):
    z = zone_name if zone_name is not None else _ACTIVE_ZONE
    if not z:
        return False
    from world.zone_keys import zone_key
    return zone_key(z) in {zone_key(m) for m in MULGORE_ZONES}


def mulgore_pool(kind, level, zone_name=None):
    """{material id: weight} for a level 60 monster in Mulgore or the sea, or {} anywhere else.

    The sea (claude/underwater_zone_brief.md, 10 Dec 2026) has its own materials by depth, kept in
    SEA_POOLS: Sea Silk off its humanoids, and reefshark and stingray hides off its beasts. One hook for
    both, so the cloth and leather rolls ask the same question they always did."""
    if int(level) < HIGH_TIER_FLOOR:
        return {}
    if in_mulgore(zone_name):
        return dict(MULGORE_POOLS.get(kind, {}))
    return sea_pool(kind, zone_name)


#: The sea's own cloth and leather, by depth (tools/build_sea_materials.py writes the materials). Kyle: "cloth
#: is from humanoids... leather from beasts". Leviathan Scale isn't here: it comes off the leviathans and the
#: Abyss's great beasts by name (data/creatures/sea_mob_materials.json).
SEA_TIERS = {
    "shallows": ("The Pearl Lagoon", "The Outer Reef"),
    "kelp": ("The Sunlit Canopy", "The Kelp Halls", "The Holdfasts"),
    "coral": ("The Reef Wall", "The Coral Gardens", "The Brine Marches"),
    "abyss": ("The Glow Plains", "The Lantern Trench"),
    # the Unwound Hours (tools/build_caverns_crafting.py): the first ages, the ages underneath, and hers
    "first_ages": ("The Unnamed Shore", "The Unfinished Hills", "The Lantern Provinces", "The Moon Road", "The Quiet Azeroth", "The Makers' Yard", "The Festival House"),
    "under_ages": ("The Stopped Sea", "The Long Burning", "The Grown-Over City", "Under the Drag", "The Red Court", "The Hour That Stuck", "The Hour That Stuck: Half Past",
                   "The Hour That Stuck: One Minute To", "The Ninth Generation", "The Old Drag", "The Old Drag: The First Camp"),
}
SEA_POOLS = {
    "shallows": {"cloth": {"cloth_sea_silk": 1}, "leather": {"leather_reefshark_hide": 3, "leather_stingray_hide": 1}},
    "kelp": {"cloth": {"cloth_sea_silk": 1}, "leather": {"leather_reefshark_hide": 3, "leather_stingray_hide": 1}},
    "coral": {"cloth": {"cloth_sea_silk": 1}, "leather": {"leather_reefshark_hide": 1, "leather_stingray_hide": 3}},
    "abyss": {"cloth": {"cloth_sea_silk": 1}, "leather": {"leather_reefshark_hide": 1, "leather_stingray_hide": 3}},
    "first_ages": {"cloth": {"cloth_evening_silk": 1}, "leather": {"leather_dapple_hide": 4, "leather_moss_hide": 1}},
    "under_ages": {"cloth": {"cloth_evening_silk": 1}, "leather": {"leather_dapple_hide": 1, "leather_moss_hide": 3}},
    # Thunvald, all of it (tools/build_thunvald_crafting.py)
    "sky": {"cloth": {"cloth_stormweave": 3, "cloth_titanweave": 2, "cloth_ghostgauze": 2}, "leather": {"leather_behemoth": 3, "leather_frostwyrm": 2, "leather_thunderlizard": 2}},
}


def sea_tier(zone_name=None):
    """'shallows', 'kelp', 'coral' or 'abyss' for a sea map, 'sky' for Thunvald's, else None."""
    z = zone_name if zone_name is not None else _ACTIVE_ZONE
    if not z:
        return None
    from world.zone_keys import zone_key
    k = zone_key(z)
    for tier, maps in SEA_TIERS.items():
        if k in {zone_key(m) for m in maps}:
            return tier
    from world.zone_gates import ZONE_NEEDS_RAID
    return "sky" if k in {zone_key(m) for m in ZONE_NEEDS_RAID} else None


def sea_pool(kind, zone_name=None):
    tier = sea_tier(zone_name)
    return dict(SEA_POOLS.get(tier, {}).get(kind, {})) if tier else {}


def first_top_tiers():
    """Every material level-60 content is allowed from the endgame ladders: the two per kind above."""
    return {m for ms in LEVEL60_TOP.values() for m in ms}


def heroic_top(kind):
    """{material id: weight} a heroic monster adds to its level-59 pool: the two lowest top-tier rungs of `kind`."""
    return dict(zip(HEROIC_TOP.get(kind, []), HEROIC_TOP_WEIGHTS))


#: THE ZONE DECIDES, NOT THE CREATURE. Kyle, 16 Nov 2026: "this is CRITICAL that no post-game materials
#: drop and no post-game gathering nodes in zones that are NOT pure 60. So even though these zones go to
#: 60, they are not at pure 60." A level 60 elite in a 55-60 zone used to clear HIGH_TIER_FLOOR on its own
#: level. Now a roll is only allowed past the floor when the zone it happens in is PURE 60: a band of
#: exactly 60 to 60 (Kyle chose "60-60 only"). Anywhere else, and anywhere unknown, the roll is held at
#: 59, the top of the pre-60 ladder.
_ACTIVE_ZONE = None


def set_active_zone(zone_name):
    """Combat sets this before it rolls loot, so every material roll knows where it is."""
    global _ACTIVE_ZONE
    _ACTIVE_ZONE = zone_name


def is_pure_60(zone_name):
    """True only for a zone whose level band is exactly 60 to 60."""
    if not zone_name:
        return False
    from world.zone_levels import band, _load
    b = band(zone_name)
    if not b:
        # combat passes a key ("eastern_plaguelands"), the bands are keyed by display name
        key = str(zone_name).lower().replace(" ", "_").replace("'", "")
        b = next((v for k, v in _load().items() if k.lower().replace(" ", "_").replace("'", "") == key), None)
    if not b:
        # ...or the game's zone key, which drops a leading "The" (node_pools.json: "The Pearl Lagoon" -> pearl_lagoon)
        from world.zone_keys import zone_key
        key = zone_key(zone_name)
        b = next((v for k, v in _load().items() if zone_key(k) == key), None)
    return bool(b) and int(b[0]) >= HIGH_TIER_FLOOR and int(b[1]) >= HIGH_TIER_FLOOR


def tier_level(level, zone_name=None):
    """The level a material roll is allowed to use: the creature's own level in a pure 60 zone, and
    never more than 59 anywhere else (an unknown zone counts as anywhere else)."""
    level = int(level)
    if level < HIGH_TIER_FLOOR:
        return level
    return level if is_pure_60(zone_name if zone_name is not None else _ACTIVE_ZONE) else HIGH_TIER_FLOOR - 1


def is_postgame(material_id, materials=None):
    """True for anything that may only appear in a pure 60 zone.

    One test for every ladder, so nodes, drops and tables all ask the same question: is it above the
    pre-60 line? That line is skill 300 (PRE_60_SKILL_CEILING), where Kyle put the top of traditional
    crafting ("Go to skill 300. But keep only wow terminal stuff"), plus HIGH_TIER for cloth and leather.
    Frontier fillers between the WoW anchors and 300 (Ashen Steel, Starleaf) are pre-60 by that canon,
    whatever their tier label says; the label "endgame" is also on Thorium and Runecloth.
    """
    if material_id in HIGH_TIER:
        return True
    if materials is None:
        import json
        from pathlib import Path
        materials = json.loads((Path(__file__).resolve().parent.parent / "data/gathering/materials.json")
                               .read_text(encoding="utf-8")).get("materials", {})
    m = materials.get(material_id)
    if not m:
        return False
    return (m.get("skill_range") or [0])[0] > PRE_60_SKILL_CEILING


def in_reach(weights, level):
    """Drop weights with everything above level `level`'s tier ceiling removed.

    Returns the table unchanged at or above the floor, and strictly filtered below it - INCLUDING
    down to an empty table. The first version of this returned the unfiltered table when filtering
    emptied it, meaning to fail loudly rather than silently; what it actually did was leak. A
    level-58 humanoid sits in a band of four high tiers and nothing else, so the fallback fired and
    handed out Moonsilk. Bands that empty are normal near the boundary and the caller skips them;
    a caller left with no band at all picks its own floor material.
    """
    if tier_level(level) >= HIGH_TIER_FLOOR:
        return weights
    return {m: w for m, w in weights.items() if m not in HIGH_TIER}
