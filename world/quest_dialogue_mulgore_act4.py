"""
Topic content for the DIALOGUE objectives in Mulgore's Act 4 (tools/mulgore_act4_quests.py). Same shape as
world/quest_dialogue_mulgore.py, merged in by world/quest_dialogue.py.

Bertrand's last night, and Grenna's count. Nobody's death is described, and nothing here is gory. Grenna knows nothing
of the fourth attempt (the Horn's ceiling). Leaders say "your planet"; the Earthborn say Earth. VOICE: the earlier
acts' rules exactly, and no narrator tics.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # Brother Bertrand Ashford, in the wounded tent by the gate, the night after the market.
    # -----------------------------------------------------------------------------------------------------------
    "mq4_the_long_night": {
        "the_tent": {
            "label": "How many of them will make it?",
            "response": (
                "More than would have if Danny hadn't gone back in, and fewer than I'd like. The grunt by the door will "
                "live, and the two tauren girls at the back, and probably the Sentinel with the arm. The rest are going "
                "to slip away before morning, and they know it, most of them. So I go round with the lamp and say their "
                "names, and hold a hand if they want one. That's the whole of it, really, and it's enough."
            ),
        },
        "danny": {
            "label": "Tell me about Danny.",
            "response": (
                "He came to me after Red Rocks, shaking so hard he couldn't hold his cup, and asked me if the Light "
                "minded him being scared. I told him the Light had never once minded anyone being scared. After that "
                "he walked the pyres with me most nights, and he talked the whole time, about his mother and his kids "
                "and the van. He went back in for that grunt because it was the same thing he'd always done. There's "
                "nothing about it I'd change, except the ending."
            ),
        },
        "the_morning": {
            "label": "Will you get some sleep?",
            "response": (
                "When the morning comes, I expect I will. Don't worry about me, there's nowhere I'd rather be than "
                "this tent tonight. The Commander will grumble that I wasn't at the front, and somebody should tell him "
                "I was exactly where the front was. Go on after the others now, they'll need you at the hall. Leave the "
                "lamp where it is, please, the man by the door doesn't like the dark."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # War-Captain Grenna Splitjaw, at Bloodhoof's totem, before she reads the names.
    # -----------------------------------------------------------------------------------------------------------
    "mq4_the_count": {
        "the_names": {
            "label": "Who are you reading last?",
            "response": (
                "Ottavin Serrane, who blew the gate and wouldn't let anyone else hold the levers. Hakan Duskhorn, who "
                "went through it first and held the breach until the army was past. Danny Whitlock, who went back into "
                "the market for one more. Brother Bertrand Ashford, who sat the night with the dying. Oleksandr Moroz, "
                "who went down under the town and sealed it so the door could hold. That's the order they fell in, and "
                "it's the order I'll read them."
            ),
        },
        "the_town": {
            "label": "What happens to Bloodhoof now?",
            "response": (
                "We hold it, first and always. The wall needs mending, and the hall needs cleaning out, and every "
                "lodge the demons grew into needs burning or rebuilding. Torvah's Horn is taking the town for its own, "
                "and nobody on the council has argued. It's not a home yet, not for anyone. Give it time and people, "
                "and it might be."
            ),
        },
        "what_next": {
            "label": "What comes after this?",
            "response": (
                "There are people out there in Mulgore still alive, tauren mostly, and some of your Earthborn, holed up "
                "wherever the demons haven't reached. Three years they've been hiding, and now there's a town to bring "
                "them to. That's the next job, and it'll take a while. The bluffs can wait until we're strong enough to "
                "go up them and come back down."
            ),
        },
    },
}
