#!/usr/bin/env python3
"""Flame Crest's people: the Commander and his garrison, the wind riders, the Ember Hearth inn, the bank, the shops and
the trainers, and the Nine Banners' envoy and horse trader in the Herders' Yard. Idempotent.

    PYTHONPATH=. python3 tools/build_flame_crest.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: the Burning Steppes are 51-60, built zone by zone; Flame Crest
is the one town, Horde, and pays Orgrimmar. The Nine Banners' own people (and their quartermaster) are at their camps
out in the Steppes (tools/build_burning_steppes_people.py).

Every person stands where tools/handbuilt_flame_crest.py NPC_POSITIONS says; a person in one and not the other stops
the script.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import handbuilt_flame_crest as KG  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(KG.NAME)

SERVICES = {"fc_innkeeper": ["inn"], "fc_flightmaster": ["flight"]}
FLIGHT_NODES = [
    ("flame_crest", {"name": "Flame Crest", "zone": KG.NAME, "master": "fc_flightmaster", "pos": [110, 140],
                     "continent": "eastern_kingdoms"}),
]
CLASS_TRAINER = "ct_flame_crest"
TRAINERS = {
    "pt_fc_works": ["mining", "blacksmithing"],
    "pt_fc_herbs": ["herbalism", "alchemy"],
    "pt_fc_hide": ["skinning", "leatherworking"],
    "pt_fc_cloth": ["tailoring", "enchanting"],
    "pt_fc_fish": ["cooking", "fishing"],
    "pt_fc_wood": ["woodcutting", "woodworking"],
}
#: the bank is MerchantTusk, the one troll banker in every town; the mailbox is the inn's
BANKER = "fc_banker"
MAILBOX = ("mailbox_fc_innkeeper", (66, 60), "assets/tiles/market/props/mailbox_orc.png",
           "The Ember Hearth's mailbox, scorched black down one side. The wyverns drop the post on the roof and the "
           "innkeeper's boy fishes it out of the gutter.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "fc_innkeeper": ("Innkeeper Ruga Ashmane", "orc", F, 4, "down", 54, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey", "cook_spice",
                      "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots", "cook_water"],
                     "This is the Ember Hearth, and the name was a joke before the grass started burning. Sit down and "
                     "eat something. I'll bind your hearth if you want to wake up behind a wall that isn't on fire."),
    "fc_flightmaster": ("Wind Rider Master Throk", "orc", M, 3, "down", 54, False,
                        ["meal_spiced_haunch", "drink_honeyed_mead", "healing_potion_major", "mana_potion_major"],
                        "The wyverns fly high over the steppe, because the smoke chokes them low down and the black "
                        "dragons hunt anything that flies near the mountain. Tell me where you're going and I'll pick "
                        "you one that isn't afraid of either."),
    "fc_general": ("Trader Mazga", "orc", F, 5, "right", 54, False,
                   ["parchment", "healing_potion_major", "mana_potion_major", "beast_lure_lesser", "beast_lure",
                    "heavy_arrows", "heavy_bolts", "meal_spiced_haunch", "drink_honeyed_mead", "verdant_reagent_case"],
                   "Arrows, bandages and wet cloth for your face when the smoke comes. The herders taught us that last "
                   "one, and it's the best thing I sell."),
    "fc_smith": ("Smith Durgo Ironhide", "orc", M, 3, "down", 54, True,
                 ["whetstone", "flux_medium", "coal"],
                 "The Blackrock orcs make good steel, and I've got a rack full of what we took off them. If yours is "
                 "melted, I'll swap it, and I won't ask how it melted."),
    "fc_quartermaster": ("Quartermaster Hesk", "orc", M, 3, "left", 54, True,
                         ["healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts",
                          "ironbound_prospector_case"],
                         "Orgrimmar sends the stores up the ridge and I hand them out. Anything spare, I'll sell. The "
                         "Commander says a blade on a rack doesn't kill any dragons."),
    "fc_horse_trader": ("Tumur the Horse Trader", "human", M, 5, "down", 53, False,
                        ["drink_honeyed_mead", "spiced_stew", "cook_cheese", "cook_water"],
                        "My family has traded horses on the steppe for longer than anyone wrote it down. I can't sell "
                        "you a horse, because the Banners don't sell their horses to strangers. I can sell you airag, "
                        "though, and dried curd, and you'll thank me on a long ride."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the War Hall
    "fc_commander": ("Commander Gorrash Bloodfang", "orc", M, 5, "down",
                     "Flame Crest held this ridge against the Blackrock orcs for years before your Integration. Then a "
                     "whole steppe came down around it, the black dragons set it alight, and riders I'd never heard of "
                     "started bringing me news faster than my wolves could. I've still got the same walls, and now I "
                     "need the riders more than I'd like."),
    "fc_scout_master": ("Scout-Master Vashka", "orc", F, 4, "right",
                        "My scouts run the ridge on foot, and the herders ride the grass. They see more than we do, and "
                        "they tell us about half of it. I'd do the same in their boots."),
    # ---- the Ridge Market
    "fc_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ct_flame_crest": ("Trainer Kurga Ashfist", "orc", F, 4, "down",
                       "I train the ridge's grunts, and I'll train you the same way. Tell me what you are and I'll "
                       "show you what comes next. The smoke won't make me any gentler."),
    "fc_crier": ("Runner Jinx", "goblin", F, 2, "down",
                 "News from the ridge! The burn line's moved east again, the Blackrock orcs are marching under the "
                 "mountain, and the Banners have moved their camp twice this week. That's normal, they say."),
    # ---- the Wyvern Ledge
    "fc_wind_rider": ("Wind Rider Oshka", "orc", F, 3, "left",
                      "I flew the burn line yesterday. From up there it looks like the edge of a page being turned, gold "
                      "on one side and black on the other, and it's turning toward us."),
    # ---- the Herders' Yard
    "fc_envoy": ("Baatar of the Nine Banners", "human", M, 4, "down",
                 "Aigerim sent me to sit on this ridge and talk to the orcs, so here I sit. Your Commander shouts, and "
                 "I drink tea. We understand each other better every week."),
    "fc_herd_master": ("Herd-Master Ganbold", "human", M, 2, "down",
                       "These are the Banners' remounts, and I count them every morning. Since the Tenth Banner went "
                       "over, I count them every night as well."),
    "pt_fc_hide": ("Tanner Dulma", "human", F, 3, "down",
                   "Skinning and leatherworking. On the steppe nothing of an animal goes to waste, not the hide, the "
                   "sinew or the bone. I'll teach you to take it all and use it all."),
    "pt_fc_fish": ("Cook Saule", "human", F, 4, "down",
                   "Cooking and fishing. The river's full of grayling and the lakes are full of salt, and between them "
                   "I can feed a camp. I'll teach you to do the same."),
    # ---- the Lookout
    "fc_lookout": ("Lookout Grenth", "orc", M, 3, "right",
                   "From this tower you can see the mountain, and from the mountain they can see this tower. Every "
                   "night I count the fires at Blackrock Stronghold, and every night there are more of them."),
    "fc_shaman": ("Seer Utakh", "orc", F, 4, "down",
                  "The fire on the steppe isn't natural, and it isn't wild either. Something feeds it, and something "
                  "steers it. The spirits of the grass are screaming, and I can't make them stop."),
    # ---- trainers by trade
    "pt_fc_works": ("Miner Grolt Deepvein", "orc", M, 4, "down",
                    "Mining and blacksmithing. The kopjes on the steppe are full of ore, if you can mine between the "
                    "fires. I'll teach you to dig it and work it."),
    "pt_fc_herbs": ("Herbalist Altan", "human", M, 3, "down",
                    "Herbalism and alchemy. Wormwood and steppe sage came through with the grass, and firebloom grows "
                    "in the ash behind every burn. I'll teach you to find all three."),
    "pt_fc_cloth": ("Weaver Zazji", "troll", F, 4, "down",
                    "Tailoring and enchanting. The herders' felt turns a spark better than any cloth I've woven. I'll "
                    "teach you to make it, and then how to make it hold a charm."),
    "pt_fc_wood": ("Woodwright Krag", "orc", M, 4, "down",
                   "Woodcutting and woodworking. There's no forest on the steppe, only the odd willow by the river. "
                   "I'll teach you to cut and build, and to waste nothing."),
    # ---- the gates
    "fc_north_guard": ("Grunt Thrag", "orc", M, 2, "down",
                       "North road goes down into the east half. Ogres at the Altar of Storms and Dreadmaul Rock, and "
                       "the grass is still gold out there, mostly."),
    "fc_south_guard": ("Grunt Morga", "orc", F, 2, "down",
                       "South road goes down to the west half, where the burn line is. Past that it's the Scorch, and "
                       "nobody goes there on purpose."),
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
    print(f"Flame Crest: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
