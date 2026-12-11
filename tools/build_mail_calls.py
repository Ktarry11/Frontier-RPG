#!/usr/bin/env python3
"""Four letters that tell a player a zone exists: the Underdark, the World Tree, the Abyssal Sands, the Tempest Isle.

    PYTHONPATH=. python3 tools/build_mail_calls.py

Kyle, 11 Dec 2026: "I want more call to action style quests. Like in the mail. One for the under dark, one for the
world tree, one for Tempest Isle, and one for under the abyss sands. So players know of these zones."

The shape is Pearlwatch's (data/quests/mail_starters.json "pearlwatch_invite"): a letter arrives a level or two
before the zone, carrying an item that starts a quest; the quest is to take the letter to the person who wrote it,
and the letter says how to get there. Each is written by the first person you'd meet on arrival, in their voice,
and handed back to them. Rewards sit at the zone's own opening quest.

Writes data/quests/mail_calls.json and merges four rows into data/quests/mail_starters.json by id.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CALLS = [
    dict(id="underdark_invite", quest_id="mc_the_lights_below", level=31, zone="the_crystalline_underdark",
         npc="ud_dawn_watch", sender="Watcher Kaelen Mornstride", exp=2470, gold=9900,
         item=("mcq_mornstride_letter", "Mornstride's Letter",
               "A letter on cave-damp paper, sealed with a smear of glowing lichen. It's from a watcher at the "
               "bottom of the world."),
         subject="There's a sky under the mountains",
         title="The Lights Below",
         body="You don't know me, but the Dawn Watch hears the names of everyone who's still alive past thirty, "
              "and yours came up. Under the Alterac foothills there's a cavern so big it has weather, and the "
              "crystals in its ceiling light it like a dawn that never finishes. I've stood watch at the top of "
              "it for three years, and I still stop every morning to look. The way down is the Frostward Descent, "
              "a long cold stair that starts in the hills of Eastern Hillsbrad. Bring this letter to the Dawn "
              "Watch on the shelf at the bottom, and I'll tell you what's living down here now.",
         accept="The stair's cold and longer than you'll believe, so pack something warm before you start down.",
         turn_in="You stopped at the edge, didn't you? Everyone does, and I've never once blamed them for it. "
                 "That's the Crystalline Underdark, and it's bigger than any map we've managed to draw. Catch your "
                 "breath, because there's plenty down here that won't wait for you to finish looking."),
    dict(id="worldtree_invite", quest_id="mc_a_tree_with_a_coast", level=41, zone="rootwater_isle",
         npc="rw_dockhand", sender="Fizzle Brasswinch", exp=3080, gold=12300,
         item=("mcq_brasswinch_letter", "Brasswinch's Letter",
               "A goblin's letter on oily paper, with a sketch of a lift-cage in the margin. It smells of sap and "
               "machine oil."),
         subject="Biggest tree you'll ever climb (lifts extra)",
         title="A Tree With a Coast",
         body="Name's Fizzle Brasswinch, and I build lifts, which is how I know there's a tree off the "
              "Stranglethorn coast so big it's got its own islands round the roots. The trolls call it the World "
              "Tree, and nobody's found the top of it yet, though I've built my way up a good bit of it. There's "
              "work up there for somebody who can handle trouble, because the Bloodsail have started treating my "
              "lifts like a free ride. Take the boat out from Grom'gol, or the long row from Zoram Strand if "
              "you're on that side. Ask for me at the winch on Rootwater Isle, and bring this so I know you're "
              "not Bloodsail.",
         accept="Grik'zul runs the boat out of Grom'gol, and he'll take a goblin's letter as fare if you smile.",
         turn_in="You made it, and with all your fingers, which puts you ahead of the last three. That trunk "
                 "you're looking at goes up past the clouds, and every bough of it has somebody living on it. "
                 "Rootwater's the bottom step, so get your bearings here before you try the Root Stair."),
    dict(id="abyssal_invite", quest_id="mc_seven_months_standing", level=43, zone="the_abyssal_sands",
         npc="ab_surveyor", sender="Chief Surveyor Peska Vane", exp=3160, gold=12600,
         item=("mcq_vane_letter", "Vane's Survey Letter",
               "A surveyor's letter with a grid ruled across the back and a hole marked in red ink. The sand in "
               "the fold isn't from Tanaris."),
         subject="The desert south of Tanaris is falling in",
         title="Seven Months Standing",
         body="I'm the Chief Surveyor at Fourth Peg, which is a camp on a desert that keeps falling into holes "
              "nobody can find the bottom of. Three pegs went down before this one, and this one's stood for "
              "seven months, which out here counts as a city. Under the Abyssal Sands there's another country "
              "entirely, cut through with sinks and tunnels, and something's still moving down there. I need "
              "people who can fight to go where my rods can't. Take the one way south out of Northern Tanaris "
              "and follow the pegs to the northeast flat.",
         accept="It's the western pass out of Northern Tanaris, and if the ground sounds hollow, walk on the "
                "pegs.",
         turn_in="Good, you found the pegs, and they're still standing, which is better news than you know. "
                 "Every one of those holes out there goes down into the Dry Deep, and I've got a map of it "
                 "that's mostly question marks. Get some water in you first, and then I'll show you where the "
                 "ground's moving."),
    dict(id="tempest_invite", quest_id="mc_the_boat_from_saltspur", level=51, zone="tempest_shallows",
         npc="ts_landing_bosun", sender="Bosun Grekka Sparfall", exp=3800, gold=15000,
         item=("mcq_sparfall_letter", "Sparfall's Letter",
               "A bosun's letter, stained with salt and something that might be ash, ordering a passage "
               "east."),
         subject="Passage to the Tempest Isle",
         title="The Boat From Saltspur",
         body="I run the jetty at Ashclaim Landing on the Tempest Isle, and I'm short of people who can hold a "
              "weapon and a rope at the same time. The isle's off the Arathi coast where the storms never quite "
              "stop, and the Ashclaim have been dug in on it longer than anybody's records go. There's a war in "
              "the ash further in, and the dead in the shallows don't stay down. Ride to Saltspur Landing on the "
              "east coast of Arathi and give this letter to Bosun Tidewright. He'll put you on the next boat "
              "over, and I'll be waiting at the end of the jetty.",
         accept="Saltspur's on the east coast of Arathi, and Tidewright's boat leaves when it's full, not "
                "before.",
         turn_in="Mind the planks, some of them are loose and I've told everyone twice. Welcome to Ashclaim "
                 "Landing, which is the only bit of the Tempest Isle that's safe, and only on a good day. You "
                 "came at the right time, because I've got more work than hands."),
]


def main():
    qp = ROOT / "data/quests/mail_calls.json"
    quests = []
    for c in CALLS:
        iid, iname, _desc = c["item"]
        quests.append({
            "quest_id": c["quest_id"], "title": c["title"], "giver_npc_id": f"item:{iid}", "zone": c["zone"],
            "level_min": c["level"], "level_max": c["level"] + 4, "description": c["body"],
            "objectives": [{"type": "deliver", "target": iid, "count": 1,
                            "label": f"{iname} handed back to {c['sender']}"}],
            "accept_text": c["accept"], "turn_in_text": c["turn_in"], "next_quest_id": None,
            "turn_in_npc_id": c["npc"], "reward_exp": c["exp"], "reward_gold": c["gold"]})
    qp.write_text(json.dumps({"_doc": "Mail call-to-action quests (tools/build_mail_calls.py).", "quests": quests},
                             indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    mp = ROOT / "data/quests/mail_starters.json"
    m = json.loads(mp.read_text(encoding="utf-8"))
    rows = {r["id"]: r for r in m["starters"]}
    for c in CALLS:
        iid, iname, idesc = c["item"]
        rows[c["id"]] = {"id": c["id"], "quest_id": c["quest_id"], "trigger": {"level": c["level"]},
                         "sender": c["sender"], "subject": c["subject"], "body": c["body"],
                         "item": {"id": iid, "name": iname, "description": idesc, "icon": "qi_letter"},
                         "delay_hours": 0}
    m["starters"] = list(rows.values())
    mp.write_text(json.dumps(m, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(CALLS)} mail calls written; {len(m['starters'])} letters in the table")


if __name__ == "__main__":
    main()
