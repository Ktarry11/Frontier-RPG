#!/usr/bin/env python3
"""Silithus's people: Cenarion Hold, the caravan out on the dunes, the Unjoined, and the ones who hold the posts between.
Idempotent.

    PYTHONPATH=. python3 tools/build_cenarion_hold.py

docs/silithus_brief.md. Everyone stands where the maps' NPC_POSITIONS say; a person in one and not the other stops it.
The writing of the files is tools/build_shadowprey.py's. ART names the people with a picture of their own (sheets SI1 and
SI3), copied to assets/npcs/leaders/<npc_id>/.

HOW THE UNJOINED TALK (Kyle, 22 Dec 2026): "something learning the language. Like a bug trying." They're missing the small
words, they're unsure who "you" and "I" are, and they mean every bit of it. Their lines skip the full-sentence rule.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import build_shadowprey as BS  # noqa: E402
from tools import handbuilt_cenarion_hold as CH  # noqa: E402
from tools import handbuilt_silithus_east as SE, handbuilt_silithus_south as SS, handbuilt_silithus_west as SW  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"

SERVICES = {"chd_innkeeper": ["inn"], "chd_flightmaster": ["flight"]}
FLIGHT_NODES = [("cenarion_hold", {"name": "Cenarion Hold", "zone": CH.NAME, "master": "chd_flightmaster",
                                   "pos": [92, 20], "continent": "kalimdor"})]
CLASS_TRAINER = "ct_cenarion_hold"
TRAINERS = {
    "pt_chd_works": ["mining", "blacksmithing"], "pt_chd_herbs": ["herbalism", "alchemy"],
    "pt_chd_hide": ["skinning", "leatherworking"], "pt_chd_cloth": ["tailoring", "enchanting"],
    "chd_cook": ["cooking", "fishing"], "pt_chd_wood": ["woodcutting", "woodworking"],
}
BANKER = "chd_banker"
MAILBOX = ("mailbox_chd_innkeeper", (52, 66), "assets/tiles/market/props/mailbox_orc.png",
           "The Hold's mailbox. There's a drift of sand in the bottom of it, and all the letters crunch.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "chd_innkeeper": ("Innkeeper Calandrath Dewleaf", "night_elf", M, 7, "down", 58, False,
                     ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey",
                      "cook_spice", "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots", "cook_water"],
                     "For nine hundred years this inn had one guest at a time, and I knew what he wanted for breakfast. "
                     "Now there's a queue for the bath. I can bind your hearth here, if you'll shake your boots out first."),
    "chd_flightmaster": ("Hippogryph Keeper Runela", "night_elf", F, 9, "down", 58, False,
                        ["meal_ember_glazed_ribs", "drink_starfall_wine", "healing_potion_masterwork", "mana_potion_masterwork"],
                        "They'll take you anywhere but west. One of them came back from there last month and wouldn't stop "
                        "answering to its name, over and over, whether I'd called it or not."),
    "chd_general": ("Pesk Sunbonnet", "goblin", F, 9, "down", 58, False,
                   ["parchment", "healing_potion_masterwork", "mana_potion_masterwork", "beast_lure", "barbed_arrows",
                    "barbed_bolts", "meal_ember_glazed_ribs", "drink_starfall_wine", "verdant_reagent_case"],
                   "I came out here to sell water, and it turns out the druids give it away. So I sell hats. Everybody "
                   "laughs at the hat until about noon."),
    "chd_smith": ("Smith Dornan Ashby", "human", M, 26, "down", 58, True, ["whetstone", "flux_medium", "coal"],
                 "Those shells turn a good edge like it was a butter knife. I've started keeping a box of the blades that "
                 "didn't work, so people can see what they're up against."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the Well Court
    "chd_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "You walk across a whole desert, mon, and who do you find? Me. Put ya things in de box. De sand can't "
                  "get in dere. Nobody know why."),
    "ct_cenarion_hold": ("Trainer Aurelius Finch", "human", M, 48, "down",
                         "People come to me having learned to fight things that don't talk. It's a different business when it "
                         "says hello first. Tell me what you are and we'll get you ready for it."),
    "chd_cook": ("Mother Oshawi", "tauren", F, 11, "left",
                "I teach cooking and fishing. Yes, there's fishing. There's one pond, there's one fish in it, and we've come to "
                "an understanding."),
    # ---- the Circle
    "chd_elder": ("Elder Hanu Stillhorn", "tauren", M, 10, "down",
                 "I've kept this watch for thirty years, and the hard part was always staying awake. Then one night "
                 "something out there wished me good evening. I haven't had any trouble staying awake since."),
    "chd_archdruid": ("Thaelis Oakshade", "night_elf", M, 12, "down",
                     "I helped to shut that gate, the first time. I was young and I thought shut meant finished. You'll "
                     "find I'm a good deal more careful with my words these days."),
    "pt_chd_herbs": ("Herbalist Tawa Greengrass", "tauren", F, 8, "down",
                    "I teach herbalism and alchemy. There are eleven plants in this desert that will kill you and two that "
                    "will save you, and they all look like the same dead stick."),
    # ---- the Listening House
    "chd_scholar": ("Scribe Lorien Vael'tar", "blood_elf", M, 8, "down",
                   "I've filled fourteen notebooks with things it's said. It learned to count before it learned to lie. I "
                   "was rather proud of it, right up until I noticed that it was counting us."),
    "chd_transcriber": ("Ngaio Tamihana", "human", F, 31, "down",
                       "I used to teach new arrivals English in Auckland. After a while you'd hear it when somebody was one "
                       "word off saying what they meant. That thing out there's about one word off."),
    "pt_chd_cloth": ("Weaver Solenne", "night_elf", F, 5, "down",
                    "I teach tailoring and enchanting. Bring me something loose and pale, and I'll show you why nobody out "
                    "here wears black twice."),
    # ---- the Muster
    "pt_chd_works": ("Rurik Sunpeel", "dwarf", M, 13, "down",
                    "I teach mining and blacksmithing. My nose has come off four times since the spring. The ore's "
                    "grand, though, so I'm stopping."),
    "pt_chd_hide": ("Skinner Vrokka", "orc", F, 7, "up",
                   "I teach skinning and leatherworking. With the ones from the hive you don't cut, you find the seam and "
                   "you lean. If it apologises, it isn't dead yet."),
    "pt_chd_wood": ("Oleander Bramble", "night_elf", M, 4, "left",
                   "I teach woodcutting and woodworking. There are nineteen trees in the whole of Silithus. We'll be "
                   "practising on a drawing."),
    "chd_veteran": ("Grenda Scarhand", "orc", F, 12, "right",
                   "I fought them when they only screamed. I had dreams about it for years. Last week one of them told me "
                   "mind the step, and I went and sat behind the forge until it got dark."),
    "chd_healer": ("Healer Maren Holt", "human", F, 36, "left",
                  "It's sunstroke, scorpions and spit, in that order. If you've been spat on, don't rub it. If you've "
                  "been talked to, come and sit with me a minute anyway."),
    # ---- the Garden Terrace
    "chd_gardener": ("Gardener Fenwick Lowe", "human", M, 57, "down",
                    "I've got tomatoes up. The druids told me I couldn't, and one of them comes by every evening now and "
                    "pretends he's looking at the view."),
    # ---- the Gate
    "chd_sentinel": ("Sentinel Ilyra Dawnwatch", "night_elf", F, 3, "down",
                    "If somebody you know comes to this gate after dark, I'll ask them something only they'd know. Please "
                    "don't take it personally. We've had two who got it wrong."),
}
#: out in the desert: npc_id -> (map, name, race, gender, variant, facing, greeting)
OUTSIDE = {
    # ---- the Salt Road
    "sie_pass_watcher": (SE, "Pass Warden Joss Merrick", "human", M, 32, "right",
                        "You've come over from the crater, then. It took us nine weeks to dig this pass clear, and the "
                        "day we broke through there was a neat little pile of rocks on the other side. Something had been "
                        "digging to meet us."),
    "sie_well_keeper": (SE, "Taklit walet Moussa", "human", F, 24, "down",
                       "This is First Well. You drink, then your animal drinks, and then you tell me your news, because "
                       "that's what the water costs. It's a fair price and it's older than money."),
    "sie_well_trader": (SE, "Ghali ag Hamma", "human", M, 28, "left",
                       "I've got eleven camels and they all hate me. I say good morning to each one by name anyway. It's "
                       "a long road, and one of us has to have manners."),
    "sie_pan_boss": (SE, "Idriss the Digger", "human", M, 47, "down",
                    "My father cut salt, and his father cut salt, and we always said the pan had no end. I've walked to the "
                    "end of this one. It took eight minutes. After that it's somebody else's world."),
    "sie_post_druid": (SE, "Listener Myrrhin", "night_elf", F, 8, "down",
                      "Sit down slowly and don't answer it. It's been saying hello to me since sunrise. If you say it "
                      "back, it brings the others to show them how well it's done."),
    # ---- the Caravan
    "sis_caravan_leader": (SS, "Zeinabou walet Attaher", "human", F, 58, "down",
                          "You're welcome in my camp. We left Agadez with ninety people and two hundred camels, and we "
                          "arrived somewhere with two moons. I haven't lost one of my people yet, so sit where I can see you."),
    "sis_salt_trader": (SS, "Old Akli ag Moussa", "human", M, 61, "left",
                       "I've traded salt for sixty years, and I'll tell you the secret, which is that you're never in a "
                       "hurry. The hive sent one of its own to buy from me. It was in a hurry."),
    "sis_smith": (SS, "Mina the Silversmith", "human", F, 23, "right",
                 "Every cross I make has the name of a town in it. Agadez, Iferouane, Zinder. I've started one for here, but "
                 "I can't finish it until somebody tells me what we're calling the place."),
    "sis_tea_man": (SS, "Hamadou", "human", M, 42, "down",
                   "You're sitting down, and you'll take three glasses. The first is bitter like life, the second is sweet like love, and "
                   "the third is gentle like death. Nobody leaves after two. It's very rude, and also I hide your shoes."),
    "sis_guide": (SS, "Bilal ag Rissa", "human", M, 39, "left",
                 "I knew the way across the Ténéré with my eyes shut. I still know it. The dunes came with us and "
                 "they're in the right order, but the stars aren't, so I walk by the taste of the sand."),
    "sis_schoolteacher": (SS, "Moussa Diallo", "human", M, 53, "up",
                         "My school is under there, thirty steps down. I had twenty six pupils, and I got twenty six pupils out. "
                         "I counted them. So I'd like somebody to explain to me who's ringing the bell."),
    # ---- the Unjoined
    "sis_unjoined_speaker": (SS, "Tenth-of-Many", "human", M, 1, "down",
                            "Hello. This one is... I. I is hard word. In hive is only we. We is warm. I is cold, and it is small, "
                            "and it is mine. You will sit? Please is the word. Please."),
    "sis_unjoined_keeper": (SS, "Holds-a-Stone", "human", F, 1, "right",
                           "Is my stone. Not our stone. Mine! You can look. You can look for this long. Now is enough "
                           "looking."),
    # ---- the Last Camp
    "siw_camp_captain": (SW, "Captain Sefa Leota", "human", F, 49, "right",
                        "Nobody goes past this fire alone. If you meet somebody out there who's very pleased to see you, "
                        "look at their feet. It's always the feet they forget."),
    "siw_camp_scholar": (SW, "Prospector Hild Emberlode", "dwarf", F, 12, "left",
                        "I came for the crystals. They hum, and if you put three in a row they hum in tune. Then I found a "
                        "field with four hundred of them in rows, and I put mine back."),
    "siw_unjoined_guard": (SW, "Broken-Left", "human", M, 1, "left",
                          "I stand here. Hive comes, hive says come home. I say no. Is short word, no. Is best word they have. "
                          "You have good words, and you leave them lying about."),
}
TALKS_LIKE_A_BUG = {"sis_unjoined_speaker", "sis_unjoined_keeper", "siw_unjoined_guard"}

#: npc_id -> its picture: SI3's people by number, or a creature off SI1
ART = {
    "sis_caravan_leader": 1, "sis_salt_trader": 2, "sie_well_trader": 3, "sis_smith": 4, "sis_guide": 6,
    "sie_well_keeper": 7, "sis_tea_man": 8, "sis_schoolteacher": 14, "sie_pan_boss": 15, "chd_archdruid": 17,
    "chd_sentinel": 18, "chd_elder": 19, "pt_chd_herbs": 20, "chd_veteran": 21, "pt_chd_works": 22, "chd_general": 23,
    "chd_scholar": 24, "sis_unjoined_speaker": "si_unjoined_speaker", "sis_unjoined_keeper": "si_unjoined_small",
    "siw_unjoined_guard": "si_unjoined_guard",
}
SHEET = ROOT / "assets/npcs/silithus"


def art():
    for nid, a in ART.items():
        src = SHEET / f"si_npc_{a:02d}.png" if isinstance(a, int) else ROOT / f"assets/creatures/{a}.png"
        dst = ROOT / "assets/npcs/leaders" / nid
        dst.mkdir(parents=True, exist_ok=True)
        if not (dst / "down.png").exists():
            shutil.copyfile(src, dst / "down.png")


def main():
    BS.SP, BS.HOME = CH, zone_key(CH.NAME)
    for k in ("SERVICES", "FLIGHT_NODES", "CLASS_TRAINER", "TRAINERS", "BANKER", "MAILBOX", "VENDORS", "AMBIENT"):
        setattr(BS, k, globals()[k])
    from tools.build_tempest_quests import voice_problems
    bad = []
    BS.people(bad)
    for mod in (SE, SS, SW):
        want, have = set(mod.NPC_POSITIONS), {k for k, v in OUTSIDE.items() if v[0] is mod}
        if want != have:
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(want ^ have)}")
    for k, v in OUTSIDE.items():
        if k not in TALKS_LIKE_A_BUG:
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
    art()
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
    print(f"Silithus: {made} created, {moved} moved ({len(ids)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
