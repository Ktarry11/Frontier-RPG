#!/usr/bin/env python3
"""The Caverns of Time's people: the Long Lodge, and everybody standing about in the ages behind its doors. Idempotent.

    PYTHONPATH=. python3 tools/build_long_lodge.py

docs/caverns_of_time_brief.md. Everyone stands where the maps' NPC_POSITIONS say; a person in one and not the other stops it.
The writing of the files is tools/build_shadowprey.py's, the way tools/build_cenarion_hold.py uses it.

ORYON (the brief): playful, flirty, and an ancient god. He means it, and he'd forget your name if you died in the middle of it.
He never explains himself. Nobody in here says what he is, and nobody ever will: they say his name and look at the floor.
THE QUIET AZEROTH: nobody there has ever heard of the player, of Earth, of the sky islands or of anything else that came. They
don't know that anything's missing. Only the farseer does.
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools import build_shadowprey as BS  # noqa: E402
from tools import handbuilt_caverns_lodge as LL  # noqa: E402
from tools import handbuilt_caverns_shore as CS, handbuilt_caverns_hills as CH, handbuilt_caverns_lantern as CN  # noqa: E402
from tools import handbuilt_caverns_moonroad as CM, handbuilt_caverns_quiet as CQ  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
SERVICES = {"cvl_innkeeper": ["inn"], "cvl_flightmaster": ["flight"]}
FLIGHT_NODES = [("long_lodge", {"name": "The Long Lodge", "zone": LL.NAME, "master": "cvl_flightmaster", "pos": [26, 141], "continent": "kalimdor"})]
CLASS_TRAINER = "ct_long_lodge"
TRAINERS = {
    "pt_cvl_works": ["mining", "blacksmithing"], "pt_cvl_herbs": ["herbalism", "alchemy"], "pt_cvl_hide": ["skinning", "leatherworking"],
    "pt_cvl_cloth": ["tailoring", "enchanting"], "cvl_cook": ["cooking", "fishing"], "pt_cvl_wood": ["woodcutting", "woodworking"],
}
BANKER = "cvl_banker"
MAILBOX = ("mailbox_cvl_innkeeper", (80, 103), "assets/tiles/market/props/mailbox_orc.png",
           "The Lodge's mailbox. The postmarks don't make any sense, and one of the letters in it's from you.")

VENDORS = {
    "cvl_innkeeper": ("Innkeeper Odalind Marsh", "human", F, 41, "down", 60, False,
                      ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_honey", "cook_spice", "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit",
                       "cook_roots", "cook_water"],
                      "I had an inn on the road to Stratholme, and it's still there, on some nights, if I go up the right stair. Breakfast's whenever you wake up. "
                      "I've stopped asking people what day they think it is, because they get upset."),
    "cvl_flightmaster": ("Wyvern Keeper Drusha", "orc", F, 14, "down", 60, False,
                        ["meal_ember_glazed_ribs", "drink_starfall_wine", "healing_potion_sovereign", "mana_potion_sovereign"],
                        "It's a straight climb up a dark hole, and then there's sun in your face. They love it. Hold on with your knees, and don't look down, "
                        "because down's not always where you left it."),
    "cvl_general": ("Snib Tripwire", "goblin", M, 18, "down", 60, False,
                   ["parchment", "healing_potion_sovereign", "mana_potion_sovereign", "beast_lure", "barbed_arrows", "barbed_bolts", "meal_ember_glazed_ribs", "drink_starfall_wine",
                    "verdant_reagent_case"],
                   "I came down here to trap something nobody had ever trapped. So far I've got my own foot, twice. Buy something, would you? The wire isn't cheap."),
    "cvl_smith": ("Smith Halgrim Underbough", "dwarf", M, 21, "down", 60, True, ["whetstone", "flux_medium", "coal"],
                 "I've got a lad brings me metal from the first day of the world, and a lass who brings me metal from the last. The new stuff's soft and the old stuff "
                 "crumbles, and I'll tell you what, they both ring the same."),
}
AMBIENT = {
    # ---- the Long Hall
    "cvl_oryon": ("Oryon", "human", M, 26, "down",
                  "There you are. I'd started to think that you'd got yourself killed, and I'd have been cross about it for nearly an hour. Turn around, let me look at you. "
                  "Oh, you'll do. You'll do very nicely."),
    "cvl_keeper": ("Keeper Hallaya Ironkey", "tauren", F, 13, "down",
                   "You're expected, and you're always expected here. It's one of the things that you get used to. I keep the doors, the keys and the peace, and I'll thank you to wipe "
                   "your feet, because half of what's on them hasn't happened yet."),
    "cvl_banker": ("MerchantTusk", "troll", M, 3, "down",
                   "Before you ask, mon, yes, I been here de whole time. Which time? All of dem. De box is still de box. Go on."),
    "ct_long_lodge": ("Trainer Vashtene the Grey", "night_elf", F, 11, "left",
                      "I've taught your discipline in four different centuries. The footwork changes, and so do the hats. Show me what you are and I'll tell you what you've been doing wrong."),
    "cvl_cook": ("Old Bertolt Suppe", "human", M, 52, "down",
                 "I teach cooking and fishing. That stew's been on that fire since before there were spoons. You never let it go out, you just keep on adding to it. I put a turnip in this morning."),
    "cvl_reader": ("Archivist Pell Quickly", "gnome", F, 17, "down",
                   "You got a letter from yourself, didn't you? Everybody gets one in the end, and I collect them. Yours has better spelling than most, and you've drawn a little face at the end."),
    # ---- the First Fire, the Silver Camp
    "cvl_flint": ("Unn", "human", F, 33, "right",
                  "I am Unn. He asked me to hunt, and I said yes, and when I looked back at my cave there were trees growing in it. I was not sad. I had not liked the cave."),
    "pt_cvl_hide": ("Skinner Brosk", "orc", M, 23, "down",
                    "I teach skinning and leatherworking. Unn does it with a stone and she's faster than I am. I've asked her how. She says that I think about it."),
    "pt_cvl_herbs": ("Gatherer Istas", "tauren", F, 16, "right",
                     "I teach herbalism and alchemy. Down the First Door there's a flower that hasn't got a name yet, and I've been told that I can choose. I've been walking up and down for a week."),
    "cvl_silver": ("Shan'do Aravel Nightrunner", "night_elf", M, 15, "right",
                   "I was a captain of the queen's outriders. I left my company at supper, to follow a stag the colour of smoke. That was ten thousand years ago, and I've just this moment put my cup down."),
    "pt_cvl_cloth": ("Weaver Ysmera", "night_elf", F, 18, "left",
                     "I teach tailoring and enchanting. The festival silks are the finest ever woven, and I'll be able to go back and buy more of them for one more evening. I always go. I never stay past midnight."),
    # ---- the Late Camp, the Quiet Troll's
    "cvl_late": ("Rekka of the Low Drag", "orc", F, 22, "left",
                 "I was born two hundred years after you. No, I can't tell you. It isn't a rule. I tried it once with a dwarf, and he laughed for a whole day, and then he stopped."),
    "pt_cvl_works": ("Metalworker Ozrin", "goblin", M, 24, "down",
                     "I teach mining and blacksmithing, mostly the bits they'd forgotten by my day. We had a machine for it. Ask me how it worked and I'll cry in front of you."),
    "cvl_troll": ("Zan'dibu", "troll", M, 27, "left",
                  "I don' tell nobody when I'm from, mon. You ask me, and I'm gonna look at you, and den you gonna know dat I know. Nobody ever like dat. Sit down, have some fish."),
    "pt_cvl_wood": ("Woodwright Marta Hollin", "human", F, 44, "up",
                    "I teach woodcutting and woodworking. I've cut the first tree that was ever cut. It hadn't got any rings in it at all, and I've thought about that every day since."),
    # ---- the doors
    "cvl_door_first": ("Doorwarden Thorga", "dwarf", F, 20, "down",
                       "That one goes to the beginning. It's very green. Don't name anything while you're through there, because it sticks, and we've already got a bird called Bother."),
    "cvl_door_second": ("Doorwarden Ishaal", "night_elf", F, 21, "down",
                        "Through here it's the evening before the world broke. They'll give you wine, and ask you to dance, and they'll be so kind. Please don't tell them. We've tried it."),
    "cvl_door_third": ("Doorwarden Colm Ferry", "human", M, 37, "down",
                       "It's home through there, so everybody thinks that this'll be the easy one. I've had grown warriors come back out of it and sit down on the floor. Take your time after."),
}
#: npc_id -> (map, name, race, gender, variant, facing, greeting)
OUTSIDE = {
    # ---- the First Morning
    "cvs_door_hunter": (CS, "Tracker Ruvo", "forsaken", M, 9, "right",
                        "Look at that sky. It hasn't been used. I've been dead for eleven years, and I came through that door and I could smell the grass. I'm not going back up until somebody makes me."),
    "cvs_elder": (CS, "First Mother Aiyana", "tauren", F, 12, "right",
                  "This was his first camp. He lit that fire before there was anybody to cook for, and it's still alight. When I ask him why, he says that he had a feeling he'd meet somebody."),
    "cvs_namer": (CS, "Pip Thistledew", "gnome", F, 14, "left",
                  "I'm writing down the names! Somebody's got to, and nobody else was. That's a Thrumble, that's a Lesser Thrumble, and that one bit me, so that one's called Kevin."),
    "cvs_cook": (CS, "Tanager", "troll", F, 13, "down",
                 "Nothing here know it can be eaten, mon. It come right up to de pot and look in. I been livin' on leaves for a month because I can't do it to dem."),
    "cvs_wader": (CS, "Oda the Netmaker", "human", F, 51, "down",
                  "I cast a net this morning, and I pulled it up, and there was a fish in it that hadn't finished. It had one eye and it was still deciding about the tail. I put it back, and I said sorry."),
    "cvs_nursemaid": (CS, "Halle Windmere", "blood_elf", F, 17, "right",
                      "They leave their little ones here and just walk off to feed. Nothing's ever eaten one. They don't know that something could. I said I'd sit with them, until the day that they need to know."),
    "cvs_tracker": (CS, "Marksman Deoh", "orc", M, 25, "up",
                    "You see that lake? You stand up on the ridge, and you look at it again, and you tell me it isn't a foot. There are five of them. They get further apart. It'd started to run."),
    "cvh_mason": (CH, "Brannoch Levelstone", "dwarf", M, 26, "down",
                  "I've been a mason for ninety years, and I came round that corner and I had to sit down. There's a chisel over there as long as a church. They've gone for their tea! They've left it out!"),
    "cvh_hunter": (CH, "Pathfinder Kaya", "tauren", F, 15, "up",
                   "That's their yard, behind the wall. It's where the first tries are kept. You can hear them at night, moving about, and some of them are nearly animals."),
    "cvh_shepherd": (CH, "Old Ewan", "human", M, 58, "right",
                     "I brought sheep. I thought that they'd like the grass. They went straight up to where the hill stops, and stood in a line, and looked at the place where the rest of it's going to go."),
    "cvh_measurer": (CH, "Surveyor Wick Fennelby", "gnome", M, 16, "right",
                     "I've measured these lines. Each one's dead true, all three miles of it. There's only the one mistake on the whole plan, and it's round here somewhere, and it's got a coastline I know."),
    "cvh_lost_maker": (CH, "The One Who Was Left to Tidy Up", "dwarf", M, 30, "left",
                       "THE OTHERS WILL BE BACK. I am to keep the dust off. I do not know what I am to do about the animals. Nobody told me that they would be warm."),
    # ---- the Night Before
    "cvn_door_hunter": (CN, "Pathfinder Elowas", "night_elf", F, 19, "right",
                        "My mother's here. She's nineteen, she's down by the water in a blue dress, and she's laughing at something. I've never been any closer than this."),
    "cvn_hostess": (CN, "Lanternkeeper Talissa", "night_elf", F, 20, "down",
                    "You've come for the festival! Oh, you must have a lantern, everybody has a lantern. You write what you want for next year on the side, and then the water takes it. Do hurry, it's nearly dark."),
    "cvn_boatman": (CN, "Boatman Ferelas", "night_elf", M, 17, "right",
                    "I'll be putting the boat up in the morning and going over to my brother's. He's just had a little girl. I've been round this lake four thousand times, and I'd like to see something new."),
    "cvn_baker": (CN, "Baker Ruvenna Silverloaf", "night_elf", F, 22, "left",
                  "I've been up since yesterday, and I've got flour in places I won't mention. These are moon cakes. Eat it, and then look at me and tell me that you've ever had better. You haven't, have you?"),
    "cvn_astronomer": (CN, "Astronomer Caelwyn", "night_elf", M, 21, "down",
                       "The sky's wrong tonight. I've written to the palace about it three times. There's one star that isn't on any chart, and it's got brighter since supper, and I don't believe that it's a star."),
    "cvn_farmer": (CN, "Farmer Dorren Reedwater", "night_elf", M, 23, "down",
                   "It's the best harvest in a century. I've bought the field next door on the strength of it. We'll plant in the spring, and my boys can have half each when they're grown."),
    "cvn_glazier": (CN, "Glazier Nivienne", "night_elf", F, 23, "right",
                    "I've been eleven years on this one. Every pane's a different blue. They're coming to see it on the first day of the new year, and I've still got four to put in, so you'll have to talk while I work."),
    "cvn_captain": (CN, "Captain Ithriel Moonward", "night_elf", F, 24, "right",
                    "The road's open as far as the last plaza. If anybody asks you, the light's for the festival. I've been told to say that, and I've been told not to ask, and now I'm telling you."),
    "cvn_grandmother": (CN, "Grandmother Saphienne", "night_elf", F, 25, "down",
                        "My granddaughter's written that she wants a cat. Then she wrote it again on the back, in case it goes over. She's only six. I've already got the cat, it's in my kitchen, and it hates me."),
    "cvn_steward": (CN, "Steward Maelis", "night_elf", M, 24, "left",
                    "Lord Aelthas isn't receiving. He's perfectly well. He was poorly in the spring, very poorly, and then a lady came to see him, and now he's better than he's ever been. We're all so relieved."),
    "cvm_pilgrim": (CM, "Pilgrim Yssande", "night_elf", F, 26, "right",
                    "You start at the dark one, and you walk until it's dark again, and then you've had a whole month in one night. I'm doing it for my husband. He always said we'd go next year."),
    "cvm_calendar": (CM, "Moonpriest Orivel", "night_elf", M, 25, "up",
                     "The ninth stone cracked on Tuesday. I've served this road for six hundred years, and I've never known it to have a mark on it. They told me it was the frost. It's harvest time."),
    "cvm_quartermaster": (CM, "Quartermaster Sendrath", "night_elf", M, 26, "down",
                          "I've been sent eleven thousand glaives and told to have them up at the wall by midnight. For a festival! I asked who the glaives were for, and they sent me another thousand."),
    "cvm_soldier": (CM, "Sentinel Reyla Farsong", "night_elf", F, 27, "left",
                    "It's nothing, it's for the festival. I'm so sorry, I don't think I can say it any more times. Would you stand here with me for a minute? You don't have to talk."),
    "cvm_nurse": (CM, "Healer Anvess Greymantle", "night_elf", F, 28, "down",
                  "Stay on that side of the rope. It's a fever. It came from the big house, on a tray of glasses, and it's like nothing I've ever nursed. They aren't getting weaker. That's what frightens me. They're getting better."),
    "cvm_hunter": (CM, "Ranger Tessaly Vane", "human", F, 46, "right",
                   "His orders are that we follow the red thread, and nothing else. We don't warn anybody and we don't save anybody. I've written to him about it. He wrote back, one word, and it was my name, spelled right."),
    "cvm_lady": (CM, "Lady Ondrienne Starfall", "night_elf", F, 29, "down",
                 "They'll never let us live near the wall again after tonight, the noise is dreadful. I've told my husband that I want to be out of this house by spring."),
    # ---- the Quiet Azeroth
    "cvq_door_hunter": (CQ, "Tracker Iden Voss", "human", M, 55, "up",
                        "I'll tell you what I tell everybody. They're not ghosts, and you're not dead. It's only the world, the way it would've gone. Nobody did anything wrong here. Nobody came, that's all."),
    "cvq_grunt": (CQ, "Grunt Yazka", "orc", F, 27, "right",
                  "You're not on my list. That's all right, it's a short list, and nothing's happened here since the spring. Is that armour? Where'd you get that? I've never seen anything like it."),
    "cvq_innkeeper": (CQ, "Innkeeper Groshka", "orc", F, 28, "down",
                      "I've got six beds and I've never had to use more than two. Sometimes I lay the big table for twenty. I couldn't tell you why. I just think that it'd be nice."),
    "cvq_smith": (CQ, "Forgemaster Kurzul", "orc", M, 29, "down",
                  "I'll be shoeing wolves till I die, and glad of it. My father saw a war. All I've ever made is hinges. They're good hinges."),
    "cvq_cook": (CQ, "Cook Urzoth", "orc", M, 30, "left",
                 "It's boar, and it was boar yesterday. There's a troll in the Crossroads who says you could put fruit with it, and we don't talk to him."),
    "cvq_gate_guard": (CQ, "Gate Captain Orgul", "orc", M, 31, "right",
                       "The city's shut until the evening bell. It's always been shut until the evening bell. You've a look on your face as if you expected more people. So did I, once. I don't know where I got it from."),
    "cvq_thork": (CQ, "Outrider Sorrin", "orc", M, 32, "down",
                  "Four roads meet here, and I've had the same bet on for a year, that one day somebody's going to come down one of them that I don't know. You've cost me nine silver."),
    "cvq_drover": (CQ, "Drover Hinto", "tauren", M, 17, "right",
                   "I'm taking these ones home to Thunder Bluff. It's four days, and my wife will be up on the high rise with a lamp. You ought to see it. It's the prettiest city in the world, and it'll be there when we're all dust."),
    "cvq_sergra": (CQ, "Huntress Gazra", "troll", F, 16, "down",
                   "De plains been still a long time, mon. Good huntin', nobody hungry. So why I wake up every night t'inkin' dat I left somebody outside?"),
    "cvq_trainer": (CQ, "Drillmaster Hakka", "orc", F, 33, "down",
                    "They send me three a year now. We had tents put up for a hundred. There was no reason for it, somebody just gave the order one morning, and we'd all been about to ask."),
    "cvq_young": (CQ, "Young Dorg", "orc", M, 34, "left",
                  "Drillmaster says there's nothing left to fight, and I should learn a trade. But I practise anyway. I've got a feeling that somebody's going to need me. I've had it since I was born."),
    "cvq_farseer": (CQ, "Farseer Ragath", "orc", M, 35, "down",
                    "You're too loud. You're the loudest thing that I've ever heard. Don't go, please, don't go! I've been drawing all of you for nine years, and I'd begun to think I was only an old man with some stones."),
    "cvq_fisher": (CQ, "Fisher Lakoz", "troll", M, 20, "right",
                   "Same fish, same rock, every day, mon. My cousin say I'm lucky. He don' look lucky when he say it. He look like he waitin' for somebody to sit down next to him."),
}
#: the Kharad are always giants (Kyle): npc -> (picture, how much bigger than a person)
GIANTS = {"cvh_lost_maker": ("kh_mason.png", 2.1)}
# the ages underneath and the Red Court (tools/caverns_lower_people.py)
from tools import caverns_lower_people as LP  # noqa: E402
OUTSIDE.update(LP.PEOPLE)
GIANTS.update(LP.FIGURES)
SPEAKS_IN_CAPITALS = {"cvh_lost_maker"}         # the Kharad's voice (as tools/ everywhere): THE OTHERS WILL BE BACK
STILTED = {"cvl_flint"}                         # Unn doesn't use contractions: nobody had thought of them


def main():
    BS.SP, BS.HOME = LL, zone_key(LL.NAME)
    for k in ("SERVICES", "FLIGHT_NODES", "CLASS_TRAINER", "TRAINERS", "BANKER", "MAILBOX", "VENDORS", "AMBIENT"):
        setattr(BS, k, globals()[k])
    from tools.build_tempest_quests import voice_problems
    bad = []
    BS.people(bad)
    bad = [b for b in bad if not any(k in b for k in STILTED)]
    for mod in (CS, CH, CN, CM, CQ, *LP.MODULES):
        want, have = set(mod.NPC_POSITIONS) - {LP.SHOP["vendor_id"]}, {k for k, v in OUTSIDE.items() if v[0] is mod}
        if want != have:
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(want ^ have)}")
    for k, v in OUTSIDE.items():
        if k not in SPEAKS_IN_CAPITALS:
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
        rec = dict(npc_id=nid, name=name, zone=zone_key(mod.NAME), x=x, y=y, greeting=greet, gender=gender, race=race, appearance_variant=var, facing=facing)
        if nid in GIANTS:
            pic, rec["sprite_scale"] = GIANTS[nid]
            dst = ROOT / "assets/npcs/leaders" / nid
            dst.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "assets/creatures" / pic, dst / "down.png")
        if nid in by:
            safe_update(by[nid], rec)
        else:
            ad["npcs"].append(rec)
            made += 1
    BS.save("data/npcs/ambient_npcs.json", ad)
    vd = BS.load("data/npcs/vendors.json")
    old = next((v for v in vd["vendors"] if v["vendor_id"] == LP.SHOP["vendor_id"]), None)
    if old is None:
        vd["vendors"].append(dict(LP.SHOP))
        made += 1
    else:
        old.update({k: v for k, v in LP.SHOP.items() if k != "sells"})
    BS.save("data/npcs/vendors.json", vd)
    print(f"the Caverns: {made} created, {moved} moved ({len(ids)} people and a mailbox)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
