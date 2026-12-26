#!/usr/bin/env python3
"""Atlas, Helada, the letter and the two quests that teach Prestige (world/prestige.py). Kyle, 25 Dec 2026: "After clearing a heroic dungeon, Atlas
sends you a letter to summon you to Winter Spring to his Cave. He will teach you how to Prestige." "He's with Helada."

    python3 tools/build_prestige_content.py            the placeholder pictures too, if there are none yet

ATLAS  quiet, gentle and exact. He uses few words and he means each one the way it's said. He's done this more times than anybody and he doesn't say
how many. Something happened to him in this cave, and the cave shows it and he never says it (Kyle's story, kept in the private Project). Helada's a she,
she's bigger than a horse, and she decides who comes in. He doesn't explain her and nobody should explain her for him.
WHAT MUSTN'T BE SAID  anything about what comes after for the two of them. Nothing here hints at it.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAVE = "the_long_thaw"

NPCS = [
    {"npc_id": "atlas", "name": "Atlas", "zone": CAVE, "x": 55, "y": 55, "race": "human", "gender": "male", "appearance_variant": 0, "facing": "down",
     "greeting": "You've got snow on your boots. It's all right. So has she.", "prop": "assets/npcs/unique/atlas.png", "sprite_scale": 2.0},
    {"npc_id": "helada", "name": "Helada", "zone": CAVE, "x": 62, "y": 57, "race": "human", "gender": "female", "appearance_variant": 0, "facing": "down",
     "greeting": "She's a frostsaber, and she's bigger than your horse. She breathes out, and there's frost on your sleeve. Then she puts her chin back down on her paws. You think that you've been let in.",
     "prop": "assets/npcs/unique/helada.png", "sprite_scale": 2.1},
]

LETTER = {
    "id": "prestige_invite", "quest_id": "pr_the_cave_in_the_rock", "trigger": {"heroic": 1}, "sender": "Atlas", "subject": "When you've got a day",
    "body": "You don't know me. I heard that you walked into one of the old places at its worst and walked out again, and I think that you'll have gone home and wondered what comes next. I wondered that too. "
            "There's an answer, and I can't put it in a letter, because you have to look at it. I live in a cave in Frostsaber Rock, in the north of Winterspring. Go in where the rock's worn down like a bowl. "
            "The cats up there won't bother you if you walk slowly. There's a fire, and there's somebody here who'll want to smell your hands. Atlas.",
    "item": {"id": "prq_atlas_letter", "name": "Atlas's Letter", "description": "It's a short letter in very careful writing. There's a white hair stuck to the wax.", "icon": "qi_letter"},
    "delay_hours": 2,
}

QUESTS = [
    {"quest_id": "pr_the_cave_in_the_rock", "title": "The Cave in the Rock", "giver_npc_id": "item:prq_atlas_letter", "zone": CAVE, "level_min": 60, "level_max": 60,
     "description": LETTER["body"],
     "objectives": [{"type": "deliver", "target": "prq_atlas_letter", "count": 1, "label": "Atlas's Letter taken to him at Frostsaber Rock, in Winterspring North"}],
     "accept_text": "Frostsaber Rock's in the north-west of Winterspring North, and you'll see the bowl in it from the south.",
     "turn_in_text": "You came. Most people write back and ask if there's a road.\n\nThat's Helada. She used to fit inside my shirt. Sit where you like, but not there, that's hers.\n\n"
                     "I'll show you something, and then you can decide. You don't have to do it today. You don't have to do it at all.",
     "next_quest_id": "pr_look_down", "turn_in_npc_id": "atlas", "reward_exp": 0, "reward_gold": 15000},
    {"quest_id": "pr_look_down", "title": "Look Down", "giver_npc_id": "atlas", "zone": CAVE, "level_min": 60, "level_max": 60,
     "description": "Everybody looks up for it. I did, for a long time.\n\nWalk round the cave for me. Go to the far corner first, where the ring is. Then stand by the fire until your hands are warm. Then go to the edge of the pool, "
                    "on the far side, and look down. Do it in that order, because that's the order it happened to me, and I've never found a better one.\n\nCome back when you've seen it. You'll know what I mean by it.",
     "objectives": [{"type": "steps", "zone": CAVE, "label": "Look in the far corner, warm your hands at the fire, and look into the pool from its north side", "spots": [
         {"x": 24, "y": 25, "text": "There's an iron ring on a post here, and whoever put it up was four times as tall as you are. The chain's broken. There are bottles along the foot of the wall, hundreds of them, small ones, all the same, the kind you drink when you're hurt. They're empty. Somebody's stood them up in rows. Low down, about as high as you could reach if you were lying on the floor, there's a scratch in the ice for every day, and they go on past four hundred. By the last of them there's another set, and those are tiny, and they're in fours.", "r": 5},
         {"x": 85, "y": 62, "text": "It's a small fire, and it's been looked after. There's a gray sleeve next to it, off a man's shirt, and it's been folded up small and put where it'll keep warm. It's the right size for a kitten. There's white fur on it. Behind you, something that's bigger than your horse breathes out. Your hands are warm sooner than you'd expect.", "r": 5},
         {"x": 57, "y": 29, "text": "You look down. The ice is as clear as glass, and there are stars in it, thousands of them, and they aren't the ones that hang over Winterspring. Some of them are joined up. One shape's brighter than the rest, and you know it, the way that you know your own handwriting. The stars at its edge haven't been lit yet. You think that they're waiting for you.", "r": 5}],
         "wrong": "Atlas said to start in the far corner, and then the fire, and then the pool."}],
     "accept_text": "The corner, then the fire, then the pool. Take your time over the fire.",
     "turn_in_text": "You saw it.\n\nThat's everything that you've been, and there's more dark in it than light, and that's good. It means there's room.\n\n"
                     "Somebody offered to take it all off me once, every day of it. I'd have woken up at the beginning, and I wouldn't have known. She wouldn't have been there. I wasn't nice about it.\n\n"
                     "This isn't that. You go back to the beginning, and you know that you've been. You'll be as weak as you were on your first day, and your hands will remember more than you do. You keep your gold and your friends and everything that you've made. "
                     "What you've been wearing goes in my chest, and it'll come to you when you're strong enough to lift it. And some of the dark gets lit, and it doesn't go out again.\n\n"
                     "The further you've gone in the world, the further down you'll be able to see. I can't do anything about that. I've asked it.\n\n"
                     "Come and talk to me whenever you want to begin again. If your friends want to, bring them. She likes company, whatever she tells you.",
     "next_quest_id": None, "turn_in_npc_id": "atlas", "reward_exp": 0, "reward_gold": 25000},
]


def pictures():
    """Stand-ins until Kyle's sheet: a man with his hair gone silver, and the sabre cat gone white."""
    import numpy as np
    from PIL import Image
    out = ROOT / "assets" / "npcs" / "unique"
    out.mkdir(parents=True, exist_ok=True)
    a, h = out / "atlas.png", out / "helada.png"
    if not a.exists():
        im = np.asarray(Image.open(ROOT / "assets/npcs/human/male/male_p1/down.png").convert("RGBA"), float).copy()
        rows = np.nonzero(im[..., 3].max(1) > 20)[0]
        top, bot = rows[0], rows[-1]
        k = int(top + (bot - top) * 0.15)
        head = im[:k]
        r, g, b = head[..., 0], head[..., 1], head[..., 2]
        hair = (r - b > 40) & (r > 90) & (np.arange(k)[:, None] < top + (bot - top) * 0.075) | (r - b > 95)
        lum = head[..., :3].mean(-1)
        for c, m in enumerate((1.12, 1.16, 1.24)):
            head[..., c] = np.where(hair, np.clip(lum * m + 38, 0, 255), head[..., c])
        body = im[k:]
        lum = body[..., :3].mean(-1, keepdims=True)
        body[..., :3] = np.clip((body[..., :3] * 0.45 + lum * 0.55) * np.array([0.86, 0.98, 1.22]), 0, 255)
        Image.fromarray(im.astype("uint8")).save(a)
    if not h.exists():
        im = np.asarray(Image.open(ROOT / "assets/creatures/saber_cat.png").convert("RGBA"), float).copy()
        lum = im[..., :3].mean(-1, keepdims=True) / 255
        im[..., :3] = np.clip((lum ** 0.62) * np.array([214, 232, 255]), 0, 255)
        Image.fromarray(im.astype("uint8")).save(h)


def main():
    p = ROOT / "data" / "npcs" / "ambient_npcs.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    ids = {n["npc_id"] for n in NPCS}
    d["npcs"] = [n for n in d["npcs"] if n["npc_id"] not in ids] + NPCS
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    (ROOT / "data" / "quests" / "prestige.json").write_text(json.dumps({"_notes": "Written by tools/build_prestige_content.py. A prestige never resets these.", "quests": QUESTS}, indent=1, ensure_ascii=False), encoding="utf-8")
    p = ROOT / "data" / "quests" / "mail_starters.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["starters"] = [s for s in d["starters"] if s["id"] != LETTER["id"]] + [LETTER]
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    pictures()
    print("Atlas is home.")


if __name__ == "__main__":
    main()
