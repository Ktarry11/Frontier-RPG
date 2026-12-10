#!/usr/bin/env python3
"""The Wall-Bell's people: the Deep Coral's waystation on the Reef Wall's Lip (claude/underwater_zone_brief.md:
"air-pocket waystations in each tier (hearth or graveyard, vendors)"). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_coral_people.py

The Deepcallers' second bell, hung off the top of the great reef wall: Fizzik's brother Noz keeps it and the hearth, a
Samoan wall-diver scouts the ledges, a troll witch doctor has come down after the whisper, and a light-reader from
Hawai'i has learned enough of the Oaren's light to say good morning. Every person stands where
tools/handbuilt_sea_reef_wall.py NPC_POSITIONS says.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_reef_wall as KC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KC.NAME)

SERVICES = {"cw_bellkeeper": ["inn"]}

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "cw_bellkeeper": ("Bellkeeper Noz Tallowbrass", "goblin", M, 2, "down", 60, False,
                      ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "healing_potion_major",
                       "mana_potion_major", "cook_spice", "cook_water"],
                      "Fizzik built the first bell, so naturally I built a better one. This one's got a second room "
                      "and a stove that doesn't leak, and it hangs off a cliff, which he never thought of. I'll bind "
                      "your hearth here if you're working the wall."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    "cw_diver_malia": ("Malia Fonoti", "human", F, 2, "right",
                       "Back home in Samoa we free-dived the reef walls for fun, but they stopped at forty metres. "
                       "This one doesn't stop. I scout the ledges for Nenek, and I always know where the blue is "
                       "behind me."),
    "cw_witch_doctor": ("Witch Doctor Jahmu", "troll", M, 3, "down",
                        "Zabari sent me down because da song-shell had somet'ing in it besides da queen. I hear it "
                        "too, mon, under da coral, quiet like a heartbeat. I came to find out whose."),
    "cw_light_reader": ("Light-Reader Halia Kealoha", "human", F, 3, "down",
                        "The Oaren don't talk, they glow, and it took me a month to learn how they say good "
                        "morning. They let me sit in their grove now if I'm very still. I've never been so patient "
                        "in my life, and my grandmother would laugh to see it."),
    "cw_bell_rigger": ("Rigger Totes Sprocketsea", "goblin", M, 2, "left",
                       "Grindla's my aunt, and she sent me to keep the bell's chains tight. One chain goes and we "
                       "swing, two go and we fall all the way down the wall. I check them every hour, and I'll be "
                       "honest, I like my job less every time."),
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
    z = KC.generate_sea_reef_wall()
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
    print(f"The Wall-Bell: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
