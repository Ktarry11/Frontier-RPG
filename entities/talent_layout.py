"""The waterfall talent layout (Kyle, 30 Nov 2026: "remove all the weird ass zig zags in CoA, I like the waterfall
classic style that we have in the classic talents").

A waterfall tree reads top to bottom: each tier is one row, centred, two grid steps between talents, and each talent
hangs from a talent in a row ABOVE it (connected_to). The Classic trees were authored that way. The CoA trees were
built chaining each talent to its neighbour in the same row, so the lines snaked sideways through every tier.

connected_to is drawn, never enforced (tiers gate on points spent), so relinking changes how a tree looks and nothing
about what can be taken. tools/talent_waterfall.py rewrites the data; TalentManager runs is_zigzag/waterfall on load
too, so a builder re-run that brings the snake back is still drawn as a waterfall; tools/qa_talent_layout.py fails it.
"""

#: More than this share of a tree's links pointing sideways or down is a zig-zag. The Classic trees sit at 0 to 31%,
#: every CoA tree at 39% or more.
ZIGZAG_SHARE = 0.35
ROW_STEP = 2
COL_STEP = 2
TOP_Y = -6


def _tier(n):
    return int(n.get("tier", 0) or 0)


def is_zigzag(nodes):
    """nodes: list of node dicts. True when too many links run sideways or downward."""
    by_id = {n["talent_id"]: n for n in nodes}
    links = [(n, by_id.get(c)) for n in nodes for c in (n.get("connected_to") or [])]
    links = [(a, b) for a, b in links if b is not None]
    if not links:
        return False
    side = sum(1 for a, b in links if _tier(b) >= _tier(a))
    return side / len(links) > ZIGZAG_SHARE


def _place(row, desired, cols):
    """Put an ordered row into `cols` columns, keeping its order, as close to each talent's desired column as it gets
    (a small dynamic programme: k talents, cols columns)."""
    k = len(row)
    INF = float("inf")
    best = [[INF] * cols for _ in range(k)]
    back = [[-1] * cols for _ in range(k)]
    for c in range(cols):
        best[0][c] = abs(c - desired[0])
    for i in range(1, k):
        run, arg = INF, -1
        for c in range(cols):
            if c - 1 >= 0 and best[i - 1][c - 1] < run:
                run, arg = best[i - 1][c - 1], c - 1
            if run < INF:
                best[i][c] = run + abs(c - desired[i])
                back[i][c] = arg
    c = min(range(cols), key=lambda x: best[k - 1][x])
    out = [0] * k
    for i in range(k - 1, -1, -1):
        out[i] = c
        c = back[i][c]
    return out


def waterfall(nodes):
    """Lay the nodes out as a waterfall, in place: one row per tier on a fixed grid of columns (as many as the widest
    row), each talent in its parent's column wherever the row allows, so the lines fall straight down. A talent keeps
    its links to talents in rows above; one with none hangs from the nearest talent in the closest row above,
    preferring the one straight overhead."""
    tiers = {}
    for n in nodes:
        tiers.setdefault(_tier(n), []).append(n)
    by_id = {n["talent_id"]: n for n in nodes}
    cols = max(len(r) for r in tiers.values())
    col_of = {}
    order = sorted(tiers)
    for t in order:
        row = sorted(tiers[t], key=lambda n: (float(n.get("hex_x", 0) or 0), n["talent_id"]))
        k = len(row)
        ups = {n["talent_id"]: [c for c in (n.get("connected_to") or []) if c in by_id and _tier(by_id[c]) < t]
               for n in row}
        spread = [(i * (cols - 1) / (k - 1)) if k > 1 else (cols - 1) / 2 for i in range(k)]
        desired = []
        for i, n in enumerate(row):
            placed = [col_of[c] for c in ups[n["talent_id"]] if c in col_of]
            desired.append(sum(placed) / len(placed) if placed else spread[i])
        # order by where each wants to go, ties by the authored order
        idx = sorted(range(k), key=lambda i: (desired[i], i))
        row = [row[i] for i in idx]
        desired = [desired[i] for i in idx]
        for n, c in zip(row, _place(row, desired, cols)):
            col_of[n["talent_id"]] = c
            x = (c - (cols - 1) / 2.0) * COL_STEP
            n["hex_x"] = int(x) if float(x).is_integer() else x
            n["hex_y"] = TOP_Y + t * ROW_STEP
            n["connected_to"] = ups[n["talent_id"]]
    for t in order:
        above = [u for u in order if u < t]
        if not above:
            continue
        prev = tiers[above[-1]]
        for n in tiers[t]:
            if not n["connected_to"]:
                c = col_of[n["talent_id"]]
                parent = min(prev, key=lambda p: (abs(col_of[p["talent_id"]] - c), col_of[p["talent_id"]]))
                n["connected_to"] = [parent["talent_id"]]
    return nodes
