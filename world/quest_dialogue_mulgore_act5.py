"""
Topic content for the DIALOGUE objectives in Mulgore's Act 5 (tools/mulgore_act5_quests.py). Same shape as
world/quest_dialogue_mulgore.py, merged in by world/quest_dialogue.py.

Halyna reads Sasha's notebook (the seal path), and Thrall walks the town. Leaders say "your planet"; the Earthborn say
Earth. VOICE: the earlier acts' rules exactly, and no narrator tics.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # Chief Liquidator Halyna Bondar, with Sasha's notebook, in Bloodhoof. Only on the seal path.
    # -----------------------------------------------------------------------------------------------------------
    "mq5_sashas_seal_work": {
        "the_notebook": {
            "label": "What's in the notebook?",
            "response": (
                "Four hundred and twelve seals, every one of them numbered, from the first one he drove at the "
                "Black Strand to the one under this town. He wrote down the ground and the weather and how long each "
                "spike took. Half the margins are drawings for his daughter, ships and trams and a cat with too many "
                "legs. He meant to post them home when the post ever started working again. I'll keep them until it "
                "does."
            ),
        },
        "his_crew": {
            "label": "How is his crew?",
            "response": (
                "Mykola hasn't said a word since, and Jess hasn't stopped talking, which is how they grieve, I "
                "suppose. They drove three seals this week without him and every one of them held. They keep his "
                "hammer in the tent, on its own hook, and nobody touches it. I've told them they can take as long as "
                "they need. They told me Sasha would have had them back at work by Tuesday, and they're right."
            ),
        },
        "the_last_page": {
            "label": "What does the last page say?",
            "response": (
                "It says, whoever's reading this, I'm sorry about the handwriting. Then it's a ward, the way he'd seal "
                "a rift if the rift were coming at you instead of sitting in the ground, worked out for a shield. At "
                "the bottom he wrote that it's the best thing he ever made and that nobody ever asked to see it. So "
                "I'm giving it to you, and you're going to use it."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Thrall, on the bench by Bloodhoof's totem, at the end of the south.
    # -----------------------------------------------------------------------------------------------------------
    "mq5_a_town_standing": {
        "the_town": {
            "label": "What do you make of Bloodhoof now?",
            "response": (
                "It's the first thing in Mulgore we've built instead of taken, and I'd forgotten how that feels. "
                "Kauth's bread is the best I've eaten since Orgrimmar, and I'll deny saying so if Grenna asks. Narm "
                "sends the fallen back to us on their feet, and the lodges have roofs. A year ago this was a demon's "
                "throne room. Now there's a class of eleven children in the old council lodge, and a postman."
            ),
        },
        "the_fire_that_went_out": {
            "label": "What about the fire we didn't reach?",
            "response": (
                "I watched it go out from the lookout, the same as you did. There was one relief party, and you "
                "chose, and the people you reached are alive because you did. Every commander learns that there's "
                "always a fire they don't reach. The ones worth following never stop counting it. Neither will I, and "
                "neither should you."
            ),
        },
        "the_west": {
            "label": "What's next?",
            "response": (
                "The west, the wells and the ridges and the old Venture mine, where Keiko says there are more fires "
                "than she can count. Some of the people out there have been surviving on their own for three years, "
                "and a few of them may not want to be found. Torvah's been quiet about the west, and that worries me. "
                "Rest tonight, and we'll talk about it when you're ready."
            ),
        },
    },
}
