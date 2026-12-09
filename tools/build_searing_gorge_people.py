#!/usr/bin/env python3
"""The people out on the Searing Gorge's two maps (not Thorium Point's: tools/build_thorium_point.py). Idempotent.

    PYTHONPATH=. python3 tools/build_searing_gorge_people.py

Each stands where its map's NPC_POSITIONS says (tools/handbuilt_gorge_rim.py, tools/handbuilt_the_cauldron.py);
a person in one and not the other stops the script. Most of the zone's quests come from Thorium Point; these are the ones
out where the trouble is (claude/badlands_gorge_steppes_brief.md).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_gorge_rim as BN, handbuilt_the_cauldron as BS  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
#: npc_id -> (map module, name, race, gender, variant, facing, greeting)
PEOPLE = {
    # ---- the Gorge Rim
    "gr_pass_lookout": (BN, "Lookout Dagna Firebrow", "dwarf", F, 3, "left",
                        "Thorium Point's west along the rim, and the Badlands are back down the pass. Everything "
                        "in between is either steaming, burning or carrying a whip."),
    "gr_vent_crew": (BN, "Kristjan Einarsson", "human", M, 4, "down",
                     "I read the vents for Dr. Hallsdottir. Back home I'd go a year without seeing one this angry, "
                     "and out here there are forty of them in a field."),
    "gr_escaped_slave": (BN, "Hemmi Gudmundsson", "human", M, 5, "down",
                         "I had a farm under Hekla, and then I had shackles. Keep your voice down, because the "
                         "slavers still come out this way looking for the ones who got loose."),
    # ---- the Cauldron
    "ca_vent_team": (BS, "Helga Sveinsdottir", "human", F, 3, "down",
                     "We're the forward vent team, which means we're the ones who find out the hard way. Mind the "
                     "crust, because it doesn't always stay down."),
    "ca_brotherhood_scout": (BS, "Scout Borin Cinderstep", "dwarf", M, 4, "left",
                             "From here I can see the Rise and the gate both. The Thane wants to know the minute "
                             "either one moves, and so far it's been a long minute."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def main():
    from tools.build_tempest_quests import voice_problems
    bad = []
    for mod in (BN, BS):
        want = set(mod.NPC_POSITIONS)
        have = {k for k, v in PEOPLE.items() if v[0] is mod}
        if want != have:
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(want ^ have)}")
    for k, v in PEOPLE.items():
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    ad = load("data/npcs/ambient_npcs.json")
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for nid, (mod, name, race, gender, var, facing, greet) in PEOPLE.items():
        x, y = mod.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=zone_key(mod.NAME), x=x, y=y, greeting=greet, gender=gender,
                   race=race, appearance_variant=var, facing=facing)
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
        else:
            ad["npcs"].append(rec)
            made += 1
    (ROOT / "data/npcs/ambient_npcs.json").write_text(json.dumps(ad, indent=2, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")
    print(f"the Searing Gorge's people: {made} created, {moved} moved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
