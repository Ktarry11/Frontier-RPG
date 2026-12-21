#!/usr/bin/env python3
"""Shadowprey Village's people: the Darkspear headman and the village, the driftwood inn, the bank, the shops and the
trainers, the wind riders on the bluff, the dockmaster and the Feathermoon boat, and the walk-in camp of everyone the
land threw out. Idempotent.

    PYTHONPATH=. python3 tools/build_shadowprey.py

claude/desolace_brief.md. Kyle, 20 Dec 2026: Shadowprey is Desolace's town, its own map with an inn and a flight master,
and about 70% of the zone's quests come from it. A boat runs from its pier to Feathermoon.

Every person stands where tools/handbuilt_shadowprey_village.py NPC_POSITIONS says; a person in one and not the other
stops the script. The people out on Desolace's maps are written by tools/build_desolace_people.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import handbuilt_shadowprey_village as SP  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(SP.NAME)

SERVICES = {"sp_innkeeper": ["inn"], "sp_flightmaster": ["flight"]}
FLIGHT_NODES = [
    ("shadowprey_village", {"name": "Shadowprey Village", "zone": SP.NAME, "master": "sp_flightmaster",
                            "pos": [80, 20], "continent": "kalimdor"}),
]
CLASS_TRAINER = "ct_shadowprey"
TRAINERS = {
    "pt_sp_works": ["mining", "blacksmithing"],
    "pt_sp_herbs": ["herbalism", "alchemy"],
    "pt_sp_hide": ["skinning", "leatherworking"],
    "pt_sp_cloth": ["tailoring", "enchanting"],
    "pt_sp_fish": ["cooking", "fishing"],
    "pt_sp_wood": ["woodcutting", "woodworking"],
}
BANKER = "sp_banker"
MAILBOX = ("mailbox_sp_innkeeper", (64, 60), "assets/tiles/market/props/mailbox_orc.png",
           "The inn's mailbox, nailed to a post by the door. The wind riders bring the mail when they "
           "remember to, and the boat brings the rest.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "sp_innkeeper": ("Innkeeper Zanjira", "troll", F, 4, "down", 35, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey",
                      "cook_spice", "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots",
                      "cook_water"],
                     "This inn was a ship once, till the sea threw it up on our beach. It sleeps forty and "
                     "there's ninety of us in it most nights. Find a corner, eat what's in the pot, and I'll bind "
                     "your hearth here if you want somewhere to come back to."),
    "sp_flightmaster": ("Wind Rider Master Jekzo", "troll", M, 3, "down", 35, False,
                        ["meal_spiced_haunch", "drink_honeyed_mead", "healing_potion_major", "mana_potion_major"],
                        "The wyverns don't like flying over the salt. It throws the sun back at them and they come "
                        "down blinking. Tell me where you're going, and I'll pick one with good eyes."),
    "sp_general": ("Rakzi the Trader", "troll", F, 5, "right", 35, False,
                   ["parchment", "healing_potion_major", "mana_potion_major", "beast_lure_lesser", "beast_lure",
                    "heavy_arrows", "heavy_bolts", "meal_spiced_haunch", "drink_honeyed_mead",
                    "verdant_reagent_case"],
                   "Water, arrows, bandages, salt fish. Everything I sell comes in on the boat or off the sea. If "
                   "you're walking out into the grey, buy twice the water you think you'll need."),
    "sp_smith": ("Smith Bazzu", "troll", M, 3, "down", 35, True,
                 ["whetstone", "flux_medium", "coal"],
                 "Sea air rusts a blade overnight, and the dust out there gets in the rust. I sharpen, I oil, and "
                 "I've got better steel on the rack if yours is past saving."),
    "sp_dockmaster": ("Dockmaster Ula'mo", "troll", F, 4, "left", 35, False,
                      ["meal_spiced_haunch", "drink_honeyed_mead", "cook_water"],
                      "The boat runs down the coast to Feathermoon and back. The elves let us tie up, so we let them "
                      "buy our fish. Step aboard whenever you like, the tide doesn't care who's on it."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the four who give Desolace's quests alongside the village (tools/desolace_quests.py)
    "sp_walkin_keeper": ("Nita Longwalker", "tauren", F, 6, "down",
                         "I keep the list. Everyone who walks in off the grey gives me their name and the names of "
                         "the people they're looking for, and I read the whole thing out every night by the fire."),
    "sp_shadow_hunter": ("Shadow Hunter Zal'jani", "troll", M, 6, "left",
                         "I hunt what the loa tell me to hunt. Lately they point south, at the green light in the "
                         "salt, and they don't stop pointing."),
    "sp_legionnaire": ("Legionnaire Murka", "orc", F, 9, "down",
                       "Orgrimmar sent me to count demons. I've stopped sending the count back, because nobody "
                       "believes it, and I'm starting to think I'd rather they didn't."),
    "sp_salvager": ("Nix Rattlegear", "goblin", M, 3, "down",
                    "Every wreck on this coast came through with your lot, and so did half the junk in it. I'm not "
                    "saying it's your fault the market's gone mad. I'm saying it isn't mine."),
    # ---- the Hut Ring
    "sp_headman": ("Headman Ro'tash", "troll", M, 5, "down",
                   "Shadowprey was twenty huts and a lot of fish. Now it's every centaur who quit a clan, every "
                   "tauren who lost a herd, and a camp full of your Earthborn. I feed them all. Help me keep it that "
                   "way and you'll eat too."),
    "sp_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ct_shadowprey": ("Trainer Shaynu", "troll", F, 4, "down",
                      "I train the village's hunters and its fishers, and they fight better than you'd think. Tell "
                      "me what you are and I'll show you what comes next."),
    "sp_crier": ("Runner Moz'ji", "troll", M, 2, "down",
                 "News from the grey! The Magram burned another Gelkis camp, the salt pan's grown again, and the "
                 "ghost herd walked right past Freewater. Nobody's sure where it's going, and nobody wants to "
                 "follow it."),
    # ---- the Bluff
    "sp_wind_rider": ("Wind Rider Nakoa", "troll", F, 3, "left",
                      "I flew over the south yesterday. There's green fire coming up out of the ground down there, "
                      "and the salt flats shine like a mirror. I didn't land, and I won't."),
    # ---- the Docks
    "sp_net_mender": ("Hasha", "troll", F, 4, "right",
                      "The fish changed when the land did. Half of what comes up in the nets I've never seen, and "
                      "the other half's twice as big as it should be. I mend the nets and I don't ask."),
    "pt_sp_fish": ("Cook Tahwa", "troll", M, 3, "down",
                   "Cooking and fishing. The grey sea's got more in it than you'd think, and I'll teach you to "
                   "catch it and cook it on a hot stone."),
    # ---- the Walk-In Camp
    "sp_ranger": ("Ranger Teresa Ochoa", "human", F, 4, "down",
                  "I spent fifteen years as a ranger at Furnace Creek, telling tourists not to hike Badwater in "
                  "July. Then Death Valley came through and landed here. I'm still telling people to carry water, "
                  "and they're still not listening."),
    "sp_prospector": ("Roy Haskins", "human", M, 4, "right",
                      "My granddad hauled borax out of the valley with a twenty-mule team. I came through with the "
                      "salt and the mules didn't. If you find anything shiny out on that pan, bring it here first."),
    "sp_ghost_walker": ("Waya Saltreader", "tauren", F, 6, "down",
                        "I'm a Ghost Walker. I read the kodo trail and I walk the dead home, or I did until the salt "
                        "cut the trail in two. The herd still walks it, and they don't know where to stop."),
    "pt_sp_herbs": ("Herbalist Vashira", "troll", F, 3, "down",
                    "Herbalism and alchemy. That gold field out in the grey is full of flowers I've never seen and a "
                    "few I have. I'll teach you to tell the good ones from the rest."),
    "pt_sp_hide": ("Tanner Grenzik", "troll", M, 3, "down",
                   "Skinning and leatherworking. Kodo hide, scorpid plate, basilisk if you're brave. I'll teach you to "
                   "take it clean and work it soft."),
    # ---- trainers by trade, round the ring
    "pt_sp_works": ("Miner Zul'den", "troll", M, 4, "down",
                    "Mining and blacksmithing. There's iron in the ridges and gold in the breaks, and borax on the "
                    "pan if you ask the Earthborn. I'll teach you to dig and to work what you dig."),
    "pt_sp_cloth": ("Weaver Tikki", "troll", F, 4, "down",
                    "Tailoring and enchanting. Out here you want cloth that keeps the sun off and the grit out. I'll "
                    "teach you to make it, and then how to make it hold a charm."),
    "pt_sp_wood": ("Woodwright Ozenji", "troll", M, 4, "down",
                   "Woodcutting and woodworking. Every board in this village came off a wreck or down the coast, so "
                   "we waste nothing. I'll teach you to cut and build the same way."),
    # ---- the gate
    "sp_gate_guard": ("Guard Kazu", "troll", M, 2, "down",
                      "The road goes east into the grey and splits at the middle. North's the Burning Road, south's "
                      "the salt and the Coven, and east is the bones. Stay on the road and you'll be fine."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(SP.NPC_POSITIONS)
    if roster != want:
        bad.append(f"roster and layout disagree: {sorted(roster ^ want)}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        if k == BANKER:
            continue
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    bad += [f"{MAILBOX[0]}: {p}" for p in voice_problems(MAILBOX[3])]
    for sid in TRAINERS:
        if sid not in AMBIENT:
            bad.append(f"trainer {sid} has no record")


def write_people():
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for vid, (name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        x, y = SP.NPC_POSITIONS[vid]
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
        x, y = SP.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=HOME, x=x, y=y, greeting=greet, gender=gender, race=race,
                   appearance_variant=var, facing=facing)
        if nid == CLASS_TRAINER:
            rec["trains_class"] = "*"
        if nid == BANKER:
            rec.update(is_banker=True, sprite_scale=2.0, art_of="org_banker")
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
            aby[nid]["zone"] = HOME
        else:
            ad["npcs"].append(rec)
            made += 1
    mid, (mx, my), prop, mgreet = MAILBOX
    mrec = dict(npc_id=mid, name="Mailbox", zone=HOME, x=mx, y=my, greeting=mgreet, facing="down", race="human",
                appearance_variant=0, is_mailbox=True, prop=prop)
    if mid in aby:
        moved += bool(safe_update(aby[mid], mrec))
    else:
        ad["npcs"].append(mrec)
        made += 1
    save("data/npcs/vendors.json", vd)
    save("data/npcs/ambient_npcs.json", ad)

    td = load("data/travel/travel_data.json")
    for k, v in SERVICES.items():
        td["services"][k] = sorted(set(td["services"].get(k, [])) | set(v))
    for key, node in FLIGHT_NODES:
        td["flight_nodes"][key] = node
    save("data/travel/travel_data.json", td)
    tr = load("data/training/trainers.json")
    tr["class_trainers"].setdefault(CLASS_TRAINER, "*")
    for k, v in TRAINERS.items():
        tr["profession_trainers"][k] = list(v)
    (ROOT / "data/training/trainers.json").write_text(json.dumps(tr, indent=2) + "\n", encoding="utf-8")
    return made, moved


def main():
    bad = []
    people(bad)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    made, moved = write_people()
    print(f"Shadowprey Village: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
