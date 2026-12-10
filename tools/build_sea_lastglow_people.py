#!/usr/bin/env python3
"""Lastglow's Oaren: the vigil's keepers, the Darklight Abyss's town (claude/underwater_zone_brief.md, the finishing
list's step 3; Kyle's OA-1 and OA-2, claude/oaren_art_prompts.md). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_lastglow_people.py

They speak in light, so what they say here is what their light says. Ambient for now: Lastglow's quests come with the
finishing list's step 5. Every person stands where tools/handbuilt_sea_lastglow.py NPC_POSITIONS says; the crowd is
tools/townsfolk/lastglow.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_lastglow as KC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KC.NAME)

SERVICES = {"lg_guest_keeper": ["inn"]}

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {}
#: npc_id -> (name, race, gender, variant, facing, greeting); variant is the place in race_registry._OAREN_VARIANTS
AMBIENT = {
    "lg_guest_keeper": ("Keeper of the Guest Stones", "oaren", M, 8, "down",
                        "Anyone who comes down this far gets a stone to rest on and a light kept on for them, and "
                        "that's my work. The surface folk sleep badly here, because it's so quiet, so I hum for them "
                        "until they drift off."),
    "lg_door_keeper": ("Keeper of the Sealed Door", "oaren", F, 45, "down",
                       "My light's nearly out, because I'm in mourning, and I've been in mourning a very long time. I "
                       "keep the memory of the door below, and of everyone who went behind it. Don't ask me to open "
                       "it, because I don't know how, and I wouldn't if I did."),
    "lg_vigil_warden": ("Warden of the Vigil", "oaren", M, 27, "down",
                        "My breastplate's been cracked and mended four times, and every crack came up out of the "
                        "trench. We keep the watch so the city doesn't have to. Somebody has to stand in the dark."),
    "lg_deep_hunter": ("Deep-Hunter", "oaren", F, 30, "right",
                       "I hunt by dimming my light until the things down here forget I'm there. The angler's lure "
                       "looks like one of us, and it's taken more of my people than the naga ever have."),
    "lg_ward_keeper": ("Ward-Keeper of the Watchfire", "oaren", M, 39, "down",
                       "These pearls circling me hold the watch-light's ward, and I've held it for two hundred years "
                       "without a break. It's been heavier this year, and I can feel something pushing on it."),
    "lg_mourner": ("Chief Mourner", "oaren", F, 15, "down",
                   "We come to the Steps to grieve the ones the deep took, and the deep's taken a lot of us lately. "
                   "Sit with me for a moment if you like, and don't say anything, because silence is our word for "
                   "love."),
    "lg_scout": ("Trench Scout", "oaren", M, 31, "down",
                 "I go down the trench's ledges with my light almost dark, as far as I dare. The whisper's louder "
                 "every time I go, and last time it said a word I knew."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(KC.NPC_POSITIONS)
    if roster != want:
        bad.append(f"roster and layout disagree: {sorted(roster ^ want)}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    z = KC.generate_sea_lastglow()
    for k, (x, y) in KC.NPC_POSITIONS.items():
        if not z.is_walkable(x, y):
            bad.append(f"{k} stands on an unwalkable tile ({x},{y})")


def write_people():
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for vid, (name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        x, y = KC.NPC_POSITIONS[vid]
        rec = dict(vendor_id=vid, name=name, zone=HOME, x=x, y=y, tile_sprite="npc", buys_from_player=True,
                   faction="neutral", gear_level=gl, sells_gear=gear, race=race, gender=gender,
                   appearance_variant=var, facing=facing, greeting=greet)
        if vid in vby:
            moved += bool(safe_update(vby[vid], rec))
            vby[vid]["zone"] = HOME
        else:
            rec["sells"] = list(stock)
            vd["vendors"].append(rec)
            made += 1
    for nid, (name, race, gender, var, facing, greet) in AMBIENT.items():
        x, y = KC.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=HOME, x=x, y=y, greeting=greet, gender=gender, race=race,
                   appearance_variant=var, facing=facing)
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
            aby[nid]["zone"] = HOME
        else:
            ad["npcs"].append(rec)
            made += 1
    save("data/npcs/vendors.json", vd)
    save("data/npcs/ambient_npcs.json", ad)

    td = load("data/travel/travel_data.json")
    for k, v in SERVICES.items():
        td["services"][k] = sorted(set(td["services"].get(k, [])) | set(v))
    save("data/travel/travel_data.json", td)
    return made, moved


def main():
    bad = []
    people(bad)
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  ", b)
        return 1
    made, moved = write_people()
    print(f"Lastglow: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
