"""
World chains, the endgame set (Kyle, 9 Dec 2026): "we need to ensure that quests are linked around the world and we
still have variety and multi-zone quests or chains (this is more prevalent at high level! Since quest level wont go up
much but we have so many 50+ zones we can form massive quests that unlock rare items, special things etc!)"

Four long chains across the 55-60 zones. Each one:
  - starts from a monster drop, and the drop only falls once the player has finished two other zones' stories (the
    first step's requires; world/quest_manager.still_needs_item gates a starter on its quest being unlocked), the
    Linken's Sword shape Kyle asked for;
  - walks four or five zones, on more than one continent where it can;
  - ends in a choice of three named epics and a title (tools/build_collection.py reads the titles back).

The endings are spread the way the recruits' are: one hopeful, one sad, one still unknown, one happy.
Same bar as the rest of the world chains (tools/build_world_chains.py). Added to CHAINS by world_chains_content.py.
"""


def add_endgame(CHAINS, T):
    # =================================================================================================================
    # THE LONG COUNT (59-60): Eastern Plaguelands -> Ariden's Watch -> Light's Hope -> Darrowshire -> the Bulwark ->
    # Ariden's Watch. Opens once Deadwind's Board of Names is read and the Ossifier is dead. A ghoul in Darrowshire
    # wears a liquidator's dosimeter scratched with a name: Petro Hnatiuk, Halyna Bondar's father's shift partner on
    # the Chernobyl roof in 1986. The Dawn's book says he walked out of the field hospital alive; his camp in
    # Darrowshire's chapel cellar says he went west; he's alive at the Bulwark, counting the Forsaken's pyre smoke with
    # a pencil. His readings say the plague isn't the Seep's cousin, so nobody from the Watch need walk north. He won't
    # come to Deadwind: he's walking west to look for his wife. Hopeful.
    # =================================================================================================================
    CHAINS["the_long_count"] = dict(
        title=("{name} of the Long Count", "Earned carrying Petro Hnatiuk's notebook home to Ariden's Watch."),
        people=[
            ("wc_petro_hnatiuk", "Petro Hnatiuk", "The Bulwark", 78, 72, "human", "male", 5,
             "Twelve pyres a day the Forsaken burn here, and I sit with every one of them. They think I'm praying, and "
             "I let them, because counting is a kind of praying if you do it long enough."),
        ],
        items={
            "wc_hnatiuk_dosimeter": (
                "A Liquidator's Dosimeter",
                "An old dosimeter in green-painted steel, in a leather case cracked and shaped to somebody's hand. Two "
                "words are scratched into the back in Cyrillic, and under them again in careful Latin letters: Hnatiuk, "
                "Slavutych."),
            "wc_count_halyna_letter": (
                "Halyna's Letter to the Dawn",
                "Two pages in Luiz Ferreira's neat hand describing Petro Hnatiuk from his white moustache to his bad "
                "left knee. Halyna Bondar signed the bottom so hard that the pen went through the paper."),
            "wc_count_notebook": (
                "Petro's Notebook",
                "A cheap notebook in oilcloth, every page ruled into columns of date, place and reading, and every "
                "reading a zero. Inside the front cover is a letter in Ukrainian, written small to fit."),
        },
        fights={
            "wc_count_darrowshire": dict(
                zone="Eastern Plaguelands East", sub="Darrowshire", level=60, scales=False,
                waves=[["Darrowshire Ghoul", "Darrowshire Ghoul"],
                       ["Carrion Bat", "Darrowshire Ghoul", "Carrion Bat"],
                       ["Plague-Rotted Bear", "Darrowshire Ghoul", "Darrowshire Ghoul"]],
                intro=("The cellar door under Darrowshire's old chapel hangs open, and a tarp is stretched across the "
                       "stairs to keep the rain out. Somebody has lived down there, with a camp stove, a cot and a row "
                       "of tins lined up by size. The ghouls in the street have smelled the same thing you have, and "
                       "they're coming back for the rest of it."),
                between=["The ghouls drag at the tarp and the stove goes over with a clang. Bats come down out of "
                         "the chapel roof to see what the noise is.",
                         "A plague-rotted bear shoulders in through the chapel door, too big for it, and two more "
                         "ghouls come down the stairs behind it."],
                won=("The cellar's quiet again. There's no body on the cot and no bones under it. Tucked behind a "
                     "loose stone by the stove is a notebook wrapped in oilcloth, every page ruled into columns of "
                     "date, place and reading, and every reading a zero. The last page isn't a reading. It's a note "
                     "in Ukrainian with careful English underneath, saying he's gone west to the Bulwark because the "
                     "Forsaken burn their dead there and somebody ought to count the smoke."),
                where="the camp under Darrowshire's chapel"),
        },
        quests=[
            dict(id="wc_count_counter", title="A Counter From Slavutych", giver="item:wc_hnatiuk_dosimeter",
                 turn_in="dw_halyna", zone="Eastern Plaguelands East", level=59,
                 requires=["dw_the_board_of_names", "ple_the_ossifier"],
                 starter=dict(item="wc_hnatiuk_dosimeter", drops={"Darrowshire Ghoul": 0.07}),
                 desc=("The ghoul had it on a cord round what was left of its neck, the way a man wears something he's "
                       "afraid of losing. It's a dosimeter, an old one in green-painted steel, and the needle is stuck "
                       "at the bottom of the dial. Somebody has scratched two words into the back in Cyrillic, and "
                       "under them the same words again in careful Latin letters: Hnatiuk, Slavutych. Ariden's Watch "
                       "in Deadwind Pass is the only place you know where people carry these on purpose. Chief "
                       "Liquidator Halyna Bondar came from Slavutych, and she'll know what this is."),
                 objectives=[{"type": "deliver", "target": "wc_hnatiuk_dosimeter", "count": 1,
                              "label": "Take the dosimeter to Halyna Bondar at Ariden's Watch"}],
                 accept=("The leather is warm from the ghoul's chest and it smells of the Plaguelands. Whoever wore "
                         "this wore it every day for years, until the case took the shape of his hand. Halyna Bondar "
                         "keeps the board of names by the pyre at Ariden's Watch."),
                 done=("Where did you get this? No, tell me after, give me a minute first. It's a DP-5, the same as "
                       "my father's, and that's Uncle Petro's name on the back, scratched with the same nail he used "
                       "to clean his pipe. He sat at our kitchen table every Sunday of my life.")),
            dict(id="wc_count_petro", title="Uncle Petro", giver="dw_halyna", turn_in="dw_halyna",
                 zone="Ariden's Watch", level=59,
                 desc=("The dosimeter you took off a ghoul in Darrowshire belonged to Petro Hnatiuk, who worked the same "
                       "shifts as Halyna Bondar's father at Chernobyl in 1986 and lived two doors down from them in "
                       "Slavutych. Halyna hasn't sat down since you handed it over. She keeps opening the case to look "
                       "at the needle, as if it might tell her something. She'd like to talk about him, and she'd like "
                       "to work out whether the ghoul that wore it was him. Sit with her and listen."),
                 objectives=[{"type": "dialogue", "topics": ["who_petro", "the_counter", "where_he_went"],
                              "label": "Hear Halyna Bondar out about Petro Hnatiuk"}],
                 topics={
                     "who_petro": T(
                         "Who was Petro Hnatiuk?",
                         "He was my father's partner on the roof shifts in eighty-six, when they cleared the graphite "
                         "by hand, ninety seconds at a time. After that they lived two doors apart in Slavutych for "
                         "thirty years, and he came for tea every Sunday and lost to Mykola at chess on purpose. When "
                         "my father died, Petro carried the coffin at the front on the left, and he wouldn't let "
                         "anybody take his place. He was seventy-one the last time I saw him, and he still walked to "
                         "the river every morning."),
                     "the_counter": T(
                         "Why would he still carry a dosimeter?",
                         "Every man who worked the roof kept his counter, because the state never told them what "
                         "they'd taken in and the counter was the only thing that knew. My father kept his on the "
                         "shelf, but Petro wore his every day, even to church. He said if it ever moved he wanted to "
                         "be the first to know. So if a ghoul had it round its neck, either it took it off him or it "
                         "was him, and I can't stop thinking about which."),
                     "where_he_went": T(
                         "Where would he have gone?",
                         "If he came through, he'd have gone where the dead are, because that's what we were trained "
                         "to do and he never stopped. The Plaguelands are full of the dead, so of course he walked "
                         "into them with a counter round his neck. The Argent Dawn keeps a book at Light's Hope of "
                         "every soul they bury or take in, and the Earthborn there all know each other. If his name "
                         "is written anywhere, it's in that book."),
                 },
                 accept=("Sit, please, there's tea in the pot and it's even hot. I need to say his name out loud to "
                         "somebody who'll listen, and the crew all knew my father, so they'll only look at me. Ask me "
                         "anything you like."),
                 done=("I can't leave the Watch, not with the pyre and the wheel and the readings to take. Luiz has "
                       "offered to write to the Dawn for me, because my hands won't hold a pen steady this morning. Go "
                       "and see him before he changes his mind about my handwriting.")),
            dict(id="wc_count_letter", title="A Letter to the Dawn", giver="dw_luiz",
                 turn_in="lhc_tf_highelf_scribe", zone="Ariden's Watch", level=59, grant=["wc_count_halyna_letter"],
                 desc=("Luiz Ferreira has written out a letter for Halyna Bondar, describing Petro Hnatiuk as she "
                       "remembers him: a tall old man with a white moustache, a bad left knee and a dosimeter he'd "
                       "never take off. It's addressed to the keeper of the great book at Light's Hope Chapel, where "
                       "the Argent Dawn writes down every soul it buries or takes in. Halyna signed it herself. Luiz "
                       "knows the road east, and he knows what the Plaguelands do to old men, and he isn't hopeful. "
                       "He'd like you to carry it all the same."),
                 objectives=[{"type": "deliver", "target": "wc_count_halyna_letter", "count": 1,
                              "label": "Take Halyna's letter to Scribe Elandria Sunfall at Light's Hope Chapel"}],
                 accept=("In Goiania, after the powder, my family spent a year writing to hospitals to find out who'd "
                         "been taken where. Most of the answers were bad, and every one of them was better than not "
                         "knowing. Take it to the scribe at Light's Hope, and wait while she reads the book."),
                 done=("A man from Earth with a counter round his neck and a bad knee. I don't need the book for that "
                       "one, because I remember him, though I'll find his line all the same. He gave the nurses a "
                       "dreadful time.")),
            dict(id="wc_count_book", title="The Fourth Volume", giver="lhc_tf_highelf_scribe",
                 turn_in="lhc_tf_highelf_scribe", zone="Light's Hope Chapel", level=59,
                 desc=("Scribe Elandria Sunfall keeps the great book at Light's Hope, where every soul the Dawn lays "
                       "to rest or takes in gets a line. She remembers Petro Hnatiuk without looking, and she's found "
                       "his line anyway, in the fourth volume, from the end of last winter. It isn't a burial. He came "
                       "into the field hospital with plague fever and walked out of it against the nurses' advice. Ask "
                       "her what the book says and what she remembers."),
                 objectives=[{"type": "dialogue", "topics": ["the_entry", "the_hospital", "darrowshire"],
                              "label": "Ask Scribe Elandria what the book says about Petro"}],
                 topics={
                     "the_entry": T(
                         "What does his line say?",
                         "Petro Hnatiuk, Earthborn, of a town called Slavutych, brought in from the road with the "
                         "fever. Underneath it, in Sergeant Reyes's hand, it says he left against advice. There's no "
                         "line after that, which in this book is good news, because the dead get two lines and the "
                         "living get one. Whatever the ghoul in Darrowshire was, the book says it wasn't him when he "
                         "walked out of here."),
                     "the_hospital": T(
                         "What was he like in the hospital?",
                         "He argued with everyone, in three languages, none of them Thalassian. He wanted to know why "
                         "nobody here measured the plague, and he wouldn't believe that it can't be measured the way "
                         "his poison could. Hannah Schulz nursed him, and she says he held his counter up to every "
                         "patient on the ward and wrote the numbers in a little notebook. The numbers were all zero, "
                         "and that made him angrier."),
                     "darrowshire": T(
                         "Where did he go when he left?",
                         "Hannah would know better than I would, because she was the one he talked to at night. She "
                         "told me he'd decided Darrowshire was hot, which was his word for it, and that he'd go there "
                         "and prove the plague and his poison were cousins. The Dawn doesn't let anybody walk to "
                         "Darrowshire alone, and he went anyway. Hannah's at the far end of the infirmary, changing "
                         "dressings."),
                 },
                 accept=("The fourth volume's on the stand, and I've marked the page with a ribbon. Sit down, the "
                         "book isn't going anywhere and neither are you."),
                 done=("Go and find Hannah, she'll be glad somebody's asking after him. She was fond of him, I think, "
                       "though she'd never have said so to his face.")),
            dict(id="wc_count_numbers", title="What He Was Counting", giver="lhc_tf_earth_nurse",
                 turn_in="lhc_tf_earth_nurse", zone="Light's Hope Chapel", level=59,
                 desc=("Hannah Schulz nursed Petro Hnatiuk through the plague fever last winter, and he told her his "
                       "plan the night before he walked out. He meant to set up in Darrowshire, where the ghouls are "
                       "thickest, and take a reading off every one of them until the needle moved. She'd like to know "
                       "whether he's still out there, and she can't go herself, because she's the only nurse on nights. "
                       "The ghouls round the old town keep its streets full. Thin them out and look for an old man's "
                       "camp."),
                 objectives=[{"type": "kill", "target": "Darrowshire Ghoul", "count": 10,
                              "zone": "Eastern Plaguelands East", "label": "Kill ghouls in the streets of Darrowshire"},
                             {"type": "explore", "target": "Eastern Plaguelands East", "sub": "Darrowshire",
                              "radius": 8, "count": 1, "label": "Search Darrowshire for Petro's camp"}],
                 accept=("Twenty years nursing in Hamburg, and I never had a patient argue with me about physics at "
                         "three in the morning. He made me promise not to tell Sergeant Reyes where he was going, and "
                         "I kept it, which I've been sorry for ever since. Darrowshire's south of the lake road, past "
                         "the ruined farms."),
                 done=("Under the old chapel, you say, with a tarp and a little stove? That's him, he told me he "
                       "wanted a roof the Light had blessed once. But you didn't find him, and the ghouls have been "
                       "through his things, and I don't like that at all.")),
            dict(id="wc_count_camp", title="The Camp Under the Chapel", giver="lhc_tf_earth_nurse",
                 turn_in="wc_petro_hnatiuk", zone="Light's Hope Chapel", level=60,
                 desc=("Petro Hnatiuk's camp is in the cellar under Darrowshire's old chapel, and the ghouls have been "
                       "in and out of it since he left. Hannah Schulz wants it cleared and searched properly, because "
                       "he'd never have left his notebook behind on purpose. If he's down there, she'd rather know, and "
                       "she'd rather it was somebody kind who found him. Go back to Darrowshire and clear the chapel "
                       "cellar. Whatever you find there, follow it."),
                 objectives=[{"type": "fight", "target": "wc_count_darrowshire", "count": 1,
                              "label": "Clear the camp under Darrowshire's chapel"}],
                 accept=("If you find out where he went, don't come back here to tell me first. Go straight to him, "
                         "and send word with the hawks after, and I'll sleep for the first time in a week. What I can't "
                         "bear is another night of not knowing."),
                 done=("You've got my notebook, so you've been in my cellar, and you've got the face of somebody who "
                       "expected to find me dead in it. Sit down, I'm not dead, I'm counting. The ghouls came in one "
                       "night and I went out the back with nothing but my knees, and I've been sitting by these pyres "
                       "for a month with no counter, which is like a priest without a book.")),
            dict(id="wc_count_smoke", title="Counting the Smoke", giver="wc_petro_hnatiuk",
                 turn_in="wc_petro_hnatiuk", zone="The Bulwark", level=60,
                 desc=("Petro Hnatiuk is alive, seventy-four, and sitting on a crate by the Forsaken's pyre in the "
                       "Bulwark with a pencil and no counter. He worked the roof at Chernobyl in 1986 beside Halyna "
                       "Bondar's father, and he's spent three years walking into places where the dead are, because "
                       "nobody ever told him to stop. He's read his own notebook back to front twice since you gave it "
                       "to him. He wants to know about Halyna, and he's got something to say about the numbers. Sit "
                       "with him by the fire."),
                 objectives=[{"type": "dialogue", "topics": ["halyna", "the_readings", "why_not_go"],
                              "label": "Sit with Petro Hnatiuk by the pyre"}],
                 topics={
                     "halyna": T(
                         "Halyna's alive, and she's looking for you.",
                         "Little Halya, running a crew, of course she is, she ordered her father about when she was "
                         "six. And Mykola with her, I suppose? No, I can see it on your face, so don't tell me yet. "
                         "When I didn't know if they were alive I'd have walked to the end of the world to find them, "
                         "and now I find I'm frightened to. It's a stupid thing for an old man to be frightened of."),
                     "the_readings": T(
                         "What do the numbers say?",
                         "They say zero on every page, from Light's Hope to Darrowshire to these fires here. The "
                         "plague isn't our poison, not a cousin and not a neighbour, and a counter can't see it any "
                         "more than it can see a cold. That matters, because Halya's people will hear about the "
                         "Plaguelands, and some brave fool will walk north with a counter to check. My book says they "
                         "don't need to, and I'd like her to have it."),
                     "why_not_go": T(
                         "Why not go to Deadwind yourself?",
                         "Because I did one of those already, in eighty-six, and I'm not doing two. Halya's built "
                         "herself a second Chernobyl in a mountain pass and she's standing in the middle of it, and "
                         "I'd sit at her table and see her father in every corner. My Oksana is somewhere west of "
                         "here, I think, if she came through at all, and I'm walking toward the sea one town at a "
                         "time. Tell Halya I'll write, and that I mean it."),
                 },
                 accept=("Sit on that crate, it's the dry one. The Forsaken don't mind me here, and I think they like "
                         "that somebody watches the smoke with them."),
                 done=("Then that's settled, and I'm glad it was you who came and not a letter. Give me a minute to "
                       "write in the front of the book. My hand's not what it was, and Halya always complained about "
                       "it.")),
            dict(id="wc_count_home", title="Gone West", giver="wc_petro_hnatiuk", turn_in="dw_halyna",
                 zone="The Bulwark", level=60, grant=["wc_count_notebook"],
                 desc=("Petro Hnatiuk has given you his notebook, every reading from Light's Hope to Darrowshire to "
                       "the pyres at the Bulwark, and inside the front cover he's written a letter to Halyna Bondar in "
                       "Ukrainian. The numbers say the plague isn't the Seep's cousin, and nobody from Ariden's Watch "
                       "need ever walk north to check. He isn't coming with it. He's walking west to look for his wife, "
                       "one town at a time, and he means to write. Carry his book home to Halyna in Deadwind Pass."),
                 objectives=[{"type": "deliver", "target": "wc_count_notebook", "count": 1,
                              "label": "Take Petro's notebook to Halyna Bondar at Ariden's Watch"}],
                 accept=("Tell her I'm sorry I wasn't at the table that last Sunday, when the world came apart. And "
                         "tell her the knee's fine. It isn't, but tell her anyway."),
                 done=("He's alive, and he's walking to the sea with no counter and a bad knee, of course he is. Read "
                       "me the last page, please, I can't see it properly just now. I'm going to put his book on the "
                       "board by the pyre, open, so everybody who comes into this camp knows they don't have to walk "
                       "north. Thank you for bringing a living name home for once."),
                 rewards=[
                     dict(slot="chest", kind="armor", type="leather", ident="bear", name="Hnatiuk's Roof Coat", icon="gear_inv_chest_leather_03",
                          flavour="A liquidator's canvas coat lined with sheet lead, worn thin at the shoulder where "
                                  "the strap of a counter rubbed for thirty years."),
                     dict(slot="hands", kind="armor", type="plate", ident="strength_crit",
                          name="Ninety-Second Gauntlets", icon="gear_inv_gauntlets_26",
                          flavour="Work gloves cased in thorium plate, made at Ariden's Watch for the stopped "
                                  "gallery, where nobody stays longer than a minute and a half."),
                     dict(slot="wand", kind="weapon", type="wand", ident="caster_crit", name="The Needle at Zero", icon="gear_inv_wand_01",
                          flavour="A rod of seep-glass bound in a dosimeter's steel housing. The needle in its window "
                                  "never moves, and the liquidators say that's the point."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE LAST FACE (56-57): Winterspring West -> Timbermaw Hold -> Moonglade -> Winterfall Village -> Timbermaw Hold.
    # Opens once the Hold's deep gate is open and Felwood's Unbound is dead (the rot's whole story, both ends of it). A
    # Winterfall mystic carries a Timbermaw totem with the Ashpaw family's paw on its base: Carver Bennik made it for
    # his brother Dellik, who went north to trade the winter before the world changed and was cut off when the
    # tunnel's north mouth fell. The moonwell lifts the sap out clean and shows a second pair of hands that fought it.
    # Dellik is dead in a pen at Winterfall Village, holding a half-carved face of his brother. The yard totem Bennik's
    # been waiting a year to finish gets its last face. Sad.
    # =================================================================================================================
    CHAINS["the_last_face"] = dict(
        title=("{name}, Friend of the Ashpaw", "Earned bringing Dellik Ashpaw's story home to Timbermaw Hold."),
        people=[],
        items={
            "wc_ashpaw_totem": (
                "A Totem in Timbermaw Style",
                "A hand-high totem of pale birch with a bear's face at the top and a paw mark burned into the base. "
                "The Winterfall have rubbed black sap into the cuts, but the carving underneath is careful and old."),
            "wc_ashpaw_totem_wrapped": (
                "Dellik's Totem, Wrapped",
                "Bennik's birch totem for his brother, black sap still in the cuts, wrapped in clean wool and tied with "
                "a braided cord in the Ashpaw family's colours."),
        },
        fights={
            "wc_ash_village": dict(
                zone="Winterspring East", sub="Winterfall Village", level=57, scales=False,
                waves=[["Winterfall Runner", "Winterfall Ravager"],
                       ["Winterfall Mystic", "Winterfall Ravager", "Winterfall Runner"],
                       ["Winterfall Rot-Tender", "Winterfall Ravager", "Winterfall Mystic"]],
                intro=("The Winterfall village sits low by the creek behind a fence of sharpened birch, and there's a "
                       "pen at the back with a roof of hides. The fire in the middle is burning black, and the furbolgs "
                       "round it are passing a pot of sap from hand to hand. They see you at the fence, and they don't "
                       "wait to ask why you've come."),
                between=["The runners go down and a mystic starts shrieking at the fire, and more Winterfall come out "
                         "of the huts with their eyes gone dark.",
                         "A rot-tender comes out of the pen at the back carrying a clay pot, and the last of the "
                         "village closes round you."],
                won=("The village is quiet except for the creek. In the pen at the back, under the hide roof, a "
                     "Timbermaw lies curled on his side in the straw, a long time dead, his fur grey with sap. He's "
                     "holding a carving in both paws, a small bear's face, half finished, with a scar cut across its "
                     "lip. Round the base, over and over, he's scratched the same Timbermaw sign, and the sign is his "
                     "own name."),
                where="the pen behind Winterfall Village"),
        },
        quests=[
            dict(id="wc_ash_totem", title="A Totem in Timbermaw Style", giver="item:wc_ashpaw_totem",
                 turn_in="th_carver", zone="Winterspring West", level=56,
                 requires=["az_open_the_deep_gate", "fw_the_unbound"],
                 starter=dict(item="wc_ashpaw_totem", drops={"Winterfall Mystic": 0.08, "Winterfall Ravager": 0.05}),
                 desc=("The Winterfall you took it from had it tied to a staff, the way their mystics carry a fetish, "
                       "but it isn't a Winterfall fetish. It's a Timbermaw totem in pale birch, with a bear's face at "
                       "the top and a paw mark burned into the base, and the black sap smeared into its cuts can't "
                       "hide how carefully it was made. The paw mark isn't the Hold's sign, it's a family's. Carver "
                       "Bennik Ashpaw carves most of the totems Timbermaw Hold gives away. He'll know whose paw this "
                       "is."),
                 objectives=[{"type": "deliver", "target": "wc_ashpaw_totem", "count": 1,
                              "label": "Take the totem to Carver Bennik Ashpaw in Timbermaw Hold"}],
                 accept=("The sap's still tacky, and it stains your fingers grey. Wrap it in something before "
                         "it goes in your pack. Bennik works in the Carvers' Quarter of Timbermaw Hold, in Azshara."),
                 done=("That's my paw on the base, that's my mark, I burned it in with a nail when I was young enough "
                       "to think a carver needed a sign. I carved this for my brother Dellik, the winter he went north "
                       "to the Winterfall. Where did you get it? Tell me slowly.")),
            dict(id="wc_ash_dellik", title="Dellik Ashpaw", giver="th_carver", turn_in="th_carver",
                 zone="Timbermaw Hold", level=56,
                 desc=("Carver Bennik Ashpaw made the totem you took off the Winterfall for his younger brother, "
                       "Dellik, the winter Dellik went north to trade with them. That was before the rot came up, and "
                       "before the world changed and the tunnel's north mouth fell in and cut the Hold off from "
                       "Winterspring. Bennik hasn't heard a word of him since. He's put his chisel down for the first "
                       "time anyone in the Carvers' Quarter can remember. Hear him out."),
                 objectives=[{"type": "dialogue", "topics": ["dellik", "the_north", "the_sap"],
                              "label": "Hear Carver Bennik out about his brother"}],
                 topics={
                     "dellik": T(
                         "Tell me about Dellik.",
                         "He's the younger one, the one who talks, and the Hold was never loud enough for him. He "
                         "carried word and honey and carvings up and down the tunnel for the Elders, and he liked the "
                         "Winterfall better than most of us, because they laughed more. He used to say I carved like "
                         "an old furbolg and he lived like a young one. I told him one of us had to be the old one."),
                     "the_north": T(
                         "Why did he go north?",
                         "Trade, he said, and a Winterfall girl called Selu, which he didn't say, but I've got eyes. "
                         "He went up the tunnel with a pack of my carvings to swap for furs, and he meant to be back by "
                         "the thaw. The thaw came and the world changed with it, and the north mouth of the tunnel "
                         "fell in. After that there was no road to Winterspring a furbolg could walk in a season."),
                     "the_sap": T(
                         "Could he have taken the sap?",
                         "You've seen what the rot does, you went down the deep gate with the Elder's blessing. If "
                         "the Winterfall drank black sap, Dellik drank it with them, because he'd never sit apart from "
                         "a fire he'd been welcomed at. But a mystic was carrying my totem, not wearing it, and that "
                         "sticks in me. Dellik wouldn't have given it away, not even rotten."),
                 },
                 accept=("Sit on the bench and mind the shavings. I've had a chisel in my hand since I was a cub, and "
                         "I find I can't pick it up this morning. Ask me what you like about him."),
                 done=("If anything in the world can tell me whether my brother's still my brother, it's moonwell "
                       "water. The night elves in Moonglade say it shows a thing as it truly is. I'd go myself, but the "
                       "Elders want the yard totem finished, and my hands aren't any use to anybody today.")),
            dict(id="wc_ash_moonwell", title="Moonwell Water", giver="th_carver", turn_in="mg_moonwell_keeper",
                 zone="Timbermaw Hold", level=56, grant=["wc_ashpaw_totem_wrapped"],
                 desc=("Carver Bennik Ashpaw wants his brother's totem washed in Moonglade's great moonwell. The night "
                       "elves say the water shows a thing as it truly is, and a carving keeps something of the hands "
                       "that held it last. If Dellik went over to the rot, the water will say so, and if he didn't, "
                       "it'll say that too. Bennik has wrapped the totem in clean wool and tied it with the Ashpaw "
                       "cord. Take it to Moonwell Keeper Aedris Silverbrook in Moonglade."),
                 objectives=[{"type": "deliver", "target": "wc_ashpaw_totem_wrapped", "count": 1,
                              "label": "Take Dellik's totem to Moonwell Keeper Aedris in Moonglade"}],
                 accept=("Hold it upright, the way you'd carry a sleeping cub. I've tied it with the family cord, so "
                         "the Keeper will know it's sent with leave. Whatever the water says, I want to hear it from "
                         "you and not from a letter."),
                 done=("A Timbermaw carving with Winterfall sap in the cuts and a family cord round it. Set it on the "
                       "stone by the water, gently, and don't touch it again until I say. Furbolgs don't often ask the "
                       "well anything, and when they do it's because they're afraid of the answer.")),
            dict(id="wc_ash_answer", title="What the Water Showed", giver="mg_moonwell_keeper",
                 turn_in="mg_moonwell_keeper", zone="Moonglade", level=57,
                 desc=("Moonwell Keeper Aedris Silverbrook laid Dellik Ashpaw's totem in the shallows of the great "
                       "moonwell and kept watch over it all night. By morning the black sap had lifted out of the cuts "
                       "and floated off like oil, and the birch underneath was clean. The well showed her something "
                       "more, and she's written it down in the book where she keeps the nights the water runs over. "
                       "She'd like to tell you what she saw before you carry anything back to Timbermaw Hold. Ask her "
                       "about the night."),
                 objectives=[{"type": "dialogue", "topics": ["the_washing", "the_hands", "winterfall_village"],
                              "label": "Ask Moonwell Keeper Aedris what the water showed"}],
                 topics={
                     "the_washing": T(
                         "What happened to the totem?",
                         "The sap came out of it in the first hour, all of it, which it doesn't do from a thing "
                         "that's rotten all the way through. The water only lifts what doesn't belong. Whatever this "
                         "totem has been through, the birch was never part of it. Bennik's carving is as clean as the "
                         "day he finished it."),
                     "the_hands": T(
                         "Did it show you who carried it?",
                         "It showed me two pairs of hands, which is more than I've ever had from a carving. One pair "
                         "is Bennik's, old and patient. The other is younger and shaking, and it kept carving after "
                         "the totem was finished, small marks round the base, over and over, the way you'd scratch a "
                         "name into a wall to keep from forgetting it. Those hands had the sap in them, and they "
                         "fought it."),
                     "winterfall_village": T(
                         "Where is he now?",
                         "The water doesn't give places, it gives feelings, and I felt snow and a fence and a great "
                         "many voices. The Winterfall keep their village in the east of Winterspring, on the creek, "
                         "and they've been taking captives since the rot came up. If Dellik's anywhere, he's there, "
                         "and if he's alive he isn't himself. I'd want somebody to go and see before Bennik does."),
                 },
                 accept=("Come and stand by the water with me. It's settled now, and it'll stay quiet for an hour or "
                         "two before it starts climbing again."),
                 done=("Then you'll go to Winterfall Village. I'll leave the totem in the well while you're gone, and "
                       "send it south to the Hold with the next druid who goes that way. Go carefully, because the "
                       "Winterfall are frightened, and frightened people bite.")),
            dict(id="wc_ash_village", title="Winterfall Village", giver="mg_moonwell_keeper", turn_in="th_carver",
                 zone="Moonglade", level=57,
                 desc=("Moonwell Keeper Aedris Silverbrook felt snow, a fence and a lot of frightened voices in the "
                       "water, and the Winterfall village on the creek in eastern Winterspring is the only place that "
                       "fits. The Winterfall have been taking captives since the black sap came up through the roots. "
                       "If Dellik Ashpaw is still alive, he's behind their fence. Go to Winterfall Village and get "
                       "through it. Whatever you find there, Bennik should hear it from you, at the Hold."),
                 objectives=[{"type": "fight", "target": "wc_ash_village", "count": 1,
                              "label": "Break into the pen behind Winterfall Village"}],
                 accept=("I won't tell you what to hope for, because I don't know what to hope for myself. Bring "
                         "Bennik the truth, and let him do with it what he can. Furbolgs are better at grief than we "
                         "are, I think, because they carve it."),
                 done=("Sit down, you're shaking, or I am. Give me the little carving first. Yes, that's my face, "
                       "he's even got the scar on my lip that he gave me when we were cubs. He was carving me at the "
                       "end, the fool, to keep from forgetting who he was.")),
            dict(id="wc_ash_face", title="The Last Face", giver="th_totemkeeper", turn_in="th_totemkeeper",
                 zone="Timbermaw Hold", level=57,
                 desc=("The totem in the Carvers' Yard has waited a year for its last face while the Elders argued "
                       "over whose it should be. Totemkeeper Ungar Ashbrow took them Dellik Ashpaw's story last night: "
                       "the totem in the Winterfall's hands, the clean water in Moonglade and the half-carved face in "
                       "the pen. They didn't argue for long. Bennik has a chisel in his hand again, and Ungar wants you "
                       "there when he starts. Go to the yard and hear what was decided."),
                 objectives=[{"type": "dialogue", "topics": ["the_elders", "the_face", "bennik"],
                              "label": "Stand with Totemkeeper Ungar in the Carvers' Yard"}],
                 topics={
                     "the_elders": T(
                         "What did the Elders decide?",
                         "That the last face on the yard totem goes to the first of us who went north and the last of "
                         "us to come home, even if he came home as a story. Dellik wasn't an Elder and never would "
                         "have been, because he laughed in the wrong places. But he fought the rot with a chisel for "
                         "three years, alone, in a pen, and not one of the Elders could say they'd have lasted a "
                         "season. It was the shortest vote I've ever sat through."),
                     "the_face": T(
                         "Whose face will Bennik carve?",
                         "Dellik's, from memory, which is the only way Bennik's ever carved anything. Under it, small, "
                         "he's going to set the half-finished bear his brother was making, the one with Bennik's scar "
                         "on its lip. So the totem will carry both of them, the old one and the young one, the way "
                         "Dellik used to say it. I think that's the right way round."),
                     "bennik": T(
                         "How is Bennik?",
                         "Carving, which is how he's well and how he's sick, both at once. He hasn't said much since "
                         "you came back, but he sharpened every chisel in the quarter last night, and that's a good "
                         "sign in a carver. He asked me to give you something from the Ashpaw stores, because he "
                         "couldn't bear to do it himself. Don't refuse it, it would hurt him."),
                 },
                 accept=("Stand here by me at the edge of the yard. The first cut's the one that matters, and he'll "
                         "want to know somebody outside the family saw it."),
                 done=("There, the first cut's in, and he didn't stop to look at us. That's the Ashpaw way, I'm told: "
                       "you carve the grief until it's a face, and then you can look at it. Take these with the "
                       "family's thanks, and come back in a month to see him finished."),
                 rewards=[
                     dict(slot="staff", kind="weapon", type="staff", ident="spirit_healer", name="Ashpaw Birch Staff", icon="gear_inv_staff_26",
                          flavour="A long staff of pale Winterspring birch with a bear's face at the head, cut from "
                                  "the same tree as a totem a carver once made for his brother."),
                     dict(slot="dagger", kind="weapon", type="dagger", ident="assassin", name="Dellik's Carving Knife", icon="gear_inv_weapon_shortblade_04",
                          flavour="A short furbolg knife worn thin by three winters of whittling in a pen, its edge "
                                  "kept bright by somebody who wouldn't stop."),
                     dict(slot="shoulder", kind="armor", type="mail", ident="hunter",
                          name="Mantle of the Two Brothers", icon="gear_inv_shoulder_18",
                          flavour="Timbermaw mail shoulders with two bear faces worked into the plates, one old and "
                                  "patient and one young and laughing."),
                 ]),
        ],
    )

    # =================================================================================================================
    # WRONG DAYS (57-58): Tempest Shallows -> Cinderwharf -> the Tempest Shallows -> the Anchorfields -> the Fading
    # Firmament. Opens once the Mountain's Heart is dead under Tempest Isle and the Unmoored is dead on the Anchorfields,
    # so the player has stood on both the ground and the sky. Sipho Ndlovu, a Durban scrap man at Lastlight, has spent a
    # year sealing letters to his daughter Lindiwe in Aetherian wind canisters and dropping them off the edge. They come
    # down off Tempest Isle, the murlocs hoard them, and a Singaporean insurer at Cinderwharf has kept them in a drawer.
    # A Krakow surveyor works out a drift table that will carry the next ones to the mainland. Lindiwe isn't found.
    # Still unknown.
    # =================================================================================================================
    CHAINS["wrong_days"] = dict(
        title=("{name}, Bearer of Letters", "Earned carrying Sipho Ndlovu's letters home to Lastlight."),
        people=[],
        items={
            "wc_sky_canister": (
                "A Canister From the Sky",
                "A brass cylinder the length of a forearm, sealed at both ends with tar and stamped with Aetherian "
                "sigils. Something inside rattles like folded paper."),
            "wc_post_packet": (
                "Priya's Packet",
                "Twenty damp letters from Sipho Ndlovu to his daughter, sorted by date and tied in oilskin, with a note "
                "from Adjuster Priya Raman folded on top in a neat insurer's hand."),
            "wc_post_table_item": (
                "The Drift Table",
                "A surveyor's card ruled into neat columns of wind, day and landfall, tied on top of an oilskin packet "
                "of twenty letters and a note from Cinderwharf."),
        },
        fights={
            "wc_post_hoard": dict(
                zone="Tempest Shallows", sub="The Tempest Shallows", level=57, scales=False,
                waves=[["Wreckpicker Murloc", "Wreckpicker Murloc"],
                       ["Shallows Snapper", "Wreckpicker Murloc", "Wreckpicker Murloc"],
                       ["Bargebreaker Crab", "Wreckpicker Murloc", "Shallows Snapper"]],
                intro=("The nest is built into the ribs of an old wreck in the surf, and it glitters with bottle "
                       "glass, buckles and a ship's bell. There's a heap of brass canisters stacked up in the middle "
                       "of it like eggs. The murlocs guarding it start burbling before you're halfway across the sand."),
                between=["The first of the wreckpickers go down in the shallows, and the snappers that feed off "
                         "their leavings come up out of the water to see what's dead.",
                         "Something huge shifts under the wreck's hull, and a bargebreaker crab drags itself out of "
                         "the surf with the last of the murlocs behind it."],
                won=("The nest is yours. Fourteen canisters are stacked in the middle of it, and most of them are "
                     "still sealed. One has been opened and pecked at, and the letter inside is too wet to read except "
                     "for its first line, which is the same as all the others."),
                where="the wreckpickers' nest on the Tempest Shallows"),
        },
        quests=[
            dict(id="wc_post_canister", title="A Canister From the Sky", giver="item:wc_sky_canister",
                 turn_in="cw_claims_clerk", zone="Tempest Shallows", level=57,
                 requires=["tmp_the_mountains_heart", "afq_the_unmoored"],
                 starter=dict(item="wc_sky_canister", drops={"Wreckpicker Murloc": 0.08}),
                 desc=("The murloc had it wedged under one arm like the best thing it had ever found, and it may have "
                       "been right. It's a brass canister sealed with tar and stamped with Aetherian sigils, the kind "
                       "the sky people drop to read the wind, and there's a letter inside it in English, folded small. The "
                       "letter is to somebody called Lindiwe, and it's signed by a man called Sipho, from a place "
                       "called Lastlight. Cinderwharf's claims office keeps a register of every Earthborn who's turned "
                       "up on Tempest Isle. Adjuster Priya Raman will want to see this."),
                 objectives=[{"type": "deliver", "target": "wc_sky_canister", "count": 1,
                              "label": "Take the canister to Adjuster Priya Raman in Cinderwharf"}],
                 accept=("The tar's cracked at one end, and the letter's damp at the corners. Whoever wrote it pressed "
                         "hard and wrote small, to fit as much as he could on one page. Priya Raman works out of the "
                         "Underwriter's office in Cinderwharf."),
                 done=("Oh, not another one. No, I'm glad you brought it, it's only that I've got six of these in my "
                       "drawer already, every one from the same man to the same girl. I thought they were somebody's "
                       "cargo manifests until I opened one.")),
            dict(id="wc_post_drawer", title="Six Letters in a Drawer", giver="cw_claims_clerk",
                 turn_in="cw_claims_clerk", zone="Cinderwharf", level=57,
                 desc=("Adjuster Priya Raman has been keeping letters in her desk drawer for most of a year. They come "
                       "ashore in brass canisters with Aetherian stamps, the murlocs of the Tempest Shallows hoard "
                       "them, and the salvage men bring them to her because the claims office pays for anything that "
                       "looks like paperwork. Every one is from a man called Sipho Ndlovu, written from a place called "
                       "Lastlight, to his daughter Lindiwe. Priya has read them all, and she can't stop. Ask her about "
                       "them."),
                 objectives=[{"type": "dialogue", "topics": ["the_letters", "the_register", "the_canisters"],
                              "label": "Ask Adjuster Priya Raman about the letters in her drawer"}],
                 topics={
                     "the_letters": T(
                         "What do the letters say?",
                         "He tells her what he's eaten and what the weather's doing and what broke that day, because "
                         "he fixes things, or sorts them, I can't quite tell which. He asks if she finished her "
                         "thesis, which was something about kelp. In every single letter he tells her to eat properly "
                         "and to stop worrying about him. He never once says he's worried about her, which is how I "
                         "know he's terrified."),
                     "the_register": T(
                         "Is Lindiwe on your register?",
                         "No, and I've looked a dozen times. My register has two hundred and eleven Earthborn on "
                         "Tempest Isle, and there's no Lindiwe, no Ndlovu and no Dube, which is the name he writes "
                         "under hers in brackets, so she must have married. I wrote her name on every callboard "
                         "between the wharf and the landing in the spring. Not one person has answered."),
                     "the_canisters": T(
                         "Where do the canisters come from?",
                         "The Aetherians drop them off their islands to read the winds, and the salvagers up there "
                         "use the empty ones for whatever they like. This man has been sealing letters in them and "
                         "dropping them off the edge, hoping. They come down in the sea off this coast and drift in "
                         "on the tide, and the murlocs think they're treasure. There must be more of them out there "
                         "than the ones I've got."),
                 },
                 accept=("Pull that chair over, the other one's got a short leg. I've never told anybody about the "
                         "drawer, because it felt like reading somebody's diary, and it still does."),
                 done=("If the murlocs have been hoarding them, the rest are in the wreckers' nests along the shore. "
                       "I want every one of them before the sea gets them. Then I want to do something I should have "
                       "done months ago.")),
            dict(id="wc_post_hoard", title="The Murlocs' Treasure", giver="cw_claims_clerk",
                 turn_in="cw_claims_clerk", zone="Cinderwharf", level=57,
                 desc=("Sipho Ndlovu's letters come down from the sky in brass canisters and drift ashore on the "
                       "Tempest Shallows, and the Wreckpicker murlocs hoard them in their nests like treasure. Adjuster "
                       "Priya Raman has six. She wants the rest, every one, before the sea or the murlocs ruin them. "
                       "The biggest nest is out on the shallows, where the old wrecks lie in the surf. Clear the nest "
                       "and bring back whatever letters are in it."),
                 objectives=[{"type": "fight", "target": "wc_post_hoard", "count": 1,
                              "label": "Clear the wreckpickers' nest on the Tempest Shallows"}],
                 accept=("Don't open them on the beach, they're soft enough as it is. Keep them dry under your arm, "
                         "and if any of them are past reading, bring them anyway."),
                 done=("Fourteen more, and two of them dated by his own count of the days. That's twenty letters, "
                       "nearly a year of them. Help me sort them by date, and then I'll tell you what I want to do.")),
            dict(id="wc_post_up", title="Letters Going Up", giver="cw_claims_clerk", turn_in="af_tilt_surveyor",
                 zone="Cinderwharf", level=57, grant=["wc_post_packet"],
                 desc=("Adjuster Priya Raman has sorted twenty of Sipho Ndlovu's letters into order and written one of "
                       "her own to go with them. She wants him to know where his letters have been landing, that "
                       "somebody has kept them safe, and that Lindiwe isn't on Tempest Isle. She can't send any of it "
                       "up herself. The skiff crews say an Earthborn surveyor on the Anchorfields measures everything "
                       "up there that moves, and Priya thinks he's the man to work out where a falling letter comes "
                       "down. Take the packet to Bartosz Wierzbicki at Keelstone."),
                 objectives=[{"type": "deliver", "target": "wc_post_packet", "count": 1,
                              "label": "Take Priya's packet to Bartosz Wierzbicki at Keelstone"}],
                 accept=("The skiff men say he's measured the tilt of his island every morning for two years, a Polish "
                         "surveyor, very serious. A man like that can tell you where a falling thing will land. Ask him "
                         "to work out which days Sipho should drop his letters if he wants them found."),
                 done=("Letters dropped off the Firmament, landing on Tempest Isle, and an insurer kept them in a "
                       "drawer? This is the best problem anybody's brought me since I came up here. Leave them with "
                       "me, because I need to know which way the high winds turned on twenty different days.")),
            dict(id="wc_post_wind", title="Reading the High Winds", giver="af_tilt_surveyor",
                 turn_in="af_tilt_surveyor", zone="The Anchorfields", level=58,
                 desc=("Bartosz Wierzbicki thinks he can work out where a canister dropped off the Fading Firmament "
                       "comes down, if he knows how the high winds turned on the days Sipho Ndlovu dropped his "
                       "letters. The Chain-Wind elementals that coil round the anchors are made of those winds, and "
                       "when they break they leave a twist of the current behind that Bartosz can read like a weather "
                       "vane. He also needs a reading from the Dropfield, where the Aetherians test what falls. Break "
                       "the elementals and stand at the Dropfield. Then take what you've learned back to him at Keelstone."),
                 objectives=[{"type": "kill", "target": "Chain-Wind Elemental", "count": 6, "zone": "The Anchorfields",
                              "label": "Break Chain-Wind elementals by the anchor chains"},
                             {"type": "explore", "target": "The Anchorfields", "sub": "The Dropfield", "radius": 8,
                              "count": 1, "label": "Stand at the Dropfield for Bartosz's reading"}],
                 accept=("Six of the wind elementals should do it, the big ones by the anchor chains. Then go and "
                         "stand in the Dropfield while I time you from here with a mirror. Yes, a mirror, because "
                         "surveyors are very old-fashioned people."),
                 done=("There it is, the drift table. When the wind's from the north, a canister off the Firmament "
                       "comes down in the sea off Tempest Isle, and that's every one of his letters. On the days it "
                       "backs west, it would carry on past the isle to the mainland coasts, where there are far more "
                       "Earthborn to find them. He's been dropping them on the wrong days.")),
            dict(id="wc_post_table", title="The Drift Table", giver="af_tilt_surveyor", turn_in="ff_salvager",
                 zone="The Anchorfields", level=58, grant=["wc_post_table_item"],
                 desc=("Bartosz Wierzbicki has worked out a drift table for Sipho Ndlovu's letters: which way the wind "
                       "has to blow off the Fading Firmament for a canister to come down on the mainland coasts "
                       "instead of in the sea off Tempest Isle. He's written it out on one card and tied it to Priya "
                       "Raman's packet. None of it brings Lindiwe any closer, and Bartosz knows it. But it means the "
                       "next letter has a far better chance of reaching somebody who knows her. Take it all to Sipho "
                       "at Lastlight, in the Fading Firmament."),
                 objectives=[{"type": "deliver", "target": "wc_post_table_item", "count": 1,
                              "label": "Take the drift table and the letters to Sipho Ndlovu at Lastlight"}],
                 accept=("Tell him the table's good for about a season, because the winds change in winter. And tell "
                         "him from me that I measure my island every morning because I can't measure anything that "
                         "matters. Writing to her is the same thing, and he'll understand."),
                 done=("Those are my letters, look at them, twenty of them in one place, kept dry by somebody I've "
                       "never met. Sit down, please, before I fall over. I've been dropping these off the edge for a "
                       "year and talking to nobody.")),
            dict(id="wc_post_answer", title="Wrong Days", giver="ff_salvager", turn_in="ff_salvager",
                 zone="The Fading Firmament", level=58,
                 desc=("Sipho Ndlovu ran a scrapyard in Durban for twenty years before he woke up in the sky, and he's "
                       "spent a year sealing letters to his daughter in Aetherian wind canisters and dropping them off "
                       "the edge of the Fading Firmament. You've brought twenty of them back to him, with a note from "
                       "the woman who kept them and a table that says he's been dropping them on the wrong days. "
                       "Lindiwe still isn't found. He's holding his own letters in his lap and reading them as if "
                       "somebody else wrote them. Sit with him at Lastlight."),
                 objectives=[{"type": "dialogue", "topics": ["lindiwe", "the_letters_back", "the_table"],
                              "label": "Sit with Sipho Ndlovu while he reads his letters"}],
                 topics={
                     "lindiwe": T(
                         "Tell me about Lindiwe.",
                         "She's twenty-six, and she was doing her doctorate in Cape Town on kelp forests, which I "
                         "never understood and always bragged about. She married a boy called Themba Dube last year, "
                         "a good boy, a teacher, and I gave a speech at the wedding that made her cry for the wrong "
                         "reasons. The last time I spoke to her was the night before, on the phone, and she told me to "
                         "eat properly. I tell her the same thing in every letter, so she knows it's me."),
                     "the_letters_back": T(
                         "How does it feel to have them back?",
                         "Like being handed my own voice in a box. Part of me wants to throw them all off the edge "
                         "again, and part of me wants to keep them, because somebody in a harbour I've never seen read "
                         "every one and dried it out. Mrs Raman's note says she kept them in a drawer because it felt "
                         "like reading a diary. That woman is going to get a letter from me too, a long one."),
                     "the_table": T(
                         "Will you use the drift table?",
                         "Every day the wind backs west, yes, and I'll write twice as many on those days. The surveyor "
                         "is right that it doesn't bring her closer, it only means somebody who might know her could "
                         "open the next one. That's more than I had this morning. In my yard we used to say there's "
                         "no such thing as scrap, only parts nobody's found a use for yet."),
                 },
                 accept=("Sit, sit, push the engine casing off that crate, it won't mind. I need to read these with "
                         "somebody next to me, because I've never read my own letters before."),
                 done=("I'll write the next one tonight and wait for the wind. Take one of these, I made them out of "
                       "the best of what fell this year, and the Aetherians say they're better than anything in their "
                       "shops. You've earned better, but this is what a scrap man has."),
                 rewards=[
                     dict(slot="hands", kind="armor", type="plate", ident="tank",
                          name="Scrapper's Gauntlets of Lastlight", icon="gear_inv_gauntlets_06",
                          flavour="Plate gauntlets hammered out of a fallen sky-engine's casing by a man from Durban "
                                  "who says there's no such thing as scrap."),
                     dict(slot="shoulder", kind="armor", type="cloth", ident="high_healer", name="Windreader's Mantle", icon="gear_inv_shoulder_24",
                          flavour="A cloth mantle sewn from the silk of a burst wind canister, still faintly stamped "
                                  "with Aetherian sigils along the hem."),
                     dict(slot="ring", kind="armor", type=None, ident="agility", name="Canister-Brass Band", icon="gear_inv_jewelry_ring_28",
                          flavour="A ring cut from the brass of a sky canister that carried a letter to the ground and "
                                  "back again."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE COALFATHER (55-57): the Cauldron -> Thorium Point -> Flame Crest -> the East Steppes -> Thorium Point ->
    # Cinderwharf -> the Tempest Shallows -> Thorium Point. Opens once the Firelord's Camp is broken in the Gorge and
    # Warlord Krull is dead in the Steppes. When the Brotherhood walked out of the Dark Iron forges, the overseers broke
    # Torvin Blackanvil's hammer in three at the gate: the head stayed with them, the haft went to the Dreadmaul as
    # tribute, and the rune-plate was sold south to a Cinderwharf broker. Durn Blackanvil makes it whole and makes the
    # player something with it. Happy.
    # =================================================================================================================
    CHAINS["the_coalfather"] = dict(
        title=("{name}, Friend of the Coalfather",
               "Earned bringing the Coalfather home to Thorium Point in three pieces."),
        people=[],
        items={
            "wc_coal_hammerhead": (
                "A Hammer-Head With a Maker's Mark",
                "The head of a heavy forging hammer in dark thorium, cracked through the haft-hole and scorched black. "
                "Somebody's stamped a maker's mark into the cheek, an anvil with a single coal."),
            "wc_coal_letter": (
                "Hagra's Letter Under Seal",
                "A letter in thick dwarven script under the Thorium Brotherhood's seal, addressed to a goblin broker in "
                "Cinderwharf and folded very sharply, as if it were angry."),
            "wc_coal_runeplate": (
                "The Coalfather's Rune-Plate",
                "A hand-long band of dark thorium cut with Dark Iron runes and stamped with an anvil and a single coal, "
                "wrapped in a goblin's best velvet."),
        },
        fights={},
        quests=[
            dict(id="wc_coal_head", title="A Hammer-Head With a Maker's Mark", giver="item:wc_coal_hammerhead",
                 turn_in="tp_forgemaster", zone="The Cauldron", level=55,
                 requires=["sgq_the_firelords_camp", "bsq_warlord_krull"],
                 starter=dict(item="wc_coal_hammerhead",
                              drops={"Dark Iron Taskmaster": 0.08, "Tunnel Overseer": 0.06}),
                 desc=("The Dark Iron overseer carried it on his belt like a trophy, and from the look of the face he'd "
                       "used it on the slaves at the Slag Works. It's the head of a forging hammer in dark thorium, "
                       "broken off its haft, and stamped into the cheek is a maker's mark: an anvil with a single coal "
                       "on it. Every smith at Thorium Point stamps their work. The Brotherhood's forgemaster, Durn "
                       "Blackanvil, will know whose mark this is. He works the big forge on the Forge Terrace."),
                 objectives=[{"type": "deliver", "target": "wc_coal_hammerhead", "count": 1,
                              "label": "Take the hammer-head to Forgemaster Durn Blackanvil at Thorium Point"}],
                 accept=("It's heavier than it looks, and it's still warm on one side, though it can't have been near "
                         "a fire for days. Thorium Point is at the top of the Thorium Descent."),
                 done=("Put it on the anvil. No, gently, put it down like it's sleeping. That's my father's mark, "
                       "Torvin Blackanvil's coal, and this is the head of the Coalfather, and I watched them break it "
                       "in front of him.")),
            dict(id="wc_coal_torvin", title="The Coalfather", giver="tp_forgemaster", turn_in="tp_forgemaster",
                 zone="Thorium Point", level=55,
                 desc=("Forgemaster Durn Blackanvil's father, Torvin, made the Coalfather, the hammer every Blackanvil "
                       "smith used under the Firelord's priests. When the Brotherhood walked out of the Dark Iron "
                       "forges, the overseers caught Torvin at the gate and broke the hammer in front of him before "
                       "they let him go. He died the next winter at Thorium Point without lifting another. Durn hasn't "
                       "talked about it in years. He wants to now."),
                 objectives=[{"type": "dialogue", "topics": ["torvin", "the_breaking", "the_pieces"],
                              "label": "Hear Forgemaster Durn out about the Coalfather"}],
                 topics={
                     "torvin": T(
                         "Who was Torvin Blackanvil?",
                         "The best smith the Dark Iron ever had under a whip, and he'd tell you so, loudly, at the "
                         "wrong moment. He made weapons for the Firelord's priests for sixty years and hated every "
                         "one, and he made the Coalfather for himself, to make the rest with. When Hagra said we were "
                         "walking out, he was the first to pick up his tools. He was also the slowest walker in the "
                         "clan, which is how they caught him."),
                     "the_breaking": T(
                         "What happened at the gate?",
                         "The overseers held him down and broke the Coalfather in three across the gate stone, the "
                         "head and the haft and the rune-plate that bound them, so he'd hear each one go. Then they let "
                         "him walk, because a broken smith frightens the others more than a dead one. He never picked "
                         "up a hammer again, and the cold didn't have to work very hard. It only finished what the "
                         "gate started."),
                     "the_pieces": T(
                         "Where did the pieces go?",
                         "The head stayed with the overseers, and you've just pulled it off one of them. The haft went "
                         "to the ogres at Dreadmaul Rock in the Steppes as tribute, because the Dark Iron paid the "
                         "Dreadmaul to raid the Banners for them. The rune-plate was the only piece worth real money, "
                         "so it went to the goblins, and the goblins sell everything somewhere. Herd-Master Ganbold at "
                         "Flame Crest watches that rock for the Banners, so start with him."),
                 },
                 accept=("Sit on the quench barrel, it's cold today. I've a story I haven't told since the funeral, "
                         "and I'd like it told to somebody who brought me a piece of him."),
                 done=("I'll put the head in the forge's coals tonight, where he'd want it, and keep it warm. If you "
                       "can find the haft, I'll find the rest. Flame Crest is east across the Steppes, and Ganbold "
                       "keeps the herders' yard there.")),
            dict(id="wc_coal_haft", title="Tribute at Dreadmaul Rock", giver="fc_herd_master",
                 turn_in="tp_forgemaster", zone="Flame Crest", level=56,
                 desc=("Herd-Master Ganbold has watched Dreadmaul Rock from the Flame Crest walls since the Banners "
                       "came to the Steppes, and he knows what the ogres keep up there. Their chief sits on a pile of "
                       "Dark Iron tribute, and the pole holding up his tent is a long thorium haft wrapped in iron "
                       "bands, with an anvil and a coal stamped into its foot. The ogres have taken three of Ganbold's "
                       "remounts this month. He'd like them thinned, and he'd like the Dark Iron's gift taken back off "
                       "them. Go up Dreadmaul Rock and bring the haft to Durn Blackanvil."),
                 objectives=[{"type": "kill", "target": "Dreadmaul Mauler",
                              "alt_targets": ["Dreadmaul Brute", "Dreadmaul Warhound"], "count": 10,
                              "zone": "The East Steppes", "label": "Thin out the Dreadmaul at Dreadmaul Rock"},
                             {"type": "explore", "target": "The East Steppes", "sub": "Dreadmaul Rock", "radius": 8,
                              "count": 1, "label": "Take the thorium haft from the chief's tent"}],
                 accept=("A dwarf's tent pole, yes, I've watched it through the glass a hundred times, and the ogres' "
                         "chief scratches his back on it. In my grandfather's country a man who stole a neighbour's "
                         "horse had to walk it home in front of everybody. I'd settle for the haft."),
                 done=("That's the haft, with my father's coal on the foot, and an ogre's been using it to hold up "
                       "his tent. Somebody is going to pay for that. Leave me to be angry for a minute, and then go "
                       "and see the Thane, because she kept a list of everything they took off us at the gate.")),
            dict(id="wc_coal_plate", title="Sold South", giver="tp_thane", turn_in="cw_salvage_broker",
                 zone="Thorium Point", level=56, grant=["wc_coal_letter"],
                 desc=("Thane Hagra Coalbeard led the Brotherhood out of the Dark Iron forges, and she keeps a tally of "
                       "everything the overseers took from her people on the way. The Coalfather's rune-plate is on "
                       "it. Her traders tell her it went south with a goblin dealer who buys Dark Iron work for "
                       "collectors, and turned up last spring on Tempest Isle in the shop of a broker called Tazz "
                       "Hookfinger. She's written Tazz a letter under the Brotherhood's seal. Take it to him at "
                       "Cinderwharf."),
                 objectives=[{"type": "deliver", "target": "wc_coal_letter", "count": 1,
                              "label": "Take Hagra's letter to Broker Tazz Hookfinger in Cinderwharf"}],
                 accept=("I've told him the plate was stolen off a free smith at a slaver's gate, and that the "
                         "Brotherhood remembers the names of the people who buy such things. Goblins listen to that "
                         "kind of letter. If he wants paying, pay him in work and not in gold, because it'll mean "
                         "more."),
                 done=("A Brotherhood seal, which is never good news for a man in my trade. Yes, I've got the plate, "
                       "it's in the back, the prettiest bit of Dark Iron rune-work that's ever come through my door. "
                       "The Thane writes a very persuasive letter, I'll say that for her.")),
            dict(id="wc_coal_debt", title="Paid in Work", giver="cw_salvage_broker", turn_in="cw_salvage_broker",
                 zone="Cinderwharf", level=56,
                 desc=("Broker Tazz Hookfinger will give up the Coalfather's rune-plate, mostly because Thane Hagra's "
                       "letter frightens him. But he paid for it, and he'd like something back, and he'd rather it was "
                       "work than gold. The Gate-Squatters camped outside Khaz Varun's gate on the Tempest Shallows rob "
                       "his salvage carts on the trunk road every week. Thin them out so his wagons get through. Then "
                       "he'll hand over the plate."),
                 objectives=[{"type": "kill", "target": "Gate-Squatter Brawler",
                              "alt_targets": ["Gate-Squatter Ashpreacher"], "count": 10, "zone": "Tempest Shallows",
                              "label": "Drive the Gate-Squatters off the trunk road"}],
                 accept=("I'm not a monster, I'm a businessman, which I grant you looks similar from some angles. Ten "
                         "of the squatters ought to teach the rest to rob somebody else's carts. Come back and the "
                         "plate's yours, wrapped."),
                 done=("Two carts came through yesterday without a scratch, and the drivers bought me a drink, which "
                       "has never happened before. The plate's wrapped in velvet, because I'm not a savage. Take it "
                       "straight back to the dwarf, and tell the Thane I behaved.")),
            dict(id="wc_coal_home", title="The Rune-Plate", giver="cw_salvage_broker", turn_in="tp_forgemaster",
                 zone="Cinderwharf", level=56, grant=["wc_coal_runeplate"],
                 desc=("Broker Tazz Hookfinger has handed over the Coalfather's rune-plate, wrapped in velvet, with a "
                       "note that says he behaved. It's a band of dark thorium the length of a hand, cut with Dark Iron "
                       "runes and stamped with Torvin Blackanvil's anvil and coal, and it binds the hammer's head to "
                       "its haft. Durn Blackanvil has the head in his coals and the haft by his anvil. With this he'll "
                       "have all three pieces for the first time since the gate. Take it back to Thorium Point."),
                 objectives=[{"type": "deliver", "target": "wc_coal_runeplate", "count": 1,
                              "label": "Take the rune-plate to Forgemaster Durn Blackanvil at Thorium Point"}],
                 accept=("The velvet's yours too, no charge, call it goodwill. The Brotherhood buys a lot of steel, and "
                         "I'd like them to buy it from somebody who isn't on the Thane's list."),
                 done=("All three on one anvil, for the first time since the gate. Look at the runes, look how he cut "
                       "them, every line the same depth. I'm going to fire the forge tonight, and I don't want to be "
                       "alone when I do it.")),
            dict(id="wc_coal_whole", title="The Coalfather Made Whole", giver="tp_forgemaster",
                 turn_in="tp_forgemaster", zone="Thorium Point", level=57,
                 desc=("Forgemaster Durn Blackanvil worked through the night with the Coalfather's head, haft and "
                       "rune-plate on his anvil, and by dawn the hammer his father made was whole again. Half of "
                       "Thorium Point came to watch. Durn hasn't put it down since, and he hasn't used it yet either. "
                       "He's been back at the forge since breakfast, working the thorium he cut away from the cracks "
                       "into something new. Ask him about the night."),
                 objectives=[{"type": "dialogue", "topics": ["the_reforging", "the_leftover", "using_it"],
                              "label": "Ask Forgemaster Durn about the night at the forge"}],
                 topics={
                     "the_reforging": T(
                         "How did the reforging go?",
                         "Slowly and properly, which is the only way my father ever let me do anything. The head had "
                         "to be drawn out where it cracked, the haft re-banded and the plate set again in the old "
                         "channels, and every blow had to land where his used to. Hagra held the tongs for me at the "
                         "end, and she hasn't held tongs since she was a thane-in-waiting. Nobody spoke the whole "
                         "night, and nobody left."),
                     "the_leftover": T(
                         "What are you making now?",
                         "Something from the thorium I cut away from the cracks, and there's more of it than you'd "
                         "think. My father would never have let good metal go to the slag heap, he'd have had my ears "
                         "for it. So I'm making something for the one who brought him home, and you can choose what. "
                         "It's the first thing anybody's made with his hammer since the gate."),
                     "using_it": T(
                         "Will you use the Coalfather?",
                         "Every day, from tomorrow. He didn't make it to hang on a wall, he made it to make the rest "
                         "with, and that's what it's going to do. Every blade and shield the Brotherhood sends out of "
                         "here will have been struck by it. That's the only answer I've got for what they did to him "
                         "at the gate."),
                 },
                 accept=("Come up to the anvil and mind the slack tub. I haven't slept and I'm not sorry, and I'd like "
                         "to tell you about it while it's still warm."),
                 done=("There, it's done, and it's the best work I've ever put out of this forge, because his hammer "
                       "did half of it. Choose, and carry it well. When anybody asks who made it, tell them it was the "
                       "Coalfather."),
                 rewards=[
                     dict(slot="mace_2h", kind="weapon", type="mace_2h", ident="strength",
                          name="The Coalfather's Second Son", icon="gear_inv_hammer_17",
                          flavour="A thorium maul drawn from the metal cut away when Torvin Blackanvil's hammer was "
                                  "made whole, and struck by that hammer from first blow to last."),
                     dict(slot="sword_1h", kind="weapon", type="sword_1h", ident="agility",
                          name="Blackanvil Fold-Blade", icon="gear_inv_sword_22",
                          flavour="A light thorium blade folded forty times on the Forge Terrace, with a single coal "
                                  "stamped where the edge meets the guard."),
                     dict(slot="mace_1h", kind="weapon", type="mace_1h", ident="healer", name="Gate-Stone Sceptre", icon="gear_inv_hammer_23",
                          flavour="A thorium sceptre set with a chip of the gate stone where the Coalfather was "
                                  "broken, so the stone has to carry something whole for once."),
                 ]),
        ],
    )
