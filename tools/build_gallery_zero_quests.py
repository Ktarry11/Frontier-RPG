#!/usr/bin/env python3
"""Gallery Zero's unlock chain: six quests from Kael's Bastion that lift the Breach Seal. Idempotent.

    PYTHONPATH=. python3 tools/build_gallery_zero_quests.py

Kyle, 20 Nov 2026: "The raids should take effort to unlock", and the Underdark raid's chain runs "through the
Crystalline Underdark and Kael's Bastion" (claude/raid_tier1_design.md). The last quest, gz_the_breach_seal, is the
raid's unlock_quest in data/raids/raids.json: finishing it opens Gallery Zero to that character (world/raid.py).

THE CHAIN, all level 60, all from the Codex who sealed the shaft:
  1 gz_word_from_the_bastion   a letter from Codex-Master Ilarien Duskwaking, posted at level 60
  2 gz_what_climbed_out        Hall-Sentinel Durannis: the diggers who came up before the seal, out in the Underdark,
                               and the brass tags they still wear
  3 gz_the_watchers_way        Magister Saeltheris: links of the Watchers' own seal off the Fallen Watchers, in the
                               Rift under Darkwhisper Gorge
  4 gz_the_chain_that_held     Saeltheris: the Bound Watcher, and a length of the chain she held the gorge's seal with
  5 gz_glass_that_remembers    Naturalist Orienne: ward crystal off Mazthoril's crystal guardians, to carry the pattern
  6 gz_the_breach_seal         Ilarien: the ward set over the shaft, and the old seal lifted

So the chain crosses the world twice (the Underdark, then both of Winterspring's dungeons) before the way down opens,
and it uses the Bastion's own people from the 33-40 quests (tools/build_underdark_quests.py), who remember you.

The Hollowed Diggers are the raid's own trash (quest-only, data/creatures/creatures.json): they walk the Underdark
only while a character still wants their tags, so the first time anyone meets Gallery Zero's crew is out in the open.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT = ROOT / "data/quests/gallery_zero.json"
DROPS = ROOT / "data/creatures/quest_drops.json"
ICONS = ROOT / "data/items/quest_item_icons.json"
MAIL = ROOT / "data/quests/mail_starters.json"
ENCOUNTERS = ROOT / "data/creatures/encounters.json"

KB, UD = "kaels_bastion", "the_crystalline_underdark"
RIFT, MAZ = "darkwhisper_gorge:_the_rift", "mazthoril"
ILAR, DURA, SAEL, ORIE = "kb_codex_master", "kb_hall_sentinel", "kb_magister", "kb_naturalist"
XP, GOLD = 5800, 24000

#: the quest items: id -> (name, description, icon, dropped by, chance)
ITEMS = {
    "gz_dig_tag": ("Dig Tag", "A small brass tag stamped with a shift number from Dig Site Zero. It's warm, and it "
                   "shouldn't be.", "qi_dog_tag", "Hollowed Digger", 1.0),
    "gz_watcher_seal_link": ("Watcher Seal-Link", "A heavy link of the Watchers' seal, scored with the knotwork "
                             "they bound it with. It still pulls a little toward the rift.", "qi_ward_seal",
                             "Fallen Watcher", 0.6),
    "gz_bound_watcher_chain": ("The Bound Watcher's Chain", "A length of the chain that held the gorge's seal for "
                               "ten thousand years. It came away from her arm when she fell.", "qi_shackle",
                               "The Bound Watcher", 1.0),
    "gz_mazthoril_ward_crystal": ("Mazthoril Ward Crystal", "Blue crystal cut from a Mazthoril guardian. The flight "
                                  "grows it to hold a shape, and it holds whatever you teach it.", "qi_crystal",
                                  "Mazthoril Crystal Guardian", 0.5),
}
LETTER = ("gz_duskwaking_letter", "Duskwaking's Letter",
          "A letter on pressed frostpine paper, sealed in crimson wax with the Codex's mark. The paper's been "
          "rationed down to the last inch.", "qi_letter")


def kill(target, n, zone):
    return dict(type="kill", target=target, count=n, zone=zone)


def fetch(item, n):
    return dict(type="fetch", target=item, count=n)


def boss(target, zone):
    return dict(type="kill_boss", target=target, count=1, zone=zone)


def explore(zone, x, y, radius, label):
    return dict(type="explore", target=zone, target_x=x, target_y=y, radius=radius, label=label)


def Q(qid, title, giver, desc, objs, accept, done, nxt=None, gold=GOLD, **extra):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=KB, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             reward_exp=XP, reward_gold=gold)
    q.update(extra)
    return q


def quests():
    A = []
    A.append(Q(
        "gz_word_from_the_bastion", "Word From Under the Bastion", "item:" + LETTER[0],
        "The Crimson Codex keeps a line in its index for everyone who's grown strong enough to matter, and yours "
        "has been amended so often the Archive has started to complain about the ink. Codex-Master Ilarien "
        "Duskwaking has written to ask for you by name. Kael's Bastion is in the Crystalline Underdark, under "
        "the Alterac foothills, and the letter says only that it concerns a gallery the town doesn't talk about.",
        [dict(type="deliver", target=LETTER[0], count=1,
              label="Duskwaking's Letter handed to Codex-Master Ilarien Duskwaking")],
        "Bring the letter with you. She'll want to see that it reached the right hands.",
        "You came. I'd hoped you would, and I'd written two other letters in case you didn't.\n\nYou know the "
        "Bastion has four galleries, numbered, because we ran out of names in the first year and refused to "
        "invent more. There was a fifth. This cavern wasn't here three years ago, and we dug under Gallery One "
        "to find out what it was sitting on before it was here. We called it Gallery Zero because it went below everything else. Overseer Sannoreth took her crew "
        "down for the last shift eight months ago. They broke through the floor of the dig into a room somebody "
        "had built, and they stopped answering. I had the shaft sealed that night, and I stood and watched it done. I'd like you to help me open it.",
        nxt="gz_what_climbed_out", gold=GOLD // 2, turn_in_npc_id=ILAR))
    A.append(Q(
        "gz_what_climbed_out", "What Climbed Out", DURA,
        "Not everyone on the last shift stayed down. Before Codex-Master Duskwaking sealed the shaft, some of the "
        "crew climbed out on their own and walked into the Underdark without a word to anyone. Hall-Sentinel "
        "Durannis has been tracking them for eight months. They don't eat, they don't sleep, and the crystal "
        "growing out of them has never stopped growing.",
        [kill("Hollowed Digger", 5, UD), fetch("gz_dig_tag", 5)],
        "Five of them. They'll be out past the Bastion's light, digging at nothing in the open ground, and "
        "they'll stop digging when they see you.\n\nEvery digger on that shift wore a brass tag with their "
        "shift number on it, because the Codex counts everything, people included. Bring me five tags. I want "
        "to know which of them came up, and the Archivist wants to cross them off a list she hasn't been able "
        "to close.",
        "Five tags, and every number on them is from the last shift.\n\nI've stood in that Hall for three years "
        "and nothing this cavern did ever got to me. This did. I'll tell you what the Codex won't. Those were "
        "good people, and whatever walked out of that shaft wearing them wasn't. It knew the way "
        "up, though, and it remembered to go quietly. That's what keeps me awake. Go and see Magister Saeltheris. "
        "He drew the seal's pattern the night we set it, and he's been worrying at it ever since.",
        nxt="gz_the_watchers_way"))
    A.append(Q(
        "gz_the_watchers_way", "The Watchers' Way", SAEL,
        "The Breach Seal was raised in one night by every enchanter the Codex had, to a pattern Magister "
        "Saeltheris drew on the back of a supply list. He's the only one of them who still thinks it was well "
        "made. He also thinks it's failing. The ambient arcane "
        "under the Bastion has been pressing on it for eight months, and he wants to know how a seal can be "
        "built to last for ten thousand years instead of one.",
        [fetch("gz_watcher_seal_link", 6)],
        "The night elves' Watchers sealed something under Darkwhisper Gorge in Winterspring, and their seal held "
        "until a doom lord broke it. Their knotwork's still down there, in the links of the old seal. "
        "The Watchers who fell guarding it carry pieces of it into every fight.\n\nSix links, from the Rift at "
        "the bottom of the gorge. I need to see how they tied a ward that kept its shape after everyone who "
        "made it was gone, because ours won't, and I drew ours. We're cataloguers, not wardens. I'd simply "
        "prefer not to be a cataloguer who was wrong about a door.",
        "Look at this. Every knot's tied back through the one before it, so the seal pulls itself tight under "
        "pressure instead of tearing.\n\nWe built ours like a wall. They built theirs like a net. I could weep, "
        "honestly, and I'm not going to, because there's one more thing I need from that gorge.",
        nxt="gz_the_chain_that_held"))
    A.append(Q(
        "gz_the_chain_that_held", "The Chain That Held", SAEL,
        "A net needs something to hang from. The Watchers' seal hung from a single Watcher, sent into the Rift to "
        "hold it from the inside, and when it broke its chains fused into her arms. Saeltheris wants a length "
        "of that chain to anchor the Codex's new ward, because nothing else he knows of has held a seal that long.",
        [boss("The Bound Watcher", RIFT), fetch("gz_bound_watcher_chain", 1)],
        "The Watchers in Everlook will tell you she's been set free, and they're right, and she's still down "
        "there. Whatever's at the bottom of that Rift keeps raising her to fight for it.\n\nWhen she falls, the "
        "chain comes away from her arm. Bring it back here, and Enchanter Vaelios will tie our new ward to it. "
        "We'll treat it gently, and if the Watchers ever ask "
        "for it back, they can have it the day our seal doesn't need it.",
        "Ten thousand years on one Watcher's arm, and not a link out of true.\n\nThis is what our seal hangs from "
        "now. The rest of the net needs setting in something that'll hold a pattern while Vaelios ties it, and "
        "nothing down here will. Ask Orienne why. She's been waiting three years for someone to.",
        nxt="gz_glass_that_remembers"))
    A.append(Q(
        "gz_glass_that_remembers", "Glass That Remembers", ORIE,
        "Naturalist Orienne has spent three years being told the Underdark is scenery, and she's the only person "
        "in the Bastion who can explain why its crystal won't hold a ward. It grows, the way the fungus grows, "
        "back toward a shape of its own. The blue dragonflight grows crystal under Mazthoril that does the "
        "opposite, and the guardians in its halls are made of it.",
        [fetch("gz_mazthoril_ward_crystal", 5)],
        "Five pieces, cut from Mazthoril's crystal guardians. You'll find them in the ice halls on the first "
        "floor, guarding things the flight won't explain.\n\nThe flight teaches its crystal a shape and the "
        "crystal keeps it, the way a good student does. Ours is alive, or near enough that the difference is "
        "academic. Carve it into a pattern and it grows back into its own, slowly, the way a cut heals. I've "
        "written that up four times and the Codex filed it four times. Now they need it, and I'd like it noted "
        "that I'm not saying anything.",
        "Blue and cold, and when Vaelios tied the first knot into it, it held without a fight. He laughed out "
        "loud. I've never heard him do that.\n\nThat's the last piece. Go and tell the Codex-Master you're ready. She's in the Hall, pretending she hasn't been waiting "
        "for you since the day you left.",
        nxt="gz_the_breach_seal"))
    A.append(Q(
        "gz_the_breach_seal", "The Breach Seal", ILAR,
        "Codex-Master Ilarien Duskwaking ordered the Breach Seal raised, and she's the only one in the Bastion "
        "with the right to lift it. With the Watchers' chain to hang from and Mazthoril's crystal to hold the "
        "pattern, Vaelios can tie a new ward over the shaft that lets the Codex's chosen through and keeps "
        "everything else down. All it needs now is someone standing on the far side of it.",
        [explore(KB, 82, 70, 3, "Stand at the Breach Seal while the ward is tied")],
        "Go to the dig scaffold at the end of Gallery One and stand on the seal while Vaelios ties the new ward "
        "over it. It has to learn someone, and I'd like it to be you. Then come back and tell me it held, because "
        "I can't watch it being done twice.\n\nWhen it's finished, the ward will know you. It'll let you down the shaft, and it'll let anyone you bring "
        "with you, and it'll close behind you. I can't tell you what's waiting below the Cave-In. Sannoreth's "
        "last report stopped halfway through a sentence about a door.",
        "It held, then. It's open to you now.\n\nI've written your name above the shaft, in the index and on the scaffold, which "
        "is two more places than the Codex has ever written anyone's. If you find Sannoreth, she was my "
        "friend before she was my overseer. Bring back what you can of her, and of the others. I don't need to "
        "know everything that's down there. I just need to stop counting the days since anyone came up.",
        gold=GOLD * 3 // 2, requires_quests=["gz_glass_that_remembers"]))
    return A


def mail_row():
    lid, name, desc, icon = LETTER
    return {
        "id": "gallery_zero_invite", "quest_id": "gz_word_from_the_bastion", "trigger": {"level": 60},
        "sender": "Codex-Master Ilarien Duskwaking", "subject": "A gallery the Bastion doesn't talk about",
        "body": "The Codex keeps a line in its index for everyone who has grown strong enough to matter. Yours has "
                "been amended more often than anyone's, and the Archive has started to complain about the ink. I'm "
                "writing because I need someone the Codex has never sent, and who doesn't owe us anything. Eight "
                "months ago one of our digs under Kael's Bastion broke into something older than the Underdark, and "
                "the crew didn't come back up. I had it sealed. Come to the Bastion and bring this letter, so I "
                "know it reached the right hands. I'll tell you the rest in person, because the rest isn't the kind "
                "of thing I'll put on paper we're rationing.",
        "item": {"id": lid, "name": name, "description": desc, "icon": icon}, "delay_hours": 0}


def build():
    # the letter's name, beside the quests, so the objective line reads "Deliver Duskwaking's Letter"
    # (ui/screens/quest_dialog_screen._quest_item_name reads any item_id and name pair in a quest file)
    doc = {"quests": quests(), "items": [{"item_id": LETTER[0], "name": LETTER[1]}]}
    OUT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    drops = json.loads(DROPS.read_text(encoding="utf-8"))
    for iid, (name, desc, _icon, creature, chance) in ITEMS.items():
        rows = [r for r in drops["drops"].get(creature, []) if r.get("item_id") != iid]
        rows.append({"item_id": iid, "name": name, "category": "quest", "description": desc, "chance": chance})
        drops["drops"][creature] = rows
    DROPS.write_text(json.dumps(drops, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    icons = json.loads(ICONS.read_text(encoding="utf-8"))
    icons["icons"].update({iid: v[2] for iid, v in ITEMS.items()})
    icons["icons"][LETTER[0]] = LETTER[3]
    icons["icons"] = dict(sorted(icons["icons"].items()))
    ICONS.write_text(json.dumps(icons, indent=1, ensure_ascii=False), encoding="utf-8")     # its own layout
    mail = json.loads(MAIL.read_text(encoding="utf-8"))
    mail["starters"] = [r for r in mail["starters"] if r.get("id") != "gallery_zero_invite"] + [mail_row()]
    MAIL.write_text(json.dumps(mail, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # the diggers walk the Underdark's open ground, but only while a quest wants their tags (quest_only)
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    oz = enc["zones"]["The Crystalline Underdark"]["open_zone"]["creatures"]
    oz["Hollowed Digger"] = 3
    ENCOUNTERS.write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Gallery Zero chain: {len(quests())} quests written")


if __name__ == "__main__":
    build()
