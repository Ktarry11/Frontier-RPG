#!/usr/bin/env python3
"""Kargath's people: the Warlord and her garrison, the wind riders, the Last Water inn, the bank, the shops and the
trainers, and the Earthborn of the Wash Camp who walked in out of the desert. Idempotent.

    PYTHONPATH=. python3 tools/build_kargath.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: the Badlands are 35-47, built zone by zone; Kargath is the one
town, Horde, and the Badlands' quests pay Orgrimmar.

Every person stands where tools/handbuilt_kargath.py NPC_POSITIONS says; a person in one and not the other stops the
script. The people out in the two zones are written by tools/build_badlands_people.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import handbuilt_kargath as KG  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KG.NAME)

SERVICES = {"kg_innkeeper": ["inn"], "kg_flightmaster": ["flight"]}
FLIGHT_NODES = [
    ("kargath", {"name": "Kargath", "zone": KG.NAME, "master": "kg_flightmaster", "pos": [36, 130],
                 "continent": "eastern_kingdoms"}),
]
CLASS_TRAINER = "ct_kargath"
TRAINERS = {
    "pt_kg_works": ["mining", "blacksmithing"],
    "pt_kg_herbs": ["herbalism", "alchemy"],
    "pt_kg_hide": ["skinning", "leatherworking"],
    "pt_kg_cloth": ["tailoring", "enchanting"],
    "pt_kg_fish": ["cooking", "fishing"],
    "pt_kg_wood": ["woodcutting", "woodworking"],
}
#: the bank is MerchantTusk, the one troll banker in every town; the mailbox is the inn's
BANKER = "kg_banker"
MAILBOX = ("mailbox_kg_innkeeper", (66, 60), "assets/tiles/market/props/mailbox_orc.png",
           "The Last Water's mailbox, chained to the well so the wind can't take it. Whatever comes in on the "
           "wyverns gets sorted by whoever's sober.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "kg_innkeeper": ("Innkeeper Shagra", "orc", F, 4, "down", 38, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey", "cook_spice",
                      "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots", "cook_water"],
                     "This is the Last Water, because it is. There's nothing to drink between here and the Searing "
                     "Gorge but what you carry. Sit down, eat something, and I'll bind your hearth if you want to "
                     "wake up somewhere with walls."),
    "kg_flightmaster": ("Wind Rider Master Dokhan", "orc", M, 3, "down", 38, False,
                        ["meal_spiced_haunch", "drink_honeyed_mead", "healing_potion_major", "mana_potion_major"],
                        "The wyverns hate the heat off the flats, and they hate those new striped cliffs more. They "
                        "won't land near the stone keepers at all. Tell me where you're going and I'll find you one "
                        "that's in a mood to fly."),
    "kg_general": ("Gorza the Trader", "orc", F, 5, "right", 38, False,
                   ["parchment", "healing_potion_major", "mana_potion_major", "beast_lure_lesser", "beast_lure",
                    "heavy_arrows", "heavy_bolts", "meal_spiced_haunch", "drink_honeyed_mead", "verdant_reagent_case"],
                   "Water skins, arrows, bandages, and more water skins. If you're going out past the canyons and "
                   "you aren't buying water, I'm not selling you anything else. I've buried enough customers."),
    "kg_smith": ("Smith Throk Ironjaw", "orc", M, 3, "down", 38, True,
                 ["whetstone", "flux_medium", "coal"],
                 "Grit gets in every joint of every buckle out here. Bring your gear in before it locks up, and if "
                 "you've already lost a fight to a trogg, I've got better on the rack."),
    "kg_quartermaster": ("Quartermaster Bolga", "orc", F, 3, "left", 38, True,
                         ["healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts",
                          "ironbound_prospector_case"],
                         "Orgrimmar sends the supplies and I hand them out. Anything left over, I'll sell. The "
                         "Warlord says a sword on a rack doesn't kill any ogres."),
    "kg_hollis": ("Nora Begay-Tate", "human", F, 5, "down", 37, False,
                  ["drink_honeyed_mead", "spiced_stew", "cook_spice", "cook_roots", "cook_water"],
                  "My family ran a trading post off the highway for three generations, and I'm still running one. "
                  "The road's gone and half my customers are green, but people still need coffee and someone who "
                  "knows where the water is. I'm the second one."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the Warlord's Ledge
    "kg_warlord": ("Warlord Grenna Steelhide", "orc", F, 5, "down",
                   "Kargath held this canyon against the Dark Irons and the ogres for years before your Integration. "
                   "Then the ground doubled overnight, something woke under Uldaman, and the statues started walking. "
                   "I've got the same walls and three times the enemies, and you look like you'll do."),
    "kg_scout_master": ("Scout-Master Ruuk", "orc", M, 4, "right",
                        "Every scout I send out comes back with a new map, because the old one's wrong. There are "
                        "canyons out there that weren't there last spring, and some of my scouts haven't come back "
                        "at all."),
    # ---- the Canyon Market
    "kg_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ct_kargath": ("Trainer Gulda Ashfist", "orc", F, 4, "down",
                   "I train Kargath's grunts, and I'll train you the same way. Tell me what you are and I'll show you "
                   "what comes next. Don't expect me to be gentle about it."),
    "kg_crier": ("Runner Zazik", "goblin", M, 2, "down",
                 "News from the canyon! The Dustbelch ogres are fighting each other again, the troggs are out of the "
                 "dig, and someone saw a stone keeper standing on the north road. It was there all night, and it was "
                 "gone by breakfast."),
    # ---- the Wyvern Ledge
    "kg_wind_rider": ("Wind Rider Kesh", "orc", F, 3, "left",
                      "I flew the south half yesterday. There's a field of statues down there that I'd swear were "
                      "people last week. I didn't land."),
    # ---- the Wash Camp: the Earthborn
    "kg_dr_ayer": ("Dr. Lena Ayer", "human", F, 4, "down",
                   "I spent twenty years mapping the Navajo Sandstone out of Moab, and I'd know those cross-beds "
                   "anywhere. They're sitting right on top of rock that's a completely different age, and there's "
                   "no contact zone between them. That's not how geology works, but that's the way things are now."),
    "kg_river_guide": ("Cal Moody", "human", M, 3, "right",
                       "I ran the Colorado for eleven years. Rafts, rapids, the whole thing. Now I'm a river guide "
                       "in a place with no river, so mostly I guide folks to the spring and tell them not to drink "
                       "the green stuff."),
    "pt_kg_herbs": ("Herbalist Tavi Mesa", "human", F, 3, "down",
                    "Herbalism and alchemy. I'm finding sage and mesquite I know from home growing next to plants "
                    "the orcs have names for and I don't. I'll teach you to find both and what they're good for."),
    "pt_kg_fish": ("Cook Bertie Laramie", "human", M, 4, "down",
                   "Cooking and fishing. There's a spring under this camp with fish in it that shouldn't be there, "
                   "and I've stopped asking how. I'll teach you to catch them and cook them on a hot rock."),
    # ---- the Pens
    "kg_kodo_master": ("Kodo-Master Rhuk", "orc", M, 5, "down",
                       "The kodos hate the new canyons. They're too narrow to turn around in, and a kodo that can't "
                       "turn around panics. I've lost two this month to slot canyons and one to a statue."),
    "pt_kg_hide": ("Tanner Urska", "orc", F, 3, "down",
                   "Skinning and leatherworking. Basilisk hide, scorpid plate, and buzzard, if you're desperate. "
                   "I'll teach you to take it clean and work it soft."),
    # ---- trainers by trade
    "pt_kg_works": ("Miner Groth Deepdelve", "orc", M, 4, "down",
                    "Mining and blacksmithing. The Badlands are full of ore, and now they're full of two kinds of "
                    "rock stacked on top of each other. I'll teach you to tell which is worth digging."),
    "pt_kg_cloth": ("Weaver Sazi", "troll", F, 4, "down",
                    "Tailoring and enchanting. Out here you want cloth that keeps the sun off and the sand out. "
                    "I'll teach you to make it, and then how to make it hold a charm."),
    "pt_kg_wood": ("Woodwright Torvak", "orc", M, 4, "down",
                   "Woodcutting and woodworking. There's not a real tree for a day's walk, so every board in Kargath "
                   "came a long way. I'll teach you to cut and build, and to waste nothing."),
    # ---- the gates
    "kg_north_guard": ("Grunt Mok'tar", "orc", M, 2, "down",
                       "North road goes up past the Uldaman dig to the Dun Algaz pass. Watch for troggs near the "
                       "dig and ogres past the canyons, and don't stand still near the statues."),
    "kg_east_guard": ("Grunt Varra", "orc", F, 2, "down",
                      "East road goes down into the south half. Hoodoos, dragon bones and the keepers' fields. If "
                      "something made of stone asks you a question, don't answer it."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(KG.NPC_POSITIONS)
    if roster != want:
        bad.append(f"roster and layout disagree: {sorted(roster ^ want)}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        if k == BANKER:
            continue                       # MerchantTusk's line is his own, everywhere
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
        x, y = KG.NPC_POSITIONS[vid]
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
        x, y = KG.NPC_POSITIONS[nid]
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
    print(f"Kargath: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
