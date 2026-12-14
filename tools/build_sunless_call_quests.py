#!/usr/bin/env python3
"""The Sunless Call's unlock chain: seven quests from Cinderwharf that get a boat out to the vortex. Idempotent.

    PYTHONPATH=. python3 tools/build_sunless_call_quests.py

Kyle, 20 Nov 2026: the Tempest raid's chain is "a chain that sends you all over the world before the sea gives the raid
up" (claude/raid_tier1_design.md). The last quest, sun_the_drowned_call, is the raid's unlock_quest in
data/raids/raids.json: handing it in opens the Sunless Call to that character (world/raid.py).

THE CHAIN, all level 60:
  1 sun_the_sea_that_sings       a letter from Thane Durgan Ashhold of Cinderwharf, posted at level 60: no boat that
                                 goes past the north tip comes back with its crew
  2 sun_conches_on_the_coast     Coast-Surveyor Mizzi Dredgeline, on the Ashen Reach's Scoured Coast: the Stormscale
                                 raiders carry carved conches, and every one has a black pearl in its throat
  3 sun_where_the_pearls_go      Dockmaster Pazzik of Pearlwatch, under the Booty Bay sea: the pearls are the Brine
                                 Court's, and its tidecallers in the Brine Marches have been sending them north
  4 sun_the_name_in_the_deep     the Keeper of the Sealed Door, in Lastglow on the Glow Plains: the drowned in the
                                 Lantern Trench have all turned to face north, and the Oaren hear the name being called
  5 sun_the_old_courts_rite      the Keeper again: the naga learned the rite from Zin-Azshari's court, and Tidelord
                                 Vashj'ren keeps it in the Drowned Palace, in East Azshara
  6 sun_a_ward_against_the_song  Keeper Morn Ashhold, back in Cinderwharf (open once the conches are in): stones out of
                                 the Stormbay sirens' throats, in Central Azshara, for a ward the Chorus can't sing
                                 through
  7 sun_the_drowned_call         the Thane, once both 5 and 6 are done (the Linken's Sword gate the rules ask for): a
                                 boat, a crew with the ward on them, and you on the north jetty when it comes

So the chain goes from Tempest Isle to the bottom of the sea twice and to Azshara twice, and comes home. The Oaren are the
only ones who know the name the naga are calling, and they don't know what it belongs to. Nobody in the chain does.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT = ROOT / "data/quests/sunless_call.json"
DROPS = ROOT / "data/creatures/quest_drops.json"
ICONS = ROOT / "data/items/quest_item_icons.json"
MAIL = ROOT / "data/quests/mail_starters.json"

CW, AR, PW, LG = "cinderwharf", "the_ashen_reach", "pearlwatch", "lastglow"
THANE, MORN, MIZZI, PAZZIK, KEEPER = ("cw_thane_ashhold", "cw_shrine_keeper", "ar_coast_surveyor", "pw_dockmaster",
                                      "lg_door_keeper")
XP, GOLD = 5800, 24000

#: the quest items: id -> (name, description, icon, dropped by, chance)
ITEMS = {
    "sun_calling_conch": ("Stormscale Calling Conch", "A conch carved with naga script all the way round its spiral. "
                          "There's a black pearl set deep in its throat, and it hums when you hold it to the north.",
                          "qi_horn", "Stormscale Naga Raider", 0.75),
    "sun_black_call_pearl": ("Black Call-Pearl", "A black pearl from the Brine Court's beds, drilled through and "
                             "strung for carrying. It's cold, and it stays cold in your hand.", "cb_pearl",
                             "Brine Court Tidecaller", 0.75),
    "sun_rite_of_the_calling_tide": ("Rite of the Calling Tide", "Three tablets of black coral, cut with the old "
                                     "court script of Zin-Azshari and bound in gold wire. The last tablet is newer "
                                     "than the other two.", "qi_tablet", "Tidelord Vashj'ren", 1.0),
    "sun_siren_voicestone": ("Siren's Voice-Stone", "A smooth stone from a siren's throat, the size of a thumb. It's "
                             "silent now, and you can feel that it wasn't.", "cb_songstone", "Stormbay Siren", 0.6),
}
LETTER = ("sun_ashhold_letter", "Thane Ashhold's Letter",
          "A letter sealed in black wax with the anvil of Khaz Varun. The hand is careful and square, like someone "
          "who learned to write on stone.", "qi_letter")


def kill(target, n, zone):
    return dict(type="kill", target=target, count=n, zone=zone)


def fetch(item, n):
    return dict(type="fetch", target=item, count=n)


def boss(target, zone):
    return dict(type="kill_boss", target=target, count=1, zone=zone)


def explore(zone, x, y, radius, label):
    return dict(type="explore", target=zone, target_x=x, target_y=y, radius=radius, label=label)


def Q(qid, title, giver, zone, desc, objs, accept, done, nxt=None, gold=GOLD, **extra):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             reward_exp=XP, reward_gold=gold)
    q.update(extra)
    return q


def quests():
    A = []
    A.append(Q(
        "sun_the_sea_that_sings", "The Sea That Sings", "item:" + LETTER[0], CW,
        "Thane Durgan Ashhold of Khaz Varun has written to you from Cinderwharf, on Tempest Isle. Cinderwharf's boats "
        "won't go past the north tip of the island any more, and the Thane says the two that tried came back "
        "without anyone aboard. He'd like to talk to you in the Hold, and he's asked you to bring the letter.",
        [dict(type="deliver", target=LETTER[0], count=1,
              label="Thane Ashhold's Letter handed to Thane Durgan Ashhold")],
        "Bring the letter to the Hold in Cinderwharf. He'll want to see that it was you who came.",
        "You came. Good. Sit, if you like. I don't, much, these days.\n\nCinderwharf lives off the sea, and the sea "
        "north of the island has started singing. That's what my sailors call it. Two barges went round the north tip "
        "this month. The first came back on the tide with the sails up and nobody on her. The second came back with "
        "one deckhand tied to the mast, and he'd tied himself there. He said the water was singing, and everyone else "
        "on board climbed over the rail to get closer to it.\n\nThere's a hole in the sea out there now, turning. I've "
        "looked at it through the glass from the end of the Wharf. Somebody's doing that, and I'd like to know who before it "
        "starts singing at my harbour.",
        nxt="sun_conches_on_the_coast", gold=GOLD // 2, turn_in_npc_id=THANE))
    A.append(Q(
        "sun_conches_on_the_coast", "Conches on the Coast", MIZZI, AR,
        "Coast-Surveyor Mizzi Dredgeline has charted every rock on the Ashen Reach's west shore, and she's the one who "
        "noticed the Stormscale raiders on the Scoured Coast have stopped raiding. They stand at the waterline at "
        "dusk and blow on carved conches, all of them facing north. Mizzi thinks the conches are the reason the sea's "
        "singing, and she'd like a few to take apart.",
        [fetch("sun_calling_conch", 6)],
        "Six of the conches. The Stormscale are all along the Scoured Coast, up the coast road north-west of the Works, and every raider "
        "I've seen this month has one on a cord round its neck.\n\nThey used to come ashore for copper and anything "
        "else that wasn't nailed down. Now they don't take a thing. They just stand there blowing on those shells "
        "till it's dark, and the sea answers them. I've lost two boats on this coast and I've never once heard the "
        "sea answer anyone.",
        "Look at this. I cracked one open while you were standing there, sorry. There's a pearl in every throat, "
        "black as tar, and the script's cut round the spiral so the note goes through it.\n\nThis isn't Stormscale "
        "work, though. They can't cut pearl like this, and there aren't black pearls anywhere in these waters. "
        "Somebody's making these and handing them out. The divers at Pearlwatch read pearls the way I read rock. "
        "Take one to Dockmaster Pazzik. Pazzik will know whose beds it came from, as long as you don't get the "
        "Dockmaster started on the pilings.",
        nxt="sun_where_the_pearls_go"))
    A.append(Q(
        "sun_where_the_pearls_go", "Where the Pearls Go", PAZZIK, PW,
        "Dockmaster Pazzik knew the pearl in the conch the moment it came out of your pack. It's a black pearl from the Brine "
        "Court's beds, under the sea south of Booty Bay, and the Court doesn't trade them. For a month the Pearlwatch "
        "divers have watched the Court's tidecallers carry strings of them up out of the beds, heading north.",
        [fetch("sun_black_call_pearl", 5)],
        "The tidecallers are in the Brine Marches, at the foot of the Reef Wall, round the barracks and along the "
        "Crowned Way. Every one of them's carrying a string of those pearls now, drilled through, ready to go. Bring me "
        "five.\n\nThe Brine Court's never sold us one black pearl in three years. Not one. I offered their envoy "
        "a whole crate of brass fittings once and he looked at me like I'd tried to buy his mother. So if they're "
        "giving them away, it's to somebody they want something from a lot more than brass.",
        "Five. And look, every one's drilled the same, and every one's got the same little mark scratched next to "
        "the hole. It's not a Court mark. Danilo reads every pearl that comes up, and he says it's not a mark he's ever seen.\n\n"
        "I'll tell you who'd know, and I'll tell you I don't like saying it. The Oaren at Lastglow, out on the "
        "Glow Plains. They've been listening to the deep longer than anybody's been diving it. Go "
        "and ask the Keeper of the Sealed Door. Lastglow's up the Shelf Stair, off the plains, and you get to the "
        "plains off the Lightless Shelf at the edge of the Coral Gardens. Don't stop in the dark on the way.",
        nxt="sun_the_name_in_the_deep"))
    A.append(Q(
        "sun_the_name_in_the_deep", "The Name in the Deep", KEEPER, LG,
        "The Keeper of the Sealed Door, through Listener Vex, in a slow and careful light: the pearls were heard down "
        "here long before you brought them. For a month something has been calling through the deep water, slow and "
        "far away, and every drowned thing in the Lantern Trench has turned to face north. The Keeper wants them put "
        "down before they walk out of the trench toward it, and wants to listen to the water while they're quiet.",
        [kill("Drowned Thrall", 10, "the_lantern_trench")],
        "Ten of the drowned, down in the Lantern Trench below the plains. Put them down, and my light will listen while it's quiet.\n\n"
        "They don't hunt any more. They stand in the dark with their faces turned the same way, and they lean, as "
        "if the water were running north and they were waiting for it to carry them. My light's been dim for a long "
        "time, but it isn't so dim that I can't see which way everything is leaning.",
        "Quiet, now, and I listened.\n\nThere's a name in the water. The ones you call naga are singing it, over and "
        "over, the way you'd sing to wake someone. My light doesn't know who it belongs to. I can tell you what it "
        "sounds like in your words. It sounds like Tethys.\n\nI can tell you one other thing, and I'd like you to "
        "hear it. Whatever's at the other end of that name is very deep and very heavy, and it isn't theirs. They're "
        "singing it the way a child sings a word it heard once and didn't understand.",
        nxt="sun_the_old_courts_rite"))
    A.append(Q(
        "sun_the_old_courts_rite", "The Old Court's Rite", KEEPER, LG,
        "The naga learned the song from somewhere, and the Keeper of the Sealed Door knows where. Long ago, before the "
        "sea took it, the naga's old court sang to the deep from a palace on the shore, and the Oaren heard it then "
        "too. That palace has risen again in Azshara as Zin-Azshari, and its Tidelord still keeps the court's rite.",
        [boss("Tidelord Vashj'ren", "the_drowned_palace"), fetch("sun_rite_of_the_calling_tide", 1)],
        "The palace your people call the Drowned Palace, in the east of Azshara. Tidelord Vashj'ren sits on the "
        "coral throne inside it, and the rite goes where he goes.\n\nBring it to me. I can't read their script, but "
        "my light can read what's been sung over a thing, and the rite's been sung over a great deal. If I know "
        "what they think they're calling, I can tell you what they've got wrong. And they've got something wrong. "
        "Nothing sounds that frightened when it's right.",
        "Three tablets, and the third one's new. Somebody's added to the rite, and not long ago.\n\nThe old court "
        "called the deep for a god, and they gave the god a shape so they'd know it when it came. Four arms. A "
        "crown. A tail like their own. That's what the new tablet's for. They're trying to pour whatever answers "
        "into that shape, like water into a mould.\n\nIt won't fit. I can hear that much in the stone. Something "
        "that heavy doesn't take a shape it didn't choose. When it comes up through their vortex, it'll come up "
        "fighting the mould the whole way, and I don't want to think about what it'll be like when it's done. Go "
        "back to your Thane. Tell him it's not a god, and tell him it's coming either way.",
        requires_quests=["sun_the_name_in_the_deep"]))
    A.append(Q(
        "sun_a_ward_against_the_song", "A Ward Against the Song", MORN, CW,
        "Keeper Morn Ashhold keeps a flame on the Shrine Terrace for every Dark Iron still lost under Khaz Varun, and "
        "has lit two more for the barges' crews. A boat could get to the vortex if its crew couldn't hear what the sea "
        "was singing, and the Keeper knows how to make a ward that would stop it. It needs something the song can't "
        "get through, and the only thing the Keeper trusts for that is a singer's own voice, taken out.",
        [fetch("sun_siren_voicestone", 6)],
        "The Stormbay sirens, in Central Azshara. They're in the Bay of Storms and round Hetaera's Clutch. A siren sings through a stone in her throat, the size of your thumb, and when she dies the "
        "stone keeps the last note in it and goes quiet.\n\nBring me six. I'll set them in iron and hang one round "
        "the neck of every sailor who goes. A note can't get through a stone that's already holding its own, the "
        "same way you can't fill a cup that's full. My grandmother taught me that, and she learned it the hard way.",
        "Six, and every one of them still warm. I'll start setting them tonight.\n\nI've made wards before, for the "
        "deep halls under the city, but never one meant to keep a song out. It'll hold. I made sure of it, because "
        "I'll be the one lighting the flames if it doesn't. Go and tell the Thane. He's been waiting on me and he's "
        "not good at it.",
        requires_quests=["sun_conches_on_the_coast"]))
    A.append(Q(
        "sun_the_drowned_call", "The Drowned Call", THANE, CW,
        "With the Oaren's warning and Keeper Morn's wards, the Thane can send a boat out to the vortex with a crew "
        "who won't hear the Chorus calling them over the rail. Harbourmaster Skezz has found him a boat and six "
        "sailors willing to go. What he needs now is someone on the north jetty when it comes for them.",
        [explore(AR, 78, 10, 3, "Wait at the end of the north jetty for the boat")],
        "There's a new jetty off the north tip of the island, at the end of the coast road past the Scoured Coast. Skezz had it put in so the "
        "boat wouldn't have to come round the island to fetch you. Go and stand at the end of it, and the boat will "
        "come in for you. Then come back and tell me she came.\n\nI'll be honest with you, because I owe you that. "
        "I don't know what's out there. The Oaren don't know what it is, and the naga don't know what it is either, "
        "they only think they do. What I know is my sailors climbed over the rail for it. Don't you climb over the "
        "rail.",
        "She came in, then, and the crew all had their stones on. Good.\n\nShe's yours whenever you want her. Skezz "
        "says the boat will take you and whoever you bring, and her crew will wait off the vortex as long as "
        "you're down there, because I told them to. If you come back, I'll light a flame for every barge crew we lost, and I'd like "
        "you to be there when I do.",
        gold=GOLD * 3 // 2, requires_quests=["sun_the_old_courts_rite", "sun_a_ward_against_the_song"]))
    return A


def mail_row():
    lid, name, desc, icon = LETTER
    return {
        "id": "sunless_call_invite", "quest_id": "sun_the_sea_that_sings", "trigger": {"level": 60},
        "sender": "Thane Durgan Ashhold", "subject": "The sea north of Tempest Isle",
        "body": "I'm writing to you because the people who could help me are already busy and the ones who aren't "
                "can't. Two of Cinderwharf's barges went round the north tip of the island this month, and neither "
                "came home with its crew. My sailors say the sea out there has started to sing. I've seen it through "
                "the glass, and there's something turning in the water that wasn't there before. Come to my hall in "
                "Cinderwharf and bring this letter with you. I'll tell you the rest when you're here, because I'd "
                "rather not put it on paper that might be read.",
        "item": {"id": lid, "name": name, "description": desc, "icon": icon}, "delay_hours": 0}


def build():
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
    mail["starters"] = [r for r in mail["starters"] if r.get("id") != "sunless_call_invite"] + [mail_row()]
    MAIL.write_text(json.dumps(mail, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Sunless Call chain: {len(quests())} quests written")


if __name__ == "__main__":
    build()
