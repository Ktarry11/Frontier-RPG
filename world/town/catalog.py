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
    "first_tent": {"name": "Your First Tent", "sprite": B + "tb_first_tent.png", "height": 4, "solid": 0.5,
                   "style": "timber"},
    "cabin": {"name": "Cabin", "sprite": B + "tb_cabin.png", "height": 5, "solid": 0.55, "style": "timber"},
    "house": {"name": "House", "sprite": B + "tb_house.png", "height": 6.5, "solid": 0.55, "style": "stone"},
    "manor": {"name": "Manor", "sprite": B + "tb_manor.png", "height": 8, "solid": 0.55, "style": "stone"},
    "workshop": {"name": "Workshop", "sprite": B + "tb_workshop.png", "height": 5, "solid": 0.5, "style": "timber"},
    "mailbox": {"name": "Mailbox", "sprite": B + "tb_mailbox.png", "height": 2.5, "solid": 0.25, "style": "timber"},
    "town_board": {"name": "Town Board", "sprite": B + "tb_town_board.png", "height": 3.5, "solid": 0.3,
                   "style": "timber", "mirror": False},
    "unmapped_gate": {"name": "The Unmapped Gate", "sprite": B + "tb_unmapped_gate.png", "height": 6, "solid": 0.35,
                      "style": None, "unique": True},
    "cleared_marker": {"name": "Survey Stake", "sprite": B + "tb_cleared_marker.png", "height": 3, "solid": 0.2,
                       "style": None},
}

_ITEMS = None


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
        _ITEMS = out
    return _ITEMS


def get(item_id):
    return items().get(item_id)


def in_tab(tab, style=None, search=""):
    s = (search or "").lower().strip()
    return [it for it in items().values()
            if it["tab"] == tab and (style is None or it.get("style") == style) and (not s or s in it["name"].lower())]
