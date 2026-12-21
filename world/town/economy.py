"""What building costs, how long it takes, and what clearing land pays (claude/unmapped_town_design.md, 3.1 and 3.3).

Kyle, 11 Dec 2026:
  * buildings cost gold and plain TOWN GOODS, "not biome specific. dont complicte it": Timber, Stone, Cloth and
    Iron Fittings;
  * clearing a chunk of land costs gold and a market day, and pays town goods by what stood on it (trees timber, rocks
    stone, debris the odd fitting and scrap of cloth);
  * a cabin takes 2 to 3 market days, the bigger buildings longer;
  * props are bought once with the Unmapped's currency, CHARTED FRAGMENTS, priced by size, then placed freely.

Numbers are first passes for tuning. Gold here is in gold pieces; the party holds copper (100 x 100 per gold).

The goods are materials like the Frontier Mark, but they live here rather than in data/gathering/materials.json
(dozens of builder tools rewrite that file), and world/gathering_manager.py adds them on load.
"""
import math
GOLD = 10000      # copper per gold

#: id -> material record. Each has its own icon at assets/gathering_nodes/reagents/<id>.png (sheet TI1,
#: claude/town_goods_icon_prompt.md, 11 Dec 2026).
GOODS = {
    "town_timber": {"name": "Timber",
                    "description": "Rough-sawn beams and boards, the bones of every building in your town."},
    "town_stone": {"name": "Stone", "description": "Fieldstone split and squared for foundations, chimneys and walls."},
    "town_cloth": {"name": "Cloth",
                   "description": "Heavy canvas and sacking for roofs, awnings, tents and everything in between."},
    "town_iron": {"name": "Iron Fittings",
                  "description": "Nails, hinges, brackets and bands. Nothing in your town stands up without them."},
    # raw goods for the production chains (world/town/production.py); icons from sheet TI2
    "town_logs": {"name": "Logs", "description": "Felled trunks, trimmed and stacked. The sawmill turns them into "
                                                 "Timber."},
    "town_rough_stone": {"name": "Rough Stone",
                         "description": "Raw stone straight from the quarry face. The workshop dresses it into "
                                        "building Stone."},
    "town_ore": {"name": "Raw Ore", "description": "Iron-bearing rock from the mine. The smithy works it into Iron "
                                                   "Fittings."},
    "town_flax": {"name": "Flax", "description": "Bundled flax stalks from the fields. The tailor's loft weaves it "
                                                 "into Cloth."},
    "charted_fragment": {"name": "Charted Fragment",
                         "description": "A shard of something mapped where nothing should be. The Unmapped pays in "
                                        "them, and your town spends them."},
}


def material_records():
    """The goods as gathering-manager material records."""
    return {gid: {"name": g["name"], "material_type": "reagent", "profession": "trade_goods", "tier": "town",
                  "description": g["description"], "stack_limit": 9999, "vendor_price": 0, "sell_price": 0,
                  "icon_id": gid}
            for gid, g in GOODS.items()}


# ---------------------------------------------------------------------- buildings
#: item id -> {"gold", "goods": {good: n}, "fragments", "days"} (market days to build)
BUILD = {
    "first_tent": {"gold": 0, "goods": {}, "days": 0},
    "cabin": {"gold": 25, "goods": {"town_timber": 40, "town_stone": 15, "town_cloth": 10, "town_iron": 5}, "days": 2.5},
    "workshop": {"gold": 30, "goods": {"town_timber": 50, "town_stone": 10, "town_iron": 10}, "days": 3},
    "house": {"gold": 100, "goods": {"town_timber": 80, "town_stone": 60, "town_cloth": 20, "town_iron": 15},
              "days": 6},
    "manor": {"gold": 500, "goods": {"town_timber": 200, "town_stone": 200, "town_cloth": 60, "town_iron": 50},
              "fragments": 100, "days": 14},
    "mailbox": {"gold": 5, "goods": {"town_timber": 10, "town_iron": 2}, "days": 1},
    "town_board": {"gold": 10, "goods": {"town_timber": 20, "town_cloth": 5}, "days": 1},
    "cleared_marker": {"gold": 0, "goods": {"town_timber": 5}, "days": 0.5},
    "unmapped_gate": {"gold": 0, "goods": {}, "days": 0},
    "waystone": {"gold": 0, "goods": {}, "days": 0},
    "war_banner": {"gold": 4, "goods": {"town_timber": 4, "town_cloth": 4}, "days": 0},
    # working and public buildings (world/town/production.py), in every style the catalogue offers
    "inn": {"gold": 60, "goods": {"town_timber": 100, "town_stone": 50, "town_cloth": 30, "town_iron": 10}, "days": 4},
    "farm": {"gold": 20, "goods": {"town_timber": 40, "town_stone": 10, "town_iron": 4}, "days": 2},
    "sawmill": {"gold": 20, "goods": {"town_timber": 30, "town_stone": 20, "town_iron": 6}, "days": 2},
    "quarry": {"gold": 20, "goods": {"town_timber": 35, "town_iron": 8}, "days": 2},
    "smithy": {"gold": 40, "goods": {"town_timber": 40, "town_stone": 40, "town_iron": 15}, "days": 3},
    "dock": {"gold": 30, "goods": {"town_timber": 60, "town_stone": 10, "town_iron": 10}, "days": 3},
    "market": {"gold": 15, "goods": {"town_timber": 30, "town_cloth": 15}, "days": 1.5},
    "well": {"gold": 10, "goods": {"town_stone": 30, "town_iron": 2}, "days": 1},
}


#: ROUND 2 (sheets TB2 to TB4). Homes cost by size (1 cottage, 2 family house, 3 two-storey, 4 large house): size 2
#: is the cabin's price and size 3 the house's. Unmapped-style pieces add Charted Fragments on top (UNMAPPED_FRAGMENTS).
HOME_BUILD = {
    1: {"gold": 15, "goods": {"town_timber": 25, "town_stone": 10, "town_cloth": 5, "town_iron": 3}, "days": 2},
    2: {"gold": 25, "goods": {"town_timber": 40, "town_stone": 15, "town_cloth": 10, "town_iron": 5}, "days": 2.5},
    3: {"gold": 100, "goods": {"town_timber": 80, "town_stone": 60, "town_cloth": 20, "town_iron": 15}, "days": 6},
    4: {"gold": 180, "goods": {"town_timber": 130, "town_stone": 100, "town_cloth": 30, "town_iron": 25}, "days": 9},
}
_HALL = {"gold": 40, "goods": {"town_timber": 50, "town_stone": 30, "town_cloth": 5, "town_iron": 10}, "days": 3}
BUILD.update({
    # a hall for every profession
    **{k: dict(_HALL) for k in ("alchemist_lab", "tannery", "carpenter", "engineer_shop", "jeweller",
                                 "enchanter_tower", "rune_yard", "cookhouse", "smokehouse", "hunting_lodge",
                                 "herb_garden")},
    "tailor_loft": {"gold": 40, "goods": {"town_timber": 50, "town_stone": 20, "town_cloth": 20, "town_iron": 8},
                    "days": 3},
    "mine": {"gold": 50, "goods": {"town_timber": 40, "town_stone": 10, "town_iron": 15}, "days": 3},
    "woodcutter": {"gold": 20, "goods": {"town_timber": 20, "town_stone": 5, "town_iron": 5}, "days": 1.5},
    # working and comfort buildings
    "apiary": {"gold": 15, "goods": {"town_timber": 25, "town_cloth": 5}, "days": 1.5},
    "windmill": {"gold": 60, "goods": {"town_timber": 50, "town_stone": 60, "town_cloth": 20, "town_iron": 8},
                 "days": 4},
    "granary": {"gold": 30, "goods": {"town_timber": 60, "town_stone": 15, "town_iron": 5}, "days": 2.5},
    "bakery": {"gold": 40, "goods": {"town_timber": 30, "town_stone": 50, "town_iron": 6}, "days": 3},
    "brewery": {"gold": 45, "goods": {"town_timber": 60, "town_stone": 20, "town_iron": 15}, "days": 3},
    "stable": {"gold": 35, "goods": {"town_timber": 70, "town_stone": 10, "town_iron": 8}, "days": 3},
    "watermill": {"gold": 60, "goods": {"town_timber": 50, "town_stone": 50, "town_iron": 12}, "days": 4},
    # civic
    "town_hall": {"gold": 300, "goods": {"town_timber": 150, "town_stone": 150, "town_cloth": 40, "town_iron": 40},
                  "days": 10},
    "watchtower": {"gold": 40, "goods": {"town_timber": 60, "town_stone": 30, "town_iron": 8}, "days": 3},
    "barracks": {"gold": 80, "goods": {"town_timber": 80, "town_stone": 60, "town_iron": 25}, "days": 5},
    "gatehouse": {"gold": 70, "goods": {"town_timber": 40, "town_stone": 100, "town_iron": 20}, "days": 5},
    "bathhouse": {"gold": 70, "goods": {"town_timber": 30, "town_stone": 90, "town_cloth": 10, "town_iron": 10},
                  "days": 4},
    "shrine": {"gold": 30, "goods": {"town_stone": 50, "town_cloth": 5}, "days": 2},
    "schoolhouse": {"gold": 50, "goods": {"town_timber": 70, "town_stone": 20, "town_iron": 6}, "days": 3},
    "healer_house": {"gold": 50, "goods": {"town_timber": 30, "town_stone": 50, "town_cloth": 15, "town_iron": 5},
                     "days": 3},
    "stage": {"gold": 40, "goods": {"town_timber": 70, "town_cloth": 30, "town_iron": 6}, "days": 3},
    "bandstand": {"gold": 30, "goods": {"town_timber": 40, "town_stone": 10, "town_iron": 6}, "days": 2},
    "warehouse": {"gold": 40, "goods": {"town_timber": 90, "town_stone": 20, "town_iron": 10}, "days": 3},
    "strongroom": {"gold": 120, "goods": {"town_stone": 120, "town_iron": 40}, "days": 6},
    "lighthouse": {"gold": 120, "goods": {"town_stone": 140, "town_cloth": 5, "town_iron": 20}, "days": 7},
    "sparring_ring": {"gold": 20, "goods": {"town_timber": 40, "town_iron": 4}, "days": 1.5},
    "festival_pavilion": {"gold": 50, "goods": {"town_timber": 40, "town_cloth": 60, "town_iron": 6}, "days": 2},
    "gazebo": {"gold": 25, "goods": {"town_timber": 35, "town_stone": 10}, "days": 1.5},
    "unmapped_outpost": {"gold": 60, "goods": {"town_timber": 50, "town_stone": 30, "town_iron": 15},
                         "fragments": 25, "days": 3},
    "wall_of_runs": {"gold": 80, "goods": {"town_stone": 120, "town_iron": 10}, "fragments": 25, "days": 4},
    # the Unmapped style: pieces of other places, paid for with what you bring back from the deep
    "um_hall": {"gold": 150, "goods": {"town_timber": 80, "town_stone": 100, "town_iron": 30}, "fragments": 100,
                "days": 7},
    "seam_tower": {"gold": 100, "goods": {"town_stone": 120, "town_iron": 20}, "fragments": 80, "days": 6},
    "floating_shrine": {"gold": 60, "goods": {"town_stone": 60, "town_cloth": 10}, "fragments": 60, "days": 4},
    "um_inn": {"gold": 120, "goods": {"town_timber": 120, "town_stone": 60, "town_cloth": 30, "town_iron": 10},
               "fragments": 120, "days": 6},
})
UNMAPPED_FRAGMENTS = {1: 30, 2: 40, 3: 60, 4: 90}


#: Kyle, 18 Dec 2026: "some of the buildings are too expensive? like 20g for a quarry ... maybe half the gold cost".
#: Every building's gold is halved here (rounded up), goods and Fragments untouched; the tables above stay the record.
GOLD_SCALE = 0.5


def _scaled(cost):
    if cost is None:
        return None
    out = dict(cost)
    g = int(out.get("gold", 0) or 0)
    if g:
        out["gold"] = max(1, math.ceil(g * GOLD_SCALE))
    return out


def build_cost(item_id):
    from world.town.catalog import kind_of, get
    if item_id in BUILD:
        return _scaled(BUILD[item_id])
    it = get(item_id) or {}
    if it.get("kind") == "home" and it.get("size") in HOME_BUILD:
        cost = dict(HOME_BUILD[it["size"]])
        if it.get("style") == "unmapped":
            cost["fragments"] = UNMAPPED_FRAGMENTS[it["size"]]
        return _scaled(cost)
    return _scaled(BUILD.get(kind_of(item_id)))


def is_building(item_id):
    return build_cost(item_id) is not None


# ---------------------------------------------------------------------- props
def prop_fragments(item):
    """Charted Fragments to unlock a prop, by how big it's drawn. Once unlocked it's placed freely."""
    h = float(item.get("height", 1))
    return 5 if h <= 1.5 else 10 if h <= 2.5 else 20 if h <= 4 else 30 if h <= 7 else 50


# ---------------------------------------------------------------------- clearing
CLEAR_DAYS = 1.0
#: per wild thing standing on the chunk
CLEAR_PAYS = {"tree": {"town_timber": 6}, "rock": {"town_stone": 5}, "debris": {"town_iron": 1, "town_cloth": 1}}


def clear_gold(state):
    """Gold to clear the next chunk: 5g, then 10g, then 5g more for each after that (Kyle, 18 Dec 2026: "start with 5g
    for first land, then 10g, then go from there slowly up").

    Chunks still being cleared count as well as the ones already done. Before that, the price only rose when a
    clearing FINISHED, so every chunk round the town could be queued at once for the opening price."""
    from world.town.state import START_CHUNKS
    n = max(0, len(state.chunks) - len(START_CHUNKS)) + len(getattr(state, "clearing", {}) or {})
    return 5 if n == 0 else 10 + 5 * (n - 1)


def clear_pays(kinds):
    """Town goods for clearing a chunk, given the kinds of wild thing that stood on it ([tree, rock, ...])."""
    out = {}
    for k in kinds:
        for g, n in CLEAR_PAYS.get(k, {}).items():
            out[g] = out.get(g, 0) + n
    return out


# ---------------------------------------------------------------------- paying
class Wallet:
    """The party's gold and the hero's town goods and fragments, for the town to spend."""

    def __init__(self, party, hero):
        self.party, self.hero = party, hero

    def count(self, good):
        return int(self.hero.get_material_quantity(good)) if self.hero is not None else 0

    def gold(self):
        return int(getattr(self.party, "copper", 0) or 0) // GOLD

    def short(self, gold=0, goods=None, fragments=0):
        """What's missing, as a short line, or None if it can all be paid."""
        lack = []
        if gold and int(getattr(self.party, "copper", 0) or 0) < gold * GOLD:
            lack.append(f"{gold - self.gold()}g")
        for g, n in (goods or {}).items():
            have = self.count(g)
            if have < n:
                lack.append(f"{n - have} {GOODS[g]['name']}")
        if fragments and self.count("charted_fragment") < fragments:
            lack.append(f"{fragments - self.count('charted_fragment')} Charted Fragments")
        return ", ".join(lack) or None

    def pay(self, gold=0, goods=None, fragments=0):
        if self.short(gold, goods, fragments):
            return False
        if gold:
            self.party.remove_currency(gold * GOLD)
        for g, n in (goods or {}).items():
            if n:
                self.hero.consume_material(g, n)
        if fragments:
            self.hero.consume_material("charted_fragment", fragments)
        return True

    def give(self, goods):
        from world.gathering_manager import get_gathering_node_manager
        gm = get_gathering_node_manager()
        for g, n in goods.items():
            if n <= 0:
                continue
            mat = gm.make_material_instance(g)
            if mat is not None:
                mat.quantity = n
                self.hero.add_material(mat)
