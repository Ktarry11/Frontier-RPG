"""Everything that can stand in your town (claude/unmapped_town_design.md, sections 3.2 to 3.4).

Each item: {"id", "name", "sprite" (image path), "height" (tiles tall when drawn; width follows the picture),
"solid" (the share of its height, from the bottom, that blocks walking), "tab" (buildings | street | nature |
furniture | trophies), "style" (one of STYLES, or None), "mirror" (False for anything with lettering on it)}.

  * BUILDINGS are the town's own high-res art (sheet TB1, claude/town_art_prompts_round1.md). Building tiers in all
    eight styles come with later sheets.
  * PROPS come from the game's own prop art, filtered so nothing is drawn bigger than its picture
    (tools/build_town_catalog.py -> data/town/catalog_props.json).
  * Furniture and trophies wait on interiors and their own art.

Placing is MIRROR, never rotate (Kyle, 11 Dec 2026: "Mirror is fine!"): the art is painted from one fixed angle.
"""
import json
from pathlib import Path

STYLES = ["timber", "stone", "adobe", "stilted", "frost_hewn", "orcish_troll", "elven", "unmapped"]
TABS = ["buildings", "street", "nature", "furniture", "trophies"]

B = "assets/buildings/"
BUILDINGS = {
    # one of a kind (Kyle, 18 Dec 2026: "I can drop unlimited free tents but i cant pick them back up"): every extra
    # tent was a free home a settler moved into, and a home somebody lives in can't be taken down
    "first_tent": {"name": "Your First Tent", "sprite": B + "tb_first_tent.png", "height": 4, "solid": 0.5,
                   "style": "timber", "unique": True},
    "cabin": {"name": "Cabin", "sprite": B + "tb_cabin.png", "height": 5, "solid": 0.55, "style": "timber"},
    "house": {"name": "House", "sprite": B + "tb_house.png", "height": 6.5, "solid": 0.55, "style": "stone"},
    "manor": {"name": "Manor", "sprite": B + "tb_manor.png", "height": 8, "solid": 0.55, "style": "stone"},
    "workshop": {"name": "Workshop", "sprite": B + "tb_workshop.png", "height": 5, "solid": 0.5, "style": "timber"},
    "mailbox": {"name": "Mailbox", "sprite": B + "tb_mailbox.png", "height": 2.5, "solid": 0.25, "style": "timber"},
    "town_board": {"name": "Town Board", "sprite": B + "tb_town_board.png", "height": 3.5, "solid": 0.3,
                   "style": "timber", "mirror": False},
    "unmapped_gate": {"name": "The Unmapped Gate", "sprite": B + "tb_unmapped_gate.png", "height": 6, "solid": 0.35,
                      "style": None, "unique": True},
    # YOUR WAYSTONE (Kyle, 12 Dec 2026: "the stone, gate, starting house...everything is movable"): set down when the
    # town is founded, moved like anything else, never removed or built twice. You use it from its doorstep.
    "waystone": {"name": "Your Waystone", "sprite": B + "tb_waystone.png", "height": 3.2, "solid": 0.3,
                 "style": None, "unique": True, "mirror": False, "fixed": True},
    # WHERE RAIDS GATHER (Kyle, 18 Dec 2026: "we should be able to make a building that "places" where raids spawn
    # too"): raiders form up in front of it (world/town/raids.spot). Without one they find open ground to the south.
    "war_banner": {"name": "War Banner", "sprite": "assets/buildings/ae_war_standard.png", "height": 3.2, "solid": 0.2,
                   "style": None, "unique": True},
    "cleared_marker": {"name": "Survey Stake", "sprite": B + "tb_cleared_marker.png", "height": 3, "solid": 0.2,
                       "style": None},
}

#: WORKING AND PUBLIC BUILDINGS (design 3.3 and 3.7), in the styles the game's own art already covers. Kyle: "There
#: are no biome-only buildings. Every building comes in several styles and the player picks the style per building."
#: Each variant is its own catalogue entry ("<kind>_<style>") sharing its kind's cost, rank and yield. Sprites are
#: existing high-res building art, each drawn no taller than its picture allows (34 px a tile).
KIND_NAMES = {"inn": "Inn", "farm": "Farm", "sawmill": "Sawmill", "quarry": "Quarry", "smithy": "Smithy",
              "dock": "Dock", "market": "Market Stall", "well": "Well"}
VARIANTS = {
    "inn": [("timber", "ek_village_inn", 6), ("stone", "forsaken_inn", 6.5), ("orcish_troll", "orc_inn", 6.8),
            ("elven", "mg_elf_inn", 5.4), ("stilted", "gob_inn", 6.9), ("frost_hewn", "dw_inn", 5.7),
            ("adobe", "gs_inn", 5.1)],
    "farm": [("timber", "cs_farmhouse", 6.2), ("stone", "cs_walled_farmhouse", 5.8),
             ("orcish_troll", "bd_seized_farmhouse", 6.4)],
    "sawmill": [("timber", "ek_sawmill_shed", 5.1)],
    "quarry": [("stone", "kh_quarry_blocks", 4.6)],
    "smithy": [("timber", "ek_smithy_forge", 6), ("stone", "di_smithy", 5.6), ("elven", "be_smithy", 5.3),
               ("frost_hewn", "dw_smithy", 4.8), ("adobe", "moj_forge", 4.6)],
    "dock": [("timber", "bd_dock_house", 6.9), ("stilted", "gob_dock_office", 5.6)],
    "market": [("timber", "bazaar_stall_row", 4.9), ("orcish_troll", "orc_market_stalls", 4.9),
               ("elven", "mg_market_stall", 5.2), ("adobe", "gs_stall_spice", 5.1)],
    "well": [("timber", "cs_wellhouse", 6.4), ("stone", "forsaken_well", 5.5), ("orcish_troll", "orc_town_well", 5),
             ("elven", "fm_well", 5.5), ("adobe", "moj_well", 4.7)],
}
for _kind, _vs in VARIANTS.items():
    for _style, _pic, _h in _vs:
        BUILDINGS[f"{_kind}_{_style}"] = {
            "name": f"{KIND_NAMES[_kind]} ({_style.replace('_', ' ').replace('orcish troll', 'orcish').title()})",
            "sprite": B + _pic + ".png", "height": _h, "solid": 0.5, "style": _style, "kind": _kind}

#: ROUND 2 (sheets TB2 to TB4, claude/town_buildings_tb2_tb4_prompts.md, Kyle 12 Dec 2026: "close to 100" buildings,
#: "fully fleshed out"). Each is (id, name, sprite, kind, style); homes carry a size (1 to 4). Heights are worked out
#: from the picture (HIGH_PX a tile) so nothing is ever drawn bigger than it was painted, and the sheets kept their
#: relative scale, so a cottage still stands smaller than a large house.
HIGH_PX = 36
HOME_SIZE_NAMES = {1: "Cottage", 2: "Family House", 3: "Two-Storey House", 4: "Large House"}
_HOME_STYLES = [("stone", "Stone"), ("adobe", "Adobe"), ("stilted", "Stilted"), ("frost", "Frost-Hewn"),
                ("orcish", "Orcish"), ("elven", "Elven")]
_STYLE_ID = {"stone": "stone", "adobe": "adobe", "stilted": "stilted", "frost": "frost_hewn",
             "orcish": "orcish_troll", "elven": "elven", "timber": "timber"}
ROUND2 = []
for _tag, _label in _HOME_STYLES:
    for _n in (1, 2, 3, 4):
        ROUND2.append((f"home_{_tag}_{_n}", f"{_label} {HOME_SIZE_NAMES[_n]}", f"tb_home_{_tag}_{_n}", "home",
                       _STYLE_ID[_tag], {"size": _n}))
for _n, _label in ((1, "Timber Hut"), (3, "Timber Two-Storey House"), (4, "Timber Large House")):
    ROUND2.append((f"home_timber_{_n}", _label, f"tb_home_timber_{_n}", "home", "timber", {"size": _n}))
#: a hall for every profession (blacksmithing's is the smithy)
HALLS = {"alchemist_lab": ("Alchemist's Lab", "alchemy"), "tailor_loft": ("Tailor's Loft", "tailoring"),
         "tannery": ("Tannery", "leatherworking"), "carpenter": ("Carpenter's Shop", "woodworking"),
         "engineer_shop": ("Engineer's Workshop", "engineering"), "jeweller": ("Jeweller's Workshop", "jewelcrafting"),
         "enchanter_tower": ("Enchanter's Tower", "enchanting"), "rune_yard": ("Runecrafter's Yard", "runecrafting"),
         "cookhouse": ("Cookhouse", "cooking"), "smokehouse": ("Smokehouse", "fishing"),
         "hunting_lodge": ("Hunting Lodge", "skinning"), "herb_garden": ("Herbalist's Garden", "herbalism"),
         "mine": ("Mine", "mining"), "woodcutter": ("Woodcutter's Yard", "woodcutting")}
for _id, (_label, _prof) in HALLS.items():
    ROUND2.append((_id, _label, f"tb_{_id}", _id, "timber", {"profession": _prof}))
for _id, _label, _style in (("apiary", "Apiary", "timber"), ("windmill", "Windmill", "stone"),
                            ("granary", "Granary", "timber"), ("bakery", "Bakery", "stone"),
                            ("brewery", "Brewery", "timber"), ("stable", "Stable", "timber"),
                            ("watermill", "Watermill", "stone"), ("town_hall", "Town Hall", "timber"),
                            ("watchtower", "Watchtower", "timber"), ("barracks", "Guard Barracks", "timber"),
                            ("gatehouse", "Gatehouse", "stone"), ("bathhouse", "Bathhouse", "stone"),
                            ("shrine", "Shrine", "stone"), ("schoolhouse", "Schoolhouse", "timber"),
                            ("healer_house", "Healer's House", "stone"), ("stage", "Open-Air Stage", "timber"),
                            ("bandstand", "Bandstand", "timber"), ("warehouse", "Warehouse", "timber"),
                            ("strongroom", "Strongroom", "stone"), ("lighthouse", "Lighthouse", "stone"),
                            ("sparring_ring", "Sparring Ring", "timber"),
                            ("festival_pavilion", "Festival Pavilion", None), ("gazebo", "Garden Gazebo", "timber"),
                            ("unmapped_outpost", "Unmapped Outpost", None), ("wall_of_runs", "Wall of Runs", None),
                            ("um_cottage", "Unmapped Cottage", "unmapped"), ("um_house", "Unmapped House", "unmapped"),
                            ("um_hall", "Unmapped Hall", "unmapped"), ("seam_tower", "Seam-Glass Tower", "unmapped"),
                            ("floating_shrine", "Floating-Stone Shrine", "unmapped"),
                            ("um_inn", "Unmapped Inn", "unmapped")):
    _extra = {}
    if _id in ("um_cottage", "um_house"):
        _extra = {"size": 2 if _id == "um_cottage" else 3}
    _kind = {"um_cottage": "home", "um_house": "home", "um_inn": "inn", "floating_shrine": "shrine"}.get(_id, _id)
    ROUND2.append((_id, _label, f"tb_{_id}", _kind, _style, _extra))
#: only ever one of these in a town
ONE_ONLY = {"town_hall", "wall_of_runs", "unmapped_outpost"}
#: nothing in these has a mirror-safe picture (symbols carved on the wall)
NO_MIRROR = {"wall_of_runs"}


def _px_height(path):
    try:
        from PIL import Image
        with Image.open(Path(__file__).resolve().parents[2] / path) as im:
            return im.height
    except OSError:
        return HIGH_PX * 5


for _id, _label, _pic, _kind, _style, _extra in ROUND2:
    _path = B + _pic + ".png"
    BUILDINGS[_id] = dict({"name": _label, "sprite": _path, "height": round(_px_height(_path) / HIGH_PX, 1),
                           "solid": 0.5, "style": _style, "kind": _kind}, **_extra)
    if _id in ONE_ONLY:
        BUILDINGS[_id]["unique"] = True
    if _id in NO_MIRROR:
        BUILDINGS[_id]["mirror"] = False

#: FACTION BANNERS (envoy decor, claude/town_faction_banners_fb1_prompt.md): each faction's banner shows in the Trophies
#: tab once that faction's envoy has visited (state.envoys_seen), and unlocks free. Five were already drawn in the same
#: style; the other twenty come from Kyle's FB1 sheet and appear as soon as their art is in.
BANNERS = {"aetherians": "assets/buildings/ae_banner.png", "feathermoon_sentinels": "assets/buildings/fm_banner.png",
           "cenarion_circle": "assets/buildings/mg_circle_banner.png",
           "the_wakened": "assets/buildings/mg_wakened_banner.png", "timbermaw_hold": "assets/buildings/tm_war_banner.png"}
FB1 = ["argent_dawn", "booty_bay_authority", "crimson_codex", "darkspear_tribe", "deepcallers",
       "emerald_reclamation", "everlook", "highbough_tribes", "nine_banners", "oaren",
       "orgrimmar", "pale_flame", "steamwheedle_cartel", "sunreach_conclave", "the_ashclaim",
       "the_forsaken", "the_liquidators", "thorium_brotherhood", "thunder_bluff", "unbroken_horn"]
for _fid in FB1:
    BANNERS[_fid] = f"assets/buildings/fb_{_fid}.png"
# the Unclaimed (20 Dec 2026): the Nine Banners' banner with its eagle taken off and the cloth turned the grey-blue of
# the waste, because there's no clan mark at Freewater (data/factions/factions.json, their lore)
BANNERS["the_unclaimed"] = "assets/buildings/fb_the_unclaimed.png"
# the Unjoined (22 Dec 2026): the same plain banner in the caravan's indigo
BANNERS["the_unjoined"] = "assets/buildings/fb_the_unjoined.png"
# the Long Hunt (23 Dec 2026): the same, in the lodge's firelight
BANNERS["the_long_hunt"] = "assets/buildings/fb_the_long_hunt.png"
# the homebrew towns' own factions (25 Dec 2026, tools/build_town_factions.py): off sheet FA4
BANNERS["the_revantusk"] = "assets/buildings/fb_the_revantusk.png"
BANNERS["the_long_table"] = "assets/buildings/fb_the_long_table.png"
BANNERS["the_kept_flame"] = "assets/buildings/fb_the_kept_flame.png"
BANNERS["the_fold"] = "assets/buildings/fb_the_fold.png"
# Thunvald's eleven (30 Dec 2026, tools/build_thunvald_factions.py)
for _fid in ("seaward_bench", "barley_bench", "elder_bench", "small_table", "hazel_ring", "the_struck", "the_catchers", "the_one_rope", "the_lamplighters", "the_quiet_camp", "the_waiting"):
    BANNERS[_fid] = f"assets/buildings/fb_{_fid}.png"
BANNER_HEIGHT = 3.2


def _banner_name(fid):
    try:
        from world.faction_manager import get_faction_manager
        name = get_faction_manager().get(fid).name
    except Exception:          # noqa: BLE001
        name = fid.replace("_", " ").title()
    return f"Banner of {('the ' + name[4:]) if name.startswith('The ') else name}"


_ITEMS = None


#: Kyle's placeable trees and ready-made water (tools/slice_building_sheet.py town_trees1 and town_water1): id ->
#: (name, tiles tall, solid share). Bigger than the world's own trees on purpose; each is drawn no taller than its
#: picture allows (34 px a tile). Water blocks walking across most of its footprint.
NATURE_EXTRA = {
    "tn_glass_willow": ("Gate-Glass Willow", 9, 0.12), "tn_golden_oak": ("Golden Oak", 9, 0.12),
    "tn_crimson_elder": ("Crimson Elder", 9, 0.12), "tn_azure_crystal_oak": ("Azure Crystal Oak", 9, 0.12),
    "tn_blue_willow": ("Blue Weeping Willow", 9, 0.12), "tn_lilac_storm_tree": ("Lilac Storm Tree", 9, 0.12),
    "tn_crimson_maple": ("Crimson Maple", 9, 0.12), "tn_violet_rune_oak": ("Violet Rune Oak", 9, 0.12),
    "tn_olive_oak": ("Olive Oak", 9, 0.12), "tn_silverleaf_pine": ("Silverleaf Pine", 9, 0.12),
    "tn_lantern_maple": ("Lantern Maple", 9, 0.12), "tn_plum_willow": ("Plum Weeping Willow", 9, 0.12),
    "tw_crystal_lily_pond": ("Crystal Lily Pond", 7, 0.6), "tw_waterfall_pond": ("Waterfall Pond", 8.5, 0.55),
    "tw_gate_glass_spring": ("Gate-Glass Spring", 8.4, 0.5), "tw_stepped_falls": ("Stepped Falls", 8.5, 0.6),
    "tw_willow_dock_pond": ("Willow Pond with a Jetty", 10, 0.5), "tw_blossom_island_pond":
        ("Blossom Island Pond", 8.9, 0.45), "tw_reed_marsh": ("Reed Marsh", 8.4, 0.55),
    "tw_cliff_falls": ("Cliff Waterfall", 9.6, 0.5), "tw_hot_spring": ("Hot Spring", 8.3, 0.6),
    "tw_frozen_pond": ("Frozen Pond", 8.7, 0.6), "tw_twilight_bridge_pond": ("Twilight Pond", 8.8, 0.55),
    "tw_starfall_pool": ("Starfall Pool", 8, 0.6),
}


def items():
    global _ITEMS
    if _ITEMS is None:
        out = {}
        for iid, it in BUILDINGS.items():
            out[iid] = dict(it, id=iid, tab="buildings", mirror=it.get("mirror", True))
        path = Path(__file__).resolve().parent.parent.parent / "data" / "town" / "catalog_props.json"
        try:
            for p in json.loads(path.read_text(encoding="utf-8")).get("props", []):
                out[p["id"]] = p
        except (OSError, ValueError):
            pass
        root = Path(__file__).resolve().parent.parent.parent
        for fid, path in BANNERS.items():
            if (root / path).exists():
                out[f"banner_{fid}"] = {"id": f"banner_{fid}", "name": _banner_name(fid), "sprite": path,
                                        "height": BANNER_HEIGHT, "solid": 0.15, "tab": "trophies", "style": None,
                                        "mirror": True, "envoy": fid}
        # LEGENDARY SET PIECES (world/achievements.py): one-off landmarks from the world, each earned by finishing a
        # zone's quests (Kyle: "set pieces (one per zone)", "only 80 need to be done for set piece"). They show under
        # Trophies once earned, and they're free.
        try:
            from world.achievements import setpieces
            for p in setpieces():
                if (root / p["sprite"]).exists():
                    out[p["id"]] = {"id": p["id"], "name": p["name"], "sprite": p["sprite"], "height": p["height"],
                                    "solid": 0.3, "tab": "trophies", "style": None, "mirror": True,
                                    "legendary": True, "achievement": p["achievement"]}
        except Exception:          # noqa: BLE001
            pass
        # FESTIVAL PRIZES AND DECOR (world/town/prizes.py, sheet FP1): earned at the town's festivals, free once earned
        from world.town import prizes
        for pid, it in prizes.items().items():
            if (root / it["sprite"]).exists():
                out[pid] = it
        # BIG TREES AND WATER (Kyle's sheets, 13 Dec 2026: "These ones (trees and water) can be larger")
        for pid, (name, h, solid) in NATURE_EXTRA.items():
            path = f"assets/props/town/{pid}.png"
            if (root / path).exists():
                out[pid] = {"id": pid, "name": name, "sprite": path, "height": h, "solid": solid, "tab": "nature",
                            "style": None, "mirror": True}
        # STRANGE PLOTS' pieces (world/unmapped/plots.py): free under Trophies once a claim of that kind is earned
        try:
            from world.unmapped.plots import decor_items as _plot_decor
            out.update(_plot_decor())
        except Exception:          # noqa: BLE001
            pass
        # THE UNMAPPED OUTPOST's decor (world/unmapped/curios.py): bought with Charted Fragments, then free to place
        try:
            from world.unmapped.curios import decor_items
            out.update(decor_items())
        except Exception:          # noqa: BLE001
            pass
        _ITEMS = out
    return _ITEMS


def earned(it, state=None):
    """A faction banner only shows once that faction's envoy has been to town, and a legendary set piece once its
    achievement is earned."""
    if it.get("legendary"):
        from world.achievements import done
        return done(it["achievement"])
    if it.get("strange_plot"):
        from world.unmapped.plots import kinds_earned
        return it["strange_plot"] in kinds_earned(state)
    if it.get("curio"):
        from world.unmapped.curios import decor_owned
        return decor_owned(it["id"], state)
    if it.get("prize"):
        from world.town import prizes
        from world.town.state import get_town
        return prizes.earned(it["id"], state or get_town())
    if not it.get("envoy"):
        return True
    from world.town.state import get_town
    t = state or get_town()
    return it["envoy"] in (getattr(t, "envoys_seen", None) or [])


def get(item_id):
    return items().get(item_id)


def kind_of(item_id):
    """What a placed thing is for: a variant's kind ("inn_elven" is an inn), or the item itself."""
    it = get(item_id) or {}
    return it.get("kind", item_id)


def in_tab(tab, style=None, search=""):
    s = (search or "").lower().strip()
    return [it for it in items().values()
            if it["tab"] == tab and (style is None or it.get("style") == style) and (not s or s in it["name"].lower())
            and earned(it) and not it.get("fixed")]


#: the Build tab in groups, in this order (Kyle, 18 Dec 2026: "building menu needs better sorting....like homes, jobs,
#: production, etc.")
GROUPS = [
    ("Your house", {"first_tent", "cabin", "house", "manor"}),
    ("Homes for settlers", {"home"}),
    ("Goods and production", {"farm", "sawmill", "quarry", "mine", "woodcutter", "smithy", "workshop", "dock",
                              "apiary", "windmill", "granary", "watermill", "bakery", "brewery", "stable",
                              "warehouse"}),
    ("Crafting halls", {"alchemist_lab", "tailor_loft", "tannery", "carpenter", "engineer_shop", "jeweller",
                        "enchanter_tower", "rune_yard", "cookhouse", "smokehouse", "hunting_lodge", "herb_garden"}),
    ("Trade and services", {"inn", "market", "mailbox", "town_board", "well", "bathhouse", "healer_house",
                            "schoolhouse", "shrine", "cleared_marker"}),
    ("Guard and civic", {"war_banner", "town_hall", "watchtower", "barracks", "gatehouse", "strongroom", "lighthouse",
                         "sparring_ring"}),
    ("Leisure", {"stage", "bandstand", "festival_pavilion", "gazebo"}),
    ("The Unmapped", {"unmapped_gate", "unmapped_outpost", "wall_of_runs", "um_hall", "seam_tower",
                      "floating_shrine", "um_inn"}),
]


def group_of(item_id):
    """The Build tab's group for a building (the last group, "Other", if none claims it)."""
    k = kind_of(item_id)
    it = get(item_id) or {}
    if it.get("style") == "unmapped" and k == "home":
        return "Homes for settlers"
    for name, kinds in GROUPS:
        if k in kinds or item_id in kinds:
            return name
    return "Other"


def grouped(items_list):
    """[(group name, [items])] in GROUPS order, empty groups left out."""
    order = [g for g, _k in GROUPS] + ["Other"]
    by = {}
    for it in items_list:
        by.setdefault(group_of(it["id"]), []).append(it)
    return [(g, by[g]) for g in order if g in by]


def what_it_does(item_id):
    """One line on what a building is for, for the build panel."""
    from world.town.economy import GOODS
    it = get(item_id) or {}
    k = it.get("kind", item_id)
    if k == "home" or item_id in ("cabin", "house"):
        return "A home for one settler. Bigger homes make happier settlers."
    if item_id == "manor":
        return "Your own house, the biggest there is. Only you live here."
    from world.town.production import RAW, PROCESS
    if k in RAW:
        made = " and ".join(f"{n} {GOODS[g]['name']}" for g, n in RAW[k].items())
        return f"Makes {made} a market day, half as much again with a settler working it."
    if k in PROCESS:
        src, dst, n = PROCESS[k]
        return f"Turns up to {n} {GOODS[src]['name']} into {GOODS[dst]['name']} a market day."
    if k in HALLS:
        prof = HALLS[k][1].replace("_", " ")
        return f"Crafting {prof} in your town: a 5% chance of making one more."
    from world.town.happiness import COMFORTS
    if k in COMFORTS:
        return f"Makes everyone in town a little happier (+{COMFORTS[k]})."
    return {"inn": "Where settlers spend their evenings. They want one once the town reaches rank 3.",
            "market": "Where settlers spend their middays. Wanted from rank 4.",
            "well": "Fresh water for everyone. Wanted from rank 5.",
            "lighthouse": "A light for the coast. Only on coast or island land.",
            "unmapped_outpost": "The outpost at the gate into the Unmapped.",
            "wall_of_runs": "Where your deepest runs into the Unmapped are carved.",
            "town_hall": "The heart of the town, and worth the most rank of any building.",
            "war_banner": "Raiders gather in front of it. Put it where you want the fights to happen.",
            "first_tent": "Where you slept the first night.", "mailbox": "Your town's own mailbox.",
            "town_board": "The town's notice board.", "unmapped_gate": "The way into the Unmapped.",
            "cleared_marker": "Marks land being cleared."}.get(k) or _rank_line(item_id)


def _rank_line(item_id):
    from world.town.rank import worth
    n = worth(item_id)
    return f"Worth {n} rank point{'s' if n != 1 else ''} once it's built." if n else ""
