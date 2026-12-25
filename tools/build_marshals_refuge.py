#!/usr/bin/env python3
"""Marshal's Refuge's people and the ones out in the crater: the Marshals who were here first, Earth's palaeontologists
in the Bone Yard, the hunters, the shops and the trainers. Idempotent.

    PYTHONPATH=. python3 tools/build_marshals_refuge.py

docs/ungoro_brief.md. Everyone stands where the maps' NPC_POSITIONS say; a person in one and not the other stops it.
The writing of the files is tools/build_shadowprey.py's.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import build_shadowprey as BS  # noqa: E402
from tools import handbuilt_marshals_refuge as MR  # noqa: E402
from tools import handbuilt_ungoro_basin as UB, handbuilt_ungoro_ridge as UF, handbuilt_ungoro_run as UR, handbuilt_ungoro_understory as UU  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"

SERVICES = {"rfg_innkeeper": ["inn"], "rfg_flightmaster": ["flight"]}
FLIGHT_NODES = [("marshals_refuge", {"name": "Marshal's Refuge", "zone": MR.NAME, "master": "rfg_flightmaster",
                                     "pos": [64, 20], "continent": "kalimdor"})]
CLASS_TRAINER = "ct_marshals_refuge"
TRAINERS = {
    "pt_rfg_works": ["mining", "blacksmithing"], "pt_rfg_herbs": ["herbalism", "alchemy"],
    "pt_rfg_hide": ["skinning", "leatherworking"], "pt_rfg_cloth": ["tailoring", "enchanting"],
    "rfg_cook": ["cooking", "fishing"], "pt_rfg_wood": ["woodcutting", "woodworking"],
}
BANKER = "rfg_banker"
MAILBOX = ("mailbox_rfg_innkeeper", (52, 66), "assets/tiles/market/props/mailbox_orc.png",
           "The Refuge's mailbox. The post comes in with the gryphons, and about one letter in ten has been chewed.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "rfg_innkeeper": ("Innkeeper Dossie Pratt", "human", F, 21, "down", 50, False,
                     ["meal_saltback_roast", "drink_deepwell_cordial", "hunters_brace_platter", "cook_flour", "cook_honey",
                      "cook_spice", "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots", "cook_water"],
                     "I built this inn for twelve hunters and a cat. I've got ninety scientists in it now, and they "
                     "all want to eat at the same table so they can keep arguing. I'll bind your hearth here if you "
                     "don't mind the noise."),
    "rfg_flightmaster": ("Gryphon Keeper Orla Stonewing", "dwarf", F, 5, "down", 50, False,
                        ["meal_saltback_roast", "drink_deepwell_cordial", "healing_potion_masterwork", "mana_potion_masterwork"],
                        "My gryphons fly high and they don't fly at dusk. There's something out over the rookery with "
                        "forty feet of wing on it, and they've seen it eat. Tell me where you're headed."),
    "rfg_general": ("Nergal Stitchpocket", "goblin", M, 11, "down", 50, False,
                   ["parchment", "healing_potion_masterwork", "mana_potion_masterwork", "beast_lure", "broadhead_arrows",
                    "quarrel_bolts", "meal_saltback_roast", "drink_deepwell_cordial", "verdant_reagent_case"],
                   "I sell rope, lamp oil, bandages and boots. You'd be amazed how often it's just the one boot "
                   "somebody needs."),
    "rfg_smith": ("Smith Garrik Holloway", "human", M, 30, "down", 50, True, ["whetstone", "flux_medium", "coal"],
                 "Tar gets into everything out there and it eats an edge in a day. Bring me your blade before you "
                 "clean it, because everybody cleans it wrong."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the Green
    "rfg_williden": ("Williden Marshal", "human", M, 41, "down",
                    "My family's camp was six people and a stove. I went to bed one night as an explorer and woke up "
                    "as a mayor, with a piece of somebody's Montana at the bottom of my garden. What can I do for you?"),
    "rfg_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ct_marshals_refuge": ("Trainer Isolde Venn", "human", F, 33, "down",
                           "Everybody I teach here has the same question, and it's how to hit something that weighs "
                           "nine tons. Tell me what you are and we'll work out your answer."),
    "rfg_cook": ("Big Hanno", "tauren", M, 12, "left",
                "I teach cooking and fishing. A dinosaur is just a very large chicken, and I've had three professors "
                "tell me I'm closer to right than I know."),
    # ---- the Bone Yard
    "rfg_ferrante": ("Dr. Renata Falk", "human", F, 44, "down",
                    "I spent thirty years putting these animals back together out of pieces the size of my thumb. "
                    "Last month one of them sneezed on me. I had to go and sit down for a while."),
    "rfg_halvard": ("Dr. Sverre Lien", "human", M, 52, "up",
                   "I count the herds every morning. Back home there's a thin line of clay in the rock, and above it "
                   "none of these animals ever turn up again. Out there they've got calves. I count the calves twice."),
    "rfg_priddy": ("Clem Priddy", "human", M, 20, "right",
                  "I'm the preparator, so I'm the one who scrapes the rock off and glues the bits together. I'm "
                  "sixty one and I've been waiting for somebody to ask me what colour they were. They're mostly brown."),
    "rfg_spraggle": ("Spraggle Frock", "gnome", M, 2, "down",
                    "I'm looking for a friend, a green hat, and a sword, and I've been looking for all three for a "
                    "long time. If you find any of them out there, I'd take them in any order."),
    "pt_rfg_herbs": ("Herbalist Suri Wexley", "human", F, 27, "down",
                    "I teach herbalism and alchemy. Half the plants out on that plain haven't flowered anywhere for "
                    "sixty six million years, and one of them gave me a rash."),
    # ---- the Workings
    "pt_rfg_works": ("Dunna Copperlode", "dwarf", F, 8, "down",
                    "I teach mining and blacksmithing. The thorium's good here and the pylons don't like you taking "
                    "it, so I'll teach you to be quick."),
    "pt_rfg_hide": ("Old Tarrow", "tauren", M, 9, "up",
                   "I teach skinning and leatherworking. Devilsaur hide turns a spear, and it'll turn your knife as "
                   "well until you learn where to start."),
    "pt_rfg_cloth": ("Miss Adeline Croft", "human", F, 38, "down",
                    "I teach tailoring and enchanting. Nothing dries in this crater, so I'll show you what doesn't rot."),
    "pt_rfg_wood": ("Cuthbert Tilley", "human", M, 36, "left",
                   "I teach woodcutting and woodworking. Look up before you swing. I don't mean at the branches."),
    "rfg_tinker": ("Fizzy Quillbucket", "goblin", F, 14, "left",
                  "I buy tar. It burns, it sticks, it seals and it keeps the rain out, and nobody's ever asked me "
                  "where I put it all. I'd like to keep it that way."),
    # ---- the Ledge
    "rfg_teacher": ("Miss Odalys Trent", "human", F, 50, "down",
                   "There are eleven children in the Refuge now. I set them a drawing of their favourite animal and "
                   "nine of them drew the thing that ate the fence."),
    "rfg_lookout": ("Lookout Jonty", "human", M, 22, "right",
                   "I ring the bell once for a storm and twice for a stampede. If I ring it three times, get off the "
                   "road and get behind something bigger than a house."),
    # ---- the Old Cave
    "rfg_karna": ("Karna Marshal", "human", F, 29, "right",
                 "We lived in this cave for four years and thought we had the crater to ourselves. I still sleep in "
                 "here some nights. It's the only place in town you can't hear anybody say Cretaceous."),
    "rfg_pylon_reader": ("Runekeeper Brunna Flintlock", "dwarf", F, 10, "left",
                        "The pylons are writing a list. I've read the stegodon on it, and the gorillas, and every "
                        "fern in the marsh. Yesterday it started a new column, and I don't like what's in it."),
    # ---- the Gate
    "rfg_torwa": ("Torwa Pathfinder", "tauren", M, 16, "down",
                 "I've hunted this crater since before there was a town in it. I knew every animal here by its "
                 "footprint. Now I find a new one most mornings, and some of them are deeper than my knee."),
    "rfg_gate_guard": ("Gate Warden Dudley Mabbott", "human", M, 34, "down",
                      "The gate's shut at dusk and it stays shut, whoever's knocking. If you're outside when it "
                      "closes, knock anyway. I like to know who I'm looking for in the morning."),
}
#: out in the crater: npc_id -> (map, name, race, gender, variant, facing, greeting)
OUTSIDE = {
    "ugb_slope_warden": (UB, "Slope Warden Idris Kay", "human", M, 45, "down",
                        "Welcome to the bottom. I write down everyone who comes in off the Sands, and I cross them "
                        "off when they come back up. Try not to leave me with an untidy page."),
    "ugb_pylon_watcher": (UB, "Tessy Wobblecog", "gnome", F, 4, "up",
                         "It came on by itself, all at once, with every bird in the crater going quiet. I've sat here "
                         "for nineteen days since, and I'm fairly sure it's reading me back."),
    "ugb_tar_puller": (UB, "Foreman Gritz Mopple", "goblin", M, 18, "down",
                      "Tar's a simple business. You stand on the hard bit, you scoop the soft bit, and you don't lean. I've got "
                      "a crew of six, and I started with nine."),
    "ugr_camp_lead": (UR, "Dr. Nkechi Balogun", "human", F, 55, "down",
                     "Welcome to Hell Creek. I dug in this formation for fourteen seasons and I knew this river by "
                     "its mud. I knelt down and drank out of it the first morning, which I don't recommend."),
    "ugr_herd_watcher": (UR, "Casimir Bielak", "human", M, 60, "left",
                        "Keep your voice down, please. There's a duckbill with a new calf by the bend, and she's decided I'm a tree. "
                        "I've been a tree since breakfast."),
    "ugr_camp_guard": (UR, "Kenna Longspear", "tauren", F, 14, "right",
                      "These scholars walk up to things. I've pulled the same man out of the same nest twice. I like "
                      "them very much, and I haven't slept."),
    "ugr_springs_healer": (UR, "Soaker Zan'ju", "troll", M, 5, "down",
                          "Sit in de water, mon. It fix ya back, ya knees and ya temper. Just check first dat nobody "
                          "big already sittin' in it."),
    "ugf_ash_scout": (UF, "Ash Scout Merrin Vale", "human", F, 40, "down",
                     "This is as far as the ground stays where you left it. The volcano's to the south, the ash is "
                     "past that, and if you hear humming then you've gone too far."),
    "ugf_hive_reader": (UF, "Quintis Jonespyre", "night_elf", M, 6, "down",
                       "The pylons mark every creature that doesn't belong here. The silithids have been digging for a "
                       "month and not one of them has been marked. I'd very much like to know why."),
    "ugu_lamp_keeper": (UU, "Lampwright Odda Kettlestone", "dwarf", F, 7, "down",
                        "I've counted four hundred and six lamps down here, and I've put a chalk mark on every one. This "
                        "morning somebody had rubbed out the first ninety. I'd like to think it was you."),
    "ugu_cradle_reader": (UU, "Dr. Pilar Almagro", "human", F, 47, "right",
                          "I think they're nests. I don't care what the dwarf says about lamps and glass, I know a nest when I "
                          "see one. Something was hatched in every one of those, and it was hatched on purpose."),
}


def main():
    BS.SP, BS.HOME = MR, zone_key(MR.NAME)
    for k in ("SERVICES", "FLIGHT_NODES", "CLASS_TRAINER", "TRAINERS", "BANKER", "MAILBOX", "VENDORS", "AMBIENT"):
        setattr(BS, k, globals()[k])
    from tools.build_tempest_quests import voice_problems
    bad = []
    BS.people(bad)
    for mod in (UB, UR, UF, UU):
        want, have = set(mod.NPC_POSITIONS), {k for k, v in OUTSIDE.items() if v[0] is mod}
        if want != have:
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(want ^ have)}")
    for k, v in OUTSIDE.items():
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    names = {v[0] for v in VENDORS.values()} | {v[0] for k, v in AMBIENT.items() if k != BANKER} | {v[1] for v in OUTSIDE.values()}
    ids = set(VENDORS) | set(AMBIENT) | set(OUTSIDE)
    vd, ad = BS.load("data/npcs/vendors.json")["vendors"], BS.load("data/npcs/ambient_npcs.json")["npcs"]
    taken = {r["name"] for r in vd if r["vendor_id"] not in ids} | {r["name"] for r in ad if r["npc_id"] not in ids}
    bad += [f"{n} is already somebody" for n in sorted(names & taken)]
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    made, moved = BS.write_people()
    ad = BS.load("data/npcs/ambient_npcs.json")
    by = {r["npc_id"]: r for r in ad["npcs"]}
    for nid, (mod, name, race, gender, var, facing, greet) in OUTSIDE.items():
        x, y = mod.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=zone_key(mod.NAME), x=x, y=y, greeting=greet, gender=gender, race=race,
                   appearance_variant=var, facing=facing)
        if nid in by:
            safe_update(by[nid], rec)
        else:
            ad["npcs"].append(rec)
            made += 1
    BS.save("data/npcs/ambient_npcs.json", ad)
    print(f"Marshal's Refuge: {made} created, {moved} moved ({len(ids)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
