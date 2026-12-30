#!/usr/bin/env python3
"""The Nine of Thunvald: tier 2's nine bosses who stand out in the open, one in each of nine countries. Item level 86, and a quest a week for each. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=.:tools python3 tools/build_t2_hunts.py

They work the way the Unwound Hours' seven do (tools/build_caverns_bosses.py): a scripted fight that you choose to go to (data/quests/quest_fights.json), a weekly from somebody who wants it done for their own reasons, and three pieces a
kill. The scripts are combat/encounters/t2_hunts.py, the loot's tools/build_t2_hunts_loot.py, the pictures are Kyle's and tools/t2_hunts_art.py's, and the numbers are fitted by tools/fit_raids.py --raid t2_hunts.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

from tools.build_gallery_zero import dmg  # noqa: E402
from tools.build_t2_hunts_loot import AMBERIS, AZHAR, BRANNOK, CINDRAK, KAGEMORI, MAHAGAN, SKAGRATH, STEINGRUND, VALKRA  # noqa: E402

G, PAGE = 10000, "The Nine of Thunvald"
CREATURES, KITS, SPRITES = ROOT / "data/creatures/creatures.json", ROOT / "data/creatures/ability_kits.json", ROOT / "data/raids/raid_sprites.json"
#: boss -> (picture, template, its two ordinary attacks)
BOSSES = {
    STEINGRUND: ("t2_boss_walking_mountain", "elemental_bruiser", [dmg("Back of a Very Big Hand", 440), dmg("Shrugs, and It's Raining Turf", 250, 5)]),
    VALKRA: ("t2_boss_thunderbird", "beast_fast", [dmg("Beak Like a Coal Shovel", 430), dmg("Edge of the Wing", 250, 5)]),
    AZHAR: ("t2_boss_masked_auctioneer", "humanoid_warrior", [dmg("Silver-Topped Cane, Swung", 420), dmg("Any Advance on That", 250, 5)]),
    KAGEMORI: ("t2_boss_moonlit_blade", "humanoid_warrior", [dmg("Exactly as Far as It Needed to Go", 430), dmg("Flat of the Scabbard", 240, 5)]),
    AMBERIS: ("t2_boss_hive_queen", "beast_fast", [dmg("Gold Front Feet", 420), dmg("Barbs Down One Side", 250, 5)]),
    CINDRAK: ("t2_boss_comet_drake", "beast_large", [dmg("Claw With Frost on It", 430), dmg("Tail With a Tail On", 250, 5)]),
    BRANNOK: ("t2_boss_lava_brother", "elemental_bruiser", [dmg("Red Right Hand", 430), dmg("Leaves a Dent That Smokes", 250, 5)]),
    MAHAGAN: ("t2_boss_war_elephant", "beast_large", [dmg("Trunk Comes Round", 430), dmg("Leans, and You're Under It", 250, 5)]),
    SKAGRATH: ("t2_boss_kraken", "beast_large", [dmg("Wet Slap Round the Ear", 430), dmg("Tries You With the Beak", 250, 5)]),
}
#: what they bring with them: (picture, template, attacks)
STILL = [dmg("Groan", 1)]
ADDS = {
    "Leg of Steingrund": ("hu_leg", "elemental_bruiser", STILL), "Arm of Steingrund": ("hu_arm", "elemental_bruiser", STILL), "Red Howdah": ("hu_howdah", "elemental_bruiser", STILL),
    "Nest Egg": ("hu_egg", "elemental_bruiser", STILL), "Piece of the Sky": ("hu_star", "elemental_bruiser", STILL), "Arm of Skagrath": ("hu_tentacle", "elemental_bruiser", STILL),
    "Hired Blade": ("hu_blade", "humanoid_warrior", [dmg("Paid by the Cut", 300), dmg("Nothing Personal, Friend", 220, 5)]),
    "Drone of Amberis": ("hu_drone", "beast_fast", [dmg("Sting No Longer Than Your Arm", 280), dmg("Gets In Your Collar", 200, 5)]),
    "Surtrek of the Ash": ("t2_boss_ash_brother", "elemental_bruiser", [dmg("Gray Left Hand", 400), dmg("Burning Sword, Badly Kept", 250, 5)]),
}
#: what somebody looks like once they've changed (monster._looks_like)
ALSO = {"Kagemori by Moonlight": "t2_boss_moonlit_blade_final", "Kesara the Warlord": "t2_boss_warlord"}
#: the fights: id -> (boss, country, where to stand, what that's called, what's said as it starts, what's said when it's over)
LAIRS = {
    "thf_steingrund": (STEINGRUND, "Haugland", (176, 140), "the wide ground south of the chalk man",
                       "The grass is trembling. Every blade of it's going, and it stops, and then it goes again. There's a great shadow coming over the mounds, with a wood on top of it.",
                       "He's gone to sleep. He puts his cheek down on the grass, and he sighs, and it blows all of your hats off. He'll be a very nice hill, for a week. The heron walks up him until she gets to the shoulder, and she looks for her pond."),
    "thf_valkra": (VALKRA, "Tordenvik", (94, 90), "the three skiffs at the edge",
                   "They're three skiffs, and they're lashed together with rope, and somebody's hung a bell on the front one. You cast off. The whole sky goes white, and in the middle of it there's a wing.",
                   "She lets go of the mast. She sits down on the front of the skiff, all of her, with her feathers smoking, and she looks at you with one eye and then the other. Then she shakes herself, and everybody's hair stands up, and she drops off the side and "
                   "she's gone. The thunder comes a good while after."),
    "thf_azhar": (AZHAR, "Stenmel", (92, 228), "the carpet in the dunes",
                  "Somebody's unrolled a carpet. It's a very good one. There's a man at the end of it in a gold mask, with a little hammer, and behind him there are crates, and there's a stone hand sticking up out of one of them.",
                  "\"Withdrawn,\" says Azhar, on one knee. \"The lot's withdrawn.\" He takes his mask off, and there's another one, and it's smiling. He folds himself up in the carpet, and the carpet folds itself up in the sand. He's left the crates."),
    "thf_kagemori": (KAGEMORI, "Holmgang", (224, 214), "the island that's nobody's",
                     "There's a man on the grass with a straw hat on, and he's got his back to you. He's looking at the two ends of the long stone seat. \"Would you mind if we used this one?\" says the man. \"It seems a shame that nobody has.\"",
                     "You go to help him up. There's nobody in the coat. There's only the hat, on the grass, with the inside of it facing up, and a sword standing next to it, and the moon's in the lake where it ought to be."),
    "thf_amberis": (AMBERIS, "Sunnavang", (244, 200), "the middle of the Fallow",
                    "There's gold all over the plain field. It's got wings. Every bee in Sunnavang's come over the hedge, and they're going round, and round, and something's getting up in the middle of them.",
                    "She lies down in the furrow, very carefully, so as not to bend anything. The rest of them settle on her, one at a time, until there's only a gold heap, breathing. By the evening they've all gone home. There's a jar's worth of honey left in every hoofprint."),
    "thf_cindrak": (CINDRAK, "Kongsfall", (292, 104), "the end of the Bare Point",
                    "Signe's gone in. She's left the broom leaning on the air. There's a star right over the end of the point, and it wasn't there a moment ago, and it's got wings.",
                    "He gets up off the stone, a bit at a time. He isn't angry. He's got a long way to go. He walks to the end of the point, and he looks back at all of you, once, and he steps off, and he falls *up.* You can see him for the rest of the night. He's left "
                    "the most terrible mess."),
    "thf_the_brothers": (BRANNOK, "Glodmark", (112, 104), "the ground between the two chimneys",
                         "Both of the chimneys have stopped. It's the first time in anybody's life that there hasn't been any smoke, and it's so quiet that you can hear the snow landing on the clinker.",
                         "It's just a heap of slag, and a heap of ash. They've gone down side by side. Then there's a rumble in the one chimney, and a sort of a cough in the other, and two lines of smoke go up, quite straight, and they lean over at the top, and "
                         "they go off toward Skarhavn together."),
    "thf_mahagan": (MAHAGAN, "Vidmark", (170, 116), "the open grass, out in the sun",
                    "There's red coming through the long grass, a good way up. It's a castle. There's a drum, and there's a trumpet, and the trumpet turns out to be the elephant.",
                    "She gets up on his back again by herself. It takes her three goes. He doesn't help, and then he does. \"I'll be back,\" says Kesara, \"with a bigger one.\" The elephant shuts his eyes. They go off into the grass very slowly, and he's going round "
                    "all of the flowers."),
    "thf_skagrath": (SKAGRATH, "Sotviken", (164, 152), "the white skimmer on the quay",
                     "You take the white skimmer out as far as the end of the lamps. Her bell's ringing. Something comes up from under the harbor and has a look at the bottom of her, and the bell stops.",
                     "All eight of the arms let go, one after another, and the last one puts the lid back on the soup. He goes down past the lamps, and past the ropes, and there's a big slow eye, and then there isn't. You row her in. You've got to bail the whole way."),
}
#: the weeklies: id -> (title, fight, giver, the quest it waits on, asking, accept, done)
WEEKLIES = {
    "thw_mind_the_heron": (
        "Mind the Heron", "thf_steingrund", "hgl_deep", "hgl_the_seventh_step",
        "I've got my ear on the ground, dear, don't mind me. It's better for the back. I've listened to this country for ninety years, and I know what's under all of it, and there's one bit that's never in the same place. It'll be over by the pond on "
        "a Monday, and then I'll hear it by the ropes. I thought that it was my heart! It isn't, it's *feet.* He used to go round the edges. He's got lost, and he's coming straight through the middle, and they're all in bed down there, all of my friends, with "
        "only a bit of turf over them. I don't want him hurt. He's somebody's hill. I'd only like him to lie down for a few days.",
        "Go for the legs. You'll never get to the top of him, not while he's up. And there's a heron. You're to mind the heron.",
        "I felt him go down. All of my cups jumped off the hook, and then it was as quiet as anything.\n\nHe'll be up again in a week. He can't help it, he's looking for the place where he was. I do that. I got up in the night to go to my mother's, only last "
        "month, and I'd got as far as the gate. Somebody turned me round, and they were very nice about it."),
    "thw_home_for_dinner": (
        "Not Calling Anybody", "thf_valkra", "trd_tauren", "trd_a_quiet_wedding",
        "Do you hear that? Be still a moment. No, that's the kettle. There, *that.* I told you once that the thunder was somebody calling people in for their dinner. I was wrong, and I'm glad of it. That one isn't calling anybody. She's got nobody to call. Every storm "
        "that comes up the coast has got her in the front of it, and she's looking, and she gets to the end and she turns round. She took the roof off the net shed last night, and there were six people under it. I've borrowed three skiffs. They're quite small. I tied them "
        "together, so that nobody'd have to go on their own.",
        "When she's up, let the bows and the spells do the work. And keep some hands free for the buckets, because she'll set the sails alight.",
        "She sat *down?* On the skiff?\n\n(He laughs, very low, and you can feel it in the floor.)\n\nMy grandmother would've said that she only wanted to be held on to for a minute, and nobody's got arms that long. You've a good many between you. She'll be "
        "round again next week. I'll mend the rope."),
    "thw_not_for_sale": (
        "They're Not for Sale", "thf_azhar", "stm_dunes", "stm_the_same_thumbs",
        "Somebody's been in my drawers. I had a thumb in there, in cotton wool, I'd had it for two years, I was waiting for the rest of her. And there's a *ticket* in its place. It says, 'Lot four.' He's got a carpet, out past the shoes. I went and I stood at the back. He "
        "had the baker's ear up, on a cushion, and he was telling the chairs what a rare thing it was. There's nobody *in* the chairs. I said, 'That's not yours, that's Ivar.' And he looked at me through that mask, and he said, 'Madam, what am I bid for the "
        "tent?' I'm not a violent person. I've brought you a mallet.",
        "If he starts on one of you, then you all go for him at once. He'll always stop for a higher offer.",
        "There's all of them! There's Ivar, there's my thumb, there's a foot that I've never seen before. He'd *polished* them. I'll say that for him, he'd kept them lovely.\n\nHe'll be back. That sort always is, there's always another carpet. I've put a "
        "ticket on my own drawers. It says, 'Not for sale,' and I've underlined it twice."),
    "thw_the_last_of_them": (
        "He Was Very Polite", "thf_kagemori", "hlm_nobody", "hlm_the_other_end_of_the_log",
        "Sit down, sit down, I've had a visitor. I had *two* in one year. He asked if the seat was taken. I said that it wasn't, and he sat on the other end, and we had a very nice evening. I told him what I'd said at the dinner. And he laughed, and nobody's ever laughed at it before. He's come from "
        "a long way off, and he's had four hundred fights, and he's won all of them, and he's so tired of it that he can hardly pick up his cup. He thought that he'd find somebody here. I said that I'd ask. I'd do it myself, only I lost the one that I had. He's "
        "out on the grass. I think that he'd like you.",
        "Watch his feet, he'll show you what he's about to do. When he goes quite still, you're not to touch him. Don't even think about it.",
        "He's left me his hat. He went off without it. He'll be back for that, I should think, he's the sort who'd come back for a hat.\n\nHe said a funny thing to me before he went out there. He said, 'What's it like, afterward? When you've lost?' And I "
        "thought about it. I said, 'It's quiet for a bit, and then somebody comes and sits down.'"),
    "thw_the_wrong_field": (
        "It's Only Barley", "thf_amberis", "snv_fallow", "snv_plowed_round",
        "Keep your voice down, and don't flap. I've got one shoot to the yard out there, and it's as thin as a hair, and I'm so proud of it that I could burst. And *she's* found it. She's as big as my barn. She had all of the red fields, the other side, for years, and she's never "
        "been over the hedge. Now she's come and sat down in mine, with her whole family. I think that it's since it's got nothing on it. They've never tasted plain. They've gone silly over it. She isn't doing it to be wicked, but she's lying "
        "on the barley. You couldn't shift her for me, could you? She'll only want to come back.",
        "Whoever's got the yellow all over them wants to stay near somebody with a shield. They'll all go for that one.",
        "It's only bent, it isn't broken. It'll stand up again when it's had a bit of rain.\n\nLook at this, she's left me a pot. It's plain, it hasn't got any red in it at all. I put some on a bit of bread, and I sat down on the step, and I had to have a minute. It "
        "tastes the way that things used to. She can come back. I'll put her in the corner."),
    "thw_swept_it_on_monday": (
        "I'd Only Just Swept It", "thf_cindrak", "kon_bare", "kon_what_he_swore",
        "I'd like you to look at that, and tell me what you see. It's a *footprint,* isn't it? It's got claws on, and it's a yard deep, and it's still hot. I'd swept that on Monday! He comes in off the dark, all on fire at the one end, and he sits on the only bare place in "
        "the whole of the sky. I know why he likes it. I like it myself. There's nothing on it that wants anything from you. But when he's sat there he sings, and then other things come down to see who it is, and they don't land the way that he does. They just land. The "
        "last one took off the corner. We haven't got so many corners.",
        "There'll be something on its way down, there always is. You want to break it up while it's still small, dear.",
        "(She's got the broom. She's standing in a hole up to her waist, and she's sweeping it.)\n\nIt'll be a pond, I think, when it's rained. I've never had a pond.\n\nHe looked back, did he? He always does that. I went out to him once, when he was asleep. "
        "He was so cold at the back end. I put my shawl on it. He'll be round again. He's got nowhere to be, he's only going round."),
    "thw_no_smoke": (
        "Neither of Them's Smoking", "thf_the_brothers", "glo_ridge", "glo_lit_all_through",
        "I've got to run down and tell them. That's my whole job! It's stopped, both of them have. I've got it in the book, it says, 'No smoke,' and it says, 'No smoke,' and then I dropped the pencil. I've been up here for twenty-two years, waiting for that. And I've gone "
        "and got halfway down the steps, and I thought, 'What'll I *say?*' They've got out. There's one from each. My gran used to tell us about them, they'd had a falling-out over who got the big one, and they've been sitting in there ever since, not speaking. That's "
        "what the smoke is, it's them not speaking.",
        "Don't you put one of them down and leave the other. They can't stand each other, but you hit his brother and you'll see. You've got to do both.",
        "They're both of them lit! Oh, that's lovely, look, they've gone and leaned the same *way.*\n\nI didn't run down and tell anybody. I thought about it. I've written it in. It says, 'Stopped for a bit, and went again.' There's not a lot of room on the line.\n\nThey'll be out "
        "again. My gran said that it was about once in a thousand years, but I don't think that she'd ever checked."),
    "thw_only_the_grass": (
        "It's Only Grass", "thf_mahagan", "vdm_camp", "vdm_they_stood_up",
        "There's somebody on our bit. We've only just got shade, we've had it for a month, and there's a woman come out of the south with an elephant and she says that she's taking the *city.* I said, 'What city?' She'd a very big map. She'd got a drawing of it, with towers. I "
        "said, 'That's my grandfather, he's a statue, and that's a goat.' She thought that it was a trick. She's got a drum. She's walked up and down on the grass all night, to frighten us, and it's the elephant that I'm sorry for. He looked at me. I've got a goat "
        "at home who looks at me like that. I don't want a war. I'd like somebody to go and have it over there, please, and then we can all sit down.",
        "He'll give up before she does. He's only waiting for somebody to give him a reason. Don't stand anywhere that he's looking.",
        "He lay *down?* Oh, the good boy.\n\nI took him some water. I took her some as well, she was behind him, she'd got her back to me. She said, 'It was a very big city.' I said, 'I expect that it was.' She'll be back next week. She told me so, she'd got "
        "her chin up. I said that we'd do some soup."),
    "thw_lid_off_the_soup": (
        "Lid Off the Soup", "thf_skagrath", "sot_quay", "sot_the_ghost_skimmer",
        "I've had three ships come in this week with no galley. I don't mean that it was damaged, I mean there was a *hole*, and it was round, and it'd been taken out very neatly, with the cook standing next to it holding a spoon. There's something under the harbor. We've had a lamp over "
        "that water for eight hundred years, and I'll tell you what I think. I don't think that he's new. I think that he's always been there, and it was too bright to come up. He's got eight arms, and he's got no manners, and he picks people up to see what "
        "they do. You can take the white one. She's been out in worse, and there's twelve of them on the post who'd like to see her go.",
        "Get the arms off her. It's every arm that's got hold that's costing you a board, and she hasn't got a lot of boards.",
        "You brought her back! Never mind the hole, I've got a man for holes. I've chalked you up. You're on the post, look, right under the twelve.\n\nHe put the lid back on? I'll have to tell the cooks. I've had them leave a pot out for him, at the end of "
        "the quay, and it's gone in the morning, and he's washed it. It isn't enough, though. He'll be up again to see where it comes from."),
}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def save(p, d, indent=2):
    Path(p).write_text(json.dumps(d, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")


def check(kits):
    from tools.build_tempest_quests import voice_problems
    bad = [f"{f}: {p}" for f, r in LAIRS.items() for t in r[4:] for p in voice_problems(t)]
    bad += [f"{q}: {p}" for q, r in WEEKLIES.items() for t in r[4:] for p in voice_problems(t)]
    bad += [f"{q}: the accept line's {len(r[5])} characters" for q, r in WEEKLIES.items() if len(r[5]) > 200]
    theirs = {a["name"] for r in {**BOSSES, **ADDS}.values() for a in r[2]} - {"Groan"}
    bad += [f"{a} is somebody else's ability" for k, kit in kits.items() if not k.startswith("hu_") for a in (x.get("name") for x in kit) if a in theirs]
    return bad


def main():
    cr, kd = load(CREATURES), load(KITS)
    bad = check(kd["kits"])
    if bad:
        print("FAILED - fix the data, not the check:\n  - " + "\n  - ".join(sorted(set(bad))))
        return 1
    sp = load(SPRITES)
    for name, (sprite, template, kit) in {**BOSSES, **ADDS}.items():
        kid, old = "hu_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_"), cr["creatures"].get(name)
        if old is not None and old.get("ability_kit") != kid:
            print(f"FAILED - {name} is already a creature")
            return 1
        row = {"template": template, "level_range": [60, 60], "is_boss": name in BOSSES, "ability_kit": kid, "quest_only": True, "raid_page": PAGE, "tune": {"health": 1.0, "damage": 10}}
        if name in BOSSES:
            row.update(raid_boss=True, boss_multiplier=5.0)
        else:
            row.pop("raid_page")
        cr["creatures"][name], kd["kits"][kid], sp[name] = row, kit, sprite
    sp.update(ALSO)
    save(CREATURES, cr)
    save(KITS, kd)
    save(SPRITES, sp)
    fp = ROOT / "data/quests/quest_fights.json"
    raw = fp.read_text(encoding="utf-8")
    fj = json.loads(raw)
    for fid, (b, zone, at, where, intro, won) in LAIRS.items():
        fj["fights"][fid] = {"zone": zone, "at": list(at), "radius": 3, "level": 60, "waves": [[b]], "intro": intro, "between": [], "won": won, "objective": fid, "where": where, "scales": False}
    save(fp, fj, 1 if raw[2:4] != "  " else 2)
    from world.zone_keys import zone_key
    quests = []
    for qid, (title, fid, giver, after, desc, acc, done) in WEEKLIES.items():
        b, zone, _at, where = LAIRS[fid][:4]
        who = {"Brannok of the Lava": "Brannok and Surtrek", MAHAGAN: "Mahagan and Kesara"}.get(b, b)
        quests.append({"quest_id": qid, "title": title, "giver_npc_id": giver, "turn_in_npc_id": giver, "zone": zone_key(zone), "level_min": 60, "level_max": 60, "description": desc,
                       "objectives": [{"type": "fight", "target": fid, "count": 1, "label": f"Face {who} at {where}"}], "accept_text": acc, "turn_in_text": done, "requires_quests": [after],
                       "repeatable": True, "reward_gold": 30 * G, "reward_exp": 0, "elite": True, "faction_daily": {"giver": giver, "kind": "thunvald", "weekly": True}})
    save(ROOT / "data/quests/t2_hunts.json", {"_about": "The nine of Thunvald's weekly fights (tools/build_t2_hunts.py).", "quests": quests})
    print(f"{len(LAIRS)} bosses, {len(ADDS)} that they bring with them, {len(quests)} weeklies")
    return 0


if __name__ == "__main__":
    sys.exit(main())
