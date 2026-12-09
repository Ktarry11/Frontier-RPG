#!/usr/bin/env python3
"""Menethil Harbor's people: the harbourmaster and the garrison that still hold it, the bayou families who work out of it,
the Horde's envoy and the wind riders, the Deepwater Tavern, the bank, the shops and the trainers. Idempotent.

    PYTHONPATH=. python3 tools/build_menethil.py

claude/wetlands_plan.md. Kyle, 8 Dec 2026: the Wetlands are 30-37, built zone by zone; Menethil is the one town, neutral,
with a Horde envoy's post because of the Dragonmaw. No faction of its own: the Wetlands' quests pay Orgrimmar (the
Thorium Brotherhood and the Herders are the region's two new factions, further south).

Every person stands where tools/handbuilt_menethil_harbor.py NPC_POSITIONS says; a person in one and not the other stops
the script. The people out in the two zones are written by tools/build_wetlands_people.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import handbuilt_menethil_harbor as MH  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(MH.NAME)

SERVICES = {"mh_innkeeper": ["inn"], "mh_flightmaster": ["flight"]}
FLIGHT_NODES = [
    ("menethil_harbor", {"name": "Menethil Harbor", "zone": MH.NAME, "master": "mh_flightmaster", "pos": [16, 122],
                         "continent": "eastern_kingdoms"}),
]
CLASS_TRAINER = "ct_menethil"
TRAINERS = {
    "pt_mh_works": ["mining", "blacksmithing"],
    "pt_mh_herbs": ["herbalism", "alchemy"],
    "pt_mh_hide": ["skinning", "leatherworking"],
    "pt_mh_cloth": ["tailoring", "enchanting"],
    "pt_mh_fish": ["cooking", "fishing"],
    "pt_mh_wood": ["woodcutting", "woodworking"],
}
#: the bank is MerchantTusk, the one troll banker in every town; the mailbox is the tavern's
BANKER = "mh_banker"
MAILBOX = ("mailbox_mh_innkeeper", (78, 70), "assets/tiles/market/props/mailbox_orc.png",
           "The Deepwater Tavern's mailbox. It's nailed to a piling because the post kept floating away, and Maudie "
           "sorts whatever comes in on the boat.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "mh_innkeeper": ("Maudie Fairweather", "human", F, 4, "down", 34, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey", "cook_spice",
                      "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots", "cook_water"],
                     "Welcome to the Deepwater Tavern. The name was a joke before the water came up, and now it's just "
                     "accurate. The beds are dry, the stew is hot, and I'll bind your hearth here if you want "
                     "somewhere to come back to."),
    "mh_flightmaster": ("Wind Rider Master Tagha", "orc", F, 3, "down", 34, False,
                        ["meal_spiced_haunch", "drink_honeyed_mead", "healing_potion_major", "mana_potion_major"],
                        "The Warchief sent us three wind riders and told us to keep the envoy alive. The riders "
                        "fly better than they swim, which is lucky round here. Where do you want to go?"),
    "mh_general": ("Hollis Penrose", "human", M, 5, "right", 34, False,
                   ["parchment", "healing_potion_major", "mana_potion_major", "beast_lure_lesser", "beast_lure",
                    "heavy_arrows", "heavy_bolts", "meal_spiced_haunch", "drink_honeyed_mead", "verdant_reagent_case"],
                   "Everything I sell came in on a boat or out of the marsh, and you can usually tell which by the "
                   "smell. The shop's been in my family four generations. It's been on stilts for three years."),
    "mh_smith": ("Torva Brassbeard", "dwarf", F, 3, "down", 34, True,
                 ["whetstone", "flux_medium", "coal"],
                 "Damp gets into everything here, steel most of all. Bring your gear in before it rusts through, and "
                 "if it already has, I've got better on the rack."),
    "mh_remy": ("Remy Arceneaux", "human", M, 4, "down", 33, False,
                ["spiced_stew", "cook_spice", "cook_roots", "cook_flour", "cook_water"],
                "Catfish, gar, crawfish when I can get 'em, and something with too many teeth my mama won't let me "
                "name. Everything's fresh this morning. Me and my brothers pull it out of the bayou down south."),
    "mh_quartermaster": ("Sergeant Alden Crewe", "human", M, 3, "left", 34, True,
                         ["healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts",
                          "ironbound_prospector_case"],
                         "The keep's stores are the King's stores, technically, and the King hasn't written in "
                         "three years. So I'm selling them. Captain Halloran says that's fine as long as it's "
                         "spent on the walls."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the Harbour
    "mh_harbourmaster": ("Harbourmaster Brannoc Stonepier", "dwarf", M, 5, "down",
                         "Every pier in this harbour used to sit a good six feet above the water. Now I'm bailing "
                         "out the office every morning and arguing with three sides about whose boats go where. "
                         "I'd like everyone to stop arguing on my pier."),
    "mh_dockhand": ("Dockhand Pell Corwin", "human", M, 2, "left",
                    "Nets don't mend themselves. I've been at this one since dawn, and something out in the bay "
                    "has been chewing through them faster than I can tie."),
    # ---- Keep Hill
    "mh_captain": ("Captain Wynne Halloran", "human", F, 4, "down",
                   "Menethil Keep has held this harbour for a hundred years, and it'll hold it while I'm in charge "
                   "of it. Who's flying which banner doesn't matter much anymore. What matters is who's standing on "
                   "the wall when the Dragonmaw come down out of the hills."),
    # ---- Deepwater Square
    "mh_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ct_menethil": ("Trainer Osric Vane", "human", M, 4, "down",
                    "I trained the garrison's recruits before the water came, and now I train anyone who comes "
                    "through the gate. Tell me what you are and I'll show you what comes next."),
    "mh_crier": ("Little Tobias Fenn", "human", M, 1, "down",
                 "News from the harbour! The east road's flooded again, the Dragonmaw were seen at the creep, and "
                 "the boat from Grom'gol is late. That last one's every week, so it's not really news."),
    # ---- the Drowned Row
    "mh_josette": ("Josette Guidry", "human", F, 5, "down",
                   "I was a nurse at the hospital in Houma, and when the water came I was the closest thing to a "
                   "doctor anyone down at the landing had. Now I'm the closest thing up here too. Mind the "
                   "boardwalk, the third plank's rotten."),
    "mh_old_ambrose": ("Ambrose Landry", "human", M, 6, "right",
                       "This is Terrebonne Parish, and anybody tells you different is trying to sell you something. "
                       "Water's the same, the gators are the same, and that dwarf on the pier is just a short fella "
                       "from Lafourche."),
    "pt_mh_fish": ("Angler Celeste Boudreaux", "human", F, 4, "down",
                   "Cooking and fishing. My daddy taught me both on a pirogue in the Atchafalaya, and I'll teach you "
                   "the same way. You catch it clean, you cook it hot, and you never waste the head."),
    "pt_mh_herbs": ("Herbalist Wenna Thorne", "human", F, 3, "down",
                    "Herbalism and alchemy. The marsh grows more than it ever did, half of it I'd never seen before "
                    "the families came. I'll teach you to find it and what it's good for."),
    # ---- the Horde Post
    "mh_envoy": ("Envoy Garrak Ashjaw", "orc", M, 5, "down",
                 "I wore the Dragonmaw's colours for twelve years and chained red dragons in Grim Batol. I walked "
                 "out the day the Warchief's word reached the internment camps, and now he's sent me back to talk "
                 "the rest of them home. Some of them will come. Most will try to kill me first."),
    "mh_grunt": ("Grunt Rakka", "orc", F, 2, "left",
                 "The envoy talks and I watch his back. In a town full of humans and dwarves, that's mostly watching "
                 "them stare at me. Out at the creep it's a lot more work."),
    # ---- trainers by trade
    "pt_mh_works": ("Smith-Master Gorin Deepforge", "dwarf", M, 4, "down",
                    "Mining and blacksmithing. The hills round Dun Modr are thick with ore, if you can get past the "
                    "Dark Irons squatting in them. I'll teach you to dig it out and work it."),
    "pt_mh_hide": ("Tanner Bryce Holloway", "human", M, 3, "down",
                   "Skinning and leatherworking. Raptor hide, crocolisk, and now gator, which makes a better boot "
                   "than any of them. I'll teach you to take it clean and work it soft."),
    "pt_mh_cloth": ("Seamstress Ida Threadgill", "human", F, 4, "down",
                    "Tailoring and enchanting. Everything in this town is damp, so I'll teach you to sew something "
                    "that keeps the wet out, and then how to make it hold a charm."),
    "pt_mh_wood": ("Woodwright Fenwick Ash", "human", M, 4, "down",
                   "Woodcutting and woodworking. Half this town is boardwalk now, and boardwalk rots. I'll teach "
                   "you to cut good timber and build with it, and you can help me keep the town above water."),
    # ---- the gates
    "mh_east_guard": ("Keep Guard Edwin Lowe", "human", M, 2, "down",
                      "East gate's the old dwarven road to the Thandol Span. Watch for gnolls in the fen, and stay on "
                      "the road where it isn't underwater."),
    "mh_south_guard": ("Keep Guard Marta Ellis", "human", F, 2, "down",
                       "South gate goes down into the bayou, the families' country. Past their landing it's Dragonmaw "
                       "country too, and you'll know when you've crossed into it."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(MH.NPC_POSITIONS)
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
        x, y = MH.NPC_POSITIONS[vid]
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
        x, y = MH.NPC_POSITIONS[nid]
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
    print(f"Menethil Harbor: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
