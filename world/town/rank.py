"""Town rank (claude/unmapped_town_design.md, 3.7 and 3.1).

Kyle: "Town rank comes from finished buildings plus settlers. Start with about 10 ranks, with no name treated as final
so the list has room to grow. Rank opens land rings, visitors, events and decor sets." And for land: "Each rank opens
a ring, and the in-between chunks are cleared by hand or by errands."

POINTS. Each finished building is worth something (POINTS), each settler is worth SETTLER_POINTS, and the total sets
the rank (THRESHOLDS). Plans and buildings still going up count for nothing until they're done. Props don't count.

LAND. Reaching rank N opens the four chunks straight out from the middle at distance N (north, south, east and west),
so each new rank reaches a ring further out. The chunks between those spokes stay wild until you clear them by hand
or send a settler to.

The names are working names (Kyle: "no name treated as final").
"""
from world.town.state import get_town

#: rank points for each finished building
POINTS = {"cabin": 1, "house": 2, "manor": 5, "workshop": 2, "mailbox": 1, "town_board": 1, "unmapped_gate": 1,
          "inn": 3, "farm": 1, "sawmill": 1, "quarry": 1, "smithy": 2, "dock": 1, "market": 1, "well": 1}
SETTLER_POINTS = 2
#: points needed for ranks 1 to 10
THRESHOLDS = [0, 3, 7, 12, 18, 25, 33, 42, 52, 63]
NAMES = ["Claim", "Camp", "Steading", "Hamlet", "Village", "Town", "Market Town", "Borough", "Free Town",
         "Frontier City"]


def points(state=None):
    from world.town.works import status
    t = state or get_town()
    from world.town.catalog import kind_of
    built = sum(POINTS.get(kind_of(r["item"]), 0) for r in t.placed if status(r) == "done")
    return built + SETTLER_POINTS * len(t.settlers)


def rank_for(pts):
    r = 1
    for i, need in enumerate(THRESHOLDS):
        if pts >= need:
            r = i + 1
    return r


def rank(state=None):
    t = state or get_town()
    return rank_for(points(t)) if t.founded else 0


def name(r):
    return NAMES[max(0, min(len(NAMES), r) - 1)] if r else ""


def next_at(r):
    """Points for the next rank, or None at the top."""
    return THRESHOLDS[r] if r < len(THRESHOLDS) else None


def spokes(r):
    """The four chunks a rank opens."""
    return [(r, 0), (-r, 0), (0, r), (0, -r)]


def settle(state=None):
    """Bring the town up to its rank: open the land each new rank brings and say so. Returns the lines said."""
    t = state or get_town()
    if not t.founded:
        return []
    now = rank(t)
    said = []
    while t.rank_reached < now:
        t.rank_reached += 1
        r = t.rank_reached
        if r <= 1:
            continue
        for c in spokes(r):
            t.chunks.add(c)
            t.clearing.pop(f"{c[0]},{c[1]}", None)
        said.append(f"Your town is now rank {r}, a {name(r).lower()}. New land has opened to the north, south, "
                    f"east and west.")
    if said:
        t.news = (list(t.news) + said)[-8:]
        from world.town.festival import announce
        announce(t.rank_reached, t)
    return said
