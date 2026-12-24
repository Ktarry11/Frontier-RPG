#!/usr/bin/env python3
"""The Long Hunt: the Caverns of Time's faction, Oryon's hunters in the Long Lodge, with its quartermaster, shelf, supply,
tabard and dailies. Idempotent.

    PYTHONPATH=. python3 tools/build_long_hunt_shelf.py          # then tools/build_sea_exalted.py, for the 76 epics

docs/caverns_of_time_brief.md. Kyle, 23 Dec 2026: "It's a rep grind and it should be rewarded", and "Okay 76 then". Every quest
in the Caverns pays them (tools/build_caverns_quests.py), the fevered things pay by the kill, and Aravel at the Silver Camp has
work every day. The shelf is built on Moonglade's shelf code the way tools/build_unjoined_shelf.py is: friendly their own
supply, honored a neck piece and a pattern, revered six blues and a pattern, exalted the epics and two recipes.

Everything Sevrian sells belonged to a hunter from some year or other. NOBODY SAYS WHAT ORYON IS.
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

FID = "the_long_hunt"
QM_ID = "cvl_quartermaster"
QM_AT = (68, 52)                 # the Long Hall, in the Long Lodge
QM = {FID: QM_ID}
DAILY_GIVER, DAILY_REP, DAILY_GOLD = "cvl_silver", 150, 15000
FACTION = {
    "name": "The Long Hunt",
    "description": ("Hunters out of every age there's been, and one or two that there haven't, who live in the lodge under Tanaris "
                    "and hunt for the man at the end of the hall."),
    "home_zone": "long_lodge",
    "home_name": "The Long Lodge, under Tanaris",
    "leader": {
        "title": "The Hunter",
        "name": "Oryon",
        "npc_id": "cvl_oryon",
        "location": "The head of the Long Hall, the Long Lodge",
        "line": ("They'll tell you that I lead them. I don't, I just go somewhere and then I look round, and there they all are. "
                 "It's very sweet."),
    },
    "_lore_note": "Kyle, 23 Dec 2026: the hub belongs to 'Oryon's hunters', and so does the rep.",
    "lore": [
        "There's a hall under the desert as big as a cathedral, and the fire in the middle of it has never gone out. The hunters who live "
        "there come from every year that there's been. Unn walked out of a cave. Aravel left his supper. Rekka won't be born "
        "until everybody you know has been dead for a long time, and she's asked them not to look at her like that.",
        "They were all asked. It goes the same way every time. You're out after something, on your own, and it's getting dark, "
        "and there's a man leaning on a tree who says that you're holding your bow wrong. You argue with him. Then he asks you whether you'd "
        "like to come and hunt something difficult. Nobody's ever said no, and nobody's sure whether they could have.",
        "The Hunt has one rule about killing. It takes what's sick and it leaves what's well. The rule about everything else is that "
        "you wipe your feet, put something in the stew, and don't tell the people on the other side of the Second Door what day it is.",
        "What they're hunting now is a who. She goes through the ages the way that other people go through a garden, and picks things. "
        "Whatever she's touched runs hot, and doesn't sleep, and gets stronger until it breaks. She ties a red ribbon on the ones "
        "that she likes.",
    ],
    "lore_revered": [
        "Everybody kneels the first time. You don't decide to. Your knees do it, and you're down there with your nose near his boots, and "
        "you hear him sigh. Drusha says that it wears off in about a year. Zan'dibu says that it doesn't wear off, you just learn to do it "
        "standing up.",
        "He forgets names, and he's not ashamed of it. He calls Brosk 'the green one' and he calls Old Bertolt 'Soup'. But he's hung up "
        "something in that hall for every one of them who didn't come back. There's a bow, and a child's sling, and a boot. Hallaya dusts them. She "
        "asked him about the boot once, and he told her about its owner for the whole night, down to what he used to whistle. He couldn't remember "
        "what he'd been called.",
        "Aravel Nightrunner has gone back through the Second Door eleven times to look at his own empty chair. The pie's still warm. The rest "
        "of his company are laughing at something, and he's worked out from where they're looking that it's him, and that he'd just gone "
        "out of the door.",
        "They tried to tell them once. It was nearly all of the lodge, and they went up and down the lake for a whole evening and "
        "knocked on every door. People thanked them and gave them cake. When the hunters came back the next day it was the night before, "
        "and nobody had heard a word. That's when Ishaal took on the door. She says that somebody ought to be the one who asks you not to.",
    ],
    "lore_exalted": [
        "Oryon does get angry. It's happened twice since there's been a lodge. The fire went down to nothing, all by itself, and the "
        "stuffed heads on the walls turned to face the other way. Then he said, 'Well, that's enough of that,' and asked what was for dinner. Nobody's "
        "ever found out what it was about.",
        "There's one place on the wall with a hook in it, and there's nothing on the hook. It's at the end, by his chair, and it's a good spot, it "
        "gets the light. Hallaya thinks it's for the red coat. Unn, who's known him longest, says that he put it up on the first day, and that it isn't "
        "for the coat.",
        "He isn't trying to save anybody, and he'll tell you so. The ages that she's been through are finished, and you can't put a finished "
        "thing right. But Tracker Ruvo sat up one night and went through the ledger, and he's noticed something. In all of that time, "
        "in every age there's a door to, the Hunt hasn't been sent anywhere until it was already too late, and somebody has to be working that out.",
        "Your own letter's in the ledger. Pell showed it to you. You'd written it at the table by the fire, with a hole in your sleeve, and "
        "you'd got stew on the corner. On the back there's a line in somebody else's writing, very large and very untidy. It says: 'Is this the one "
        "who snores?' Pell says that it's the nearest he's ever come to remembering anybody.",
    ],
    "quest_rep": {"_comment": "Every quest in the Caverns (tools/build_caverns_quests.py); dailies by capstone.", "default": 250, "boss": 500, "capstones": {},
                  "zones": []},
    "dungeon_rep": {"_comment": "The Caverns' five (tools/build_caverns_deeps.py).", "per_boss": 75, "dungeons": ["The Makers' Yard", "The Hour That Stuck", "The Hour That Stuck: Half Past", "The Hour That Stuck: One Minute To", "The Festival House", "The Ninth Generation", "The Old Drag", "The Old Drag: The First Camp"]},
    "kill_rep": {"_comment": ["What's gone sick. 10 a kill, to the standing named."],
                 "creatures": {"Fevered Thrumble": [10, "revered"], "Fevered Clay": [10, "revered"], "Fever-Bright Guest": [10, "revered"],
                               "Fever-Bright Footman": [10, "revered"], "Recovered Patient": [10, "revered"], "Red-Thread Courier": [10, "revered"],
                               "Fever-Struck Boar": [10, "honored"], "Fever-Struck Kodo": [10, "honored"], "Fever-Struck Prowler": [10, "honored"],
                               "Wine-Fed Alderman": [10, "revered"], "Rust-Red Stalker": [10, "revered"], "Fevered Digger": [10, "revered"], "Oxblood Courtier": [10, "revered"],
                               "Lady-in-Waiting": [10, "revered"], "Lacquered Guard": [10, "revered"], "Silver-Fingered Steward": [10, "revered"], "Collared Mosquito": [10, "revered"],
                               "Red Glass Hound": [10, "revered"]}},
}
HONORED = {FID: [("lh_first_tooth", "Unn's First Tooth", "neck", "armor", None, "agility", 40,
                  "It isn't hers. It's off the first thing that she ever caught, and it nearly went the other way.")]}
REVERED = {FID: [
    ("lh_hall_wardens_plate", "Hall-Warden's Plate", "chest", "armor", "plate", "tank", 64,
     "Hallaya wore it the only time that anybody ever tried to come in without wiping their feet."),
    ("lh_festival_cloak_robe", "Robe for One More Evening", "chest", "armor", "cloth", "spirit_healer", 62,
     "Ysmera makes one each time she goes back. She's never kept one."),
    ("lh_stag_followers_boots", "Stag-Follower's Boots", "feet", "armor", "leather", "agility", 56,
     "They were on their way to the door before he'd put his cup down."),
    ("lh_low_drag_goggles", "Low Drag Goggles", "head", "armor", "mail", "mail_caster", 58,
     "Rekka says that everybody wore them. She won't say what for."),
    ("lh_wolf_line_belt", "Belt of the Long Line", "waist", "armor", "mail", "hunter", 52,
     "There's a notch on it for every year that it's been to, and they're not in order."),
    ("lh_ring_of_the_dropped_cup", "Ring of the Dropped Cup", "ring", "armor", None, "caster", 55,
     "Silver, from a supper that's still on the table."),
]}
EXALTED = {FID: [
    ("lh_ruvos_last_breath", "Ruvo's Deep Breath", "main_hand", "weapon", "sword_1h", "agility", 310,
     "He held it all the way back up the stairs, and he let it out over the forge."),
    ("lh_lamp_for_the_way_home", "Lamp for the Way Home", "main_hand", "weapon", "mace_1h", "spirit_healer", 320,
     "It was hung in the window at the Long Lodge, for somebody who's a bit late."),
    ("lh_zandibus_secret", "What Zan'dibu Knows", "off_hand", "weapon", "tome", "caster", 290,
     "It's an empty book. He says that it isn't, and he watches your face while you turn the pages."),
]}
#: (id, trade, name, slot, kind, type, identity, flavour, icon): the icon is one of ours tinted by tools/reward_icons.py
EXALTED_RECIPES = {FID: [
    ("rep_lh_doorwardens_greaves", "blacksmithing", "Doorwarden's Greaves", "legs", "armor", "plate", "tank",
     "Made for standing in front of a door and saying please.", "gear_lh_doorwardens_greaves"),
    ("rep_lh_mantle_of_no_particular_year", "tailoring", "Mantle of No Particular Year", "shoulder", "armor", "cloth", "caster",
     "It's in fashion about once every four hundred years.", "gear_lh_mantle_of_no_particular_year"),
]}
#: the patterns before exalted, blue
SHELF_PATTERNS = {FID: [
    ("rep_lh_brosks_skinning_grips", "leatherworking", "Skinner's Good Grips", "hands", "armor", "leather", "agility",
     "Brosk's own cut. Unn thinks that they're cheating.", "gear_lh_brosks_skinning_grips", "honored"),
    ("rep_lh_sash_of_the_late_camp", "tailoring", "Sash of the Late Camp", "waist", "armor", "cloth", "healer",
     "There's a pocket in it that hasn't been invented yet.", "gear_lh_sash_of_the_late_camp", "revered"),
]}
CONSUMABLES = {FID: ("elixirs", {
    "consumable_id": "lh_ladle_of_the_stew", "name": "A Ladle of the Stew", "consumable_type": "elixir",
    "description": ("There's a bit of every year in it, and one turnip. +30 Stamina for 30 minutes. Guardian elixir: one at a time."),
    "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
    "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 11800, "sell_price": 90, "buff_category": "guardian",
    "stat_bonuses": {"stamina": 30},
})}
HONORED_SUPPLIES = {FID: ["flask_mending"]}
EPIC_ICONS = {}
COLOURS = ((92, 62, 40), (214, 156, 72))      # the lodge's timber and its firelight, for the tabard
#: a new picture for each of the four patterns: icon -> (slot, made of, hue)
ICONS = {"doorwardens_greaves": ("legs", "plate", 0.08), "mantle_of_no_particular_year": ("shoulder", "cloth", 0.58),
         "brosks_skinning_grips": ("hands", "leather", 0.1), "sash_of_the_late_camp": ("waist", "cloth", 0.45)}

QM_RECORD = {
    "vendor_id": QM_ID, "name": "Falconer Sevrian Dusk", "zone": "long_lodge", "x": QM_AT[0], "y": QM_AT[1],
    "tile_sprite": "npc", "buys_from_player": True, "faction": "neutral", "gear_level": 60, "sells_gear": True,
    "race": "blood_elf", "gender": "male", "appearance_variant": 19, "facing": "right",
    "greeting": ("The Long Hunt doesn't pay in coin. You bring us what's gone sick, and we find you something that belonged to somebody better than both of us. "
                 "That's the arrangement, and it's older than money. If you haven't earned it, though, I'll take money."),
    "sells": ["healing_potion_sovereign", "mana_potion_sovereign", "starleaf_arrows", "starleaf_bolts"],
}


def K(*pairs):
    from world.zone_keys import zone_key
    return [{"type": "kill", "target": t, "count": n, "zone": zone_key(m), "label": f"{lab} in {m}"} for t, n, m, lab in pairs]


SE, BU, GR, UN, CO = "The Stopped Sea", "The Long Burning", "The Grown-Over City", "Under the Drag", "The Red Court"
SH, HI, LA, RO, QU = "The Unnamed Shore", "The Unfinished Hills", "The Lantern Provinces", "The Moon Road", "The Quiet Azeroth"
#: Aravel's work: four of these on any one day (world/faction_dailies.py), 150 standing each
DAILIES = [
    ("lhd_running_hot", "fever", "Running Hot", SH, K(("Fevered Thrumble", 8, SH, "Fevered Thrumbles")),
     "The First Door's open, and there's more of them running than there was yesterday. The poor fat things go round and round in the great prints until they fall over. Aiyana's been out with water, and "
     "they won't stop to drink it. She asked me for somebody with a steady hand. I'd go myself, but I'm on the doors tonight. See to the Fevered Thrumbles, and be back in time to eat.",
     "It's kinder than leaving them, so don't stop halfway.", "Aiyana's sent word that it's gone quiet out there. She'll have the fire up. That's one good thing done today, and it isn't even supper."),
    ("lhd_red_in_the_clay", "fever", "Red in the Clay", HI, K(("Fevered Clay", 8, HI, "Fevered Clay")),
     "The giant with the duster's been down to the door again. He had to lie on his side to get his face to it. He says there's more red in the clay, and he says that it wasn't him, and he said it four times. Somebody "
     "needs to go up there and take the Fevered Clay off his hands. If he offers you a look at what's in his pocket, then you're to say how nice it is.",
     "It sticks to your boots, so do it before you go anywhere near the hall.", "He's very pleased. He's knocked over two trees to tell us so. I'm told that it's had kittens, whatever he's got in there."),
    ("lhd_off_the_dance_floor", "fever", "Off the Dance Floor", LA, K(("Fever-Bright Guest", 6, LA, "Fever-Bright Guests"), ("Fever-Bright Footman", 4, LA, "Fever-Bright Footmen")),
     "I went to a good many parties at that house. The wine was always bad, and people always went home. Nobody's going home from this one. They've come down through the outer gate again, and "
     "they're dancing in the road, and Captain Moonward's looking the other way as hard as she can. Take the Guests off the floor, and the Footmen with them. I knew some of those families.",
     "Don't dance with any of them, however well they ask.", "Thank you. I looked down the list of who was there, once, to see if I'd got any cousins on it. I'd got nine. I'd sooner it was us who did it."),
    ("lhd_over_the_rope", "fever", "Over the Rope", RO, K(("Recovered Patient", 8, RO, "Recovered Patients")),
     "Healer Greymantle's rope's down again. She puts it back up every time, and she ties it with a surgeon's knot, and they walk straight through it and thank her. There's no malice in them at all, and that's what I "
     "can't stand. I had a company of men once, and I'd have followed that woman anywhere. Go and hold the line for her. See to the Recovered Patients before they get in among the villas.",
     "Leave the rope alone, she'll want to do that bit herself.", "She's had an hour's sleep. She'll say that she hasn't. Vane saw her with her head down on a box of bandages, and put a coat over her."),
    ("lhd_the_post_is_late", "thread", "The Post Is Late", RO, K(("Red-Thread Courier", 6, RO, "Red-Thread Couriers")),
     "Vane's having the time of her life. She's worked out where they change over, and she's worked out that they don't look up. Six of tonight's cards haven't got where they were going, and there's a lady somewhere who "
     "must be wondering why. I'd like it to be twelve. Go up the Moon Road and make the Red-Thread Couriers late. It's a petty sort of war, and I find that I don't mind that at all.",
     "Vane'll be up a tree somewhere. Wave to her, or she'll think that you're one of them.", "That's a dozen people who didn't get asked for a list of names tonight. It won't last. It's still the night before. But I like to think of her tapping her foot."),
    ("lhd_the_running_herd", "fever", "The Running Herd", QU, K(("Fever-Struck Kodo", 5, QU, "Fever-Struck Kodo"), ("Fever-Struck Boar", 6, QU, "Fever-Struck Boars")),
     "Voss came in for his tea, and he says the ground's shaking again out past the Crossroads. It's the sick kodo, and they've got boars running with them, and a boar and a kodo don't keep company. There's an old "
     "drover out there with a herd that he's fond of. He's four days from home, and I'd like him to get there. I'd like somebody down here to get home. Go and turn the Fever-Struck ones before they reach him.",
     "Don't stand in the road to do it. I'd have thought that was obvious, but I've had to carry people back.", "He'll be sat down for his supper about now, with all of them round him. He'll never know. I've decided that I like it better when they don't."),
    ("lhd_lay_them_down", "unarrived", "Lay Them Down", QU, K(("Unarrived Traveller", 6, QU, "Unarrived Travellers"), ("Unarrived Watchman", 4, QU, "Unarrived Watchmen")),
     "They aren't sick, the Unarrived. I don't want you to think that. They're only lost, and they get more lost the longer they walk about. The old farseer's asked for somebody to come. He draws round the Travellers when he can catch "
     "one, so that they've got somewhere to be. The Watchmen he wants gone. They've got red ribbon on their lamps, and I needn't tell you what I think of that. Go and lay them down for him.",
     "Speak kindly to the Travellers, and don't bother with the rest.", "Ragath says that it's a good sort of quiet tonight. I didn't know that he had sorts. Thank you, that'll let him sleep."),
    ("lhd_first_things_first", "wild", "It's Learned Something", SH, K(("Fernstalker", 6, SH, "Fernstalkers"), ("Tidepool Clatter", 4, SH, "Tidepool Clatters")),
     "One of them's worked out how to hunt in a pair. Think about that! It was the very first time that anybody had ever thought of it, and it went and thought of it next to a nursery. I was a hunter for "
     "eight hundred years, and I can't be angry with it. I can still ask you to do something about it, though. Thin out the Fernstalkers, and the crabs too, because Oda says that they've started taking turns.",
     "They'll come at you from two sides, and they'll be so proud of themselves.", "Halle says that there's one of the little ones that's learned to hide behind her skirt. So that's two people who've learned something today."),
    ("lhd_tools_down", "wild", "Tools Down", HI, K(("Chisel-Hand", 6, HI, "Chisel-Hands"), ("Rough Cut", 5, HI, "Rough Cuts")),
     "Kaya's lost another tent. It was round when she went to bed, and she woke up inside a cube. The Chisel-Hands don't mean anything by it, they only want something to do, and I've known a good many soldiers like that. "
     "Go through the First Door and up, and put some of them down for the day, and some of the Rough Cuts that follow them about. She'd do it on her own, but she's still laughing.",
     "If you feel a tap on the shoulder then duck, don't turn round.", "She's kept the cube. She says that it's the best tent she's ever had, there isn't a draught in it anywhere."),
    ("lhd_not_fireworks", "wild", "They Aren't Fireworks", RO, K(("Cracklight Scout", 6, RO, "Cracklight Scouts"), ("Cracklight Imp", 6, RO, "Cracklight Imps")),
     "My sergeant's girl is on that plaza by herself. I've no right to ask you, and I know that it won't change anything, because it never does. In the morning she'll be a name on a stone, and the stone'll be under the sea. But tonight she's on "
     "till dawn, and there's a gap in the light, and I'd like there to be somebody standing next to her. That's all that it is. Take the Cracklight ones off her hands for a while.",
     "She'll tell you that it's nothing. You just say that you were passing.", "Did she laugh? She's got her father's laugh. It goes off like a gate. Thank you, I'll sleep now, I think."),
    ("lhd_one_more_minute", "glass", "One More Minute", SE, K(("Sea-Glass Swimmer", 6, SE, "Sea-Glass Swimmers"), ("Drowned Lamplighter", 4, SE, "Drowned Lamplighters")),
     "Selwen's been walking up and down that beach since breakfast. She says there's a new one on the gold road, down by the end. She thinks that it was a fisherman. They come out to see it, and it's so pretty, and they mean to go home. I know something about that. Go down past the "
     "hills, and see to the Swimmers and to the poor wet lads by the lighthouse. Keep your feet moving the whole time. I'll be counting the minutes up here for you, and I'll shout if you're late.",
     "Don't sit down, not even to do up a boot.", "You weren't late. I'd got my hand on the rope, though. We've got a rope now, it was Hallaya's idea."),
    ("lhd_short_on_the_quota", "legion", "Short on the Quota", BU, K(("Street Constable, Second Class", 6, BU, "Street Constables"), ("Toll Collector", 4, BU, "Toll Collectors")),
     "Korrin's got it all written down. They've got a book, and in the book there's a number, and when they haven't reached the number they go into the Old Quarter and they get it there. So every time you knock one of them over on the road there's a door that doesn't get kicked in. I had to have it "
     "explained to me twice. In my day, when demons came, you knew what they were for. Take ten of them off the road, and we'll see how they like filling in the form for that.",
     "If they start to read you a regulation then hit them before the end of it.", "He says that there was a supper on somebody's step last night, with six chairs out. There were six of them! That's what we did today."),
    ("lhd_the_watch_is_kept", "ghosts", "The Watch Is Kept", GR, K(("Ivy Guard", 6, GR, "Ivy Guards"), ("Rust Walker", 4, GR, "Rust Walkers")),
     "I was a captain, and a captain walks the wall at night and has a word with everybody on it. There's nobody left to do that for those guards of theirs. They've stood there for two hundred years, and nobody's told them that they did it well. The Walkers are only machines, and I feel sorry for them as well. Go in by "
     "the front gate. Relieve them, one at a time. If you can bear to, then tell them that it was a quiet night.",
     "Square your shoulders when you do it. They'll notice if you slouch.", "It was a quiet night. That's what you said to them, isn't it? I used to love to be told that."),
    ("lhd_keep_the_lamps_lit", "drag", "Keep the Lamps Lit", UN, K(("Lamp Thief", 6, UN, "Lamp Thieves"), ("Fevered Digger", 4, UN, "Fevered Diggers")),
     "Rekka's asked me, and she never asks. She won't go down there herself, and she won't say why, but she's heard that there's trouble on Lamp Street, and she's been sharpening the same knife since the morning. It's the thieves on the Long Stair, and it's those lads who can't stop digging. See to both. When you come back, tell "
     "me how the street looked, and say it loudly, so that anybody who might be standing behind that post can hear you.",
     "Bring back a loaf if you can. I'm told that the bread's good, by somebody who wouldn't tell me how she knew.", "And it was all lit up, was it, all the way down? That's good to hear. I only ask for my own interest. There's no one behind that post."),
    ("lhd_an_untidy_house", "court", "An Untidy House", CO, K(("Oxblood Courtier", 5, CO, "Oxblood Courtiers"), ("Lady-in-Waiting", 4, CO, "Ladies-in-Waiting"), ("Red Glass Hound", 4, CO, "Red Glass Hounds")),
     "He's had an idea, and he's been laughing about it on his own for an hour. She can't bear a mess. So he'd like somebody to go down to the Court every day at about the same time and make one. That's all it is. He says that it needn't be a big one. A few of the courtiers on the floor, and some of the ladies, and a hound or two through a hedge. Then she'll have to have it "
     "cleaned up, and it'll be nice again, and she'll know that you're coming back tomorrow.",
     "Wipe your feet when you leave, not when you go in.", "He's written down the time. He's going to have us do it four minutes later tomorrow, so that she'll sit there and wait for it."),
    ("lhd_off_the_washing", "court", "Off the Washing", CO, K(("Collared Mosquito", 8, CO, "Collared Mosquitoes"), ("Lacquered Guard", 4, CO, "Lacquered Guards")),
     "Isolde sent us a tablecloth. It was wrapped in brown paper, and there wasn't a note with it. It's perfectly white. Hallaya's put it on the long table, and nobody's dared to eat off it. There's a woman down there who's managed to get one clean, after all this time, and I'd like her to manage it again. Clear those whining things away from her washing "
     "line, and the guards that stand and watch her do it.",
     "Don't touch the sheets, whatever happens. Don't even brush by them.", "I've moved the salt off it, and I've told Snib that if he puts his elbows on it then I'll have them off him."),
]


def icons():
    from tools.reward_icons import own_icon
    for uid, (slot, made, hue) in ICONS.items():
        own_icon({"slot": slot, "armor_type": made, "name": uid}, uid, hue, 0.7, prefix="gear_lh_")


def dailies():
    from tools.build_tempest_quests import voice_problems
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    from world.zone_keys import zone_key
    out = []
    for qid, kind, title, mp, objs, desc, acc, turn in DAILIES:
        bad = [p for t in (desc, acc, turn) for p in voice_problems(t)] + [o["target"] for o in objs if o["target"] not in cre]
        if bad:
            raise SystemExit(f"FAILED - {qid}: {bad}")
        out.append({"quest_id": qid, "title": title, "giver_npc_id": DAILY_GIVER, "turn_in_npc_id": DAILY_GIVER, "zone": zone_key(mp), "level_min": 60,
                    "level_max": 60, "description": desc, "objectives": objs, "accept_text": acc, "turn_in_text": turn, "repeatable": True,
                    "reward_gold": DAILY_GOLD, "reward_exp": 0, "faction_daily": {"faction": FID, "giver": DAILY_GIVER, "kind": kind}})
        FACTION["quest_rep"]["capstones"][qid] = DAILY_REP
    (ROOT / "data/quests/caverns_dailies.json").write_text(json.dumps({"quests": out}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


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
    dailies()
    icons()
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
        "TBC-style shelf (tools/build_long_hunt_shelf.py, 23 Dec 2026): friendly a ladle of the stew, honored a "
        "neck piece and a pattern, revered six blues and a pattern, exalted twelve epics at 76 and two recipes."]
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
    print(f"The Long Hunt: {len(DAILIES)} dailies, 7 blues, 3 epics, 2 recipes, 2 patterns, a supply, a tabard and a quartermaster; "
          f"{swapped} patterns on their real ingredients")
    return 0


if __name__ == "__main__":
    sys.exit(main())
