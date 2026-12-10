#!/usr/bin/env python3
"""The Last Bell's people: the Darklight Abyss's waystation at the foot of the Lightless Shelf, on the Glow Plains
(claude/underwater_zone_brief.md: "air-pocket waystations in each tier (hearth or graveyard, vendors)"). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_abyss_people.py

The Deepcallers' third bell, the deepest air in the sea: Mother Gizzel Tallowbrass, who built it to show her boys how
it's done, keeps it and the hearth; a Japanese ama diver works the plains; the Leeward Star's ship's surgeon studies
what glows; and a troll bone-seer has followed the whisper all the way down. Every person stands where
tools/handbuilt_sea_glow_plains.py NPC_POSITIONS says.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_glow_plains as KC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KC.NAME)

SERVICES = {"db_bellmother": ["inn"]}

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "db_bellmother": ("Mother Gizzel Tallowbrass", "goblin", F, 4, "down", 60, False,
                      ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "healing_potion_major",
                       "mana_potion_major", "cook_spice", "cook_water"],
                      "My boys each built a bell and each one thinks his is the best, so I built this one to settle "
                      "it. It's the deepest air in the sea, and it's never leaked a bubble. I'll bind your hearth "
                      "here, and you can tell them both their mother won."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    "db_ama_hana": ("Hana Kaito", "human", F, 3, "right",
                    "My grandmother was an ama, diving for abalone off Ise in the cold with one breath and a knife. "
                    "She'd have laughed at this pearl and gone down without it. I've never been this deep, and "
                    "I've never felt so far from the surface."),
    "db_surgeon_ines": ("Doctor Ines Varga", "human", F, 3, "down",
                        "I was the Leeward Star's surgeon, and now I'm the only one down here who's read a biology "
                        "book. Everything at this depth makes its own light, and some of it shouldn't be able to. "
                        "I'm writing it all down before it eats me."),
    "db_bone_seer": ("Bone-Seer Tikka", "troll", F, 3, "down",
                     "Jahmu heard da whisper in da coral, and I've followed it all da way down here. It's louder "
                     "every ledge, mon, and it knows my name now. Somet'ing at da bottom of dat trench is awake, "
                     "or it's dreamin' very loud."),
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
    z = KC.generate_sea_glow_plains()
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
    print(f"The Last Bell: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
