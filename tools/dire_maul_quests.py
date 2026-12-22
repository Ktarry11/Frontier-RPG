"""
Dire Maul's quests (58-60): the gate, the three wings and the evening under the city (docs/dire_maul_brief.md). Read by
tools/build_dire_maul_quests.py.

Feralas ended on "everybody's digging": the naga and the Gordunni were both after the way into Eldre'Thalas. These pick
that up with the way open. Most are given in Camp Mojache and Feathermoon Stronghold, a good few by people who've stood
in those towns since they were built without a job to give. Two people stand in the Broken Court and one in the library.

THE CLOCK. dm_the_stopped_clock opens the great stair (world/zone_gates.PORTAL_NEEDS_QUEST): the last boss of each wing
carries one of its hands and always drops it. Nothing in here changes the city; every run finds the same evening.
"""
from tools.build_durotar_quests import kill, fetch
from tools.shattered_reaches_quests import R, explore as _explore, deliver, carry, boss

HIGH = "the_high_wilderness"
MOJ, FEA, COURT = "camp_mojache", "feathermoon_stronghold", "dire_maul"
EAST, WEST = "dire_maul:_the_warpwood_quarter", "dire_maul:_the_capital_gardens"
NORTH, DEEP = "dire_maul:_the_gordok_commons", "dire_maul:_the_evening_before"

ZARGA, COOK, DRUMMER = "mj_tf_orc_warrior", "mj_tf_old_camp_cook", "mj_tf_drummer"
KODO, HERBS = "mj_tf_kodo_herder", "pt_moj_herbs"
SCRIBE, AERITH, THAERON = "fms_tf_hall_scribe", "fms_tf_hall_veteran", "fms_tf_grove_treehouse"
SYLVARA, ELENA, SHANDRIS, KINDAL = "fms_tf_grove_bowyer", "fms_tf_earth_visitor", "fm_shandris", "fm_kindal"
ELYNDRA, GRATHOK, LYDROS = "dmq_elyndra", "dmq_grathok", "dmq_lydros"

TOWN_GIVERS = {ZARGA, COOK, DRUMMER, KODO, HERBS, SCRIBE, AERITH, THAERON, SYLVARA, ELENA, SHANDRIS, KINDAL}
HUB_GIVERS = TOWN_GIVERS
#: Mojache answers to Orgrimmar, the stronghold and the library's keeper to the Sentinels; Elena pays nobody
FACTIONS = {**{g: "orgrimmar" for g in (ZARGA, COOK, DRUMMER, KODO, HERBS, GRATHOK)},
            **{g: "feathermoon_sentinels" for g in (SCRIBE, AERITH, THAERON, SYLVARA, SHANDRIS, KINDAL, ELYNDRA,
                                                    LYDROS)}}

#: who's new: (npc record)
PEOPLE = [
    dict(npc_id=ELYNDRA, name="Sentinel Elyndra Duskwatch", zone=COURT, x=62, y=30, gender="female", race="night_elf",
         appearance_variant=3, facing="down",
         greeting="Shandris sent me to find out what's still alive in here. I've been standing in front of this clock "
                  "for two days, and I'd swear it ticked once."),
    dict(npc_id=GRATHOK, name="Grathok Gatebreaker", zone=COURT, x=38, y=34, gender="male", race="orc",
         appearance_variant=6, facing="down",
         greeting="Krueg wanted somebody inside the gate, so here I am. The elf doesn't like sharing the court, and I "
                  "don't like sharing it either, so we take turns not talking."),
    dict(npc_id=LYDROS, name="Lorekeeper Lydros", zone=WEST, x=178, y=80, gender="male", race="night_elf",
         appearance_variant=9, facing="down",
         greeting="Keep your voice down, please. This room's the only one in Eldre'Thalas where nobody's hurt anybody, "
                  "and I've worked very hard at that for ten thousand years."),
]

FETCH_DROPS = {
    "Alzzin the Wildshaper": [("dmq_hour_hand", "The Hour Hand", "A slim silver clock hand as long as your forearm, "
                               "with a root grown twice round it. It's trembling very slightly.", 1.0)],
    "Prince Tortheldrin": [("dmq_minute_hand", "The Minute Hand", "A long silver clock hand the prince wore on his "
                            "belt like a dagger. The point's been sharpened.", 1.0)],
    "King Gordok": [("dmq_second_hand", "The Second Hand", "A thin silver clock hand that King Gordok had been using to "
                     "pick his teeth.", 1.0)],
    "Whip Lasher": [("dmq_lasher_seed", "Striped Lasher Seed", "A seed the size of a walnut, striped green and white. "
                     "It turns over in your palm when you aren't looking.")],
    "Gordok Brute": [("dmq_gordok_grog", "Gordok Green Grog", "A leather bottle of something green. It's fizzing, and "
                      "the stopper's been chewed.")],
    "Shen'dralar Ancient": [("dmq_name_ribbon", "Shen'dralar Name Ribbon", "A strip of faded blue silk with a name "
                             "stitched on it, the kind the Highborne wore to supper so the servants would know "
                             "them.")],
    "Evening Magister": [("dmq_star_leaf", "Leaf From the Evening's Almanac", "A page of star positions in fresh ink, "
                          "every one of them worked out for a sky that hasn't existed in ten thousand years.")],
}
STARTER_DROPS = {
    "Lamplighter": [("dmq_letter_for_morning", "A Letter for the Morning", "A folded letter in a neat hand, still warm "
                     "from somebody's pocket. It's addressed to Lydros, at the library, and it says not to open it "
                     "until morning.", 0.12)],
}
STARTER_IDS = {"dmq_letter_for_morning": "dm_a_letter_for_the_morning"}


def explore(x, y, label, zone=COURT, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=COURT, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi, description=desc,
             objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt, _prefix=prefix,
             _rewards=rewards or R(prefix, lo, hi))
    q.update({k: v for k, v in engine.items() if v})
    return q


def build():
    out = []
    A = out.append

    # ============================================================================== IN THROUGH THE GATE
    A(Q("dm_the_door_is_open", "The Door Is Open", ZARGA, 58, 58, "Zarga's",
        "Krueg's been watching the ogres' gate for longer than I've been in this camp, and yesterday it was open. "
        "Nobody opened it. The Gordunni who were digging at it ran, and I've never seen a Gordunni run from anything "
        "that wasn't bigger than he was. There's a court on the other side with a clock in it, Krueg says, and the "
        "clock's stopped. He's sent Grathok in to hold it. Go through the gate of Dire Maul, have a look at the court, "
        "and see if Grathok needs anything.",
        [explore(52, 60, "Go through the gate into Dire Maul's Broken Court")],
        "It's north of the camp and up the old stone road, and you'll smell the ogres before you see it.",
        "Krueg sent you, did he? Good, because I've got an elf on one side of me and a stair that goes nowhere on the "
        "other.\\n\\nThere's a way east into some gardens, a way west with lamps on it, and the north way's full of "
        "ogres. Pick whichever one you like least and start there.",
        zone=MOJ, turn_in_npc_id=GRATHOK))
    A(Q("dm_what_shandris_asked", "What Shandris Asked", SHANDRIS, 58, 58, "Shandris's",
        "I was a young woman when the doors of Eldre'Thalas closed. The people inside chose to keep their magic and "
        "lose the rest of the world, and we never heard from them again. Now the gate's standing open, and I'd like to "
        "know which of us was right. Sentinel Elyndra went in two days ago and hasn't written, which isn't like her. "
        "Find her in the Broken Court, behind Dire Maul's gate, and take her my orders.",
        [deliver("dmq_shandris_orders", "Take Shandris's orders to Sentinel Elyndra in Dire Maul's Broken Court")],
        "She'll tell you she's fine, and I'd like you to look at her when she says it.",
        "I'm fine, and I can see from your face that the General told you I'd say that.\\n\\nI couldn't leave, that's "
        "all. There's a clock in this court that's been stopped since before my mother was born, and last night I heard "
        "it tick.",
        zone=FEA, turn_in_npc_id=ELYNDRA, nxt="dm_the_stopped_clock",
        grant_items=carry("dmq_shandris_orders", "Shandris's Orders", "A folded sheet of Sentinel orders. The seal's a "
                          "crescent moon, and there's a second, smaller note inside that isn't an order at all.")))
    A(Q("dm_the_stopped_clock", "The Stopped Clock", ELYNDRA, 58, 60, "Duskwatch",
        "The stair behind this clock goes down to the old palace, and it won't let anybody down it, because I've tried it myself. You "
        "walk down and you're standing back up here. All three of the clock's hands are gone, and I think the stair's "
        "waiting for them. The satyrs' druid in the Warpwood Quarter has one, the prince in the Capital Gardens wears "
        "another, and the king of the Gordok's got the last one, though I don't suppose he knows what it is. Bring me "
        "the hands Alzzin the Wildshaper, Prince Tortheldrin and King Gordok are carrying, and we'll see what the "
        "clock says then.",
        [fetch("dmq_hour_hand", 1), fetch("dmq_minute_hand", 1), fetch("dmq_second_hand", 1)],
        "They'll each be at the far end of their own part of the city, and they won't be giving anything away.",
        "Hold it steady while I set them. The big one goes first.\\n\\nThere. Do you hear that? It's running, and it's "
        "running at supper time. I can smell candles coming up that stair, and somebody's playing a harp.",
        elite=True))

    # ============================================================================== THE WARPWOOD QUARTER
    A(Q("dm_the_imp_with_the_key", "The Imp With the Key", KODO, 58, 58, "Takoda's",
        "A little red imp ran through my herd last week with a key round his neck as long as his leg, laughing the "
        "whole way. Three of my kodo are still limping. I followed him as far as the ogres' gate, and he turned round "
        "and waved at me. I don't care about the key, but I'd like him to stop laughing. He's called Pusillin, he told "
        "everybody so, and he's gone to ground in the Warpwood Quarter in Dire Maul. Go in there and kill Pusillin.",
        [boss("Pusillin", EAST)],
        "He'll run and he'll throw things, and he'll have family with him, so don't chase him into a corner on your own.",
        "So he's dead, and I hope he wasn't laughing when you did it.\\n\\nOne of the kodo put her weight on the bad leg this "
        "morning. I told her what you did, and I think she liked it.",
        zone=MOJ, elite=True))
    A(Q("dm_seeds_that_bite", "Seeds That Bite", HERBS, 58, 59, "Windsong's",
        "Every garden in that city went bad, and I want to know how. The Whip Lashers in the Warpwood Quarter were "
        "flowers once. Kindal Moonweaver over at Feathermoon says they were white and came up to your ankle, and the "
        "ladies wore them in their hair. If I had some of their seed I could grow one in a pot, a long way from "
        "anything it could eat, and see what went wrong with it. Go into the Warpwood Quarter in Dire Maul and bring "
        "me the striped seeds the Whip Lashers carry.",
        [fetch("dmq_lasher_seed", 8)],
        "Don't keep them in a pocket you're fond of, because they've been known to chew.",
        "Look at that, they're still turning over. I'll plant them behind the camp with a wall round them.\\n\\nIf one "
        "comes up white, I'm sending it to Feathermoon. If one comes up the other way, I'm sending it to somebody I "
        "don't like.",
        zone=MOJ))
    A(Q("dm_the_weaver_of_hate", "The Weaver of Hate", KINDAL, 59, 59, "Moonweaver's",
        "There's a blood elf in the Warpwood Quarter weaving a web out of hatred, and I mean that exactly as I say it. "
        "The birds came and told me, and they were so angry they could hardly get it out. That's how it works. It "
        "catches whatever you've got and makes more of it. I felt it myself, two days' walk away, and I snapped at a "
        "child. I haven't done that in four hundred years. Go into the Warpwood Quarter in Dire Maul and stop "
        "Lethtendris before the web's any bigger.",
        [boss("Lethtendris", EAST)],
        "If you find yourself furious with the people beside you, that's her, so go for the web and not for them.",
        "It's gone quiet. I didn't know how loud it was until just now.\\n\\nI've apologised to the child. She'd "
        "forgotten all about it, and she gave me a shell.",
        zone=FEA, elite=True))
    A(Q("dm_what_the_garden_was", "What the Garden Was", THAERON, 60, 60, "Thaeron's",
        "I walked in those gardens when I was a boy. You came in under white arches, and there was a glasshouse so big "
        "it had its own rain. My father was one of the druids who planted it. A friend of his called Alzzin planted it "
        "with him, and he knew every shape a living thing could take, and he let me ride on his back when he was a "
        "stag. The satyrs have him now, or he's one of them. I'm too old to walk that far, and I'm glad of it. Go into "
        "the Warpwood Quarter in Dire Maul and end it for Alzzin the Wildshaper.",
        [boss("Alzzin the Wildshaper", EAST)],
        "He'll change on you, bark first and then the wolf, and at the end he won't be anything I'd know.",
        "Thank you. I'd rather remember the stag.\\n\\nWas there anything left? You saw the glasshouse whole? With the "
        "beds in flower? Sit down, please, and tell me what was growing in them.",
        zone=FEA, elite=True))

    # ============================================================================== THE CAPITAL GARDENS
    A(Q("dm_names_on_ribbons", "Names on Ribbons", SCRIBE, 59, 59, "Ithelis's",
        "I keep the rolls of our people, the living and the dead, and there's a page that's been blank for ten thousand "
        "years. It's headed Eldre'Thalas, and there's nothing under it, because nobody came out to tell us who was in "
        "there. The Shen'dralar Ancients on the avenue still wear their supper ribbons, with their names stitched on. "
        "They won't answer to them any more. I'd still like to write them down. Go into the Capital Gardens in Dire "
        "Maul and bring me the ribbons the Shen'dralar Ancients wear.",
        [fetch("dmq_name_ribbon", 10)],
        "Some of them might still know what the ribbon's for, so be quick about it, and be as kind as they'll let you.",
        "Vaelorn, and Ilsariel, and this one's only got a flower on it, so perhaps she was very small when they made "
        "it.\\n\\nI'll write the flower down too. It's somebody's name, and it's the only one we've got.",
        zone=FEA))
    A(Q("dm_ten_thousand_years_of_supper", "Ten Thousand Years of Supper", AERITH, 60, 60, "Aerith's",
        "People keep asking how the Highborne in that city lived so long without the Well. I've stood on this wall for "
        "three hundred years, and I can tell you nobody lives on nothing. They've got a demon in there. They built a "
        "prison round him and pylons round the prison, and they've been drinking him ever since. His name's "
        "Immol'thar. The pylons are failing, and when the last one goes he'll walk out through that gate, and the first "
        "thing he'll come to is Camp Mojache. Go into the Capital Gardens in Dire Maul and kill Immol'thar.",
        [boss("Immol'thar", WEST)],
        "His eyes come off and go hunting by themselves, so keep somebody near whoever's looking after you.",
        "So he's dead, and there's nothing left for them to drink. I wonder if they knew that when they came at "
        "you.\\n\\nI'll sleep better, and so will Mojache, and I doubt anybody will tell them why.",
        zone=FEA, elite=True))
    A(Q("dm_the_prince_of_nobody", "The Prince of Nobody", SHANDRIS, 60, 60, "Moonfeather",
        "Elyndra's written at last, and I've read it more than once. There were hundreds of them when the doors closed. "
        "There's a handful now. When the demon's strength ran short, their prince decided who'd go without, and he "
        "went on deciding for ten thousand years. I've sent sisters to their deaths, and I know every one of their "
        "names. I don't believe he knows a single one of his. Go into the Capital Gardens in Dire Maul, and put an end "
        "to Prince Tortheldrin.",
        [boss("Prince Tortheldrin", WEST)],
        "He'll tell you he did it for them, and he might even believe it, so don't stand there and argue.",
        "Then it's finished, and nobody's left to be prince of.\\n\\nI knew him a little, before. He was kind to "
        "servants, and he couldn't dance. I've been trying all morning to work out which day it was that he "
        "changed.",
        zone=FEA, elite=True))

    # ============================================================================== THE GORDOK COMMONS
    A(Q("dm_green_grog", "Green Grog", COOK, 58, 58, "Hania's",
        "You'll think I'm mad, and my daughter does already. The ogres up in Dire Maul drink something green, and one "
        "of them dropped a bottle by the river. I put a drop of it in a stew to see what would happen, and that stew "
        "fed the whole camp and two people cried. I need more of it, and I'm not walking up there with a ladle. The "
        "Gordok Brutes in the Gordok Commons all carry it. Go up to Dire Maul and get me their grog.",
        [fetch("dmq_gordok_grog", 8)],
        "Don't drink any on the way back, because I'll be able to tell, and so will everybody else.",
        "That's the stuff, and it's still fizzing. Stand back a little.\\n\\nYou'll have the first bowl. If your "
        "tongue goes numb, that's only the grog saying hello, and it wears off by the evening.",
        zone=MOJ))
    A(Q("dm_the_drum_and_the_horn", "The Drum and the Horn", DRUMMER, 59, 59, "Achak's",
        "I play the camp to sleep, and I've done it every night since we walked out of Mulgore. For the last week an "
        "ogre's been blowing a horn up at Dire Maul the moment I start. He isn't even in time. The little ones wake up "
        "crying, and they think it's the thing we ran from. They call him Guard Fengus, and he keeps the king's dogs "
        "in the Gordok Commons. I'm not asking for much. I'd like one quiet night. Go into Dire Maul and stop Guard "
        "Fengus's horn.",
        [boss("Guard Fengus", NORTH)],
        "He'll set the dogs on somebody first and blow the horn after, and you'll want to stop him at the horn.",
        "I played last night, all the way to the end, and nobody woke up.\\n\\nI'd forgotten how that song finishes. "
        "It's a good ending, and I'll teach it to you if you've got the time.",
        zone=MOJ, elite=True))
    A(Q("dm_whoever_beats_the_king", "Whoever Beats the King", GRATHOK, 60, 60, "Gatebreaker's",
        "I've been listening to them through the north door, and I've worked out how it goes. Whoever beats the king is "
        "the king. That's all the law they've got, and I've served under worse. The one they've got now is planning to "
        "come out of the gate and see what's for dinner in Camp Mojache. I'd do it myself, but if I left this court the "
        "elf would say she held it alone. Go into the Gordok Commons and beat King Gordok.",
        [boss("King Gordok", NORTH)],
        "He's got a clever one with two heads standing behind him, so don't leave either of them on his own for long.",
        "So you're the king of the ogres. I thought you'd look different.\\n\\nThey'll have picked another one by "
        "tomorrow, but he'll be thinking about you when he does, and he'll stay on his side of the gate.",
        elite=True))

    # ============================================================================== THE EVENING BEFORE
    A(Q("dm_the_last_good_evening", "The Last Good Evening", LYDROS, 60, 60, "Lydros's",
        "You've been down the stair, then. I can smell the candles on you. I was there, you know. I was at that supper, "
        "third table from the end, and I left early because I had a book I wanted to finish. It's the only reason I "
        "wasn't in the palace when it happened. I've never gone back down. I'd only stand in the doorway and look at "
        "everybody. The captain on the gate that night was Thalendir, and he won't let anyone past him who isn't on the "
        "list. Go down into the Evening Before and get past Captain Thalendir for me.",
        [boss("Captain Thalendir", DEEP)],
        "He was the most reliable man I ever met, so please don't expect him to look the other way.",
        "Of course he didn't let you by. He once turned the prince away for being out of uniform.\\n\\nHe'll be back on "
        "that gate the next time you go down. They all will. I can't decide if that's the worst thing I've ever heard "
        "or the kindest.",
        zone=WEST, requires_quests=["dm_the_stopped_clock"], nxt="dm_the_sky_that_stopped", elite=True))
    A(Q("dm_the_sky_that_stopped", "The Sky That Stopped", LYDROS, 60, 60, "Almanac-Keeper's",
        "The palace astronomer was a friend of mine, Ilthalas, and he'll have noticed the stars have stopped, because "
        "he notices everything up there and nothing down here. He'll be going mad over it. The magisters copied out his "
        "almanac every night, and tonight's would show the exact moment it all came loose. I'd like to know when that "
        "was. I'd like to know what I was reading. Go down to the Evening Before, take the leaves the Evening Magisters "
        "are carrying, and be careful of Starwright Ilthalas.",
        [fetch("dmq_star_leaf", 6), boss("Starwright Ilthalas", DEEP)],
        "He'll try to wind the evening back if it goes against him, and you mustn't let him finish.",
        "Here it is. Every star's where it should be until a little after the second course, and then he's written the "
        "same line eleven times.\\n\\nI was on page forty. I remember it, because somebody shouted in the avenue, and I "
        "was annoyed at losing my place.",
        zone=WEST, nxt="dm_how_it_ends", elite=True))
    A(Q("dm_how_it_ends", "How It Ends", LYDROS, 60, 60, "Evening's",
        "There's one more person down there I should've spoken to. You've met the prince up here, and what's left of "
        "him. Down there he's thirty years from being crowned and he still thinks he'll be good at it. He's quick, and "
        "he'll look at your clothes and your face and work out where you've come from. Then he'll ask you what he "
        "does. I've had ten thousand years to think of an answer, and I haven't got one. Go down to the Evening Before "
        "and face Prince Tortheldrin, the Evening Before.",
        [boss("Prince Tortheldrin, the Evening Before", DEEP)],
        "You don't have to tell him the truth, and I won't ask you what you said.",
        "He made you do it, didn't he? He worked out what he'd become, and he decided he'd rather you stopped him "
        "there.\\n\\nThat's the boy I remember. I've hated him for such a long time that I'd forgotten there was "
        "somebody else to miss. Thank you, and please take something from the shelf, I'd like you to have it.",
        zone=WEST, elite=True))
    A(Q("dm_a_letter_for_the_morning", "A Letter for the Morning", "item:dmq_letter_for_morning", 58, 60, "Lamplighter's",
        "The Lamplighter had a letter in his coat, folded twice and still warm. It's addressed to Lydros at the "
        "library, and it says he isn't to open it until morning. There hasn't been a morning. I should take it to "
        "Lorekeeper Lydros, in the library in the Capital Gardens.",
        [deliver("dmq_letter_for_morning", "Take the letter to Lorekeeper Lydros in the Shen'dralar Library")],
        "It's only a letter, and it's ten thousand years late, so another hour won't hurt.",
        "That's my sister's hand. She'd have given it to a servant on her way in to supper, so I couldn't argue with "
        "her about it.\\n\\nIt says I'm to stop reading at the table, and that she's asked the cook to save me a pear. "
        "That's all it says. I'm going to sit down for a minute, if you don't mind.",
        zone=COURT, turn_in_npc_id=LYDROS))
    A(Q("dm_the_wrong_trees", "The Wrong Trees", ELENA, 58, 60, "Elena's",
        "I came through with the redwoods, and I know how it feels to look at a forest and have it be the wrong one. A "
        "Sentinel told me there are people in that palace who think it's still their own evening, with their own trees "
        "outside the window. I haven't stopped thinking about it. Nobody told me anything either, the night it happened "
        "to us. I'd want to be told. I'd want somebody to at least go and look at me. Would you go down the stair in "
        "Dire Maul, stand in the Moon Garden for a minute, and tell me what it's like?",
        [explore(98, 82, "Stand in the Moon Garden, in the Evening Before", zone=DEEP, radius=6)],
        "You needn't say anything to them, because I don't think there's anything you could say.",
        "Lamps in the water, and a harp, and nobody looking up. All right.\\n\\nWe had a barbecue, the night before "
        "ours. My brother burned everything, and we stayed out until it got cold. I think I'd have liked to be told, "
        "and I think I'd have asked for one more hour first.",
        zone=FEA, requires_quests=["dm_the_stopped_clock"]))
    return out


_ = (kill, HIGH)
