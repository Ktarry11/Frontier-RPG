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


def build_cost(item_id):
    from world.town.catalog import kind_of
    return BUILD.get(item_id) or BUILD.get(kind_of(item_id))


def is_building(item_id):
    return build_cost(item_id) is not None


# ---------------------------------------------------------------------- props
def prop_fragments(item):
    """Charted Fragments to unlock a prop, by how big it's drawn. Once unlocked it's placed freely."""
    h = float(item.get("height", 1))
    return 5 if h <= 1.5 else 10 if h <= 2.5 else 20 if h <= 4 else 30


# ---------------------------------------------------------------------- clearing
CLEAR_DAYS = 1.0
#: per wild thing standing on the chunk
CLEAR_PAYS = {"tree": {"town_timber": 6}, "rock": {"town_stone": 5}, "debris": {"town_iron": 1, "town_cloth": 1}}


def clear_gold(state):
    """Gold to clear the next chunk: a little more for each one already cleared past the first clearing."""
    from world.town.state import START_CHUNKS
    extra = max(0, len(state.chunks) - len(START_CHUNKS))
    return 10 + 5 * extra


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
