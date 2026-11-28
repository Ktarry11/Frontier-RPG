# -*- coding: utf-8 -*-
"""Sheet 8: the Caelora start route (claude/recruit_art_prompts_sheet8.md), written one at a time as each is placed.

Kyle, 28 Nov 2026: eight new Earthborn companions from the White Expanse to Aurelion, "Woman near the capital, men at
the start", two tanks, two healers, two melee and two ranged, the level 3 healer a Witch Doctor. The art landed the same
day and is sliced. Pedro Alves (the healer) keeps his dispensary in Lumen Reach's Earthborn Lodge and Marcelo Ibanez
(melee) camps below the Fallen Arches. The other six are written when their zones are built.

The recruit-overhaul voice: whole sentences said out loud, no clipped fragments, no "it's not X, it's Y". Recruits are
strangers to each other, so nobody's text names another.
"""

TRAITS = {
    "pedro_witchdoctor": "Warm, unhurried and quietly brave. He hands everyone a cup of something hot, explains what's "
                         "in it whether they asked or not, and gets stubborn with anyone who won't rest.",
    "marcelo_barbarian": "Loud, quick and generous, with a temper that's over in a minute. He's the first one through "
                         "the door and the worst at waiting, and he talks about his daughter more than he means to.",
}

BATCH = {
"pedro_witchdoctor": dict(
    greeting="Sit down a minute, my friend, you look like you need it. Here, this one's lemon balm and a little "
             "ginger, and it's good for the nerves.",
    backstory=(
        "Pedro ran his family's herbal remedy stall in the Sao Jose market in Recife, the third generation behind the "
        "same counter. He was pulling the shutter down on a Friday evening when the light came, and he woke on a "
        "hillside of pale gold grass with his two cloth bags over his shoulders and the shutter key in his hand. Now "
        "he keeps a little dispensary in Lumen Reach, where the new Earthborn are brought, and most of them have had a "
        "cup of his tea before anything else. Up here his grandmother's recipes answer him, and something he can't "
        "see sits on his shoulder while he brews."),
    before=(
        "He grew up behind the counter of the stall, sorting dried leaves into paper twists before he could read. His "
        "grandmother knew a remedy for everything and a story to go with each one, and his mother kept the books.\n\n"
        "He tried an office job at an insurance company and lasted eighteen months. He came back the week his "
        "grandmother died and never left."),
    adjustment=(
        "The scholars found him brewing tea over a little fire on his third morning, and they were so taken with what "
        "it did for a burned apprentice that they haven't stopped asking him questions since.\n\n"
        "He lets them watch him work and write it all down, and he charges them in ingredients. What he hasn't got "
        "used to is the warm weight on his shoulder whenever the pot starts to boil."),
    now=(
        "He sees everyone who comes through the Earthborn Lodge: the frightened, the hurt and the ones who just need "
        "someone to talk to.\n\n"
        "He asks every new arrival the same question, whether they've seen a teacher from Recife with two boys. Then "
        "he makes them a cup of tea, and he always makes one more than there are people."),
    forward=(
        "He wants to find his family, or just to know they're all right.\n\n"
        "Before that, he wants to understand whatever sits on his shoulder when he brews. His grandmother always said "
        "she had a spirit that helped her, and he used to think it was one of her stories."),
    look=("Brazilian man, 40, medium build with a slightly round warm face, short curly black hair going grey at the "
          "temples, a short neat beard, warm brown skin, kind dark eyes. Earthy green witch doctor robes with "
          "feathers, beads and bone charms, a gnarled staff hung with herb bundles and vials, two cloth shoulder "
          "bags."),
),
"marcelo_barbarian": dict(
    greeting="Careful there, that whole arch is coming down one of these days, and I'd rather it didn't take you with "
             "it. I'm Marcelo, and I knock things down for a living.",
    backstory=(
        "Marcelo took condemned houses down by hand and by machine on the hills of Valparaiso, in Chile, from the day "
        "he left school at sixteen. He was on a Saturday shift, swinging a sledgehammer at the last wall of a "
        "burned-out house, when the light came. He woke on the White Expanse still holding the hammer, and the wall in "
        "front of him was a marble arch older than his whole country. Now he clears the rubble of the old monuments "
        "that have started cracking and falling, and he fights whatever climbs up out of the cloud with the same "
        "swing he used on walls."),
    before=(
        "He grew up on Cerro Baron in a house that leaned so badly you had to hold your plate at dinner. His father "
        "worked the docks, and Marcelo went straight onto the demolition crews.\n\n"
        "He had a daughter, Isidora, who lived with her mother in Vina del Mar. He saw her every other weekend, and "
        "he missed more of those weekends than he likes to admit."),
    adjustment=(
        "He didn't hit the arch. He sat down in the grass for a long time instead, and he hasn't told anyone what he "
        "did there.\n\n"
        "The Aetherian builders took him on the same week. They want every broken stone written down before it's "
        "moved, and he wants it moved before it falls on someone, so they argue every day and secretly like each "
        "other."),
    now=(
        "He camps in a tent on the slope below the Fallen Arches, because he says a man who knocks things down "
        "shouldn't sleep under a roof he didn't build.\n\n"
        "He knocks on every wall he passes to hear what's inside. Wherever he sits, he draws little stick figures in "
        "the dust without noticing he's doing it."),
    forward=(
        "He wants to see his daughter again and to be there every single weekend.\n\n"
        "Lately he's started wanting to build something, one thing that lasts, and that scares him more than the "
        "cloud does."),
    look=("Chilean man, 34, compact and athletic, short black hair, stubble, light olive skin, dark eyes, a quick grin. "
          "Barbarian leathers and fur over a sleeveless tunic, a heavy two-handed war hammer, a green felt-tip pen "
          "clipped to his collar and stick-figure doodles on one forearm."),
),
}
