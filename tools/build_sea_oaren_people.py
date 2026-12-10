#!/usr/bin/env python3
"""The Oaren of the Lantern Grove, in the Coral Gardens: the first of the deep sea's old people anyone can stand beside
(claude/underwater_zone_brief.md; Kyle's OA-1 and OA-2 art, claude/oaren_art_prompts.md). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_oaren_people.py

They speak in light, so what they say here is what their light says, the way Light-Reader Halia reads it. Ambient for
now: the Oaren give quests from their own town (the finishing list's step 3), where the First Light and the Keeper of
the Sealed Door will stand. Every person stands where tools/handbuilt_sea_coral_gardens.py NPC_POSITIONS says.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_coral_gardens as KC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KC.NAME)

SERVICES = {}

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {}
#: npc_id -> (name, race, gender, variant, facing, greeting); variant is the place in race_registry._OAREN_VARIANTS
AMBIENT = {
    "oa_grove_leader": ("Leader of the Grove", "oaren", F, 22, "down",
                        "My light says welcome, slowly, the way we say everything. You're the one who sat so still "
                        "that the grove glowed gold for you. We remember that, and we remember for a long time."),
    "oa_light_speaker": ("Light-Speaker", "oaren", F, 2, "down",
                         "Halia's learning to read me, and she reads me better every day. She still thinks good "
                         "morning and good evening are the same word, though. To us they nearly are."),
    "oa_garden_tender": ("Garden-Tender", "oaren", M, 0, "right",
                         "Every bed in this garden was planted before your grandmother's grandmother was born. I prune "
                         "them a little each day. They'll outlive me, and that's the whole point of a garden."),
    "oa_lantern_keeper": ("Lantern-Keeper", "oaren", M, 3, "down",
                          "I keep the grove's lanterns lit, because a light that goes out down here doesn't come back "
                          "easily. Some of ours went out a long time ago, far below. We don't speak of where."),
    "oa_grove_warden": ("Grove Warden", "oaren", M, 24, "down",
                        "The naga cut our beds and we let them, because we're slow and they're not. I'd rather they "
                        "didn't come to this grove, though. My spear is old, but it remembers what it's for."),
    "oa_grove_elder": ("Old One of the Grove", "oaren", F, 1, "down",
                       "My light's gone dim with age, so you'll have to lean close to hear it. I've watched your "
                       "people come down the wall, one breath at a time. You're braver than you look, all of you."),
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
    z = KC.generate_sea_coral_gardens()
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
    print(f"The Lantern Grove: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
