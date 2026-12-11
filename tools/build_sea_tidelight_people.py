#!/usr/bin/env python3
"""Tidelight's Oaren: the ones who lead and defend the city, the Deep Coral's town (claude/underwater_zone_brief.md, the
finishing list's step 3; Kyle's OA-2, claude/oaren_art_prompts.md). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_tidelight_people.py

They speak in light, so what they say here is what their light says. Ambient for now: Tidelight's quests come with the
finishing list's step 5. Every person stands where tools/handbuilt_sea_tidelight.py NPC_POSITIONS says; the crowd is
tools/townsfolk/tidelight.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_tidelight as KC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KC.NAME)

SERVICES = {"td_guest_keeper": ["inn"]}    # the Guest Mat is the city's inn

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    # the Oaren's quartermaster (tools/build_sea_factions.py writes the faction and the shelf)
    "td_oaren_quartermaster": ("Keeper of Gifts", "oaren", F, 38, "down", 60, True,
                               ["healing_potion_major", "mana_potion_major"],
                               "We don't sell, the way your people sell. We give to those who've given to us, and I "
                               "keep count, slowly and carefully. Your light's still new to me, but it's getting "
                               "brighter."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting); variant is the place in race_registry._OAREN_VARIANTS
AMBIENT = {
    "td_first_light": ("The First Light", "oaren", F, 47, "down",
                       "You've come a long way down to stand in front of me, and slowly is the only way I know how to "
                       "say welcome. My light is the oldest in Tidelight. It's seen your people's ships come and go "
                       "since before you had a word for the sea."),
    "td_war_leader": ("War-Leader of the Wardens", "oaren", M, 46, "down",
                      "We're a gentle people, and that's exactly why someone has to stand at the edge with a glaive. "
                      "The naga learned that once, a long time ago. They've started to forget."),
    "td_council_indigo": ("Elder of the Indigo Light", "oaren", F, 42, "down",
                          "I sit on the council because I'm old enough to remember why we made the rules. Most of "
                          "them are about patience. The rest are about the door far below."),
    "td_council_pearl": ("Elder of the Pearl Light", "oaren", M, 43, "down",
                         "My light speaks for the gardens and the beds, and for everyone who tends them. When the "
                         "cutters come, it's my light that goes dark first."),
    "td_council_tablet": ("Elder of the Carved Light", "oaren", F, 44, "down",
                          "Everything we remember is carved on these tablets, in spirals of light. You can't read "
                          "them yet, but Halia's learning, and she reads faster than any surface folk before her."),
    "td_warden_captain": ("Captain of the Wardens", "oaren", M, 29, "down",
                          "My wardens drill every morning on the Ring, and they drill slowly, because a warden who "
                          "rushes misses. Watch them for a while, and you'll see how we've lasted."),
    "td_light_mage": ("Light-Mage of the Well", "oaren", F, 36, "down",
                      "The Lightwell holds the city's oldest light, and I keep it from going out. It flickered last "
                      "month for the first time in a thousand years, and nobody on the council will say why."),
    "td_day_warden": ("Warden of the Day's Watch", "oaren", M, 33, "down",
                      "Every morning I'm told where the city needs hands, and every morning I pass it on to whoever "
                      "comes to the Ring. Come back to me each day, and there'll be something worth your light."),
    "td_guest_keeper": ("Keeper of the Guest Mat", "oaren", M, 16, "down",
                        "The surface folk who stay in Tidelight stay on this mat, and I look after them. They're loud "
                        "and quick and they mean well, and most of them don't know they're shouting."),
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
    z = KC.generate_sea_tidelight()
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
    print(f"Tidelight: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
