#!/usr/bin/env python3
"""Pearlwatch's people: the Deepcallers' stilt village on the atoll off the east coast (claude/underwater_zone_brief.md).
Idempotent.

    PYTHONPATH=. python3 tools/build_pearlwatch.py

Kyle, 9 Dec 2026: the town's people are all four of the brief's, together: Earthborn pearl divers (the Sama-Bajau and
their neighbours from the Indo-Pacific, who came through with a stretch of reef), goblin salvagers (the wrecks), coastal
trolls (who were fishing this sea long before either) and shipwreck castaways (whose ship the rift put on the atoll).
They call themselves the Deepcallers. Their faction and its shelf come with the sea's other factions (build order step
5); this is the town: the inn, the flight path, the trainers, the bank and the people the quests come from.

Every person stands where tools/handbuilt_pearlwatch.py NPC_POSITIONS says; a person in one and not the other stops the
script.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_pearlwatch as PW  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(PW.NAME)

SERVICES = {"pw_innkeeper": ["inn"], "pw_flightmaster": ["flight"]}
#: out at sea past Light's Hope, the farthest east anything else on the map is
FLIGHT_NODES = [
    ("pearlwatch", {"name": "Pearlwatch", "zone": PW.NAME, "master": "pw_flightmaster", "pos": [196, 124],
                    "continent": "eastern_kingdoms"}),
]
CLASS_TRAINER = "ct_pearlwatch"
TRAINERS = {
    "pt_pw_fish": ["cooking", "fishing"],
    "pt_pw_trade": ["jewelcrafting", "engineering"],
}
BANKER = "pw_banker"
MAILBOX = ("mailbox_pw_dockmaster", (20, 56), "assets/tiles/market/props/mailbox_orc.png",
           "Pearlwatch's mailbox is a goblin strongbox nailed to a piling, with a slot cut in the lid. Dockmaster Pazzik "
           "empties it twice a day and swears he's never read a single letter in it.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "pw_innkeeper": ("Innkeeper Mele Kahananui", "human", F, 3, "down", 60, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey",
                      "cook_spice", "cook_fruit", "cook_roots", "cook_water"],
                     "Welcome to the Driftwood. Every plank in it came off a wreck, and the roof's the hull of the "
                     "ship that brought the castaways in. I'll bind your hearth here if you want to wake up to the "
                     "sound of the lagoon."),
    "pw_flightmaster": ("Skyhook Dazzle", "goblin", F, 2, "down", 60, False,
                        ["meal_spiced_haunch", "drink_honeyed_mead", "healing_potion_major", "mana_potion_major"],
                        "Last stop before the edge of the map, pal. My birds fly anywhere there's land, and there's "
                        "nothing under the water for them to land on. If you want to go down, you swim."),
    "pw_general": ("Trader Wikket Saltspanner", "goblin", M, 3, "right", 60, False,
                   ["parchment", "healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts",
                    "meal_spiced_haunch", "drink_honeyed_mead"],
                   "Arrows, bandages, salt pork and dry socks, all of it shipped in from Booty Bay at a very fair "
                   "markup. The divers say the sea gives you everything you need. The sea doesn't take gold, though, "
                   "and I do."),
    # the Deepcallers' quartermaster (tools/build_sea_factions.py writes the faction and the shelf)
    "pw_deepcallers_quartermaster": ("Quartermaster Ayu Wulandari", "human", F, 3, "down", 60, True,
                                     ["healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts"],
                                     "I keep the Deepcallers' stores: the divers' knives, the goblins' brass and "
                                     "the trolls' beads, all on one shelf. Earn a name with us down there and "
                                     "I'll open the good boxes for you."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the Salvage Pier and the Driftwood
    "pw_boat_captain": ("Captain Rizzle Brinegear", "goblin", M, 3, "down",
                        "The run out from Booty Bay takes two days if the weather's kind and four if it isn't. I've "
                        "done it forty times and lost one hull, which is a better record than anybody else who's "
                        "tried. You want back to the mainland, you know where the boat is."),
    "pw_dockmaster": ("Dockmaster Pazzik", "goblin", M, 2, "down",
                      "I run the pier, the post and the tide tables, and I'll run your errands too if the pay's right. "
                      "Everything that comes into Pearlwatch comes through my hands. Most of it goes back out a "
                      "little lighter."),
    # ---- the Salvage Yard
    "pw_salvage_boss": ("Boss Grindla Sprocketsea", "goblin", F, 4, "down",
                        "There are more wrecks under this sea than in the whole of the South Seas, and they're older "
                        "than anything we've got charts for. I came out here for the brass. I stayed because nobody "
                        "else knows what's sinking them."),
    "pw_shipwright": ("Shipwright Nokko", "goblin", M, 2, "right",
                      "The divers' outriggers don't have a single nail in them, and they're better boats than anything "
                      "I've ever built. I've stopped arguing with them about it and started copying."),
    # ---- the Roost: Skyhook Dazzle is a vendor (above)
    # ---- the Stilt Village and the Diving Platform
    "pw_elder_diver": ("Nenek Sari Laut", "human", F, 4, "down",
                       "My people were born on boats and buried from them, long before the world turned over. When "
                       "the reef came through with us, we already knew how to live on it. The deep here is new, and "
                       "it's listening, so I'll teach you to listen back."),
    "pw_pearl_reader": ("Danilo Tan", "human", M, 3, "down",
                        "I keep the tally of every pearl that comes up out of the lagoon. You can read a clam's whole "
                        "life in its pearl if you know how to look. Lately the pearls have been coming up darker, and "
                        "I don't like what that says."),
    "pw_young_diver": ("Ika Salim", "human", F, 2, "right",
                       "I can hold my breath for five minutes without a pearl and an hour with one. Nenek says that "
                       "makes me careless. I say it makes me fast, and we're both right."),
    "pw_net_mender": ("Lolo Bakar", "human", M, 4, "down",
                      "Sixty years mending nets, and the fish here still surprise me. Yesterday I pulled up one with "
                      "a light on a stalk over its head, and it looked at me like I owed it money."),
    # ---- the Troll Quarter
    "pw_troll_elder": ("Tide-Speaker Zabari", "troll", F, 3, "down",
                       "My people fished dese waters when dey had no name, and we be fishing dem still. Da reef folk "
                       "came, da goblins came and da wreck came. Da sea, she don't mind, but somet'ing under her "
                       "does."),
    "pw_troll_hunter": ("Kojo Sharkstalker", "troll", M, 3, "left",
                        "I ride a reef shark I raised from a pup, and she bites everybody but me. Da big ones down in "
                        "da kelp, though, I don't hunt dem. Nobody hunts dem."),
    # ---- the Castaways' Wreck
    "pw_castaway_captain": ("Captain Ottilie Marsh", "human", F, 3, "down",
                            "The Leeward Star was out of Cairns with sixty souls aboard when the sky tore. We woke up "
                            "on this atoll with the ship broken over the reef and nobody's charts making sense. That's "
                            "my hull holding up the inn's roof, and I'm proud of it."),
    "pw_castaway_cook": ("Cookie Brannigan", "human", M, 2, "right",
                         "I've cooked for sixty castaways on a beach with one pot and no salt. Now there's an inn, a "
                         "market and a goblin who sells pepper, and I've never been so spoiled."),
    # ---- trainers and the bank
    "ct_pearlwatch": ("Arrin Tidewalker", "human", M, 3, "down",
                      "Whatever you fight with, the sea'll test it. I train every trade of war that's washed up "
                      "here, and I'll sharpen yours before you go down."),
    "pt_pw_fish": ("Fisher Hana Ruatoki", "human", F, 3, "down",
                   "Coral trout off the reef, trevally on the drop and things in the deep I haven't named yet. I'll "
                   "teach you to catch them and cook them, in that order."),
    "pt_pw_trade": ("Gemcutter Rafiq Noor", "human", M, 3, "down",
                    "Pearls, coral, shell and the black glass from the vents, and goblin brass to set them in. I train "
                    "jewelcrafting and engineering both, because out here you need a lens and a valve in the same "
                    "afternoon."),
    # ---- the Deepcallers' day's work (world/faction_dailies.py, tools/build_sea_dailies.py)
    "pw_tide_captain": ("Tide-Captain Mosese Tupou", "human", M, 4, "down",
                        "I hand out the Deepcallers' work for the day, and there's always more of it than hands. "
                        "Come and see me every morning, and I'll tell you where we need you."),
    "pw_banker": ("MerchantTusk", "troll", M, 3, "down", "Dere is only one bank, mon, and dere is only one me. Do not ask "
                  "how dat works. Hand me ya things and go be a hero."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(PW.NPC_POSITIONS)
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
    z = PW.generate_pearlwatch()
    for k, (x, y) in PW.NPC_POSITIONS.items():
        if not z.is_walkable(x, y):
            bad.append(f"{k} stands on an unwalkable tile ({x},{y})")


def write_people():
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for vid, (name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        x, y = PW.NPC_POSITIONS[vid]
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
        x, y = PW.NPC_POSITIONS[nid]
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
    mrec = dict(npc_id=mid, name="Mailbox", zone=HOME, x=mx, y=my, greeting=mgreet, facing="down", race="goblin",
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
        print("PROBLEMS:")
        for b in bad:
            print("  ", b)
        return 1
    made, moved = write_people()
    print(f"Pearlwatch: {made} new records, {moved} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
