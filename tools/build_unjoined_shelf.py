#!/usr/bin/env python3
"""The Unjoined: Silithus's faction, the hive that left, with its quartermaster at the Quiet Mounds, its shelf, supply and
tabard. Idempotent.

    PYTHONPATH=. python3 tools/build_unjoined_shelf.py

Kyle, 21 Dec 2026: "Hive will be rep faction too", and "The Unjoined" is good (22 Dec). Their quests pay them (tools/
silithus_quests.py), the hive's own pay by the kill, and the two dungeons' bosses by the boss.

The shelf is built on Moonglade's shelf code the way tools/build_unclaimed_shelf.py is: friendly their own supply, honored
a neck piece and a pattern, revered six blues and a pattern, exalted three epics and two recipes.

The things they sell are things they've made after watching people make them, and each one was made by one of them.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_moonglade as BM  # noqa: E402
import build_feathermoon_sentinels as SEN  # noqa: E402

FID = "the_unjoined"
QM_ID = "sis_unjoined_quartermaster"
QM_AT = (47, 47)                 # the Quiet Mounds, on the Drowned Dunes
QM = {FID: QM_ID}
FACTION = {
    "name": "The Unjoined",
    "description": ("The one hive in Silithus that stopped being a hive. There are thirty nine of them, and they'd like you to "
                    "know that each one is a different one."),
    "home_zone": "drowned_dunes",
    "home_name": "The Quiet Mounds, on the Drowned Dunes",
    "leader": {
        "title": "Speaker for Each",
        "name": "Tenth-of-Many",
        "npc_id": "sis_unjoined_speaker",
        "location": "The Quiet Mounds, the Drowned Dunes",
        "line": ("I do not lead. I asked, and they said each one leads the one. But somebody has to say hello, and I had the "
                 "word first."),
    },
    "_lore_note": "Kyle, 21 Dec 2026: 'The hive changed sides', and 'Hive will be rep faction too'.",
    "lore": [
        "Every silithid hive in the desert is one mind now, and it's teaching itself to talk by listening to people. One hive "
        "heard the same words as the rest and got something else out of them. People say 'you'. If there's a you, there has to "
        "be somebody who isn't you. Forty of them thought of it on the same night, and it went very quiet, and they ran.",
        "They live in a ring of white mounds on the Drowned Dunes. Each mound has one door and one of them in it, because "
        "they've found out about having a room to yourself, and they think it's the best thing anybody's ever come up with. "
        "Holds-a-Stone worked out that if you own something, you can hold on to it when the voice comes at night and tells you to "
        "come home. Now everybody has a stone.",
        "The blue cloth is the caravan's. Hamadou the tea-maker left a bolt of it at the edge of his firelight and pretended "
        "that he'd forgotten it. They tie it on where it shows, so that nobody shoots at them by mistake, and also because it's "
        "blue, and they've started to have favourite colours.",
        "There ought to be forty of them. They'd only just learned to count, and by the time they'd got the number right it was "
        "morning. They keep a stone for the one who's missing.",
    ],
    "lore_revered": [
        "Holds-a-Stone was the first of them to want something. It was a grey pebble, and there were thousands like it, and it wanted "
        "that one. The others sat round and looked at it all day. By the evening they'd each gone out and found one of their own, and "
        "there was very nearly a fight, because two of them had picked the same pebble. That was their first argument. They're "
        "proud of it.",
        "They tried having names. The hive never used any, so they took theirs from whatever they'd been doing at the time. "
        "Tenth-of-Many was tenth through the gap. Counts-the-Pots carried the water. Broken-Left got his from the arm. There's one "
        "who hasn't chosen yet, and it answers to 'not yet', and it's quite happy with that.",
        "Broken-Left was a door. In a hive some of them are only ever that. When the word went round to open, he found that he didn't "
        "want to, and he said so, and nothing in the hive had ever said no before. They took his left blade off for it. He stands "
        "guard at the Last Camp now, with eleven people who bring him soup, and he holds the bowl in the other hand.",
        "Not everybody in the Caravan was pleased. Some of them had lost family in Tin Tamat, and a silithid's a silithid. Zeinabou "
        "walked up to the mounds by herself one morning and sat down, and nobody knows what was said, because nobody up there had "
        "enough words yet. She came back and told her people that they'd have neighbours from now on.",
    ],
    "lore_exalted": [
        "They still hear it at night. The hive calls every one of them by name, now that they've got names, and it's kind about it, and "
        "it says that it's warm down there. They sit up together when it's bad. Each of them holds a stone, and they say in turn "
        "whose it is, all the way round, until it stops.",
        "Tenth-of-Many has worked something out, and hasn't told the others. The hive didn't lose forty of them because it was "
        "careless. It heard the word 'I' on the same night that they did. It's been trying ever since to find somebody inside itself "
        "to say it, and there's nobody there.",
        "They keep the fortieth stone on a flat rock in the middle of the ring. It's the plainest of the lot. Every one of them has "
        "walked past it and thought that it ought to be a better one, and has gone off to look, and has come back and left it as it "
        "was. It's the one that it would've picked.",
        "They asked Hamadou what people do when somebody does a great deal for them. He told them about presents. They talked it over for "
        "three days, all of them at once, and then one at a time, which they've found works better. They'd like you to have a camel. "
        "They'd also like you to know that you're the only one who's you.",
    ],
    "quest_rep": {"_comment": "Per quest, paid by giver (tools/silithus_quests.py).", "default": 250, "boss": 250, "capstones": {},
                  "zones": []},
    "dungeon_rep": {"_comment": "Tin Tamat and the Hive's Throat.", "per_boss": 75, "dungeons": ["Tin Tamat", "The Hive's Throat",
                                                                                                "The Hive's Throat: The Hundred Mouths"]},
    "kill_rep": {"_comment": ["The hive that wants them back. 10 a kill, to the standing named."],
                 "creatures": {"Post Digger": [10, "honored"], "Post Spitter": [10, "honored"], "Dune Longleg": [10, "honored"],
                               "Hive Digger": [10, "revered"], "Hive Shieldhead": [10, "revered"], "Hive Longleg": [10, "revered"],
                               "Row Spitter": [10, "revered"], "Hive Wasp": [10, "revered"]}},
}
HONORED = {FID: [("unj_stone_of_your_own", "Birthstone Pendant", "neck", "armor", None, "tank", 40,
                  "A small grey stone on a blue string. It isn't magic. Hold it when it's dark, and say whose it is.")]}
REVERED = {FID: [
    ("unj_white_shell_cuirass", "White Shell Cuirass", "chest", "armor", "plate", "bulwark", 64,
     "They shed twice a year, and it's rude to ask whose this was. She's delighted that you're wearing it."),
    ("unj_robe_with_too_many_sleeves", "Many-Sleeved Robe", "chest", "armor", "cloth", "spirit_healer", 62,
     "The first one had six sleeves. They looked at you for a while and took four of them off, and you can see where."),
    ("unj_quiet_step_boots", "Quiet-Step Boots", "feet", "armor", "leather", "agility", 56,
     "Made for somebody with two feet by somebody who had to keep checking."),
    ("unj_listeners_hood", "Listener's Hood", "head", "armor", "mail", "mail_caster", 58,
     "The wide plates over the ears were a listener's own idea, and nobody else was allowed to help."),
    ("unj_carry_belt", "Water-Carrier's Belt", "waist", "armor", "mail", "hunter", 52,
     "It holds a pot steady at a run. The one who made it has carried eleven thousand pots, and has counted them."),
    ("unj_ring_that_fits_one", "Perfectly Fitted Ring", "ring", "armor", None, "caster", 55,
     "They couldn't see what a ring was for. Then Mina told them that you only give it to one person."),
]}
EXALTED = {FID: [
    ("unj_no", "Fist of Refusal", "main_hand", "weapon", "fist_weapon", "agility", 310,
     "Broken-Left's lost arm, given an edge and a grip. It has a name, and the name's the best word there is."),
    ("unj_staff_of_each_one", "Hand-Cast Bell Mace", "main_hand", "weapon", "mace_1h", "spirit_healer", 320,
     "It's a handbell, and they'd never seen one, so it's made to hit things with. There are forty marks cut into it by forty different hands. One of the marks was made by somebody else, for the one who "
     "couldn't be there."),
    ("unj_the_first_word", "Primer of the First Word", "off_hand", "weapon", "tome", "spirit_caster", 290,
     "It's a book with one letter in it, very large, on every page. Tenth-of-Many learned to write on it."),
]}
#: (id, trade, name, slot, kind, type, identity, flavour, icon): the icon is the pack's, for no crafted epic shares one
EXALTED_RECIPES = {FID: [
    ("rep_unj_shellback_greaves", "blacksmithing", "Shellback Greaves", "legs", "armor", "plate", "tank",
     "White shell riveted over thorium. The rivets are all different, and each one was somebody's turn.",
     "gear_unj_shellback_greaves"),
    ("rep_unj_mantle_of_the_quiet", "tailoring", "Mantle of the Quiet", "shoulder", "armor", "cloth", "spirit_healer",
     "Put it on and it goes quiet, all at once, the way that it did for them.",
     "gear_unj_mantle_of_the_quiet"),
]}
#: (id, trade, name, slot, kind, type, identity, flavour, icon, tier): the patterns before exalted, blue
SHELF_PATTERNS = {FID: [
    ("rep_unj_rag_wrapped_grips", "leatherworking", "Rag-Wrapped Grips", "hands", "armor", "leather", "agility",
     "Blue rag, wound on tight, and tied in a knot that takes three hands.",
     "gear_unj_rag_wrapped_grips", "honored"),
    ("rep_unj_chalk_dusted_cord", "tailoring", "Chalk-Dusted Cord", "waist", "armor", "cloth", "caster",
     "A plain blue cord. It took them a week, and they'd like to be told that it's good.",
     "gear_unj_chalk_dusted_cord", "revered"),
]}
CONSUMABLES = {FID: ("elixirs", {
    "consumable_id": "unj_somebody_elses_tea", "name": "Weak Giant's Tea", "consumable_type": "elixir",
    "description": ("They've watched Hamadou make it many times. There's a leaf in it, and it's hot. +26 Intellect for 30 "
                    "minutes. Guardian elixir: one at a time."),
    "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 56,
    "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 9800, "sell_price": 90, "buff_category": "guardian",
    "stat_bonuses": {"intellect": 26},
})}
HONORED_SUPPLIES = {FID: ["flask_mending"]}
EPIC_ICONS = {}
COLOURS = ((232, 226, 210), (58, 74, 150))      # chalk white and the caravan's indigo, for the tabard

QM_RECORD = {
    "vendor_id": QM_ID, "name": "Counts-the-Pots", "zone": "drowned_dunes", "x": QM_AT[0], "y": QM_AT[1],
    "tile_sprite": "npc", "buys_from_player": True, "faction": "neutral", "gear_level": 58, "sells_gear": True,
    "race": "human", "gender": "female", "appearance_variant": 1, "facing": "left",
    "greeting": ("This is shop! You give a thing, I give a thing. Then we both have a different thing. It is very good idea. "
                 "Who thought of it? I would like to meet them."),
    "sells": ["meal_ember_glazed_ribs", "drink_starfall_wine", "healing_potion_masterwork", "mana_potion_masterwork"],
}


def faction_base():
    return copy.deepcopy(FACTION)


def real_ingredients():
    for name in ("EXALTED_RECIPES", "SHELF_PATTERNS"):
        setattr(SEN, name, {SEN.FID: globals()[name][FID]})
    return SEN.real_ingredients()


def tabard_colours():
    p = ROOT / "tools/build_tabards.py"
    s = p.read_text(encoding="utf-8")
    if f'"{FID}"' in s:
        return
    a = '    "aetherians": ((235, 235, 245), (205, 160, 50)),\n'
    assert a in s
    p.write_text(s.replace(a, a + f'    "{FID}": {COLOURS!r},\n'), encoding="utf-8")


def quartermaster():
    p = ROOT / "data/npcs/vendors.json"
    t = p.read_text(encoding="utf-8")
    d = json.loads(t)
    vs = d["vendors"] if isinstance(d, dict) else d
    have = {v.get("vendor_id"): i for i, v in enumerate(vs)}
    rec = dict(QM_RECORD)
    if QM_ID in have:
        old = vs[have[QM_ID]]
        rec["sells"] = old.get("sells") or rec["sells"]
        vs[have[QM_ID]] = {**old, **{k: v for k, v in rec.items() if k != "sells"}, "sells": rec["sells"]}
    else:
        vs.append(rec)
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + ("\n" if t.endswith("\n") else ""), encoding="utf-8")


def main():
    import shutil
    dst = ROOT / "assets/npcs/leaders" / QM_ID
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "assets/creatures/si_unjoined_worker.png", dst / "down.png")
    quartermaster()
    BM.FACTIONS = {FID: faction_base()}
    for name in ("QM", "HONORED", "REVERED", "EXALTED", "EXALTED_RECIPES", "SHELF_PATTERNS", "CONSUMABLES",
                 "HONORED_SUPPLIES"):
        setattr(BM, name, copy.deepcopy(globals()[name]))
    BM.EPIC_ICONS = dict(EPIC_ICONS)
    BM.OLD_NAMES = []
    bad = []
    cd, fr, picks, docs = BM.shelves(bad)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    fd = BM.load("data/factions/factions.json")
    BM.write_factions(fd)
    fd["factions"][FID]["rewards"]["_comment"] = [
        "Gates, not a displayed ladder (the faction panel stays information only).",
        "TBC-style shelf (tools/build_unjoined_shelf.py, 22 Dec 2026): friendly the Unjoined's own tea, honored a "
        "neck piece and a pattern, revered six blues and a pattern, exalted three epics and two recipes."]
    BM.save("data/factions/factions.json", fd)
    BM.save("data/items/faction_rewards.json", fr)
    BM.save("data/items/crafted_icons.json", picks)
    BM.save("data/consumables/consumable_types.json", cd)
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    swapped = real_ingredients()
    tabard_colours()
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/build_tabards.py"), "--write"], check=True,
                   stdout=subprocess.DEVNULL)
    # the shoulder and leg scrolls on the shelf (tools/faction_enchants.py DESIGNS), and every piece onto the curve
    subprocess.run([sys.executable, str(ROOT / "tools/faction_enchants.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"The Unjoined: 7 blues, 3 epics, 2 recipes, 2 patterns, a supply, a tabard and a quartermaster; "
          f"{swapped} patterns on their real ingredients")
    return 0


if __name__ == "__main__":
    sys.exit(main())
