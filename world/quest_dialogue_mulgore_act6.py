"""
Topic content for the DIALOGUE objectives in Mulgore's Act 6 (tools/mulgore_act6_quests.py). Same shape as
world/quest_dialogue_mulgore.py, merged in by world/quest_dialogue.py.

Sinaya in Neyani's room, Gazzik making his case, and Torvah on the wall. TORVAH'S SECRET STAYS SHUT (Kyle: quests
never go past a quarter of Honored): Sinaya asks, Torvah deflects, nobody says what happened on the fourth attempt.
The ledger stays off screen, the cave survivors' rule. VOICE: the earlier acts' rules exactly.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # Sinaya Gloomwalker, in her daughter's room in Bloodhoof.
    # -----------------------------------------------------------------------------------------------------------
    "mq6_neyanis_room": {
        "her_room": {
            "label": "Tell me about Neyani.",
            "response": (
                "She wanted to be a druid from the time she could walk, and she wasn't patient about it. She'd sit "
                "out by the lake for hours trying to talk to the swoops, and come home furious when they didn't "
                "answer. Torvah used to carry her home on his shoulders, still arguing. Those are her seeds on the "
                "shelf, the ones she was going to plant when she came back."
            ),
        },
        "the_letter": {
            "label": "What did Torvah's letter say?",
            "response": (
                "It said she died well, on the fourth attempt, holding the line so the others could get out. It was "
                "four lines long, in his hand, and it's the only letter he's ever written me. A runner brought it to "
                "the well a month after. I've read it every night since, and every night it says a little less."
            ),
        },
        "torvah": {
            "label": "Why won't Torvah come in here?",
            "response": (
                "He says he's busy, and he's always busy when I'm near. He was never a man who hid from anything, "
                "not a fight, not me, not his own temper. Whatever's on him now, he's carrying it alone, and that's "
                "the part that frightens me. You'll tell me if he ever says anything, won't you?"
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Gazzik Sparkvein, at his desk, the ledger between you. The spare path.
    # -----------------------------------------------------------------------------------------------------------
    "mq6_spare_gazzik": {
        "the_deal": {
            "label": "How did the deal start?",
            "response": (
                "The first week, they came to the barricade and stood there, a lot of them, very patient. One of them "
                "could talk, after a fashion. One a month, it said, and nobody else gets touched. Every other "
                "pocket out west said no to something like that, and every other pocket out west is gone."
            ),
        },
        "the_names": {
            "label": "Why were they all Earthborn?",
            "response": (
                "You want me to say it was chance, and it wasn't. My crew followed me out of Ratchet, and the miners "
                "came in off the plains with nothing and nobody. When it's arithmetic, you count your own first. "
                "That's not a defence, it's just the truth, and you can do what you like with it."
            ),
        },
        "walking_out": {
            "label": "What happens if I let you go?",
            "response": (
                "My crew walks to Bloodhoof, and I open a stall that takes the scrap out here, because I know scrap "
                "better than anyone alive. The miners come too, and they'll never forgive me, and they shouldn't. "
                "You'll see me in the market every day. That's what sparing me costs you."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Torvah Gloomwalker, on Bloodhoof's patched palisade, looking north.
    # -----------------------------------------------------------------------------------------------------------
    "mq6_a_full_town": {
        "the_wall": {
            "label": "What do you make of the town now?",
            "response": (
                "It's louder than I remember, and fuller, and it smells of bread and forge smoke instead of the "
                "other thing. Three attempts walked past this town without stopping. We stopped, and we brought "
                "everyone home we could reach. That's the first thing in Mulgore I've done right in a long time."
            ),
        },
        "sinaya": {
            "label": "Are you going to talk to Sinaya?",
            "response": (
                "She knows where to find me, and she's been very patient about it. Don't ask me that again, please. "
                "There are things I'll tell her when I can tell them properly, and that's not today. Today's for the "
                "town."
            ),
        },
        "north": {
            "label": "What's next?",
            "response": (
                "The bluffs are next. You can see them from here when the eclipse thins, and I look every evening. Every "
                "attempt before this one went up that road without a town behind it. This time there's a town, and "
                "a horn, and you, and that'll have to be enough."
            ),
        },
    },
}
