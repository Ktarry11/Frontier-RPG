"""STRANGE PLOTS (claude/unmapped_town_design.md 3.1, Kyle: "Unmapped depth milestones opening strange plots"; Kyle,
confirmed: floating ground, seam-glass and deep-root, "one about every 15 depths").

Every PLOT_EVERY depths of your level-60 record opens one more chunk of land for your town, out on the diagonals beyond
the starting clearing, touching your land so you can walk onto it. Each plot is one of three kinds, marked by a few strange
things standing at its corners. The land is yours to build on like any other.

Kept in the town's Unmapped records (world/unmapped/run.records()["plots"]: {"cx,cy": kind}), so it saves with the
town, and depth records are never reset by prestige, so plots stay too.
"""
PLOT_EVERY = 15

#: kind -> (name, what it looks like, [(corner prop, tiles tall)])
KINDS = {
    "floating": ("Floating Ground", "a stretch of ground with stones hanging in the air over it",
                 [("assets/props/town/um_decor_floating_stones.png", 1.5),
                  ("assets/props/town/um_decor_bound_shard.png", 3.0)]),
    "seam_glass": ("Seam-Glass", "a stretch of ground with violet glass growing out of it",
                   [("assets/props/town/um_decor_seam_shard.png", 2.0),
                    ("assets/props/town/um_decor_caged_glass.png", 2.5)]),
    "deep_root": ("Deep-Root", "a stretch of ground where old roots come up through the soil",
                  [("assets/props/town/um_decor_upside_tree.png", 3.5),
                   ("assets/props/town/tn_crimson_elder.png", 9.0)]),
}
ORDER = ["floating", "seam_glass", "deep_root"]


def plots(state=None):
    from world.unmapped.run import records
    return records(state).setdefault("plots", {})


def _next_spot(chunks):
    """The next plot: a chunk touching your land (so you can walk onto it), as far round toward the diagonals as it
    can be, where rank's own rings never reach; nearest first, the same choice every time."""
    frontier = {(cx + dx, cy + dy) for cx, cy in chunks for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} - set(chunks)
    return min(frontier, key=lambda c: (-min(abs(c[0]), abs(c[1])), max(abs(c[0]), abs(c[1])), c))


def due(state=None):
    from world.unmapped.run import records
    return int(records(state)["best"].get("60", 0)) // PLOT_EVERY


def settle(state=None):
    """Open every plot the record has earned. Returns the lines to say."""
    from world.town.state import get_town
    t = state or get_town()
    if not t.founded:
        return []
    have = plots(t)
    said = []
    while len(have) < due(t):
        c = _next_spot(t.chunks)
        key = f"{c[0]},{c[1]}"
        kind = ORDER[len(have) % len(ORDER)]
        have[key] = kind
        t.chunks.add(c)
        t.clearing.pop(key, None)
        name, look, _props = KINDS[kind]
        said.append(f"Something has come through from the Unmapped. Out past the edge of town there's {look} now. "
                    f"It's yours to build on.")
    return said


def corner_props(state=None):
    """[(path, tiles tall, x, y)] standing at the corners of each strange plot (bottom-centre, world tiles)."""
    from world.town.state import CHUNK
    out = []
    for key, kind in sorted(plots(state).items()):
        cx, cy = (int(v) for v in key.split(","))
        props = KINDS[kind][2]
        corners = ((1, 2), (CHUNK - 2, CHUNK - 1), (CHUNK - 2, 2), (1, CHUNK - 1))
        for i, (dx, dy) in enumerate(corners):
            path, h = props[i % len(props)]
            out.append((path, h, cx * CHUNK + dx, cy * CHUNK + dy))
    return out
