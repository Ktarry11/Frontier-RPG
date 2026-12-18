"""Town rank (claude/unmapped_town_design.md, 3.7 and 3.1).

Kyle: "Town rank comes from finished buildings plus settlers. Start with about 10 ranks, with no name treated as final
so the list has room to grow. Rank opens land rings, visitors, events and decor sets." And for land: "Each rank opens
a ring, and the in-between chunks are cleared by hand or by errands."

POINTS. Each finished building is worth something (POINTS), each settler is worth SETTLER_POINTS, and the total sets
the rank (THRESHOLDS). Plans and buildings still going up count for nothing until they're done. Props don't count.

LAND. Reaching a new rank opens RANK_LAND chunks touching the land you already have, nearest the middle first with a
little jitter, so the town grows out in a rough round shape. (It used to open the four chunks straight out from the
middle at distance N, which left lone spokes: Kyle, 18 Dec 2026, "my thing auto cleared these weird pieces of land into
a cross".)

The names are working names (Kyle: "no name treated as final").
"""
from world.town.state import get_town

#: rank points for each finished building
POINTS = {"cabin": 1, "house": 2, "manor": 5, "workshop": 2, "mailbox": 1, "town_board": 1, "unmapped_gate": 1,
          "inn": 3, "farm": 1, "sawmill": 1, "quarry": 1, "smithy": 2, "dock": 1, "market": 1, "well": 1}
POINTS.update({
    # a hall for every profession, and the working buildings (sheets TB3 and TB4)
    **{k: 2 for k in ("alchemist_lab", "tailor_loft", "tannery", "carpenter", "engineer_shop", "jeweller",
                      "enchanter_tower", "rune_yard", "cookhouse", "smokehouse", "hunting_lodge", "herb_garden",
                      "mine", "windmill", "bakery", "brewery", "stable", "watermill", "watchtower", "gatehouse",
                      "bathhouse", "schoolhouse", "healer_house", "stage", "warehouse", "festival_pavilion",
                      "unmapped_outpost", "wall_of_runs")},
    **{k: 1 for k in ("woodcutter", "apiary", "granary", "shrine", "bandstand", "sparring_ring", "gazebo")},
    "town_hall": 6, "barracks": 3, "strongroom": 3, "lighthouse": 3, "um_hall": 4, "seam_tower": 3,
})
#: homes by size (1 cottage to 4 large house)
HOME_POINTS = {1: 1, 2: 1, 3: 2, 4: 3}
SETTLER_POINTS = 2


def worth(item_id):
    """Rank points for one finished thing."""
    from world.town.catalog import kind_of, get
    it = get(item_id) or {}
    if it.get("kind") == "home":
        return HOME_POINTS.get(it.get("size"), 1)
    return POINTS.get(kind_of(item_id), 0)
#: points needed for ranks 1 to 10
THRESHOLDS = [0, 3, 7, 12, 18, 25, 33, 42, 52, 63]
NAMES = ["Claim", "Camp", "Steading", "Hamlet", "Village", "Town", "Market Town", "Borough", "Free Town",
         "Frontier City"]


def points(state=None):
    from world.town.works import status
    t = state or get_town()
    from world.town.catalog import kind_of
    built = sum(worth(r["item"]) for r in t.placed if status(r) == "done")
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


RANK_LAND = 4


def spokes(r, state=None):
    """The chunks a new rank opens: RANK_LAND wild chunks touching your land, nearest the middle (with a steady jitter
    so the edge isn't a perfect diamond), and never one already being cleared."""
    import random
    t = state or get_town()
    have = set(t.chunks)
    out = []
    for _ in range(RANK_LAND):
        edge = {(cx + dx, cy + dy) for (cx, cy) in have for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))}
        edge = {c for c in edge if c not in have and f"{c[0]},{c[1]}" not in t.clearing}
        if not edge:
            break

        def score(c):
            jitter = random.Random(f"{c[0]},{c[1]},{r}").random()
            return (c[0] * c[0] + c[1] * c[1]) ** 0.5 + 0.9 * jitter
        best = min(edge, key=score)
        have.add(best)
        out.append(best)
    return out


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
        for c in spokes(r, t):
            t.chunks.add(c)
        said.append(f"Your town is now rank {r}, a {name(r).lower()}. New land has opened round its edge.")
        # word of the town spreads further, and raiders from further off can come (world/town/raids.py)
        from world.town.raids import opened_at, KINDS as _RK
        new = [_RK[k]["name"].lower() for k in opened_at(t.biome, r)]
        if new:
            who = new[0] if len(new) == 1 else ", ".join(new[:-1]) + " and " + new[-1]
            said.append(f"Word of the town has travelled further than it used to, and {who} from beyond your own "
                        f"land might come raiding now.")
    if said:
        t.news = (list(t.news) + said)[-8:]
        from world.town.festival import announce
        announce(t.rank_reached, t)
    return said
