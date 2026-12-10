#!/usr/bin/env python3
"""Bellmoor's people: the Kelp Forest's town (moved up from the Air-Bell on the Sunlit Canopy's Landing, 10 Dec 2026) (claude/underwater_zone_brief.md:
"air-pocket waystations in each tier (hearth or graveyard, vendors)"). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_kelp_people.py

A goblin diving bell anchored in the kelp with air in it, and the Deepcallers who work the forest from it: the
bellwright who keeps the air in, the bell's cook (the hearth), a diver who scouts the kelp, a troll shadow-hunter who
tracks the Coil, and Bosun Pete Halloran of the Leeward Star, who swam out to the wrecks in the first week and came
back white as paper. Every person stands where tools/handbuilt_sea_sunlit_canopy.py NPC_POSITIONS says.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_sea_bellmoor as KC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KC.NAME)

SERVICES = {"kb_bell_cook": ["inn"]}

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "kb_bell_cook": ("Bell-Cook Marta Oyelaran", "human", F, 3, "down", 60, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "healing_potion_major",
                      "mana_potion_major", "cook_spice", "cook_water"],
                     "There's air in the bell, a stove that runs on bladder gas and a pot that never empties. It's "
                     "the only warm place in the kelp, so I'll bind your hearth here if you're staying down. Mind "
                     "your head on the way in, because everybody hits it."),
    "bm_trader": ("Trader Skeezle Brassbottom", "goblin", M, 5, "down", 60, False,
                  ["healing_potion_major", "mana_potion_major", "cook_water", "cook_spice", "drink_honeyed_mead",
                   "meal_spiced_haunch"],
                  "Everything on this mat came down the Long Drop on somebody's back, so the prices include the "
                  "climb. I've got potions, food and a very good rope. Ask me about the rope, because nobody ever "
                  "does."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # Bellmoor's own Oaren (10 Dec 2026; Kyle: "underwater towns are mostly all Oaren people"). The variant is the
    # place in world/race_registry._OAREN_VARIANTS.
    "bm_weaver": ("Weaver of the Mat", "oaren", F, 6, "down",
                  "Every mat in Bellmoor was woven by my hands or my mother's, out of kelp and light. The surface folk "
                  "tie theirs down with rope, and we don't say anything, because they're trying their best. Mind the "
                  "loose strands on your way past."),
    "bm_well_keeper": ("Keeper of the Lightwell", "oaren", M, 13, "down",
                       "The Lightwell's the reason there's a town here at all, because it's the only light the kelp "
                       "can't shade. My work is to keep it clear. The silt never stops falling, and neither do I."),
    "kb_bellwright": ("Bellwright Fizzik Tallowbrass", "goblin", M, 3, "down",
                      "I built this bell out of a salvage tank and a lot of nerve, and it's held air for three months. "
                      "The kelp holds it down and the bladders keep it topped up. Don't poke anything that hisses, "
                      "because that's the part keeping you alive."),
    "kb_diver_rangi": ("Rangi Tawhiri", "human", M, 3, "right",
                       "My people crossed the whole Pacific in waka with nothing but the stars and the swell to steer "
                       "by. This forest's harder to read than any ocean. I scout it for Nenek, and most days it scouts "
                       "me back."),
    "kb_shadow_hunter": ("Shadow-Hunter Ama'zuri", "troll", F, 3, "down",
                         "I come down here to track one t'ing, and dat's da Coil. Da divers call her Grandmother, "
                         "because she was old when deir great-grandmothers were young. She don't make a sound, so I "
                         "watch da kelp move instead."),
    "kb_bosun": ("Bosun Pete Halloran", "human", M, 4, "down",
                 "Thirty years at sea, and the only time I've ever run from anything was from those wrecks. The "
                 "captain thinks I'm hiding down here. Maybe I am, but somebody's got to keep an eye on the "
                 "naga, and I'd rather it was me."),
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
    z = KC.generate_sea_bellmoor()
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
    print(f"Bellmoor: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
