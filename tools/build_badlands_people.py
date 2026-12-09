#!/usr/bin/env python3
"""The people out in the Badlands' two maps (not Kargath's: tools/build_kargath.py). Idempotent.

    PYTHONPATH=. python3 tools/build_badlands_people.py

Each stands where its map's NPC_POSITIONS says (tools/handbuilt_badlands_north.py, tools/handbuilt_badlands_south.py);
a person in one and not the other stops the script. Most of the zone's quests come from Kargath; these are the ones
out where the trouble is (claude/badlands_gorge_steppes_brief.md).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_badlands_north as BN, handbuilt_badlands_south as BS  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
#: npc_id -> (map module, name, race, gender, variant, facing, greeting)
PEOPLE = {
    # ---- Badlands North
    "bn_algaz_scout": (BN, "Scout Turga", "orc", F, 3, "right",
                       "Kargath's south down the road, and everything between here and there wants to eat you. The "
                       "striped cliffs weren't there three years ago, and neither was half of what lives in them."),
    "bn_dig_foreman": (BN, "Dig-Foreman Hurley Copperseam", "dwarf", M, 5, "down",
                       "Twenty years the Explorers' League dug at those doors, and I was here for every one of them. "
                       "Then they opened on their own. My crew ran, and I'm still deciding whether they were the smart "
                       "ones."),
    "bn_geologist": (BN, "Priya Natarajan", "human", F, 3, "down",
                     "Dr. Ayer's my advisor, and she sent me out here to map the contact between the two "
                     "formations. There isn't one. The new rock just sits on the old like a book on a table, and I "
                     "can't stop staring at it."),
    # ---- Badlands South
    "bs_bone_reader": (BS, "Dr. Adaeze Okafor", "human", F, 4, "down",
                       "I spent my whole career digging in the Morrison Formation, and the rock split open here the "
                       "day the world changed. There's an allosaur in it, nearly whole. I haven't slept properly in "
                       "a week, and I don't care."),
    "bs_fortress_spy": (BS, "Scout Brakk Dustfang", "orc", M, 3, "left",
                        "Keep your head down. Angor's walls have eyes, and the Shadowforge have been sending carts "
                        "east all week. I'm counting them for the Warlord, and the count's getting too long."),
    "bs_stone_wife": (BS, "Lorraine Pike", "human", F, 6, "down",
                      "My husband's out there in the rows, waving. The keepers turned him to stone a month ago, and I "
                      "come out every day to stand with him. They walk right past me, and I don't know why."),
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
    print(f"the Badlands' people: {made} created, {moved} moved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
