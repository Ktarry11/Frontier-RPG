"""Everything that can stand in your town (claude/unmapped_town_design.md, sections 3.2 to 3.4).

Each item: {"name", "sprite" (image path), "height" (tiles tall when drawn; width follows the picture), "solid"
(the share of its height, from the bottom, that blocks walking), "tab" (buildings | street | nature | furniture |
trophies), "style" (one of STYLES, or None for props with no style)}.

Stage 1 has only what founding needs: the first tent. Build mode (stage 2) fills the catalogue from the game's own art
(Kyle: "Most of these we already have"), tagged by family and style.
"""

STYLES = ["timber", "stone", "adobe", "stilted", "frost_hewn", "orcish_troll", "elven", "unmapped"]

ITEMS = {
    "first_tent": {"name": "Your First Tent", "sprite": "assets/buildings/dw_canvas_tent.png", "height": 4,
                   "solid": 0.5, "tab": "buildings", "style": None},
}


def get(item_id):
    return ITEMS.get(item_id)
