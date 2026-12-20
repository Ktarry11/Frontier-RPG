"""Links in co-op chat: a piece of gear, a recipe, or a whole profession (ui/coop_links.py draws them).

Kyle's answer (claude/coop_design.md, question 29): "Being able to link stuff in chat (recipes, gear, etc...also
professions - like a certain crafting recipe we can make and it shows output and materials)".

A chat line carries up to three links beside its text, and the text holds each one's label in brackets, so a
line reads "anyone need [Ironbark Greaves]?" and the bracketed part shows in the item's colour and opens a card
when clicked. Three kinds:
  gear    the item itself, packed the way trades pack it (world/market/goods.py). Only ever shown: a link is a
          picture of an item, never an item, so nothing a link carries can reach anyone's bags.
  recipe  a recipe id; the card is the same recipe card as the bags and the vendors: what it makes, what that does,
          the materials, the skill.
  prof    a profession, its skill, and every recipe the sender knows in it; the card lists them, each with its own
          recipe card on hover, marked where you know it too.

Whatever arrives is checked before it's kept: unknown kinds, unknown recipes and anything that won't build an
item are dropped, and a profession's list is cut to recipes that exist and to MAX_PROF_RECIPES.
"""
MAX_LINKS = 3
MAX_PROF_RECIPES = 600
_RARITIES = ("poor", "common", "uncommon", "rare", "epic", "legendary")


# ---------------------------------------------------------------------------- making links
def gear_link(obj):
    from world.market import goods as G
    good = G.pack(obj)
    return {"k": "gear", "good": good, "label": G.name(good)}


def recipe_link(recipe_id):
    from world.recipe_manager import get_recipe_info
    prof, data = get_recipe_info(recipe_id)
    if not data:
        return None
    return {"k": "recipe", "id": recipe_id, "label": recipe_name(recipe_id)}


def prof_link(character, profession):
    from world.recipe_manager import get_recipe_info
    known = sorted(r for r in (getattr(character, "known_recipes", None) or ())
                   if (get_recipe_info(r)[0] or "") == profession)
    return {"k": "prof", "prof": profession, "skill": int((character.profession_skills or {}).get(profession, 0)),
            "tier": int((getattr(character, "profession_tiers", None) or {}).get(profession, 0)),
            "recipes": known[:MAX_PROF_RECIPES], "label": prof_label(profession)}


def tier_for(link):
    """A profession link's tier (Apprentice, Journeyman...): as sent, and never one whose cap is under its skill."""
    from entities.character import Character
    caps = Character.PROFESSION_TIER_CAPS
    skill = int(link.get("skill") or 0)
    fits = next((i for i, c in enumerate(caps) if c >= skill), len(caps) - 1)
    try:
        sent = int(link.get("tier"))
    except (TypeError, ValueError):
        sent = 0
    return max(fits, min(len(caps) - 1, max(0, sent)))


def prof_label(profession):
    return str(profession).replace("_", " ").title()


def recipe_name(recipe_id):
    from world.recipe_manager import get_recipe_info
    _p, data = get_recipe_info(recipe_id)
    return (data or {}).get("name") or str(recipe_id).replace("_", " ").title()


# ---------------------------------------------------------------------------- what arrives
def clean(links):
    """The links of a chat line from a friend, checked: a list of at most MAX_LINKS good links."""
    out = []
    if not isinstance(links, list):
        return out
    for link in links[:MAX_LINKS]:
        if not isinstance(link, dict):
            continue
        k = link.get("k")
        try:
            if k == "gear":
                from world.market import goods as G
                good = link.get("good")
                if not isinstance(good, dict) or not isinstance(good.get("data"), dict):
                    continue
                G.unpack(good)                               # must build; the object is thrown away
                out.append({"k": "gear", "good": good, "label": G.name(good)[:60]})
            elif k == "recipe":
                made = recipe_link(str(link.get("id") or ""))
                if made:
                    out.append(made)
            elif k == "prof":
                from world.recipe_manager import get_recipe_info
                prof = str(link.get("prof") or "")[:40]
                ids = [str(r) for r in (link.get("recipes") or [])[:MAX_PROF_RECIPES]]
                ids = [r for r in ids if (get_recipe_info(r)[0] or "") == prof]
                made = {"k": "prof", "prof": prof, "skill": max(0, int(link.get("skill") or 0)),
                        "recipes": ids, "label": prof_label(prof)}
                made["tier"] = tier_for({"tier": link.get("tier"), "skill": made["skill"]})
                out.append(made)
        except Exception:                                    # noqa: BLE001 - a bad link is dropped, never the line
            continue
    return out


# ---------------------------------------------------------------------------- showing them
def rarity(link):
    if link["k"] == "gear":
        from world.market import catalog as C
        try:
            r = C.rarity_of(link["good"])
        except Exception:                                    # noqa: BLE001
            r = "common"
        return r if r in _RARITIES else "common"
    if link["k"] == "recipe":
        return recipe_rarity(link["id"])
    return None


def recipe_rarity(recipe_id):
    from world.recipe_manager import get_recipe_info, recipe_rarity as rr
    _p, data = get_recipe_info(recipe_id)
    try:
        return rr(data)
    except Exception:                                        # noqa: BLE001
        return "common"


def colour(link):
    """The colour the bracketed label is drawn in."""
    from ui.market_widgets import RARITY_COLOUR
    if link["k"] == "prof":
        return (255, 214, 120)
    return RARITY_COLOUR.get(rarity(link), (240, 240, 240))


def recipe_card(recipe_id, viewer=None, who=None):
    """[(text, colour)] for a recipe: its name, then the same lines as the recipe card everywhere else."""
    from types import SimpleNamespace

    from ui.market_widgets import RARITY_COLOUR
    from ui.recipe_tooltip import recipe_lines
    from world.recipe_manager import get_recipe_info
    prof, _data = get_recipe_info(recipe_id)
    out = [(recipe_name(recipe_id), RARITY_COLOUR.get(recipe_rarity(recipe_id), (240, 240, 240)))]
    scroll = SimpleNamespace(recipe_id=recipe_id, recipe_profession=prof)
    out += [(t, c) for t, c in recipe_lines(scroll, viewer, show_state=False) if t is not None]
    out = [(t.replace("Teaches you to make: ", "Makes: "), c) for t, c in out]
    if who:
        out.append(("", (160, 160, 170)))
        out.append((f"{who} can make this.", (120, 200, 255)))
    if viewer is not None:
        knows = getattr(viewer, "knows_recipe", None)
        if knows and knows(recipe_id):
            out.append(("You can make this too.", (140, 220, 160)))
    return out


def card_lines(link, viewer=None, who=None):
    """[(text, colour)] for a gear or recipe link's card (a profession gets its own list, ui/coop_links.py)."""
    if link["k"] == "gear":
        from ui.market_widgets import good_lines
        return [(t, c) for t, c in good_lines(link["good"], viewer) if not str(t).startswith("__coins__")]
    if link["k"] == "recipe":
        return recipe_card(link["id"], viewer, who)
    return [(f"{link['label']} ({link.get('skill', 0)})", colour(link))]


def spans(text, links):
    """Split a line into [(piece, link or None)], each link matched to the first "[label]" not yet used."""
    out, i = [], 0
    for link in links or ():
        tag = f"[{link['label']}]"
        j = text.find(tag, i)
        if j < 0:
            continue
        if j > i:
            out.append((text[i:j], None))
        out.append((tag, link))
        i = j + len(tag)
    if i < len(text):
        out.append((text[i:], None))
    return out
