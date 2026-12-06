#!/usr/bin/env python3
"""Hidden caches for maps built since the last secrets pass (additive, idempotent).

    PYTHONPATH=. python3 tools/find_secret_pockets.py      # (re)finds candidate spots on every map
    PYTHONPATH=. python3 tools/add_secrets_new_maps.py

Kyle, 2 Dec 2026: "i noticed a lot of the new towns dont have secrets like 0/x listed". tools/build_secrets.py is no
longer the only hand on data/world/secrets.json (later passes moved some secrets, and saves remember found secrets by
id), so running it again would undo that work. This only ADDS: every map with no secret at all gets caches from its
candidates, with build_secrets' own rules (two a map, three on a big one; a third of the map apart; the builder's
found lines; the zone's top level), and new ids after the highest one used. Nothing already in the file changes.

Maps it never touches: Azshara (its hidden content is Kyle's), the Undercroft (its secret stays hidden), Mulgore
(Kyle, 1 Dec: "we will talk....especially with this"), hidden zones, the Crossing and the Anchorage.

Kyle asked not to be told where any secret is: counts only.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

SECRETS = ROOT / "data/world/secrets.json"
CANDS = ROOT / "data/world/secret_candidates.json"
LEVELS = ROOT / "data/zones/zone_levels.json"

NEVER = ("Azshara", "The Undercroft", "The Quillboar Ground", "Eclipsed Taurajo", "Narache", "The Survivors' Cave", "The Bloodhoof Approach", "Western Mulgore", "The Venture Co. Mine", "The Fallen Bluff Approach", "The Crossing",
         "The Bloodsail Anchorage")

FOUND = {
    "behind": ["Somebody's been hiding back here.", "There's more behind here than it looks.",
               "Nobody comes round this side. Somebody does."],
    "glade": ["There's a way through.", "This wall isn't a wall.", "You've found a way nobody marked.",
              "The rock gives way."],
    "island": ["Land, where the map shows only water.", "There's ground out here."],
}


def skip(zone):
    from world.hidden_zones import is_hidden
    return is_hidden(zone) or any(n in zone for n in NEVER)


def main():
    doc = json.loads(SECRETS.read_text(encoding="utf-8"))
    secrets = doc["secrets"]
    cands = json.loads(CANDS.read_text(encoding="utf-8"))
    levels = json.loads(LEVELS.read_text(encoding="utf-8"))["zones"]
    have = {s["zone"] for s in secrets}
    used = [int(s["id"][6:]) for s in secrets if s["id"].startswith("cache_") and s["id"][6:].isdigit()]
    next_n = max(used + [0])
    added, maps = 0, 0
    for zone, cs in sorted(cands.items()):
        if zone in have or skip(zone) or not cs:
            continue
        level = (levels.get(zone) or [None, 20])[1]
        size = cs[0].get("map_area") or 0
        limit = 3 if size >= 30000 else 2
        taken = []
        placed = 0
        for c in sorted(cs, key=lambda c: (c["kind"] == "behind", -c["depth"])):
            if placed >= limit:
                break
            spot = tuple(c["spot"])
            gap = max(12, int((c.get("map_area") or 0) ** 0.5 / 3))
            if any(abs(spot[0] - t[0]) + abs(spot[1] - t[1]) < gap for t in taken):
                continue
            next_n += 1
            sid = f"cache_{next_n:03d}"
            secrets.append({"id": sid, "zone": zone, "kind": c["kind"], "passage": c["passage"],
                            "area": c["area"] if c["kind"] != "behind" else [list(spot)],
                            "mask": c.get("mask"), "ground": c.get("ground"), "shallow": c.get("shallow"),
                            "cache": {"x": spot[0], "y": spot[1], "level": level}, "vendor": None,
                            "found_text": FOUND[c["kind"]][next_n % len(FOUND[c["kind"]])],
                            "added": "2 Dec 2026 (tools/add_secrets_new_maps.py)"})
            taken.append(spot)
            placed += 1
        if placed:
            added += placed
            maps += 1
    SECRETS.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{added} new caches across {maps} maps that had none")


if __name__ == "__main__":
    main()
