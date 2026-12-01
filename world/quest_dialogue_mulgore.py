"""
Topic content for the DIALOGUE objectives in Mulgore's Act 1 (Eclipsed Taurajo and the Quillboar Ground).

Same shape as world/quest_dialogue.py: {quest_id: {topic_id: {"label", "response"}}}, merged in by name. A topic named
in a quest's objective with no text here renders no button and the quest can't be finished, so
tools/build_mulgore_quests.py checks every topic id against this file before it writes anything.

The five allies met here (Hakan, Ottavin, Sasha, Danny, Bertrand) all die in the capture of Bloodhoof. Their
sit-downs carry light flags and nothing more (Kyle: "a bit of background and light death flags"). Leaders say "your
planet"; the Earthborn say Earth. Nothing here hints at who caused the Integration, and nobody names what's in the
chasm. VOICE: whole sentences, contractions, no dashes, no one- or two-word sentences, ASCII only.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # Elder Longtread's copy, at the roundhouse fire. Measured, tired, never calls Cairne lost.
    # -----------------------------------------------------------------------------------------------------------
    "mq_the_war_council": {
        "the_seat": {
            "label": "Why is there an empty seat by the council fire?",
            "response": (
                "That's Cairne's seat. We set it every night, and every night somebody asks me why, usually one of the "
                "newcomers. The bluffs fell three years ago, and whatever took them took him with them. The council "
                "calls this a rescue when they're being kind to me, and a reclamation when they think I can't hear. "
                "The word doesn't matter to me, as long as they walk up the bluff beside me. A chieftain isn't lost "
                "until his people stop going to get him, and mine haven't stopped."
            ),
        },
        "the_army": {
            "label": "What does Thrall want?",
            "response": (
                "Thrall wants to know what he's fighting before he commits a single orc to it, and I can't fault him "
                "for that. He's lost warriors to haste before, and he doesn't mean to again. The quillboar on the "
                "Gorefields raid our line every night, and nobody's counted their warrens. He'll ask you to count them "
                "and to break the raids, and he'll listen to what you bring back more closely than you'd think. In "
                "council he says very little. When he does speak, everyone stops talking, Sylvanas included."
            ),
        },
        "the_dead": {
            "label": "Sylvanas and Rory both seem to want the dead. Why?",
            "response": (
                "They want very different things from the same dead, which is why they sit at opposite ends of the "
                "fire. Lady Sylvanas wants to know why the dead rise here, and whether the rising can be put to use. "
                "She doesn't say what use, and I've stopped asking, because her answers trouble me. Rory Callahan kills "
                "the dead that can't think and leaves the rest alone, which is the only reason he and the lady can "
                "share a council at all. He came from your planet into the Scarlet Crusade and walked out of it with "
                "half his company. When he says a thing is mindless, I believe him, because he's buried more of them "
                "than anyone in this camp."
            ),
        },
        "the_door": {
            "label": "Velanthe and Halyna keep glaring at each other. What's that about?",
            "response": (
                "One of them is building a door, and the other thinks the door will kill us all. The chasm cuts the "
                "road from here to Bloodhoof, and the only other way is south through Narache, which nobody comes back "
                "from whole. Velanthe means to open a portal over it, and she needs crystals from the chasm's edge to "
                "anchor it. Halyna says the chasm is a wound, and that you don't carry pieces of a wound home with "
                "you. She learned that on your planet, at a place she won't name at my fire. Which of them is right, "
                "I can't tell you, and when I asked the spirits, they couldn't tell me either."
            ),
        },
        "the_wall": {
            "label": "And the Aetherian and the Argent commander?",
            "response": (
                "Aldren Sorvaine came down out of the sky with a treaty in one hand and an engineer in the other. The "
                "houses of Aurelion want a place in the Horde, and siege craft is the price they offered for it. "
                "Eligor Dawnbringer holds our wall and keeps our pyres, and by his account he's held worse walls than "
                "this one. Those two get on better than anyone else in the lodge, because they both think in stone and "
                "angles. Aldren's engineer is Ottavin, and Eligor's chaplain is Brother Bertrand. You'll like them both, "
                "and you'll find them both too busy to talk for long."
            ),
        },
        "the_dreams": {
            "label": "Does anyone in this camp actually sleep?",
            "response": (
                "Not well, and Dr. Sandvik says not at all. She studied sleep on your planet for most of her life, and "
                "she tells me everyone here is dreaming the same dream and waking before it ends. Aelyra Moonbough has "
                "a worry of her own, which is the red growth coming up through the Gorefields. She fought corruption in "
                "Felwood for three years, and she says this isn't fel, which frightens her more than fel would. The "
                "doctor and the druid have started comparing notes. Either that's very good or very bad, and we'll "
                "know which when they tell us."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Brave-Captain Hakan Duskhorn. Plain, warm under it, carries his anger like a spear.
    # -----------------------------------------------------------------------------------------------------------
    "mq_sit_with_hakan": {
        "the_braves": {
            "label": "Tell me about your braves.",
            "response": (
                "There are forty-one of them now, and there were sixty when we held Taurajo. The ones who are left are "
                "good, and most of them were calves when the bluffs fell. Their parents are up there under the "
                "eclipse, or out on the plains wearing quillboar thorns, or nowhere at all. They don't talk about it, "
                "so neither do I. What I do is make them carve their notches, keep their spears sharp and eat. You'd "
                "be surprised how many braves forget to eat when they're angry."
            ),
        },
        "three_years": {
            "label": "What was holding Taurajo like?",
            "response": (
                "Quiet, mostly, and that was the worst of it. Taurajo sits right on the edge of the eclipse, and for "
                "three years we watched the dark and waited for it to come east. Some nights the dead walked up to the "
                "palisade and stood there looking at us. One night it was my sister. She didn't know me, and I didn't "
                "make her stand there any longer than she had to. Afterwards Longtread told me that holding a line is "
                "the hardest thing a brave ever does, and I told him I'd rather have gone up the bluff. If I'm honest, "
                "I still would."
            ),
        },
        "the_friend_from_the_sky": {
            "label": "You and the Aetherian engineer seem close.",
            "response": (
                "You mean Ottavin? He more or less fell out of the sky into my camp. The houses sent him down a few months ago "
                "to see whether we were worth an alliance, and he spent his first week telling me everything I was "
                "doing wrong with the palisade. He was right about all of it, and I've never forgiven him. Neither of "
                "us sleeps, so we sit up most nights, and he tells me about Aurelion and I tell him about Thunder "
                "Bluff. He's building that engine to throw stone at the bluffs, and he swears it'll hit what it's "
                "aimed at. If it does, I've promised to carve him a notch on the totem myself."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Engineer Ottavin Serrane. Talks fast, proud of his work, softer about Hakan than he lets on.
    # -----------------------------------------------------------------------------------------------------------
    "mq_sit_with_ottavin": {
        "coming_down": {
            "label": "How did an Aetherian end up building engines down here?",
            "response": (
                "First Speaker Sorvaine needed someone who could build things and wouldn't faint at the sight of mud. "
                "Our world's been dying a little more every year since the sky changed, and the houses have finally "
                "agreed that we can't save it on our own. So the Speaker offered the Horde what we do best, which is "
                "engines, and the Horde said to show them. For three months now I've been showing them. My first week, "
                "I was sure every tauren I met was about to step on me, and by the second week I'd realised they were "
                "being very careful not to."
            ),
        },
        "the_engine": {
            "label": "What does the engine actually do?",
            "response": (
                "It throws stone, a long way and very accurately, which is all a siege engine is once you take the "
                "poetry out of it. The bluffs are high and the lifts are gone, so whoever goes up there will need the "
                "walls at the top knocked in before they arrive. She's built to fire from the far side of the chasm, if "
                "Velanthe's door ever opens and we can drag her over. Hakan wants to ride the first stone up himself. "
                "When I told him the maths doesn't allow for a tauren, he told me what I could do with my maths."
            ),
        },
        "hakan": {
            "label": "You and Hakan are friends.",
            "response": (
                "He's the best friend I've ever had, and I've known him three months, which tells you something about "
                "Aurelion. My houses don't make friends with people below them, and to them everyone is below them. "
                "Hakan didn't care where I came from. He cared whether my palisade would hold, and when it did, he "
                "brought me a bowl of something terrible and sat with me while I ate it. We've sat up every night "
                "since. If anything ever happens to me, he'll want my tools and have no idea what any of them do, so "
                "somebody should tell him."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Oleksandr "Sasha" Moroz, Liquidator crew chief, from Kharkiv. Dry, patient, a father.
    # -----------------------------------------------------------------------------------------------------------
    "mq_kharkiv_time": {
        "the_watch": {
            "label": "Why do you keep your watch on Kharkiv time?",
            "response": (
                "Because that's where my daughter is, or where she was. It was ten past four in the afternoon when "
                "everything changed, and she was still at school. Nobody I've met knows what happened to Kharkiv, so "
                "the watch stays on her time. When it says half past three, I think about her walking home, and when "
                "it says nine, I think about her asleep. Halyna calls it sentimental, and then she asks me the time back "
                "home. Don't touch the crown, please, because it's the only thing on me I couldn't fix if it "
                "broke."
            ),
        },
        "the_crew": {
            "label": "Tell me about your crew.",
            "response": (
                "There are ten of us, four out here and six who rotate in from camp. Two of them worked with Halyna in "
                "the zone back home, which is why she trusts them with the instruments. The rest are people like me who "
                "were good with machines and bad at saying no to her. We came through in different places and found "
                "each other over two years, one at a time. Mykola talks to the instruments, and Jess from Glasgow "
                "swears at them, which works better. If you see any of them in camp, tell them I said to eat something "
                "hot."
            ),
        },
        "the_rip": {
            "label": "What do the readings actually say?",
            "response": (
                "They say the rip is open, and that it's still opening, about a hand's width a month along the far "
                "wall. Halyna thinks something on the other side is pushing, and I think the ground just hasn't "
                "finished settling. Either way, every crystal that comes up out of there carries a little of that push "
                "with it. That's why she hates Velanthe's door, and why I hate it too, though I'd never say so in front "
                "of an elf. If they open it wrong, I'm the one who'll have to close it. I've closed worse things than "
                "doors, though not many."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Danny Whitlock, Rory's Scarlet defector, a youth group leader from outside Tulsa. Earnest, funny, kind.
    # -----------------------------------------------------------------------------------------------------------
    "mq_a_letter_home": {
        "tulsa": {
            "label": "Where are you from, Danny?",
            "response": (
                "A little town outside Tulsa, Oklahoma, that you've never heard of and wouldn't believe if I described "
                "it. For three years I ran the youth group at our church, which mostly meant driving a van full of "
                "teenagers to lakes and making sure none of them drowned. My mom made pancakes for every one of them on "
                "Sundays, even the ones who were rude to her. We were on the way to camp when it happened. When I woke "
                "up in a field in Tirisfal, none of the kids were with me, and I've been looking for them ever since. "
                "Not one of them has turned up yet, but I haven't stopped looking."
            ),
        },
        "the_crusade": {
            "label": "How did you end up in the Scarlet Crusade?",
            "response": (
                "They found me in that field, and they were kind to me at first. They fed me and gave me a bed, and "
                "they talked about the Light in a way that sounded a lot like church back home. It took me nearly a "
                "year to notice what they were actually doing to people. When Rory walked out of the Monastery with his "
                "company, I walked out right behind him, and I didn't even pack a bag. He says I'm the only one who "
                "ever thanked him for it. Honestly, the people I didn't help are on my mind every single day, and this "
                "is how I try to make up for them."
            ),
        },
        "the_letter": {
            "label": "What's in the letter?",
            "response": (
                "Mostly the boring stuff she'd want to know. That I'm eating, that I've got a coat, that a tauren "
                "carved me a little wooden kodo. There's a page about Rory being grumpy, and a page about Brother "
                "Bertrand sitting with me when I couldn't stop shaking after Red Rocks. There's a page about you now, "
                "too, so you're famous in Oklahoma, or you'll be soon. Then there's the last page, which is the part I'd "
                "want her to read if she only ever got one page. That one stays private, sorry."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Brother Bertrand Ashford, the Argent chaplain. Gentle, stubborn, funnier than he looks.
    # -----------------------------------------------------------------------------------------------------------
    "mq_sit_with_bertrand": {
        "faith_here": {
            "label": "How can you still believe, here?",
            "response": (
                "Because the Light was never a promise that bad things wouldn't happen. It's a promise that they don't "
                "get the last word. I've stood in Stratholme's ashes and in the Plaguelands' worst winters, and the "
                "Light was there both times, only very busy. Here it's busier than I've ever seen it. Every time a pyre "
                "catches and the dead on it lie still, I feel it, and that's enough to get me up for the next one. "
                "Pretending I never doubt would be a lie. Most nights the doubt comes around the second pyre, and by "
                "the third it's usually gone."
            ),
        },
        "the_tauren_rites": {
            "label": "Longtread is teaching you the tauren rites?",
            "response": (
                "A few words a night, yes. The tauren don't ask the Light for anything; they ask the Earth Mother to take "
                "their dead back, and they thank her for lending them in the first place. That strikes me as rather "
                "beautiful and rather humbling, and I'm sure my pronunciation is dreadful. He corrects me every time "
                "without a hint of impatience. Saying the words aloud seems to help him, and learning them certainly "
                "helps me. Both our peoples have lost so much of what they were, and it seems a small thing to keep a "
                "little of each other alive."
            ),
        },
        "danny": {
            "label": "Danny said you were kind to him.",
            "response": (
                "Danny's a good lad, and he carries far too much for someone his age. He came back from Red Rocks "
                "shaking so hard he couldn't hold his cup, and he apologised to me for it, which nearly broke my heart. "
                "The Crusade taught him that faith means never being afraid, and I've spent a month untangling that. "
                "Faith doesn't mean you aren't afraid. It means you go anyway, and you let someone hold the cup when "
                "your hands won't. Keep an eye on him for me, would you, when the two of you are out there together."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Thrall's copy, after the wall. Calm, plain, carries the cost.
    # -----------------------------------------------------------------------------------------------------------
    "mq_the_turn": {
        "what_the_wall_proved": {
            "label": "What did the defence prove?",
            "response": (
                "That the quillboar and the dead are fighting on the same side now, and that they didn't need to speak "
                "to each other to do it. Something moves them both, the way wind moves grass, and last night it was "
                "testing our wall to see how we'd answer. We answered well. Next time it'll come with more, and it'll "
                "come where the wall's thinnest, and it'll keep coming until it finds the place we didn't think to "
                "guard. That kind of war can't be won from behind a palisade. I learned that a long time ago, from "
                "people who'd have liked very much to keep me behind one."
            ),
        },
        "the_offensive": {
            "label": "What does going on the offensive mean?",
            "response": (
                "It means Mulgore stops being something that happens to us. We push south from the Gorefields, through "
                "Narache, and we take Bloodhoof back from whatever holds it now, so this camp has a foothold on the far "
                "side of the chasm. From Bloodhoof we can see the bluffs, and from the bluffs we can reach the "
                "chieftain. Longtread calls it a rescue, and I let him, because he's earned the word. Whatever we call "
                "it, it starts with Narache, and Narache is going to cost us people I'd rather not lose."
            ),
        },
        "the_road_south": {
            "label": "What's waiting in Narache?",
            "response": (
                "Demons, by every account we have, and more of them than this camp has ever seen in one place. Narache "
                "was a tauren village once, and the elders still say its name like a prayer. Our scouts say it's "
                "become something that makes demons, the way a warren makes quillboar. We'll go in carefully, and we'll "
                "go in together, and every leader at that fire has promised me their best people for it. You're one of "
                "those people now, whether anyone asked you or not. I'm sorry about that, and I'm glad of it too."
            ),
        },
    },
}
