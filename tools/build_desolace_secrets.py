#!/usr/bin/env python3
"""Desolace's hidden caches: its three open maps. Idempotent; replaces its own entries in data/world/secrets.json
(tagged "desolace") and never touches anyone else's. Built on the Burning Steppes' (tools/build_burning_steppes_
secrets.py), with the same rules.

    PYTHONPATH=. python3 tools/build_desolace_secrets.py

Kyle, 4 Dec 2026: "keep in mind the secrets per zone, we want them to be in a place where people look on the map and
might think 'there could be a secret there' as opposed to just smashing our face into each wall. But we dont want it
obvious as fuck either. So a balance." And the standing rule (docs/secret_rules.md, the design rules): end of a path,
a cove, an outcrop over the water, something the eye goes to.

So the candidates are the usual ones (tools/find_secret_pockets.candidates(): a hollow cut into rock or forest with
a short way in that still looks solid, or ground a building's picture hides), and a candidate is only taken when its
way in sits by something that draws the eye: the end of a path that goes nowhere else, the shore of a lake or a pond,
or a lone landmark standing on its own. Among those, the deepest win. Three on each open map.

The standing rules hold: placed blind, nothing touches a portal, an NPC, a road or another secret, and this prints
counts only. Kyle is never told where.
"""
import contextlib
import io
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

TAG = "desolace"
PATH = ROOT / "data/world/secrets.json"
MAPS = {"Desolace North": ("tools.handbuilt_desolace_north", 3, 32),
        "Desolace Middle": ("tools.handbuilt_desolace_middle", 3, 35),
        "Desolace South": ("tools.handbuilt_desolace_south", 3, 39)}
FOUND = {
    "glade": ["The grey was hiding this.", "There's a way through the rock here.", "Somebody tucked this out of the wind.",
              "You've found a way nobody marked."],
    "behind": ["Somebody's been hiding back here.", "Nobody comes round this side. Somebody does."],
    "island": ["There's solid ground out here."],
}
HINT_RADIUS = 7
#: maps so open that every hollow they have is worth taking, by something or not
ANYWHERE = set()


def _road_ends(mod):
    """The far ends of paths that lead nowhere else: a road's last point that isn't a way off the map."""
    portals = set(getattr(mod, "PORTALS", {}))
    ends = []
    for pts, _w in (getattr(mod, "ROADS", {}) or {}).values():
        for p in (pts[0], pts[-1]):
            if not any(abs(p[0] - q[0]) + abs(p[1] - q[1]) <= 4 for q in portals):
                ends.append(p)
    return ends


def _hinted(tm, mod, c, HINT_RADIUS=HINT_RADIUS):
    """True when the way in sits by something the eye goes to."""
    door = tuple((c.get("passage") or [c["spot"]])[0])
    x0, y0 = door
    near = lambda p: abs(p[0] - x0) <= HINT_RADIUS and abs(p[1] - y0) <= HINT_RADIUS  # noqa: E731
    if any(near(p) for p in _road_ends(mod)):
        return True
    for y in range(max(0, y0 - HINT_RADIUS), min(tm.height, y0 + HINT_RADIUS + 1)):
        for x in range(max(0, x0 - HINT_RADIUS), min(tm.width, x0 + HINT_RADIUS + 1)):
            if tm.base_layer[y][x] in ("shallow_water", "deep_water"):
                return True
    lone = [lm for lm in tm.landmarks
            if near((lm["anchor_x"] + lm["width_tiles"] // 2, lm["anchor_y"] + lm["height_tiles"]))
            and lm["height_tiles"] >= 5]
    return len(lone) == 1 or c["kind"] == "behind"


def build():
    import importlib
    from find_secret_pockets import candidates
    out, bad = [], []
    doc = json.loads(PATH.read_text(encoding="utf-8"))
    used = [int(s["id"][6:]) for s in doc["secrets"] if s["id"].startswith("cache_") and s["id"][6:].isdigit()
            and not s.get(TAG)]
    mine = sorted((s for s in doc["secrets"] if s.get(TAG)), key=lambda s: s["id"])
    others = {s["id"] for s in doc["secrets"] if not s.get(TAG)}
    # keep old ids stable so saves that found them still match, and never hand one out twice
    reuse = sorted({s["id"] for s in mine if s["id"].startswith("cache_")} - others)
    n = max(used + [int(i[6:]) for i in reuse if i[6:].isdigit()] + [0])
    for zone, (modname, want, level) in MAPS.items():
        mod = importlib.import_module(modname)
        with contextlib.redirect_stdout(io.StringIO()):
            gen = next((getattr(mod, f) for f in dir(mod) if f.startswith("generate_")), None) or mod.generate
            tm = gen()
        cands = [c for c in candidates(tm) if c["kind"] in ("glade", "behind")]
        hinted = sorted((c for c in cands if _hinted(tm, mod, c)), key=lambda c: -c["depth"])
        if len(hinted) < want:          # a wider look before giving up: still by something, just a little further
            hinted += sorted((c for c in cands if c not in hinted and _hinted(tm, mod, c, 11)),
                             key=lambda c: -c["depth"])
        if len(hinted) < want and zone in ANYWHERE:
            hinted += sorted((c for c in cands if c not in hinted), key=lambda c: -c["depth"])
        if len(hinted) < want:
            bad.append(f"{zone}: only {len(hinted)} readable spots for {want} caches")
        npcs = set(getattr(mod, "NPC_POSITIONS", {}).values())
        if getattr(mod, "HIDDEN_DOOR", None):          # a hidden way in stands alone: nothing else near it
            npcs.add(tuple(mod.HIDDEN_DOOR))
        taken = []
        for c in [(c, 40) for c in hinted] + [(c, 25) for c in hinted]:     # spread wide, then a little closer
            c, gap = c
            if len(taken) >= want:
                break
            spot = tuple(c["spot"])
            if any(abs(spot[0] - t[0]) + abs(spot[1] - t[1]) < gap for t in taken):
                continue
            if any(abs(spot[0] - q[0]) <= 12 and abs(spot[1] - q[1]) <= 12 for q in npcs):
                continue
            sid = reuse.pop(0) if reuse else f"cache_{(n := n + 1):03d}"
            k = c["kind"]
            out.append({"id": sid, "zone": zone, "kind": k, "passage": c["passage"],
                        "area": c["area"] if k != "behind" else [list(spot)], "mask": c.get("mask"),
                        "ground": c.get("ground"), "shallow": c.get("shallow"),
                        "cache": {"x": spot[0], "y": spot[1], "level": level}, "vendor": None,
                        "found_text": FOUND[k][len(out) % len(FOUND[k])], TAG: True,
                        "added": "20 Dec 2026 (tools/build_desolace_secrets.py)"})
            taken.append(spot)
    return doc, out, bad


#: the hidden ways down in Maraudon (20 Dec 2026), placed blind like every door: hidden zone -> (its parent's map, how
#: to build that map)
DOORS = {"The Captives' Deep": ("Maraudon: Earth Song Falls", "maraudon"),
         "The First Kraal": ("The Captives' Deep", "layer")}


def doors(doc, mine):
    """The secret doors into Maraudon's hidden level and the frontier under it: a room cut into the parent's wall,
    chosen the way tools/build_new_zone_secrets.cut_doors chooses one, the deepest pocket clear of every other
    secret. Counts only, never where."""
    import build_secrets_pass3 as P3
    from tools.build_secrets import _is_frontier
    from tools.handbuilt_hidden_layers import PORTALS, BUILDS
    out = []
    for to, (parent, how) in DOORS.items():
        with contextlib.redirect_stdout(io.StringIO()):
            if how == "maraudon":
                from tools import handbuilt_maraudon as MR
                tm = MR.generate_floor(parent)
            else:
                tm = BUILDS[parent][0]()[0]
        taken = P3.taken_tiles(doc["secrets"] + mine + out, parent)
        cands = P3.glades(tm, taken) or P3.nooks(tm, taken)
        if not cands:
            return out, f"no room for the way into {to}"
        c = max(cands, key=lambda c: c["depth"])
        sx, sy = c["spot"]
        tx, ty = PORTALS[to]
        sid = "door_" + "".join(ch for ch in to.lower().replace(" ", "_") if ch.isalnum() or ch == "_")
        out.append({"id": sid, "zone": parent, "kind": "glade", "passage": c["passage"], "area": c["area"],
                    "mask": c.get("mask"), "cache": None, "vendor": None,
                    "door": {"x": sx, "y": sy + 1, "to": to, "tx": tx, "ty": ty},
                    "found_text": ("The air changes. Nobody has ever stood where you're standing, and the way on goes "
                                   "deeper than anything you know." if _is_frontier(to) else
                                   "There's a way down here. It goes a long way down."), TAG: True,
                    "added": "20 Dec 2026 (tools/build_desolace_secrets.py)"})
    return out, None


def main():
    doc, secrets, bad = build()
    more, why = doors(doc, secrets)
    if why:
        bad.append(why)
    secrets += more
    if bad:
        print("FAILED - fix the maps, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    doc["secrets"] = [s for s in doc["secrets"] if not s.get(TAG)] + secrets
    PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    from collections import Counter
    c = Counter(s["zone"] for s in secrets)
    print(f"{len(secrets) - len(more)} Desolace caches: " + ", ".join(f"{z} {c[z]}" for z in MAPS)
          + f"; {len(more)} hidden ways down")
    return 0


if __name__ == "__main__":
    sys.exit(main())
