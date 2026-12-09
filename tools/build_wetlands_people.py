#!/usr/bin/env python3
"""The people out in the Wetlands' two maps (not Menethil's: tools/build_menethil.py). Idempotent.

    PYTHONPATH=. python3 tools/build_wetlands_people.py

Each stands where its map's NPC_POSITIONS says (tools/handbuilt_wetlands_north.py, tools/handbuilt_wetlands_south.py);
a person in one and not the other stops the script. Most of the zone's quests come from Menethil; these are the ones
out where the trouble is (claude/wetlands_plan.md).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_wetlands_north as WN, handbuilt_wetlands_south as WS  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
#: npc_id -> (map module, name, race, gender, variant, facing, greeting)
PEOPLE = {
    # ---- Wetlands North
    "wn_span_warden": (WN, "Rope-Warden Hilda Stonebraid", "dwarf", F, 4, "down",
                       "The Thandol Span lost its middle the day the world changed, and I've spent three years "
                       "keeping the rope bridge across the gap from coming down with it. Mind the planks. Every one "
                       "of them is newer than the last."),
    "wn_modr_scout": (WN, "Scout Varra Grimtusk", "orc", F, 3, "right",
                      "Dun Modr was a dwarven hold once. Now there are Dark Irons in it, digging like they've lost "
                      "something, and I'm up here counting how many of them there are for the envoy."),
    "wn_fen_trapper": (WN, "Lucien Breaux", "human", M, 5, "down",
                       "I came north out of the bayou looking for dry land and found this, which is wetter than "
                       "home and full of gnolls. The traps are good up here, though, and nobody's poaching my lines "
                       "but the crocolisks."),
    # ---- Wetlands South
    "ws_odile": (WS, "Odile Arceneaux", "human", F, 6, "down",
                 "This is the landing, and these are my people. Forty-two of us came through with the water, and "
                 "thirty-nine are still alive, and I mean to keep it that way. If you're here to help, there's "
                 "work. If you're here to take, there's the gators."),
    "ws_thibault": (WS, "Thibault Arceneaux", "human", M, 4, "down",
                    "Mama runs the landing and I run the water. I know every channel from here to the pass, and "
                    "I know which ones the dragons sleep by now. That's a thing I never wanted to know."),
    "ws_defector": (WS, "Mokra Bladescar", "orc", F, 4, "left",
                    "Twelve years I wore the Dragonmaw's colours. I left them in the reeds the night the envoy's "
                    "word reached the camp, and I've been hiding out here since, waiting for him to come and "
                    "find me. Has he sent you?"),
    "ws_pens_watcher": (WS, "Watcher Graz Ironhide", "orc", M, 3, "down",
                        "The Dragonmaw are still going down into those pens every night, and they're bringing "
                        "chains with them. Whatever's left alive down there, they want it back."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def main():
    from tools.build_tempest_quests import voice_problems
    bad = []
    for mod in (WN, WS):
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
    print(f"the Wetlands' people: {made} created, {moved} moved")
    return 0


if __name__ == "__main__":
    sys.exit(main())
