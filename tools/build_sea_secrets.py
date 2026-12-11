#!/usr/bin/env python3
"""The sea's caches out in the open blue (the finishing list's step 7). Idempotent; ADDS to data/world/secrets.json and
never touches an older secret.

    PYTHONPATH=. python3 tools/build_sea_secrets.py [--check]

SPOILERS (Kyle, 14 Nov 2026: "I don't want to see as I want these to be secrets"): this prints counts only, and nobody
tells Kyle where.

The sea's rockier maps take their caches the ordinary way, a room in the wall (tools/build_new_zone_secrets.py). Five of
them have no rock to hide a room in, only ledges over the deep. There the secret is the deep itself: a headland, a
ledge tip pointing out into the blue, and from its point a short swim straight out over water that looks bottomless,
to a pocket of open water with a cache in it. Kyle's rule for secrets (28 Nov 2026): "some logic a player can read from
the map: end of a path, a cove, an outcrop over water... not blatantly obvious". A glade's tiles are only made walkable
(world/secrets.py), so the swim and the pocket keep looking like the open blue until you're in them, and the cache
isn't drawn until you're close.
"""
import contextlib
import importlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

SECRETS = ROOT / "data/world/secrets.json"
TAG = "sea"
#: map -> (module, how many headland caches it should hold)
WANT = {"The Pearl Lagoon": ("pearl_lagoon", 2), "The Outer Reef": ("outer_reef", 2),
        "The Sunlit Canopy": ("sunlit_canopy", 2), "The Reef Wall": ("reef_wall", 2),
        "The Lantern Trench": ("lantern_trench", 2)}
#: the sea's hidden maps (world/hidden_zones.py): hidden map -> (its parent's module, its own module). Each door is a
#: headland swim like the caches, with the way down where the cache would be (world/portal_manager links it both ways
#: with the hidden map's one exit, EXIT in its module)
DOORS = {"The White Reef": ("outer_reef", "white_reef"), "The Bakunawa's Cradle": ("sunlit_canopy", "bakunawa_cradle"),
         "Ryugu's Ruin": ("reef_wall", "ryugu_ruin"), "The Taniwha's Deep": ("lantern_trench", "taniwha_deep"),
         "The Challenger Deep": ("taniwha_deep", "challenger_deep")}
SWIM, POCKET = 4, 1          # the swim's length out from the point, and the pocket's radius round the cache
FOUND = ["The water should drop away here, and it doesn't. Something's been kept out here.",
         "Out past the point the current goes still, and there's something resting in it.",
         "Nobody swims this far off the ledge. Somebody did."]


def _zone(mod):
    m = importlib.import_module(f"tools.handbuilt_sea_{mod}")
    gen = next(getattr(m, n) for n in dir(m) if n.startswith("generate_sea_"))
    with contextlib.redirect_stdout(io.StringIO()):
        return m, gen()


def _keep_clear(m, z):
    """Tiles a secret may not come near: portals, arrivals, people, roads and the start."""
    pts = list(getattr(m, "PORTALS", {}).keys()) + list(getattr(m, "ARRIVALS", []))
    pts += list(getattr(m, "NPC_POSITIONS", {}).values()) + list(getattr(m, "KEEPERS", {}).values())
    if getattr(m, "START", None):
        pts.append(m.START)
    road = {(x, y) for y in range(z.height) for x in range(z.width) if z.base_layer[y][x] == "path"}
    return pts, road


def candidates(m, z, taken, sides_needed=3, alone=True):
    """Headlands: a walkable point with open blue on three sides, and a clear swim straight out from it."""
    drop = z.sea_drop
    pts, road = _keep_clear(m, z)
    out = []
    W, H = z.width, z.height
    for y in range(3, H - 3):
        for x in range(3, W - 3):
            if not z.is_walkable(x, y) or (x, y) in road:
                continue
            if any(abs(x - px) + abs(y - py) < 10 for px, py in pts):
                continue
            sides = [(dx, dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + dx, y + dy) in drop]
            if len(sides) < sides_needed:
                continue
            for dx, dy in sides:
                passage = [(x + dx * k, y + dy * k) for k in range(1, SWIM + 1)]
                cx, cy = x + dx * (SWIM + POCKET + 1), y + dy * (SWIM + POCKET + 1)
                area = [(cx + i, cy + j) for i in range(-POCKET, POCKET + 1) for j in range(-POCKET, POCKET + 1)]
                tiles = passage + area
                if not all(2 <= tx < W - 2 and 2 <= ty < H - 2 and (tx, ty) in drop for tx, ty in tiles):
                    continue
                if any(t in taken for t in tiles):
                    continue
                # out in the blue for real: nothing walkable beside the swim or the pocket but the point itself
                ring = {(tx + a, ty + b) for tx, ty in tiles for a in (-1, 0, 1) for b in (-1, 0, 1)} - set(tiles)
                if alone and any(z.is_walkable(*t) for t in ring - {(x, y)}):
                    continue
                # how far out the point is: the more open blue round it, the more it reads as a headland
                depth = sum(1 for a in range(-4, 5) for b in range(-4, 5) if (x + a, y + b) in drop)
                out.append({"point": (x, y), "passage": passage, "area": area, "cache": (cx, cy), "depth": depth})
    return out


def cut_doors(secrets, have):
    """One door a hidden map, out past a headland of its parent. Counts only, never where."""
    n = 0
    for hidden, (pmod, hmod) in DOORS.items():
        sid = "door_" + "".join(ch for ch in hidden.lower().replace(" ", "_") if ch.isalnum() or ch == "_")
        if sid in have:
            continue
        m, z = _zone(pmod)
        # a door takes the best headland left, or else a point with the blue on two sides (a ledge's corner)
        cands = (candidates(m, z, taken_tiles(secrets, m.NAME))
                 or candidates(m, z, taken_tiles(secrets, m.NAME), sides_needed=2)
                 # last, across a narrow stretch of blue between ledges, or out over a sinkhole: it still looks like
                 # the open deep, whatever's beside it
                 or candidates(m, z, taken_tiles(secrets, m.NAME), sides_needed=2, alone=False))
        if not cands:
            print(f"  no headland for a door on {m.NAME}")
            continue
        c = max(cands, key=lambda c: (c["depth"], c["point"][1], c["point"][0]))
        ex = importlib.import_module(f"tools.handbuilt_sea_{hmod}").EXIT
        reg = json.loads((ROOT / "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"]
        deep = (reg.get(hidden) or {}).get("kind") == "frontier"
        # coming home you're set down two tiles north of the door (world/portal_manager), so the pocket reaches there
        dx, dy = c["cache"]
        area = list(dict.fromkeys([tuple(t) for t in c["area"]] + [(dx + i, dy - j) for i in (-1, 0, 1) for j in (1, 2)]))
        secrets.append({"id": sid, "zone": m.NAME, "kind": "glade",
                        "passage": [list(t) for t in c["passage"]], "area": [list(t) for t in area],
                        "mask": "cliff", "ground": "grass", "vendor": None, "cache": None,
                        "door": {"x": c["cache"][0], "y": c["cache"][1], "to": hidden, "tx": ex[0], "ty": ex[1]},
                        "found_text": ("Down here the deep goes further than any deep should. Nobody has ever been "
                                       "where this goes." if deep else
                                       "The water opens under you, and there's a way down. It goes a long way down."),
                        TAG: True})
        have.add(sid)
        n += 1
    return n


def taken_tiles(secrets, zone):
    t = set()
    for s in secrets:
        if s.get("zone") != zone:
            continue
        for xy in list(s.get("passage") or []) + list(s.get("area") or []):
            t.add(tuple(xy))
        if s.get("cache"):
            t.add((s["cache"]["x"], s["cache"]["y"]))
    return t


def main():
    check = "--check" in sys.argv
    doc = json.loads(SECRETS.read_text(encoding="utf-8"))
    secrets = doc["secrets"]
    have = {s["id"] for s in secrets}
    levels = json.loads((ROOT / "data/zones/zone_levels.json").read_text(encoding="utf-8"))["zones"]
    added, short = 0, []
    doors = cut_doors(secrets, have)
    for zone, (mod, n) in WANT.items():
        m, z = _zone(mod)
        stem = f"secret_sea_{mod}_"
        mine = [s for s in secrets if s["id"].startswith(stem)]
        for i in range(len(mine), n):
            taken = taken_tiles(secrets, zone)
            cands = candidates(m, z, taken)
            # spread them: a new one keeps well away from this map's others
            placed = [(s["cache"]["x"], s["cache"]["y"]) for s in secrets if s["zone"] == zone and s.get("cache")]
            cands = [c for c in cands if all(abs(c["cache"][0] - px) + abs(c["cache"][1] - py) > 20
                                             for px, py in placed)]
            if not cands:
                short.append(zone)
                break
            c = max(cands, key=lambda c: (c["depth"], -c["point"][1], -c["point"][0]))
            sid = next(f"{stem}{j}" for j in range(1, 99) if f"{stem}{j}" not in have)
            secrets.append({"id": sid, "zone": zone, "kind": "glade",
                            "passage": [list(t) for t in c["passage"]], "area": [list(t) for t in c["area"]],
                            "mask": "cliff", "ground": "grass", "vendor": None, "door": None,
                            "cache": {"x": c["cache"][0], "y": c["cache"][1], "level": levels.get(zone, [60])[0]},
                            "found_text": FOUND[(added + i) % len(FOUND)], TAG: True})
            have.add(sid)
            added += 1
    if not check:
        SECRETS.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")   # one line, like build_secrets
    print(f"{doors} hidden door(s) cut, {added} sea caches out in the blue{' (check only)' if check else ''}"
          + (f"; no room on {len(set(short))} map(s)" if short else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
