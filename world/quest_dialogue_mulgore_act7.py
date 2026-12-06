"""
Topic content for the DIALOGUE objectives in Mulgore's Act 7 (tools/mulgore_act7_quests.py). Same shape as
world/quest_dialogue_mulgore.py, merged in by world/quest_dialogue.py.

Narm sings Thunderhorn's dead down, Thrall keeps watch over Grenna, and Torvah gives you the horn. TORVAH'S SECRET
STAYS SHUT (Kyle: quests never go past a quarter of Honored): he says he carried the horn up and back down, and nothing
about who was with him or what he found. VOICE: the earlier acts' rules exactly.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # Narm Skychaser, in Bloodhoof, with Thunderhorn's names.
    # -----------------------------------------------------------------------------------------------------------
    "mq7_names_at_the_well": {
        "the_names": {
            "label": "Who were they?",
            "response": (
                "Eleven of them, three families and an old hunter called Bram who'd outlived everyone he knew. The "
                "youngest was called Sora, and she'd carved her own name on the rim, very carefully, in letters "
                "too big for the stone. Bram carved the rest. He carved them in the order they arrived, and his own "
                "name's last."
            ),
        },
        "the_well": {
            "label": "What was it like at the well?",
            "response": (
                "Tell me, if you can, and I'll listen. Was the fire laid ready for the morning? Keiko says it was, "
                "and that tells me they were expecting another day. That's something to sing about too. They "
                "didn't give up, they ran out."
            ),
        },
        "the_pocket_nobody_reached": {
            "label": "Could we have got there in time?",
            "response": (
                "I've asked myself that about every grave at Red Rocks, and I've never got an answer worth having. "
                "We reached everyone we could reach, and some days that was everyone, and some days it wasn't. "
                "Sing for the ones you didn't reach, and then go and reach the next ones. That's all any of us can do."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Thrall, keeping watch over Grenna Splitjaw at the foot of the bluffs.
    # -----------------------------------------------------------------------------------------------------------
    "mq7_thralls_watch": {
        "grenna": {
            "label": "Tell me about Grenna.",
            "response": (
                "She was a pit fighter's daughter from the Valley of Strength, and she joined the guard at fourteen "
                "by lying about her age to a sergeant who knew perfectly well. She told me I was wrong in front of "
                "Saurfang once, and she was right, and Saurfang laughed for a week. I made her War-Captain the next "
                "day. She never let me forget why."
            ),
        },
        "the_foot": {
            "label": "Did she know what would happen?",
            "response": (
                "She knew it would come for whoever led, and she made very sure that was her. When I offered to go "
                "first, she told me the Warchief doesn't plant flags, he holds the ground after. Then she asked me to "
                "check the straps on her pauldron, which she'd never once asked anyone to do. She knew, I think."
            ),
        },
        "what_she_asked": {
            "label": "What did she ask of you?",
            "response": (
                "That it was worth it, the ground she held. So the camp goes up today, and the camp holds tonight, "
                "and when the way up opens, we go up it. She'd want the badge to go to you, because you were next "
                "to her and I wasn't. Keep it somewhere you'll see it."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Torvah Gloomwalker, at the edge of the siege camp, looking at the lifts.
    # -----------------------------------------------------------------------------------------------------------
    "mq7_the_horn": {
        "the_lifts": {
            "label": "What's up there?",
            "response": (
                "The bluffs, or what the eclipse has made of them. You've seen the rises from the road, and they're "
                "worse up close. The lifts used to carry traders and children and old women going to market. Now "
                "the pad's grown shut, and whatever's at the top is waiting for someone to try."
            ),
        },
        "the_fourth_attempt": {
            "label": "What happened on the fourth attempt?",
            "response": (
                "We went up, and I came down, and that's all I'll say about it today. Don't ask me again until we're "
                "standing at the top. It's not kept from you to be cruel. Some things can't be carried while you "
                "climb, and that's one of them."
            ),
        },
        "the_horn": {
            "label": "Why give the horn to me?",
            "response": (
                "Because it's never been blown, and every horn that was is on that thing's back in pieces. I carried "
                "it up and I carried it down, and I'd like someone else to carry it up the next time. When you blow "
                "it at the foot of the lifts, the Horn will follow you. All of us, every brave who'll stand."
            ),
        },
    },
}
