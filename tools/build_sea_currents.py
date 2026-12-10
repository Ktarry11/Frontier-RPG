"""The sea's currents: travel between the towns going down (claude/underwater_zone_brief.md, the finishing list's step 4).

Kyle, 10 Dec 2026: "we need actual towns going down a bit, maybe a way to move between them". The Oaren ride the great
currents that run down the slope of the sea, and a current-keeper in each town will send you along them. It is the
flight network with water instead of wind (world/travel_manager.py): speak to a keeper once to learn their current, pay
to ride to any current you've learned, and the ride passes time by the depth you cover. The sea is a network of its
own ("sea" in travel_data.json), so no current reaches the surface and no windrider comes down. Learning a current
means you swam there first, so the breath gates (world/zone_gates.py) still decide how deep you can go.

    PYTHONPATH=. python3 tools/build_sea_currents.py     (idempotent)

Each keeper stands where the map's KEEPERS says.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_pearl_lagoon as LAGOON  # noqa: E402
from tools import handbuilt_sea_bellmoor as BELL  # noqa: E402
from tools import handbuilt_sea_tidelight as TIDE  # noqa: E402
from tools import handbuilt_sea_lastglow as LAST  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"

#: node id -> (map module, generator, node name, depth on the chart, keeper id, keeper name, gender, variant, greeting)
#: The depth is the "pos" the fare and the time are worked out from: a hop down one tier is about an hour.
CURRENTS = {
    "sea_anchor_line": (LAGOON, "generate_sea_pearl_lagoon", "The Anchor Line", 0, "cur_anchor_line",
                        "Current-Keeper of the Shallows", F, 5,
                        "The great current starts right here, under Pearlwatch's platform, and runs all the way down "
                        "the slope to the dark. I'll put you in it if you know where you're going. It's gentle up "
                        "here, but it isn't gentle at the bottom."),
    "sea_bellmoor": (BELL, "generate_sea_bellmoor", "Bellmoor", 55, "cur_bellmoor",
                     "Current-Keeper of the Kelp", M, 11,
                     "The current bends round the kelp here, and the Air-Bell's people ride it more than we do. "
                     "Fizzik keeps asking me if he can put a motor on it. I keep telling him the sea's already "
                     "got one."),
    "sea_tidelight": (TIDE, "generate_sea_tidelight", "Tidelight", 110, "cur_tidelight",
                      "Current-Keeper of Tidelight", F, 19,
                      "Every current in the sea passes through Tidelight sooner or later, and I keep the gate where "
                      "they meet. Tell me where you want to go, and hold on tight. The city's current is the "
                      "fastest there is."),
    "sea_lastglow": (LAST, "generate_sea_lastglow", "Lastglow", 170, "cur_lastglow",
                     "Current-Keeper of the Vigil", M, 22,
                     "This is where the current ends, because nothing sensible goes any further. The wardens ride it "
                     "home when their month's done, and you can see the light come back into them on the way up. "
                     "I send everyone off with a little extra light for the trip."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check(bad):
    from tools.build_tempest_quests import voice_problems
    for nid, (mod, gen, _name, _depth, kid, _kn, _g, _v, greet) in CURRENTS.items():
        if kid not in getattr(mod, "KEEPERS", {}):
            bad.append(f"{nid}: {mod.NAME}'s KEEPERS has no {kid}")
            continue
        bad += [f"{kid}: {p}" for p in voice_problems(greet)]
        z = getattr(mod, gen)()
        x, y = mod.KEEPERS[kid]
        if not z.is_walkable(x, y):
            bad.append(f"{kid} stands on an unwalkable tile ({x},{y}) in {mod.NAME}")


def write():
    ad = load("data/npcs/ambient_npcs.json")
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    td = load("data/travel/travel_data.json")
    for nid, (mod, _gen, name, depth, kid, kname, gender, var, greet) in CURRENTS.items():
        x, y = mod.KEEPERS[kid]
        home = zone_key(mod.NAME)
        rec = dict(npc_id=kid, name=kname, zone=home, x=x, y=y, greeting=greet, gender=gender, race="oaren",
                   appearance_variant=var, facing="down")
        if kid in aby:
            moved += bool(safe_update(aby[kid], rec))
            aby[kid]["zone"] = home
        else:
            ad["npcs"].append(rec)
            made += 1
        td["flight_nodes"][nid] = {"name": name, "zone": mod.NAME, "master": kid, "pos": [0, depth],
                                   "continent": "sea"}
        td["services"][kid] = sorted(set(td["services"].get(kid, [])) | {"flight"})
    save("data/npcs/ambient_npcs.json", ad)
    save("data/travel/travel_data.json", td)
    return made, moved


def main():
    bad = []
    check(bad)
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  ", b)
        return 1
    made, moved = write()
    print(f"currents: {len(CURRENTS)} nodes, {made} new keepers, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
