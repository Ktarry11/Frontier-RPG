#!/usr/bin/env python3
"""The people out in Winterspring's four zones (Everlook's own are tools/build_everlook.py). Idempotent.

    PYTHONPATH=. python3 tools/build_winterspring_people.py

Every person stands where their map's NPC_POSITIONS says (tools/handbuilt_winterspring_<zone>.py); a person in one and
not the other stops the script. Most of Winterspring's quests come from Everlook (docs/winterspring_brief.md); these
are the camps and watchers out in the snow who give the rest, and the Timbermaw who want their cousins back.

The recruits (Wade Lindgren at the Trapline, Ximena Huaman at the Glacier Foot) are placed by
tools/build_sheet5_recruits.py, not here.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import (handbuilt_winterspring_west as W, handbuilt_winterspring_east as E,  # noqa: E402
                   handbuilt_winterspring_north as N, handbuilt_winterspring_south as S)
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
MAPS = (W, E, N, S)

#: npc_id -> (name, race, gender, variant, facing, greeting)
PEOPLE = {
    # ---- Winterspring West
    "ws_tm_ruuk": ("Ruuk Frostpaw", "furbolg", M, 4, "down",
                   "The Elders sent us to hold the tunnel's mouth, and we hold it. The Winterfall were our cousins "
                   "once. Now they come down out of the hollow with the rot in their eyes, and they don't know our "
                   "names."),
    "ws_tm_ghala": ("Ghala Mossmane", "furbolg", F, 3, "right",
                    "The spirits up here are cold and slow to answer, but they do answer. They tell me the rot came "
                    "up from underneath, from somewhere deep, and that it's still coming."),
    "ws_sf_ilyara": ("Sentinel Ilyara Dawnsong", "night_elf", F, 3, "down",
                     "Starfall has kept watch over this lake since before Everlook was a trading post. The goblins "
                     "think we're quaint. We think they're loud, and we're both right."),
    "ws_sf_thalonius": ("Thalonius Frostbrow", "night_elf", M, 5, "left",
                        "The moonwell still answers, even this far north. The Highborne ghosts on the lake don't, "
                        "and they've grown restless since the Integration. Something woke them, and they want "
                        "someone to listen."),
    "ws_springs_sabine": ("Sabine Lachance", "human", F, 4, "right",
                          "I ran a hot springs lodge outside Takhini, near Whitehorse, for twenty years. Then I woke "
                          "up beside these, with chimaeras in them. I've decided they're mine now. The chimaeras "
                          "haven't agreed yet."),
    # ---- Winterspring East
    "ws_e_tm_burr": ("Burr Ashpelt", "furbolg", M, 3, "right",
                     "That's Winterfall Village down there, my mother's village once. I watch it every day and every "
                     "day it's worse. If you're going in, tell me what you see. I can't go myself, because they'd "
                     "know me."),
    "ws_e_owl_maelis": ("Maelis Featherveil", "night_elf", F, 4, "down",
                        "The great owls have roosted in this thicket for a thousand years. Lately they're angry, and "
                        "they dive at anything that moves. Something has been raiding their nests, and I mean to "
                        "find out what."),
    "ws_e_muskeg_june": ("June Tetlichi", "human", F, 6, "down",
                         "I'm from Fort McPherson, up on the Peel River. My grandfather taught me to read a muskeg "
                         "before I could read a book. This one's the same as ours, and it's just as willing to swallow "
                         "you if you step wrong."),
    "ws_e_watcher_ryn": ("Watcher Ryn Coldvigil", "night_elf", M, 4, "left",
                         "The Watchers keep this gorge because it's the coldest place in Winterspring, and the cold "
                         "keeps things still. Since the Integration, the wraiths have started whispering. I'd like "
                         "them to stop."),
    # ---- Winterspring North
    "ws_n_trap_mattie": ("Mattie Kaye", "human", F, 5, "down",
                         "Trapline's mine, from Carmacks, where I ran one for twenty-six winters. The furs up here "
                         "are thicker than anything on the Yukon, and the wolves are bolder. Don't touch the sets, "
                         "and we'll get along fine."),
    "ws_n_tm_orrin": ("Orrin Mossmane", "furbolg", M, 4, "right",
                      "There's a door into the deep dens just there, and another on the far side of the snow. That's "
                      "where the rot started, the Elders say. I watch the door. Nothing good has come out of it yet."),
    "ws_n_glacier_eske": ("Eske Halvard", "human", M, 4, "down",
                          "I studied glaciers in Fairbanks for thirty years, and I've never seen one move like this. "
                          "It's advancing, not retreating, which no glacier on Earth was doing. I'd love to know "
                          "what's feeding it."),
    # ---- Winterspring South
    "ws_s_tomas": ("Tomas Quispe", "human", M, 4, "right",
                   "I carried packs for climbers out of Caraz for half my life, and I've never seen an icefall this "
                   "loud. Ximena says it's safe if you move quickly. She's usually right, so I usually move quickly."),
    "ws_s_kirin_vael": ("Apprentice Vael Frostquill", "blood_elf", M, 3, "down",
                        "Magister Coldspark sent me to watch Mazthoril, and I've been watching it for three weeks. "
                        "The blue dragons don't usually guard their caves this hard. They're afraid of something, "
                        "or they're hiding it."),
    "ws_s_watcher_ise": ("Watcher Ise Nightfrost", "night_elf", F, 5, "down",
                         "Darkwhisper Gorge was sealed long before your grandparents were born. The seal's breaking, "
                         "and the demons are walking out through the cracks. I'm holding the mouth with whoever "
                         "Everlook sends me."),
    "ws_s_hyjal_aeris": ("Aeris Greenwarden", "night_elf", F, 4, "right",
                         "Beyond that light is Hyjal, and Hyjal is closed to everyone, for now. The trees on this "
                         "side are growing faster than they should. Whatever is happening in there, it's pushing at "
                         "the border."),
}


def check(bad):
    from tools.build_tempest_quests import voice_problems
    want = {}
    for mod in MAPS:
        for k in mod.NPC_POSITIONS:
            want[k] = mod.NAME
    if set(want) != set(PEOPLE):
        bad.append(f"roster and maps disagree: {sorted(set(want) ^ set(PEOPLE))}")
    for k, v in PEOPLE.items():
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    return want


def main():
    bad = []
    where = check(bad)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    pos = {k: v for mod in MAPS for k, v in mod.NPC_POSITIONS.items()}
    p = ROOT / "data/npcs/ambient_npcs.json"
    ad = json.loads(p.read_text(encoding="utf-8"))
    by = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for nid, (name, race, gender, var, facing, greet) in PEOPLE.items():
        x, y = pos[nid]
        rec = dict(npc_id=nid, name=name, zone=zone_key(where[nid]), x=x, y=y, greeting=greet, gender=gender,
                   race=race, appearance_variant=var, facing=facing)
        if nid in by:
            moved += bool(safe_update(by[nid], rec))
        else:
            ad["npcs"].append(rec)
            made += 1
    p.write_text(json.dumps(ad, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Winterspring's people: {made} created, {moved} moved ({len(PEOPLE)} over four maps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
