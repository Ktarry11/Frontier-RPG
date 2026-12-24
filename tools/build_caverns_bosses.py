#!/usr/bin/env python3
"""The Caverns of Time's seven raid-like bosses: item level 75, one an age, once a week each. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_caverns_bosses.py

docs/caverns_of_time_brief.md. They work the way the sea's leviathans do (tools/build_leviathan_raids.py): a scripted fight that you
choose to go to (data/quests/quest_fights.json), a weekly from somebody who wants it done for their own reasons, and three of eleven
epics a kill. The scripts are combat/encounters/caverns_bosses.py, the loot's tools/caverns_boss_loot.py and the numbers are fitted
by tools/fit_raids.py --raid caverns (data/raids/scale.json).

None of the seven is a god, and nobody here says what the two gods are. When the Champion dies, she comes out to look (Kyle: "she's
disappointed but won't waste good blood"), and there's nothing that the player can do to her.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

from tools.caverns_boss_loot import AELTHAS, ANIMAL, CHAMPION, FARSEER, GOVERNOR, HUES, LOOT, WARCHIEF, WAVE  # noqa: E402

ILVL, G, FACTION, REP = 75, 10000, "the_long_hunt", 250
PAGE = "The Seven Under the Lodge"
OUT, QUESTS = ROOT / "data/loot/caverns_boss_loot.json", ROOT / "data/quests/caverns_bosses.json"
#: boss -> (picture until sheets CX1 and CX2 are cut, template, school, its attacks: a swing and two more)
CREATURES = {
    ANIMAL: ("cv_boss_first_animal", "beast_large", "nature", ["Heavy Paw", "Doesn't Know Its Own Strength", "Frightened"]),
    WAVE: ("cv_boss_last_wave", "elemental_bruiser", "frost", ["Slap of Cold Water", "Ship's Bell", "Dragged Along the Bottom"]),
    AELTHAS: ("cv_boss_lanterns", "humanoid_caster", "shadow", ["Silver Cane", "Charmed, I'm Sure", "Another Glass"]),
    GOVERNOR: ("cv_boss_governor", "humanoid_warrior", "fire", ["Leaned On You", "Old Fire", "Point of Order"]),
    FARSEER: ("cv_boss_farseer", "humanoid_caster", "nature", ["Rapped With a Staff", "Thunder in a Small Room", "Shaken by the Collar"]),
    WARCHIEF: ("cv_boss_warchief", "undead_warrior", "physical", ["Rusted Edge", "Mailed Fist", "Thrown Shield"]),
    CHAMPION: ("cv_boss_champion", "humanoid_warrior", "shadow", ["Perfect Form", "Forgive Me", "Stepped Through You"]),
}
SHORE, SEA, LANTERN, BURN, QUIET, GROWN, COURT = ("The Unnamed Shore", "The Stopped Sea", "The Lantern Provinces", "The Long Burning", "The Quiet Azeroth",
                                                  "The Grown-Over City", "The Red Court")
#: the fights: id -> (boss, map, where to stand, what that's called, what's said as it starts, what's said when it's over)
LAIRS = {
    "cvf_the_first_animal": (ANIMAL, SHORE, (112, 58), "the last of the great prints",
                             "There's a hill in the last of the prints, and it's breathing. It's got fur, and it's got flowers growing down its back. It lifts its head, and it opens one eye, and then it opens all "
                             "of the rest.",
                             "It lies down. It turns round three times first, the way that a dog does. The red goes out of it, and it's only an animal, the first one that there ever was, and it's asleep."),
    "cvf_the_last_wave": (WAVE, SEA, (158, 60), "the foot of the Great One",
                          "You've walked by the biggest wave in the world a dozen times now. This time, when you go by, it turns its head.",
                          "It goes down, and down, and it runs up the gold road as far as your boots, and it stops there, an inch deep. That's all that it wanted. It wanted to reach the shore."),
    "cvf_lord_aelthas": (AELTHAS, LANTERN, (150, 36), "the big house on the Terraces",
                         "The doors of the big house are open, and there's music. Everybody stops dancing when you come in, all at the same moment, and turns round. \"Ah, more guests!\" says the host.",
                         "He gets old, all at once, and he sits down on the step. \"I only wanted to see the glass finished,\" says Lord Aelthas, \"the blue one, by the lake,\" and then there's nobody in the coat. The lanterns "
                         "go out over the hedge, one after another, and every one of them's going home."),
    "cvf_the_governor": (GOVERNOR, BURN, (118, 86), "the dais on the Parade Ground",
                         "There's a desk on the dais, and there's a very large demon asleep behind it. There's a queue. It's nine hundred years long, and there's nobody in it.",
                         "\"Oh, well done,\" says the Governor, from the floor. \"Oh, that was marvellous. Could you do it again next week?\" He signs something. He pats your boot. Then he shuts his eyes, and he's still "
                         "smiling."),
    "cvf_the_farseer": (FARSEER, QUIET, (126, 58), "the gold road, under Thunder Ridge",
                        "An old orc's standing in the road with his hands over his ears. There are cracks in the air all round him, and in every one of the cracks there's an empty chair.",
                        "\"I heard that,\" says the farseer. He sits down in the road, and he takes his hands away from his ears. \"I heard that! That was somebody!\" He'll have forgotten it by the end of the week. You sit "
                        "with him until it's dark."),
    "cvf_the_last_warchief": (WARCHIEF, GROWN, (160, 42), "the chair in the Hall of Nobody",
                              "The chair's not empty. It was empty when you looked. The ivy lets go of the arms of it, a strand at a time, and he leans forward, and two blue lights come on in the helm.",
                              "He goes down like a wall. When the dust's settled he's in the chair again, with his chin on his chest, and somebody's put the axe across his knees. \"COURT,\" he says, \"IS ADJOURNED.\" There's a "
                              "bird singing up in the rafters."),
    "cvf_morrigans_champion": (CHAMPION, COURT, (108, 82), "the dais, at the Heart of the Red Court",
                               "He's waiting on the dais with his sword point down between his feet. He doesn't look as if he's moved in a year. Every window in the city's lit, and all of the hounds have stopped. "
                               "\"You shouldn't have come,\" says the Champion. \"I'd nearly paid it off.\"",
                               "The strings go slack, and he goes down on his knees, and then he puts one hand flat on the floor. \"There,\" says the King. \"That's the last of it. Is that all of it?\" Nobody answers him.\n\n"
                               "A door opens. She walks out across the dais in a red coat, with a glass in her hand, and she looks down at him, and she sighs, the way that you'd sigh over a dropped plate. Then she lifts one finger. "
                               "Every drop that he ever spilled comes up off the floor. It comes out of the cracks, and out of the channels, and out of your own cuffs, and it goes to her in a long red thread, and it's gone. She doesn't "
                               "waste any of it.\n\nThen she turns her head, and she looks at you. It's the first time. She looks at each of you for as long as it takes to learn a face. She finishes what's in the glass, and she sets it "
                               "down on the arm of the chair, very neatly, and she walks back the way that she came. You find that you can breathe again."),
}
#: the weeklies: id -> (title, fight, giver, the quest it waits on, asking, accept, done)
WEEKLIES = {
    "cvw_put_it_to_bed": (
        "Put It to Bed", "cvf_the_first_animal", "cvs_elder", "cv_what_it_ran_from",
        "Deoh's told you about the feet. I've known what made them for a long time, and I'd hoped that nobody would ask me. It was the first one. It came up out of the sea before there was a word for sea, and "
        "it's been trying things on ever since, and it's never hurt anybody. He won't hunt it. I asked him why, and he looked at me as if I'd hit him. She tied a ribbon on it. It's sick, and it's so big, and it doesn't understand. I "
        "can't ask you to kill it, because it doesn't stay dead. It wakes up again every few days, and it's burning. I'm only asking you to wear it out, so that it can sleep.",
        "It'll try to run when it gets frightened. Don't let it. Get in front of it, all of you, and stand there.",
        "I could feel it, through the ground. It turned round three times, didn't it? It always does that.\n\nSit with me for a bit. It'll wake up again, and it'll be bad again, and I'll have to ask you again. But "
        "it's asleep now. I don't think that anything that big has ever been tucked in before."),
    "cvw_in_by_supper": (
        "In by Supper", "cvf_the_last_wave", "cvt_captain", "cv_the_queen_of_cups",
        "I'll tell you what we're stuck on. That's the front of it, that is, the bit that we're sat on. It goes right back. It's the last wave that there ever was, and it was on its way in when everything stopped, and it "
        "didn't stop. It only got slow. I've been watching it. It leans over a little more every day, and I've got forty men on this ship, and a boy. It isn't wicked, it only wants to come in. If somebody were to go and break it, over there "
        "at the foot, then it'd go out from under us a bit easier. It'll come back. The sea does. Do it once a week, say, and I'll keep her head up.",
        "It comes in threes when it's angry, a small one and then a bigger one. You take the small one first. Any sailor would tell you that.",
        "She's come down a foot. She has, I put a mark on the rail. We're nearer level than we've been in I don't know how long.\n\nI went below and told the lads. I said, 'We'll be in by supper.' The bosun looked up, and he "
        "said, 'You said that before, Captain.' Nobody's ever said that to me. I believe they're starting to wake up."),
    "cvw_last_orders": (
        "Last Orders", "cvf_lord_aelthas", "cvn_steward", "cv_a_tray_of_glasses",
        "You've been to see the nurse, so you know. So do I, now. I went upstairs this evening with his hot water, and he was writing out place cards. There were four hundred of them. He was doing one for me. He's been a good master, "
        "and I held his hand in the spring when he was so ill, and I'd have given him a year of mine, I'd have been glad to. He didn't ask me. That's what I can't get over. She told him that he needn't ask. I've left the garden door on the latch. "
        "It'll be the night before again tomorrow, and he'll be at the top of the stairs in his good coat. I know that. I'd still like it to stop, even if it's only for tonight.",
        "If you find that there's a glass in your hand, don't move it. Don't do anything, till somebody's taken it off you.",
        "It's gone quiet up there. He asked for the window open, did he? He'd want to see the lake.\n\nThey're coming down the drive, look, all of them. They're holding on to each other. They'll have the most terrible heads in the "
        "morning. I'm going to go up and shut his eyes, and I'll fold the coat. Thank you. I'd better start on the glasses."),
    "cvw_the_other_gentleman": (
        "The Other Gentleman", "cvf_the_governor", "cvb_clerk", "cv_a_very_good_year",
        "Right, well, it's come back approved. I'm as surprised as you are. I put in a request, that's all, it was years ago. Under 'nature of business' I wrote 'to give him something to do'. He was at the front of it, you know, on the night. "
        "He was the first one through the gap! My mum's got a picture. And then there wasn't anybody left to fight, and somebody had to do the drains. He falls asleep in the meetings. He cries at the parades. You're down as 'the other gentleman'. He "
        "had an appointment to be fought by somebody nine hundred years ago, and they never came. Would you go and keep it? He's got a slot every week.",
        "Do what the order says when he reads it out. No magic, or no weapons, whichever it is. He's very strict about it, and it makes him so happy.",
        "He sent me a memo! He's never sent me a memo. It says, 'Same time next week.' He's underlined it twice, and there's a drawing of you, and you've got a very big sword.\n\nThere's a bounce in the whole building. Somebody whistled in the corridor! I've "
        "had to look up whether that's allowed, and there isn't a rule, there's just never been any. I'll put you down for the same slot."),
    "cvw_he_noticed_first": (
        "He Noticed First", "cvf_the_farseer", "cvq_farseer", "cv_everyone_ive_drawn",
        "I had a teacher. I don't talk about him. He noticed two years before I did, and he told me, and I said, 'You need more sleep, old father.' I said that to him! He could hear all of you. I only got the shape of it, but he got the voices, and they "
        "weren't there, and he heard them not being there, all day and all night. He's down on the gold road. He's trying to make the noise by himself. He thinks if it's loud enough then somebody'll come in and see what the matter is. Go and be "
        "somebody. He'll forget it again in a week, but there'll have been a week.",
        "He'll put a chair out for each of you. Break your own, and only your own. He's got to see that every one of you came.",
        "Did he laugh? He's got a laugh like a bucket going down a well. I used to do things wrong on purpose, just so that he would.\n\nI went and sat with him, after. He didn't know me. He said, 'There were some people here! You just missed them. They "
        "were so loud.' I said, 'I know, old father. I heard them as well.' It's the first time that I ever told him so."),
    "cvw_nobody_chose_him": (
        "Nobody Chose Him", "cvf_the_last_warchief", "cvo_historian", "cv_eleven_warchiefs",
        "I owe you an apology, because I got it wrong. I'd got eleven names, and nobody after. Then I went back up on my own to measure the door, and there was somebody in the chair. He's the tenth. He'd died in it, it's in the record, and they gave him a very good funeral. I think that "
        "when she put the key under the mat, and there was nobody, he couldn't stand it. So he got up again. He's been holding court for a hundred and fifty years, with nobody in the room, and he's so angry, and I can't make him hear that it's all right. "
        "Somebody's got to answer him. He was a warrior. I don't suppose that he'll listen to a footnote.",
        "He'll point at one of you, and after that it's just the two of you. The rest of you, keep that one on their feet.",
        "He adjourned it! He said so? Say it again, exactly, I want to get it down. 'Court is adjourned.' Oh, that's so much better than what I had.\n\nHe'll be back up again by the end of the week. He's stubborn, it's in the "
        "record. But I went and sat in the hall for an hour, and there was a bird in there. I've put it in. I've put, 'And then there was a bird.'"),
    "cvw_let_him_stop": (
        "Let Him Stop", "cvf_morrigans_champion", "cvr_minister", "cv_worth_turning_round_for",
        "I was his minister for thirty years, and I taught him to read. He was a grave little boy. He'd give his pudding to the dog, and then he'd worry that the cat hadn't had any. When he signed that paper he thought, 'It'll be me that pays, and that's fair.' It "
        "was all of us, and he had to watch, and now she makes him do it with his own hands. He thinks that if he does it for long enough then there'll come a day when it's paid. There isn't a day. I've read the clause. He'll be stood up there "
        "again next week with his strings on. But every time that somebody puts him down, there's a moment when he thinks that it's finished. I'd like him to have as many of those as he can.",
        "When the bill comes, somebody's got to step up and take it. If nobody does then you'll all pay, and I ought to know.",
        "He said, 'Is that all of it?' Yes, that's just what he'd say.\n\nDid you see her? She came out for it? Then I'm sorry. I'm so sorry. I ought to have told you what it'd cost you. She'll have looked at you to see what you're "
        "worth, and she never forgets a price. You should go home and lock the door. It doesn't help, but you should do it all the same."),
}


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def save(p, d, indent=2):
    Path(p).write_text(json.dumps(d, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")


def _stats(i):
    """What makes two pieces the same piece (tools/vary_clones.py)."""
    from vary_clones import sig
    return sig(i)


def build_loot():
    import tools.build_gallery_zero_loot as GZ
    from curve_pass import fix_armour
    from tools.build_fallen_bluff_loot import _make
    import tools.build_sea_exalted  # noqa: F401  (its lines for jewellery)
    from tools.reward_icons import own_icon
    ta, tw = GZ._templates()
    out = {"_notes": "The Caverns of Time's seven bosses (tools/build_caverns_bosses.py, tools/caverns_boss_loot.py): three of eleven a kill, every piece epic at "
                     "item level 75 and made by hand."}
    from tools.build_fallen_bluff_loot import LINES
    taken = {_stats(i): i["name"] for p in (ROOT / "data/loot").glob("*.json") if p != OUT
             for v in load(p).values() if isinstance(v, list) for i in v if isinstance(i, dict) and i.get("item_level") == ILVL}
    for b, rows in LOOT.items():
        out[b] = []
        for row in rows:
            # another raid's piece can't be this one under a new name: if it is, the next of the same job's lines
            job = row[3].split("_")[0]
            lines = [row[3]] + sorted(k for k in LINES if k.split("_")[0] == job and k != row[3])
            for line in lines:
                d = _make((*row[:3], line, *row[4:]), ta, tw, ILVL)
                d["required_level"] = 60
                fix_armour(d)
                school = any(k.endswith("_spell_power") for k in d.get("secondary_stats") or {})
                if _stats(d) not in taken and (line == row[3] or not school):
                    break
            taken[_stats(d)] = d["name"]
            own_icon(d, "cvb_" + d["name"], *HUES[b])
            out[b].append(d)
    save(OUT, out)
    return out


def check():
    from tools.build_tempest_quests import voice_problems
    bad = [f"{f}: {p}" for f, r in LAIRS.items() for t in r[4:] for p in voice_problems(t)]
    bad += [f"{q}: {p}" for q, r in WEEKLIES.items() for t in r[4:] for p in voice_problems(t)]
    bad += [f"{q}: the accept line's {len(r[5])} characters" for q, r in WEEKLIES.items() if len(r[5]) > 200]
    names = [i[0] for v in LOOT.values() for i in v]
    import re
    text = "".join(p.read_text(encoding="utf-8", errors="ignore") for p in (ROOT / "data").rglob("*.json") if p != OUT)
    used = set(re.findall(r'"name": "([^"]+)"', text))
    bad += [f"{n} is already the name of something" for n in names if n in used or names.count(n) > 1]
    return bad


def main():
    from tools import build_caverns_content as CC
    from world.zone_keys import zone_key
    bad = check()
    if bad:
        print("FAILED - fix the data, not the check:\n  - " + "\n  - ".join(sorted(set(bad))))
        return 1
    # ---- the creatures: a kit off the shared shapes, and out of every ordinary roll
    cr, kits = load(CC.CREATURES), load(CC.KITS)
    for b, (_spr, template, school, attacks) in CREATURES.items():
        slug = CC.kit_slug(b)
        cr["creatures"][b] = dict(cr["creatures"].get(b) or {}, template=template, level_range=[60, 60], is_boss=True, ability_kit=slug, boss_multiplier=5.0, quest_only=True,
                                  raid_boss=True, raid_page=PAGE)
        CC.D.ROSTER = {**CC.ROSTER, b: (template, 60, 60, 1.9, _spr, "rare", school, attacks + ["Everything At Once"], "")}
        kits["kits"][slug] = CC.D.kit(b)[:3]
        kits["kits"][slug][0]["school"] = "physical"          # what the tank's armour is for
    save(CC.CREATURES, cr)
    save(CC.KITS, kits)
    CC.SI.SPRITE_HEAD, CC.SI.SPRITE_FOOT = CC.SPRITE_HEAD, CC.SPRITE_FOOT
    CC.SI.write_sprite_rules({**CC.ROSTER, **{b: (None,) * 4 + (r[0],) for b, r in CREATURES.items()}})
    build_loot()
    fp = ROOT / "data/quests/quest_fights.json"
    raw = fp.read_text(encoding="utf-8")
    fj = json.loads(raw)
    for fid, (b, zone, at, where, intro, won) in LAIRS.items():
        fj["fights"][fid] = {"zone": zone, "at": list(at), "radius": 3, "level": 60, "waves": [[b]], "intro": intro, "between": [], "won": won, "objective": fid, "where": where,
                             "scales": False}
    save(fp, fj, 1 if raw[2:4] != "  " else 2)
    quests = []
    for qid, (title, fid, giver, after, desc, acc, done) in WEEKLIES.items():
        b, zone, _at, where = LAIRS[fid][:4]
        quests.append({"quest_id": qid, "title": title, "giver_npc_id": giver, "turn_in_npc_id": giver, "zone": zone_key(zone), "level_min": 60, "level_max": 60, "description": desc,
                       "objectives": [{"type": "fight", "target": fid, "count": 1, "label": f"Face {b} at {where}"}], "accept_text": acc, "turn_in_text": done, "requires_quests": [after],
                       "repeatable": True, "reward_gold": 30 * G, "reward_exp": 0, "elite": True, "faction_daily": {"faction": FACTION, "giver": giver, "kind": "age", "weekly": True}})
    save(QUESTS, {"_about": "The Caverns of Time's seven weekly fights (tools/build_caverns_bosses.py).", "quests": quests})
    fac = load(ROOT / "data/factions/factions.json")
    for qid in WEEKLIES:
        fac["factions"][FACTION]["quest_rep"].setdefault("capstones", {})[qid] = REP
    save(ROOT / "data/factions/factions.json", fac)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT, env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(LAIRS)} bosses, {len(quests)} weeklies, {sum(len(v) for v in LOOT.values())} items at {ILVL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
