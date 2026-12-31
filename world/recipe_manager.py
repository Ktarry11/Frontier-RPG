"""
Recipe scrolls / pattern items (Oct 2026).

A recipe scroll is a normal Item with recipe_id and recipe_profession set.
It sits in the player's inventory like any other item; right-clicking it
calls character.learn_recipe(). If the player doesn't have the required
skill yet they can still CARRY it — they just can't learn it until they do
(exactly like WoW patterns you loot early but can't use until higher skill).

Sources of recipe scrolls:
  - "trainer"  — bought from a trainer of the trade, one recipe at a time, once the skill reaches it
                  (no scroll item involved; world/profession_manager.buy_recipe)
  - "drop"     — world drop from a specific creature or random mob
  - "vendor"   — sold by a specific vendor NPC in a specific town
  - "quest"    — rewarded by completing a specific quest

This module provides:
  make_recipe_scroll()  — build an Item that IS a recipe scroll
  get_recipe_info()     — look up a recipe's metadata across all professions

The loot system, vendor system, and quest system all call make_recipe_scroll()
to produce the Item they then hand to the player.
"""

from pathlib import Path
import json

# All profession recipe sources, lazy-loaded
_RECIPE_SOURCES: dict | None = None


def _load_all_recipes() -> dict:
    """Returns {recipe_id: (profession, recipe_dict)} across all professions."""
    global _RECIPE_SOURCES
    if _RECIPE_SOURCES is not None:
        return _RECIPE_SOURCES

    repo = Path(__file__).parent.parent
    _RECIPE_SOURCES = {}

    # Flat recipe files (one profession per file)
    flat_files = {
        "blacksmithing": repo / "data/blacksmithing/recipes.json",
        "leatherworking": repo / "data/leatherworking/recipes.json",
        "jewelcrafting": repo / "data/jewelcrafting/recipes.json",
        "enchanting": repo / "data/enchanting/recipes.json",
        "runecrafting": repo / "data/runecrafting/recipes.json",
    }
    for prof, path in flat_files.items():
        if path.exists():
            data = json.loads(path.read_text(encoding="utf-8"))
            for rid, recipe in data.get("recipes", {}).items():
                if not rid.startswith("_"):
                    _RECIPE_SOURCES[rid] = (prof, recipe)

    # Nested crafting file (multiple professions)
    crafting_path = repo / "data/crafting/recipes.json"
    if crafting_path.exists():
        data = json.loads(crafting_path.read_text(encoding="utf-8"))
        for prof, prof_data in data.get("professions", {}).items():
            for rid, recipe in prof_data.get("recipes", {}).items():
                if not rid.startswith("_"):
                    _RECIPE_SOURCES[rid] = (prof, recipe)

    return _RECIPE_SOURCES


def shut(recipe) -> bool:
    """Is this out of a country that hasn't opened yet (world/zone_gates.sealed)? A trainer doesn't mention it, and it isn't in a list or on the auction house."""
    need = (recipe or {}).get("needs_zone")
    if not need:
        return False
    from world.zone_gates import sealed
    return sealed(need)


def all_recipes_by_source(source: str) -> dict:
    """{recipe_id: (profession, recipe)} for every recipe whose `source` field matches.

    "trainer" recipes are handed over by visiting a trainer, "drop" ones are supposed to be found on
    a corpse, "vendor" ones bought from somebody who stocks patterns. The latter two had no reader at
    all until entities/recipe_drops.py and the hidden-vendor pass, which is why 192 recipes were
    labelled as world drops and none of them were obtainable. A recipe with no source field is
    treated as trainer-taught, matching Character._migrate_known_recipes.
    """
    return {rid: (prof, r) for rid, (prof, r) in _load_all_recipes().items()
            if r.get("source", "trainer") == source}


def get_recipe_info(recipe_id: str) -> tuple[str, dict] | tuple[None, None]:
    """Returns (profession, recipe_dict) or (None, None) if not found."""
    all_recipes = _load_all_recipes()
    result = all_recipes.get(recipe_id)
    if result is None:
        return None, None
    return result


def recipe_rarity(recipe) -> str:
    """The rarity of what a recipe teaches: its item's, or for an enchanting formula its enchantment's standing."""
    out = (recipe or {}).get("output") or {}
    mid = str(out.get("material_id", ""))
    if out.get("kind") == "material" and mid.startswith("enchant_"):
        try:
            from world import enchanting as EN
            e = EN.enchant(mid) or {}
        except Exception:
            e = {}
        if e.get("proc"):
            return "epic"
        if e.get("tier", 0) >= 6:
            return "rare"
        return "uncommon" if e.get("hybrid") else "common"
    if out.get("kind") == "material":
        # a rune script takes its rune's standing: a capstone is epic, the third rank rare, the second uncommon
        try:
            import json as _json
            runes = _json.loads((Path(__file__).resolve().parent.parent / "data/runecrafting/runes.json")
                                .read_text(encoding="utf-8"))
            rune = (runes.get("runes", runes) or {}).get(mid)
        except Exception:
            rune = None
        if isinstance(rune, dict):
            if rune.get("capstone"):
                return "epic"
            return {3: "rare", 2: "uncommon"}.get(int(rune.get("rank") or 1), "common")
    r = (out.get("item") or {}).get("rarity") or out.get("rarity") or "common"
    return r if r in ("poor", "common", "uncommon", "rare", "epic", "legendary") else "common"


def make_recipe_scroll(recipe_id: str) -> "Item | None":
    """Build an Item that represents a learnable recipe scroll.

    The item:
    - slot = "recipe"  (non-equippable, lives in inventory as a usable item)
    - rarity derived from the recipe's output rarity (common recipe → poor scroll,
      uncommon → common, rare → uncommon — the scroll is worth less than the gear)
    - name = "Recipe: <recipe name>" (WoW convention)
    - recipe_id and recipe_profession set (used by UI to call learn_recipe)
    - skill_required stored as required_level proxy so inventory tooltip can show
      "Requires Blacksmithing 75" without the UI needing to look up the recipe

    Returns None if recipe_id is unknown.
    """
    from entities.item import Item

    profession, recipe = get_recipe_info(recipe_id)
    if recipe is None:
        return None

    out = recipe.get("output", {})
    recipe_name = recipe.get("name", recipe_id)
    skill_req = recipe.get("skill_required", 0)

    # Scroll rarity: one step below the gear it teaches (common gear → poor scroll is too harsh,
    # use common for everything up through uncommon gear, uncommon scroll for rare gear).
    # Scroll rarity is the rarity of what it teaches (Kyle, 11 Dec 2026: "Recipe scrolls should 100% be priced by
    # what it makes and also rarity"): an epic pattern is an epic scroll. A formula takes its enchantment's standing:
    # a proc enchantment is epic, a level-60 one rare, a hybrid uncommon.
    scroll_rarity = recipe_rarity(recipe)

    # item_level proxy: map skill_required to effective ilvl so the scroll
    # appears in appropriately-levelled loot pools / vendor lists.
    item_level = max(1, int(skill_req * 60 / 300) + 1)

    # Sell price: modest — recipe scrolls shouldn't be vendor-fodder but
    # they're not gear either. Roughly 1 silver per 10 skill points.
    sell_price = max(1, skill_req // 10) * 10  # in copper (1s = 100c)

    prefix = _profession_prefix(profession)
    display_name = f"{prefix}: {recipe_name}"

    flavor = (
        f"Teaches you how to craft {recipe_name}. "
        f"Requires {profession.replace('_', ' ').title()} ({skill_req})."
    )

    # ONE ICON PER PROFESSION, REUSED. Kyle, 2026-10-28: "we can do wow style and reuse heavily."
    # assets/icons/recipes holds a scroll for each profession plus a default; 192 scrolls, 8 files.
    # Without this every recipe scroll rendered as a rarity-coloured box, because slot "recipe" is
    # not in gear_icons' prefix table and should not be - a scroll is not a piece of gear.
    icon_id = scroll_icon(profession, recipe)

    return Item(
        item_id=f"recipe_scroll_{recipe_id}",
        icon_id=icon_id,
        name=display_name,
        slot="recipe",          # special non-equip slot; inventory screen renders these as usables
        item_level=item_level,
        rarity=scroll_rarity,
        required_level=1,       # character level gate; actual gate is profession skill
        sell_price=sell_price,
        flavor_text=flavor,
        recipe_id=recipe_id,
        recipe_profession=profession,
    )


#: skill grades for the scroll's look (Kyle's recipe sheets, docs/enchanting_recipe_art_prompts.md): apprentice to master
_GRADES = (75, 150, 225, 300)


def scroll_icon(profession: str, recipe: dict) -> str:
    """The recipe scroll's picture: the profession's scroll at the recipe's skill grade, found (a drop) or bought (a
    vendor's or a faction's), or its epic scroll for an epic. Kyle, 17 Nov 2026: "They dont need to be unique but they
    should be similar.....like each professions get about 6-8 unique ones". Falls back, in order, to the same grade
    the other way, the profession's one old picture, and the default scroll, so a missing picture never shows blank
    (every sheet, RC1 included, has landed since 20 Nov 2026)."""
    folder = Path(__file__).parent.parent / "assets" / "icons" / "recipes"
    prof = "woodworking" if profession == "woodcutting" else profession
    out = recipe.get("output", {})
    rarity = out.get("rarity") or (out.get("item") or {}).get("rarity")
    grade = 1 + sum(recipe.get("skill_required", 0) >= g for g in _GRADES)
    way = "bought" if recipe.get("source") == "vendor" else "found"
    other = "found" if way == "bought" else "bought"
    tries = ([f"recipe_{prof}_epic", f"recipe_{prof}_5_{way}", f"recipe_{prof}_5_{other}"] if rarity == "epic" else [])
    tries += [f"recipe_{prof}_{grade}_{way}", f"recipe_{prof}_{grade}_{other}", f"recipe_{profession}", "recipe_default"]
    for t in tries:
        if (folder / f"{t}.png").exists():
            return t
    return "recipe_default"


def _profession_prefix(profession: str) -> str:
    """WoW-style prefix for the recipe scroll name."""
    return {
        "blacksmithing": "Plans",
        "leatherworking": "Pattern",
        "tailoring": "Pattern",
        "alchemy": "Recipe",
        "woodworking": "Schematic",
        "cooking": "Recipe",
        "engineering": "Schematic",
        "jewelcrafting": "Design",
        "enchanting": "Formula",
        "runecrafting": "Rune Script",
    }.get(profession, "Recipe")


def scrolls_for_source(source: str, profession: str | None = None) -> list[str]:
    """Return all recipe_ids with the given source (and optionally profession).

    Useful for seeding vendor inventories and loot tables:
      vendor_recipes = scrolls_for_source("vendor", "blacksmithing")
      world_drops    = scrolls_for_source("drop")
    """
    all_recipes = _load_all_recipes()
    result = []
    for rid, (prof, recipe) in all_recipes.items():
        if profession and prof != profession:
            continue
        if recipe.get("source") == source:
            result.append(rid)
    return result


_recipe_manager_singleton = None


def get_recipe_manager():
    global _recipe_manager_singleton
    if _recipe_manager_singleton is None:
        _recipe_manager_singleton = _RecipeManagerSingleton()
    return _recipe_manager_singleton


class _RecipeManagerSingleton:
    """Thin wrapper so other modules can call get_recipe_manager().make_recipe_scroll(id)
    without importing the module-level function directly."""
    make_recipe_scroll = staticmethod(make_recipe_scroll)
    get_recipe_info = staticmethod(get_recipe_info)
    scrolls_for_source = staticmethod(scrolls_for_source)


def trainer_recipe_book(profession: str) -> dict:
    """{recipe_id: recipe} for one trade, read from the manager that crafts it (the same dicts the
    professions screen lists), so what is taught is exactly what can be made."""
    try:
        from world.crafting_manager import get_crafting_manager
        cm = get_crafting_manager()
        if profession in cm.professions():
            return cm.all_recipes(profession)
        if profession == "blacksmithing":
            from world.blacksmithing_manager import get_blacksmithing_manager
            return get_blacksmithing_manager().recipes
        if profession == "leatherworking":
            from world.leatherworking_manager import get_leatherworking_manager
            return get_leatherworking_manager().recipes
    except Exception:
        pass
    return {}


def not_learned_text(recipe: dict, profession: str | None = None) -> str:
    """Why a recipe your skill has reached still can't be made: you haven't got it. A trainer recipe is
    bought from a trainer of the trade; a pattern is found (a drop, a vendor, a quest)."""
    where = {"drop": "found on a creature", "vendor": "bought from a vendor", "quest": "earned from a quest"}.get(
        recipe.get("source"))
    if where is None:
        if not profession:
            return "You haven't learned that recipe. Buy it from a trainer."
        trade = profession.replace("_", " ").title()
        return f"You haven't learned that recipe. Buy it from {'an' if trade[0] in 'AEIOU' else 'a'} {trade} trainer."
    return f"You haven't learned that recipe. It is {where}."


#: what a quality multiplies a recipe's shop price by
SHOP_QUALITY = {"common": 1.0, "uncommon": 1.5, "rare": 3.0, "epic": 10.0, "legendary": 25.0}


def shop_price(item):
    """What a shop asks for a recipe: its trade's skill, then its quality. They were all skill times four coppers, so an epic pattern for a
    level 60 raider's trousers cost 13 silver, the same as a white one (tools/feel.py, 24 Dec 2026)."""
    _prof, r = get_recipe_info(getattr(item, "recipe_id", None))
    skill = int((r or {}).get("skill_required") or 0)
    if skill < 50:
        return 0                                            # a beginner's page keeps its few coppers
    return int(100 * (skill / 25) ** 2.3 * SHOP_QUALITY.get(getattr(item, "rarity", "common"), 1.0))
