"""
Topic content for the DIALOGUE objectives in Mulgore's Act 3 (tools/mulgore_act3_quests.py). Same shape as
world/quest_dialogue_mulgore.py, merged in by world/quest_dialogue.py.

THE FIVE (Kyle, 5 Dec 2026): completely gone, harmless, talkative, wrong in every sentence. The cannibalism is strongly
suggested and never said: nobody names it, and nothing here describes gore. They talk about what happened to them,
never why (the wish embargo). The allies who die in Act 4 (Hakan, Bertrand, Sasha, Danny, Ottavin) get light flags
here and nothing more. Leaders say "your planet"; the Earthborn say Earth. VOICE: Act 1's rules exactly, and no
narrator tics.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # Danny Whitlock, the Scarlet defector, writing page four of the letter to his mom.
    # -----------------------------------------------------------------------------------------------------------
    "mq3_letter_page_four": {
        "page_four": {
            "label": "What's going on page four?",
            "response": (
                "So far it says the food's improved, which is a lie, and that I've made a friend who carves, which is "
                "true. Hakan made me a little kodo out of a tent peg. Then I wrote two lines about the mesa and crossed "
                "them out, because there isn't a way to tell your mom about the pits that doesn't keep her up at night. "
                "Now it says we're camped somewhere high with a good view, and that the sky's a funny colour. That's "
                "true too, it's just not all of it. Mom always knew when I left things out, so she'll know anyway."
            ),
        },
        "the_kids": {
            "label": "Any word of the kids from your youth group?",
            "response": (
                "Not yet, but Keiko's taught me how to ask the Wakened properly, with names and ages and what they were "
                "wearing. Marcus had a red hoodie he never took off, and Abby had braces she was really embarrassed "
                "about. Somebody in Ironforge thinks they saw a girl with braces last spring, which is something. "
                "Every time the camp gets a new face, I go and ask. You'd be surprised how many people stop and really "
                "think about it, even here."
            ),
        },
        "if_she_never_reads_it": {
            "label": "What if the letter never reaches her?",
            "response": (
                "Then it still got written, and that matters to me more than you'd think. Brother Bertrand says a "
                "prayer's still a prayer even if nobody's sure who's listening. My dad used to write to my grandma every "
                "Sunday after she passed, and he'd burn them in the yard, and Mom never once told him it was silly. If "
                "anything happens to me up here, the letter's in my pack, in the oilskin. Rory knows where it is. You "
                "should know too, just in case."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Engineer Ottavin Serrane, between the first span and the second.
    # -----------------------------------------------------------------------------------------------------------
    "mq3_sit_with_ottavin": {
        "the_engine": {
            "label": "Didn't the engine use to throw stone?",
            "response": (
                "It did, and it still could, if anyone asked it nicely. A machine that can throw a stone a mile can "
                "lay a beam across a gap if you're patient enough to teach it, so I've taught it. It sets a span, the "
                "crew pin it, and then it walks itself forward onto the span and sets the next one. When it's done, it "
                "can carry the whole army over in a day. Lord Aldren says it's the finest thing an Aetherian has ever "
                "built on the ground. He's never seen anything else an Aetherian built on the ground, but I'll take it."
            ),
        },
        "hakan": {
            "label": "How's Hakan?",
            "response": (
                "Worried about me, which is ridiculous, since he's the one who goes over the barricade first every "
                "time. He came up to the ledge last night with a bowl of that terrible stew and stood there until I ate "
                "it. Then he told me about Camp Narache when he was a calf, the hunts and the well and the stars, and "
                "I fell asleep in the middle of it. He says he'll show me Bloodhoof when we take it. If anything goes "
                "wrong out there, somebody needs to make sure he gets my tools, and that he keeps the good spanner."
            ),
        },
        "the_ground": {
            "label": "What does an Aetherian think of the ground now?",
            "response": (
                "That it's very large, and very dirty, and that everybody down here is much braver than we were told. "
                "On Aurelion we're taught that the ground is where things fall when they've failed. Nobody up there "
                "has ever looked over the edge of an island at a gorge like this one and decided to build across it. "
                "Down here, people do that every day, with less than I've got. If I ever go home, I'll tell the houses "
                "they were wrong about all of it, and they won't listen. That's fine, because I'm not sure I'm going home."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Ruth Ekstrom, retired schoolteacher from Uppsala, by the fire. She keeps the register.
    # -----------------------------------------------------------------------------------------------------------
    "mq3_the_count": {
        "the_register": {
            "label": "What's the register for?",
            "response": (
                "For knowing who's here, dear, the same as any register. Every morning I call the names, and everyone "
                "answers, and I put a mark by each one. Some mornings it takes a while for everyone to answer, because "
                "somebody's had a bad night, but they always do answer in the end. Three years, and nobody's been "
                "marked absent once. There aren't many schools in Uppsala that could say that, I can tell you."
            ),
        },
        "the_second_column": {
            "label": "What's the second column on the wall?",
            "response": (
                "That's a separate count, and it's kept just as carefully as the first. The first column's who's "
                "present, and the second's who looked after everyone else that day. We take it in turns, you see, it's "
                "only fair. Augie's had the most marks in the second column, bless him, and he never complains, he "
                "just says grace a little longer. Don't count the marks, please. It's rude to read someone else's "
                "register."
            ),
        },
        "the_others": {
            "label": "Tell me about the other four.",
            "response": (
                "Augie's a deacon from Kentucky, and he says grace at every meal and thanks the meal by name, which "
                "is lovely. Noor was a nurse in Hamburg, and she still dresses everyone's wounds every evening, even "
                "though they close on their own by morning. Dev's a clever boy who thinks this is all a game, and he's "
                "digging his way to the edge of it. Joel's the youngest, and he's still homesick, and he says he isn't "
                "hungry. He is, of course. They always are, the young ones."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Joel Varga, at the pyres in Eclipsed Taurajo, if you took him. He's joking. He says so twice.
    # -----------------------------------------------------------------------------------------------------------
    "mq3_joel_at_the_pyres": {
        "rizzik": {
            "label": "What about Rizzik?",
            "response": (
                "He sells a waterskin for what the quartermaster sells three for, and he laughs when the grunts pay "
                "it. Nobody in this camp likes him, and nobody would notice if he packed up one night. He keeps his "
                "money in a box under the cart, with a key on a string round his neck. He's got a lot of stock, too, "
                "good stuff, more than one goblin needs. Back home my uncle had a stall like that in the market hall, "
                "and I ran it for him every summer."
            ),
        },
        "sleeping": {
            "label": "Are you sleeping?",
            "response": (
                "Some nights, by the fire, if Bertrand's still up. When he goes to bed I lie there and listen to the "
                "camp, and it's so loud here, all the people breathing. In the cave it was only ever the five of us, "
                "and the pot. Bertrand gives me bread every night and I put it in my pack for later. There's a lot "
                "of bread in there now. I keep thinking I'll want it, and then I don't."
            ),
        },
        "the_idea": {
            "label": "What's the idea?",
            "response": (
                "Look at everyone in this camp, they're all skin and bone, the grunts and the braves and the brothers. "
                "And then there's Rizzik, who's eaten well every day of this war, and nobody in camp would miss him. "
                "Somebody could take his stall over and sell things at fair prices, and the camp would be better off "
                "for it, and better fed. That's all I'm saying, he's the only thing in Eclipsed Taurajo that isn't "
                "skin and bone. I'm joking, obviously. You know I'm joking."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Oleksandr "Sasha" Moroz, the night after the seal, with his crew at the pyres. Only on the seal path.
    # -----------------------------------------------------------------------------------------------------------
    "mq3_sashas_good_day": {
        "half_past_three": {
            "label": "What time is it in Kharkiv?",
            "response": (
                "Half past nine, which means she's asleep, or she would be, if it's still that kind of world back "
                "home. Tonight I've decided that it is. My daughter falls asleep in the middle of a sentence and "
                "finishes it in the morning, and her mother says she gets that from me. I'm going to sit here and "
                "think about her asleep, and not about anything else at all. Halyna asked me the time an hour ago, "
                "and she didn't even pretend it was for the instruments."
            ),
        },
        "the_party": {
            "label": "Is this what a Liquidator party looks like?",
            "response": (
                "This is a very good one, so you're lucky. Mykola brought the bottle, Jess brought the songs, and the "
                "cook brought something he swears is goat. We've got two cups between the four of us, and the rule is "
                "you drink and pass it and tell one true thing about home. Jess's true thing was that she hates "
                "bagpipes, which nobody believed. Mine was that I miss the trams, and they all laughed, because "
                "everybody misses the trams."
            ),
        },
        "after_bloodhoof": {
            "label": "What happens after Bloodhoof?",
            "response": (
                "If Bloodhoof's got another one of those pits, I'll seal it, and then Halyna will find me something "
                "else to seal, because that's the job. One day she'll run out of holes in the world, and I'll go and "
                "look for Kharkiv. The crew want to come with me, all of them, even Jess, who's never been east of "
                "Glasgow. That's a long way off, and there's a lot of mesa between here and there. Tonight it doesn't "
                "feel so far."
            ),
        },
    },
}
