"""
Topic content for the DIALOGUE objectives in Mulgore's Act 2 (tools/mulgore_act2_quests.py). Same shape as
world/quest_dialogue_mulgore.py, merged in by world/quest_dialogue.py.

THE HORN'S CEILING (Kyle, 5 Dec 2026): no quest says what the Unbroken Horn's Revered or Exalted lore holds. Longtread
talks about Torvah as he was before the bluffs fell, and about the silence since, and about nothing else, because he
knows nothing else. None of the five Act 2 allies dies, so their sit-downs carry no death flags. Leaders say "your
planet"; the Earthborn say Earth. VOICE: Act 1's rules exactly.
"""

QUEST_TOPICS = {
    # -----------------------------------------------------------------------------------------------------------
    # War-Captain Grenna Splitjaw, at the Horde's tents. Blunt, impatient, fair.
    # -----------------------------------------------------------------------------------------------------------
    "mq2_sit_with_grenna": {
        "the_road": {
            "label": "What was it like holding the Barrens road?",
            "response": (
                "Long, mostly, and loud at night. The road from the Crossroads south had raiders on it the day the "
                "worlds came together, and nobody in Orgrimmar had grunts to spare for it. They gave me forty, and the "
                "road was three days long. We built watch posts a day apart and lit fires on the hills so we could "
                "see each other, and when one post was hit, the other two came running. Every caravan got through for "
                "three years, though not every grunt did. Those are the ones I think about when I can't sleep, which "
                "here is every night."
            ),
        },
        "why_volunteer": {
            "label": "Why did you ask to come here?",
            "response": (
                "Because the road was safe, and a safe road doesn't need me. The Warchief sent word to Orgrimmar that "
                "he needed a captain who'd stop the council arguing and start the army walking. Half the captains in "
                "the city said they'd come once the camp was settled. Settled, they said, as though there were a "
                "season for it. I packed that night and walked here with sixty grunts behind me. They've complained "
                "the whole way, and not one of them turned back."
            ),
        },
        "the_ravine": {
            "label": "What do you know about Brambleblade Ravine?",
            "response": (
                "Only what the tauren tell me and what my scouts saw from the lip. Before the eclipse it was a canyon "
                "full of quillboar and thorn, and Hesk Thornmaw was their chieftain even then. Now the thorn's grown "
                "into the quillboar, or the quillboar into the thorn, and nobody can say where one stops. Every war "
                "band on these plains comes out of that ravine sooner or later. Break it, and the plains go quiet, and "
                "an army can walk south without being bled every mile of the way."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Elder Longtread, about Torvah. He knows Torvah as he was, and nothing of where he's been.
    # -----------------------------------------------------------------------------------------------------------
    "mq2_torvah_gloomwalker": {
        "who_he_was": {
            "label": "Who was Torvah before?",
            "response": (
                "A war chief of the Gloomwalker tribe, and a hard one, and loud with it. He laughed more than any "
                "tauren on the bluffs, and he argued with Cairne in council and then drank with him after. His braves "
                "would have followed him into the sea, and some of them nearly did, once, at Feralas. When the bluffs "
                "fell, nobody saw him come down, and nobody found him either. We sang for him with the rest, and I "
                "thought I'd never hear that laugh again. Looking at him now, I don't think I will."
            ),
        },
        "the_silence": {
            "label": "Why won't he talk?",
            "response": (
                "He talks, a little, when he has something to ask for. He won't talk about the last three years, or "
                "about anyone he knew, or about what he's going to do. When I said Cairne's name to him, he looked at "
                "the fire until I stopped. Grief does that to some, and I've seen it in braves who came back from "
                "worse places than these plains. Something else is in it too, though, and that part I don't "
                "recognise. Give him time, and don't push, because I don't think he'd forgive anyone who did."
            ),
        },
        "the_horn": {
            "label": "What is the horn he carries?",
            "response": (
                "A war horn, cut from something far bigger than a kodo and bound in black iron, and I've never seen "
                "it before tonight. He sleeps with one hand on it, the guards tell me, and he hasn't sounded it once. "
                "I asked him where it came from, and he told me it isn't time. Time for what, I asked, and he got up "
                "and walked to the wall. Whatever the horn is, it's the reason he came back, and I'll learn that when "
                "he decides I should."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Sylvorin Mossmantle, Aelyra's warden, by the Emerald camp's fire. Slow, wary, kind.
    # -----------------------------------------------------------------------------------------------------------
    "mq2_sit_with_sylvorin": {
        "felwood": {
            "label": "What was Felwood like?",
            "response": (
                "Sick, all of it, the trees and the water and the animals that drank it. The Legion's fel came up "
                "through the roots before the worlds came together, and it came up worse afterwards. We cut it back a "
                "glade at a time, and every glade we cleansed, two more went bad behind us. Three years ago I'd have "
                "told you we were losing, and I'd have been right. We're losing more slowly now, and in Felwood that "
                "counts as a victory."
            ),
        },
        "the_bear": {
            "label": "Why won't you take bear form here?",
            "response": (
                "Because the bear is the oldest part of me, and something here wants it. When I reach for that shape, "
                "I feel the growth under the grass turn toward me the way a dog turns toward a voice it knows. In "
                "Felwood the fel only ever wanted to burn me. This growth wants to keep me, and that frightens me far "
                "more. A druid who loses his bear becomes something else, and I've seen what. So I fight with a staff "
                "and two old legs, and I'm slower, but I'm still Sylvorin."
            ),
        },
        "what_the_growth_said": {
            "label": "What did the growth say to you?",
            "response": (
                "It didn't speak, not in words, but it knew the bear's name. Every druid's bear has one, given in the "
                "Dream when the shape is first taken, and nobody says it aloud, ever. When I held the heartwood and "
                "the cutting together, I heard it in my head, said kindly, the way a mother would call a child in from "
                "the dark. Whatever is under these plains, it's been waiting for someone to come home to it. The Arch "
                "Druid wants me to write that down, and I've told her I'd rather not."
            ),
        },
    },

    # -----------------------------------------------------------------------------------------------------------
    # Thrall, at the council lodge, the night before the march.
    # -----------------------------------------------------------------------------------------------------------
    "mq2_the_road_south": {
        "the_door_wont_carry_us": {
            "label": "Why can't Velanthe's portal carry the army?",
            "response": (
                "Because a door is only as wide as its anchors, and hers will be narrow even when it's finished. "
                "Velanthe says she can send a handful through at a time, if the crystal holds and if Halyna is wrong. "
                "Neither of those is a thing I'd stake an army on. Bloodhoof is held by demons, and a handful walking "
                "out of a portal into the middle of them is a handful of funerals. We'll use her door when we hold the "
                "far side, and not before. Until then, the army walks."
            ),
        },
        "keikos_road": {
            "label": "Can Keiko really lead the army through the plains?",
            "response": (
                "She's walked every one of them in her sleep, and every place she's sent you to was where she said it "
                "would be. On your planet she found lost people in the mountains, and she tells me this isn't so "
                "different. I don't understand why she can see these plains when the rest of us only dream of a red "
                "field. Ingrid doesn't understand it either, which worries her more than it worries me. A scout who "
                "knows the way is worth more than a scout who knows why, and I'll take her."
            ),
        },
        "the_horn_goes_first": {
            "label": "Why does Torvah's Horn walk at the front?",
            "response": (
                "Because he asked to, and because nobody else could have stopped him. He came out of the dark alone, "
                "and he's gathered braves who'd follow him anywhere in less than a week. Longtread trusts him, though "
                "he won't say why, and Longtread's trust has never been wasted. Something drives that man south harder "
                "than anything drives the rest of us. We'll let him go first, and we'll watch his back, and one day "
                "he'll tell us what he's walking toward."
            ),
        },
    },
}
