"""
The recruits' personal quests: text and shape. tools/build_recruit_quests.py checks it and writes
data/quests/recruit_quests.json (the quests, the scripted fights' rows and every conversation) and places the new people
in data/npcs/ambient_npcs.json. world/recruit_quests.py runs them.

Kyle, 2 Dec 2026: "recruit quests. We have their dreams and goals....let's do actual quests to unlock sworn", and
"Ensure high quality detailed quests bro. Don't skimp quality". Every chain follows its recruit's profile
(claude/recruit_profile_<name>.md): the goal, the steps of the personal quest and the ending Kyle settled. What the
profile says happens is what happens, in the order it says.

Shape of one recruit:
  level    the chain's level (the recruit's own; fights marked "scales" meet the party where it is)
  ask      what they say when they ask you, the moment they become a Friend (party log and banter)
  after    what they say once it's over, as they swear (or the next time they can)
  people   new people the story needs: (npc_id, name, zone, x, y, race, gender, variant, greeting). The builder moves
           each to the nearest free tile, the way every other placed person is checked.
  fights   fight id -> {zone, sub (a subzone, the fight sits at its middle) or at (x, y), waves, intro, between, won,
           where}. Waves use the zone's own creatures.
  quests   in order. Each: id, title, giver, turn_in, zone, desc, objectives, accept, done, line (what the recruit says
           as this step starts), topics {id: (label, response)} for a dialogue objective (asked of the giver).
Voice: whole sentences, contractions, no dashes, no one- or two-word sentences, Yoda never. Natives say newcomers; the
Earthborn say Earth. Nothing anywhere hints at who made the wish.
"""


def T(label, response):
    return (label, response)


RECRUITS = {}

# =====================================================================================================================
# KESTEN AMBROSE (Runemaster 36, Kael's Bastion). Goal: find out what happened to the people he wrote down, and say
# their names to somebody who knew them. Ending (Kyle, 19 Nov): Mari Kask forgives him. Happy.
# =====================================================================================================================
RECRUITS["kesten_the_catalogued"] = dict(
    level=36,
    ask=("There's something I haven't told anyone, and I'd like to tell you on the walk back to the Bastion, if "
         "you'll let me. After that I'm going to ask you for something. You can say no, and I'll write down that you "
         "were asked properly."),
    after=("I said it out loud on the road from Brill, and you heard me. My name was Andres Tamm. I'd still like to "
           "be Kesten, if that's all right with you. It means something to me now that it didn't when I chose it."),
    people=[
        ("rq_mari_kask", "Mari Kask", "Brill", 66, 50, "human", "female", 9,
         "Sit if you're staying. The chair's the one thing in this room I didn't have to mend myself, and I'm proud "
         "of the rest of it anyway."),
    ],
    fights={
        "rq_kesten_sorting_house": dict(
            zone="Eastern Tirisfal", sub="Ruins of Lordaeron", level=36, scales=True,
            waves=[["Rattlecage Skeleton", "Rattlecage Skeleton"],
                   ["Wretched Zombie", "Rattlecage Skeleton", "Lordaeron Remnant"],
                   ["Lordaeron Remnant", "Lordaeron Remnant", "Wretched Zombie"]],
            intro=("The skeletons at the shelves stop and turn toward Kesten, the way they'd have turned for their "
                   "clerk. Then they see you, and they put down their pages."),
            between=["More of them come out of the side rooms carrying armfuls of nothing, still filing it, and drop "
                     "it all to come at you.",
                     "The doorkeeper comes last, a Lordaeron soldier in a rotten tabard, still holding its intake "
                     "list in both hands."],
            won=("The crypt goes quiet. Kesten takes a volume bound in grey hide off the lowest shelf, checks the "
                 "spine twice, and doesn't open it here."),
            where="the sorting house under the Ruins of Lordaeron"),
    },
    quests=[
        dict(id="rq_kesten_pages", title="The Pages in His Hand", giver="kb_archivist", turn_in="kb_archivist",
             zone="Kael's Bastion",
             desc=("On the walk back to the Bastion, Kesten told you what he's never told anyone. When the Lich "
                   "King's hold broke, he went looking for his own entry in the Scourge's ledger, because he wanted "
                   "to know what had been done to him. He found it. Then he turned the page, and the next entry was "
                   "in his own handwriting, and so was the one after that. While he was under the hold, they used "
                   "him as their clerk, and he wrote up four hundred and eleven people taken after him. He's traced "
                   "sixty-one of them so far. The last volume, with the final pages he ever wrote, has never turned "
                   "up, and he thinks it's still somewhere in Tirisfal. Archivist Nessaly has catalogued every "
                   "Scourge site the Bastion's scouts have mapped since the elves arrived. Kesten has asked you to "
                   "speak to her for him, because he's afraid of what she'll see on his face if he asks her himself."),
             objectives=[{"type": "dialogue", "topics": ["the_ledgers", "the_leftovers", "about_kesten"]}],
             accept=("You've come about the Scourge's books. I wondered when somebody would, and I'm a little "
                     "ashamed it wasn't one of us."),
             done=("Take the scouts' sketch of the stairs, and take it back with you when you're done, because it's "
                   "the only copy. I asked the Codex for leave to fetch those ledgers two years ago, and I'm still "
                   "waiting for an answer. Whatever's in that crypt deserves better than a shelf in the dark. If "
                   "Kesten's the one who carries it out, that seems right to me, though I couldn't tell you why."),
             line=("Thank you for doing the asking. I'll wait out here by the map table, and I'll pretend to read "
                   "it."),
             topics={
                 "the_ledgers": T(
                     "Where would the Scourge's ledgers be?",
                     "Under the Ruins of Lordaeron, below the old chapel, there's a crypt the Scourge used as a "
                     "sorting house for everyone they took in Tirisfal. Our scouts sketched it in our first year. "
                     "They saw shelves of bound volumes going back into the dark, and they were forbidden to touch "
                     "anything, because the Codex doesn't take what it hasn't been given. The Forsaken bricked up "
                     "the upper stairs and left it. Nothing in there has ever come out, so nobody's ever gone in."),
                 "the_leftovers": T(
                     "What's still down there?",
                     "The Scourge's leftovers, still doing the last thing they were told. Our scouts watched a "
                     "skeleton stack pages that weren't there for an hour, then unstack them and begin again. "
                     "There's a soldier at the door holding an intake list, waiting for the next prisoner. They "
                     "aren't cruel, which is somehow worse. They'll simply treat you as the next one in line, and "
                     "they'll be very thorough about it."),
                 "about_kesten": T(
                     "Why won't you let Kesten file anything?",
                     "Because the Codex says only archivists born to the Bastion may file, and I've enforced it, and "
                     "I've been wrong to. Last winter he left notes in the margins of our Silverpine catalogue. "
                     "Every one of them was correct, so I reshelved the whole section by them and never told him. "
                     "You can tell him that, if you think he'd want to hear it. I'd rather tell him myself, once "
                     "I've worked out how to say it without sounding like the Codex."),
             }),
        dict(id="rq_kesten_last_volume", title="The Last Volume", giver="kb_archivist", turn_in="br_tf_hall_clerk",
             zone="Eastern Tirisfal",
             desc=("The sorting house lies under the Ruins of Lordaeron, below what's left of the old chapel. Kesten "
                   "wants to go in with you, and he wants to go in first, because he says he knows how the room is "
                   "laid out even though he can't remember ever seeing it. The Scourge's leftovers are still at "
                   "their work down there, filing and admitting and waiting for the next prisoner. Get him to the "
                   "lowest shelf and get the last volume out. He won't read it in the crypt. He'd like a table and "
                   "a lamp and a door he can close, and the nearest one is the Town Hall in Brill, where Clerk "
                   "Josiah Pell keeps the town's records."),
             objectives=[{"type": "fight", "target": "rq_kesten_sorting_house", "count": 1,
                          "label": "Get the last volume out of the sorting house"}],
             accept=("Mind the third step from the bottom. Our scouts wrote that it's loose, and I've no reason to "
                     "think anybody's fixed it."),
             done=("Sit down, both of you, and take the lamp. I've had the dead in here asking for their own death "
                   "records, so a living man reading the Scourge's books won't trouble me. He's been reading for an "
                   "hour without turning a page, and now he's asked me for the town register. There's a name in "
                   "his last entry, Kask, Mari, and she's in my register as living. She took a room above the old "
                   "weaver's on the east lane eighteen months ago, and she mends half the coats in Brill."),
             line=("I've counted the steps on the sketch. There are thirty-one. I'll count them out loud on the way "
                   "down, if you don't mind, because it helps."),
             topics={}),
        dict(id="rq_kesten_mari", title="Kask, Mari", giver="rq_mari_kask", turn_in="rq_mari_kask", zone="Brill",
             desc=("The last name Kesten wrote for the Scourge is Mari Kask, and she's alive. She walked out when the "
                   "hold broke, the same as he did, and for eighteen months she's been mending coats in a room "
                   "above the old weaver's in Brill. Kesten has copied her page out properly, in pencil, with the "
                   "date at the top. He's standing at the bottom of her stairs, and he's asked you to go up first "
                   "and tell her who he is. He says she's allowed to send him away, and he means it. Speak to Mari "
                   "Kask."),
             objectives=[{"type": "dialogue", "topics": ["the_clerk", "her_name", "will_she_see_him"]}],
             accept=("You've got somebody waiting on my stairs. I can hear him counting them, so you'd better come "
                     "in and tell me why."),
             done=("He came up, and he gave me the page, and his hands were shaking more than mine. Then he told me "
                   "his name. Andres Tamm, from Tallinn, from the archive on Tolli Street, and he said it like a man "
                   "reading it off a page for the first time. I told him that in that place he was the only one who "
                   "ever wrote me down as a person, and that I'd waited three years to thank him for it. He asked if "
                   "I'd mind calling him Kesten. I told him I'd call him whatever he likes, as long as he comes back "
                   "for tea on Sundays. Look after him for me, will you?"),
             line=("I'll stay here at the bottom of the stairs. If she doesn't want to see me, tell me plainly, and "
                   "I'll leave the page with you."),
             topics={
                 "the_clerk": T(
                     "Do you remember the clerk who wrote you down?",
                     "I remember a man at a table who never looked up. Everybody else in that place said numbers. "
                     "They said mine over and over, and after a while I started answering to it. He was the only one "
                     "who asked me my name, and when I told him, he asked if it was Kask with a K, like the tree. He "
                     "asked in Estonian, in that place, in a voice like a dead man's. I've thought about that "
                     "question every day for three years."),
                 "her_name": T(
                     "Why did it matter so much?",
                     "Because a name's the first thing they take and the last thing you give up. I sold fabric at "
                     "the market by Balti Jaam for thirty years, and people knew me there. In the sorting house I "
                     "was a number on a shelf, and one man wrote me down as Mari Kask, birch, with a K. Some part of "
                     "him was still in there doing his job properly. If he's frightened that what came back isn't "
                     "really him, you can tell him I met the part that stayed."),
                 "will_she_see_him": T(
                     "He's waiting downstairs. Will you see him?",
                     "He's been standing at the bottom of my stairs the whole time you've been talking, and he's been "
                     "very bad at not listening. There's nothing to forgive a hand that was held by somebody else. "
                     "I'd like to shake it, though, and I'd like to give him a cup of tea that's too strong, the "
                     "way we drank it in Tallinn. Send him up, love."),
             }),
    ],
)

# =====================================================================================================================
# ADRIAN MENDOZA (Templar 24, Astranaar). Goal: to stop waiting to be invited. The profile's four steps: Jaime's
# things, both sides, the letter that goes against the transplants, and the fire. Ending (signed off): nobody tells him
# to leave, and somebody passes him the bread. Happy.
# =====================================================================================================================
RECRUITS["adrian_templar"] = dict(
    level=24,
    ask=("Jaime Lazaro died on the Night Run four days ago, and now both sides are fighting over his things. They've "
         "asked me to settle it, both of them, and I've said yes. I'd like you there while I do it properly, because "
         "I'd like somebody watching who'll tell me if I'm being unfair."),
    after=("Last night I sat down at the fire before anybody waved me over, and nobody said a word about it. Dolores "
           "passed me the bread. I've been thinking about it all day, and I'll probably think about it tomorrow as "
           "well."),
    people=[
        ("rq_dolores_vidal", "Dolores Vidal", "Astranaar", 66, 82, "human", "female", 12,
         "Pull up a crate if you like. We keep the fire going for anybody who came through the way we did, and for a "
         "few who didn't."),
    ],
    fights={
        "rq_adrian_night_run": dict(
            zone="Ashenvale West", sub="The Night Run", level=24, scales=True,
            waves=[["Nightsaber Stalker", "Nightsaber Stalker"],
                   ["Forest Spider", "Forest Spider", "Ashenvale Wraith"],
                   ["Corrupted Treant", "Nightsaber Stalker"]],
            intro=("Adrian finds the place where the patrol's tracks scatter, and the nightsabers that scattered "
                   "them come out of the ferns."),
            between=["Something heavy moves in the canopy, and the spiders that nest above the trail come down on "
                     "their threads with the wraith drifting after them.",
                     "The roots under the trail heave, and the treant that's grown across the place where Jaime "
                     "fell pulls itself free."],
            won=("Under the treant's roots there's a satchel with a broken strap. Inside are a few tools, a pack of "
                 "cards and a brass token stamped with the Astranaar inn's mark."),
            where="the Night Run, where Jaime fell"),
    },
    quests=[
        dict(id="rq_adrian_quarrel", title="A Quarrel Over a Dead Man", giver="astranaar_sentinel_liaison",
             turn_in="astranaar_sentinel_liaison", zone="Astranaar",
             desc=("Jaime Lazaro was a lorry mechanic from Zaragoza who landed in Ashenvale in the first week of the "
                   "Integration. For three years he mended Astranaar's carts, played cards on Fridays and sang "
                   "flamenco very badly at the lake. Four days ago he died on the Night Run, carrying medicine out "
                   "to Maestra's Post with a Sentinel patrol. Now two groups are claiming everything he owned. The "
                   "night elf family who took him in his first winter want his things, and so do the transplants "
                   "who came through the same field he did. Both sides have asked Adrian to settle it. He's said "
                   "yes, and he'd like the facts from somebody who isn't on either side first. Sentinel Shalasyr "
                   "keeps the roads, and she was the one who brought Jaime back."),
             objectives=[{"type": "dialogue", "topics": ["jaime", "the_claim", "why_adrian"]}],
             accept=("You're with Adrian. Good, then I only have to say this once, and he'll want it said in order."),
             done=("Talk to both of them yourself. Dolores keeps the transplants' fire by the south path, and "
                   "Aranelle Windrunner lives up by the refuge with her girls. They're both decent, and they're both "
                   "sure, and that's what makes it ugly. I'll tell you plainly that I'm glad it isn't my decision."),
             line=("We'll hear Sentinel Shalasyr first, because she was there. I'll ask the questions in order, and "
                   "if I miss one, tell me."),
             topics={
                 "jaime": T(
                     "What happened to Jaime?",
                     "Three of us took medicine out to Maestra's Post on the Night Run, and Jaime came along to carry "
                     "the heavy crate because he always did. The nightsabers came at dusk, and something worse came "
                     "out of the roots after them. He put himself between the crate and the cats, and he was gone "
                     "before I reached him. We carried him home and left everything else, his satchel too. He was a "
                     "good man, for a newcomer who never learned to walk quietly."),
                 "the_claim": T(
                     "Who's claiming his things?",
                     "Aranelle Windrunner's family took him in his first winter, when the newcomers had nowhere to "
                     "sleep, and her girls call him uncle. The newcomers who came through with him say he was theirs "
                     "first, and that his things should go to his own people. There's a guitar he built from our "
                     "wood, his tools, a scarf from some city of his, and a small black glass slate with pictures of "
                     "his mother on it that no longer lights. It isn't much. That's why they're both holding on so "
                     "hard."),
                 "why_adrian": T(
                     "Why did they both go to Adrian?",
                     "Our law has nothing to say about what newcomers owe each other, so the Sentinels won't rule, "
                     "and everyone knows it. Adrian is the one people bring their quarrels to now. He listens to "
                     "both sides, he doesn't take one because he likes them better, and he tells you what he's "
                     "decided before he walks away. Half of them play cards with him on Fridays. I don't envy him "
                     "this one at all."),
             }),
        dict(id="rq_adrian_both_sides", title="Both Sides, Properly", giver="rq_dolores_vidal",
             turn_in="as_tf_refuge_mother", zone="Astranaar",
             desc=("Adrian wants to hear both sides in full before he says a word about it, and he wants you to do "
                   "half the listening. Dolores Vidal keeps the transplants' fire by the south path. She ran a bar "
                   "in Valencia for twenty years, she's the one the transplants go to when something goes wrong, "
                   "and she plays cards with Adrian every Friday. Hear her out, all of it, and then take what she's "
                   "said up to Aranelle Windrunner at the refuge, so the family can answer it. Adrian says the worst "
                   "thing he could do is hear one side tired and the other side fresh."),
             objectives=[{"type": "dialogue", "topics": ["who_he_was", "what_you_want", "the_windrunners"]}],
             accept=("Sit down, both of you. If Adrian's going to rule on Jaime, he's going to hear about Jaime first, "
                     "the real one."),
             done=("So that's what she says, and I don't hate her for it. He slept on our floor the first winter, "
                   "when the newcomers had nowhere, and he mended the cradle my youngest still sleeps in. He taught "
                   "my girls a card game where everybody cheats, and they think it's the best thing anybody ever "
                   "taught them. Dolores had him for thirty years, she says. We had him for three, and they were the "
                   "only three years my daughters have known since the grove burned. I'm not asking for the guitar. "
                   "I'm asking for something of his to put by their bed."),
             line=("Dolores first, then Aranelle. I'll stand where they can both see me, and I won't say anything "
                   "until they've finished."),
             topics={
                 "who_he_was": T(
                     "Who was Jaime to you?",
                     "Jaime fixed lorries in Zaragoza and he fixed everything here, and he never once charged anybody "
                     "for it. We came through in the same field, eleven of us, in the rain, and he was the one who got "
                     "a fire going with wet wood and a lot of swearing. He sang every song wrong, on purpose, until "
                     "you sang it right to shut him up. That first month he kept us alive with jokes. Then he went to "
                     "sleep at the elves' place, and we didn't hold it against him."),
                 "what_you_want": T(
                     "What do you want from his things?",
                     "The slate with his mother's pictures, because if anybody ever finds her, it should go to her "
                     "from one of us. The Real Zaragoza scarf, because he wore it to every Friday game and it smells "
                     "of him. And the guitar, because he played it at this fire every week, and it belongs where it "
                     "was played. I know how that sounds. I've buried enough of us here to know what I want from the "
                     "next one."),
                 "the_windrunners": T(
                     "What about the Windrunners?",
                     "I've got nothing against Aranelle, and her girls are lovely. But they had him for three years "
                     "and we had him for the whole of his life that mattered before this. When we go, nobody here "
                     "will remember what we were. The things we carried through are all that's left of where we came "
                     "from, and I don't want his ending up on an elf's shelf as a curiosity. Tell Adrian that, and "
                     "tell him I said it kindly."),
             }),
        dict(id="rq_adrian_where_he_fell", title="Where He Fell", giver="as_tf_refuge_mother",
             turn_in="astranaar_innkeeper", zone="Ashenvale West",
             desc=("Aranelle remembered something at the end, almost as an afterthought. Jaime carried a satchel "
                   "everywhere, and he never went out without it. Sentinel Shalasyr brought his body home and left "
                   "the rest on the Night Run, so his satchel is still out there where he fell. Adrian won't rule "
                   "without everything Jaime owned in front of him, because he says you don't give a decision on half "
                   "the evidence. Go out to the Night Run in Ashenvale West with him and find it. Whatever's living "
                   "on that stretch of trail killed a man four days ago, so go carefully."),
             objectives=[{"type": "fight", "target": "rq_adrian_night_run", "count": 1,
                          "label": "Find Jaime's satchel on the Night Run"}],
             accept=("He kept a pack of cards in it, and his tools. If the cats left anything, I'd like the girls to "
                     "know where it went."),
             done=("That's my token. Jaime left a letter with me, oh, a year ago, sealed with candle wax because he "
                   "couldn't find a seal. He paid for a year's keeping in advance and made me promise. If he didn't "
                   "come back from somewhere, I was to give it to whoever brought me this token, and it was to be "
                   "read out loud by somebody fair. Those were his words, I wrote them on the envelope. I suppose "
                   "that's you, Adrian."),
             line=("Stay behind me on the trail and watch the canopy. Shalasyr said something came out of the roots "
                   "after the cats, so I'll hold the front and you watch above."),
             topics={}),
        dict(id="rq_adrian_ruling", title="Read Out Loud by Somebody Fair", giver="astranaar_innkeeper",
             turn_in="rq_dolores_vidal", zone="Astranaar",
             desc=("Innkeeper Rimble has kept Jaime's letter for a year, in a drawer under the bar, with a note on "
                   "the envelope in Rimble's own hand: to be read out loud by somebody fair. Adrian has called both "
                   "sides into the inn. Dolores and three of the transplants are at one table, and Aranelle and her "
                   "girls are at another. Ask Rimble for the letter, hear what's in it with Adrian, and then go with "
                   "him to tell Dolores how he's ruled. He's already said he'll rule by whatever Jaime wanted, "
                   "whoever it goes against."),
             objectives=[{"type": "dialogue", "topics": ["the_letter", "what_it_says", "the_room"]}],
             accept=("I've got it right here. I haven't opened it, and I'll thank you not to suggest I might have."),
             done=("Don't say it, Adrian. I heard it, I heard all of it, and I know what you're going to say. You read it out like "
                   "you were reading a penalty decision, Adrian, with your hands behind your back. Three years "
                   "you've sat at my fire. I know it's what he wanted. I know you're right. I'm going to be angry "
                   "with you for a while anyway, and you're going to let me."),
             line=("Whatever's in it, I'll rule by it. I want you to hold me to that if I look like I'm changing my "
                   "mind halfway through."),
             topics={
                 "the_letter": T(
                     "May we have Jaime's letter?",
                     "Here it is, wax and all. He sat at that table by the window and wrote it on the back of an old "
                     "supply list, and he crossed out more than he kept. When he gave it to me he said that if he "
                     "ever went out and didn't come back, everybody would start pulling at his things, and he'd "
                     "rather tell them himself. He laughed when he said it. I think he meant every word."),
                 "what_it_says": T(
                     "What does the letter say?",
                     "He wrote this. Everything I've got goes to Aranelle and her girls, the guitar and all. My "
                     "friends from home have got each other, and they'll always have each other, but the Windrunners "
                     "only had me. Give the slate to Dolores, because she'll know what to do if my mother's ever "
                     "found. Don't fight about any of it. Play cards instead, and cheat, and think of me. That's all "
                     "of it, and it's signed with a little drawing of a lorry."),
                 "the_room": T(
                     "How did they take it?",
                     "Aranelle cried, and her youngest asked if the guitar was coming home now. Dolores didn't move at "
                     "all until Adrian said he'd rule by it, every word of it, and then she got up and walked out. "
                     "Two of the newcomers at her table went with her, and they didn't look at him. One of them plays "
                     "cards with him every Friday. He stood there with his hands behind his back until the room was "
                     "empty, and then he asked me for a glass of water."),
             }),
        dict(id="rq_adrian_fire", title="A Seat at the Fire", giver="rq_dolores_vidal", turn_in="rq_dolores_vidal",
             zone="Astranaar",
             desc=("Adrian has ruled, and Jaime's things have gone to the Windrunners, all but the slate. The "
                   "transplants are furious with him, and some of them are people he plays cards with. That night "
                   "he stands at the edge of the south path for a long time, looking at their fire. In three years "
                   "he's never once walked up to a fire and sat down without somebody waving him over first. Tonight "
                   "he's going to, and he's going to be ready for them to tell him to leave. Walk to the fire with "
                   "him. You don't have to say anything."),
             objectives=[{"type": "explore", "target": "Astranaar", "target_x": 66, "target_y": 82, "radius": 3,
                          "count": 1, "label": "Walk to the transplants' fire with Adrian"}],
             accept=("If you've come to sit, sit. If you've come to talk about it, I'm not ready."),
             done=("He sat down. He didn't ask, he just sat down on the end of the log with his hands on his knees, "
                   "like he was waiting for the whistle to tell him he'd been sent off. Nobody said anything for a "
                   "long minute, and you could hear the fire. Then I passed him the bread, because he looked like he "
                   "hadn't eaten, and because Jaime would have thrown it at him. Nobody made a speech about it. He's still "
                   "sitting there. I think he's going to sit there all night."),
             line=("I'm going to walk over and sit down, and I'm not going to wait to be asked. If they tell me to "
                   "go, I'll go. Stay a step behind me."),
             topics={}),
    ],
)

# =====================================================================================================================
# FREJA LINDQVIST (Priest 6, Valley of Trials). Goal: to find William. The trader's rumour of a rude American fixing
# goblin flying machines on the Shimmering Flats, the dangerous road she won't wait out, the goblin baby she delivers
# first. Ending (signed off): William, under a machine, "You took your time." Happy. William is Kyle's friend's
# namesake: sarcastic, hates stupid people, the most loyal man there is.
# =====================================================================================================================
RECRUITS["freja_priest"] = dict(
    level=6,
    ask=("A trader's saying there's an American on the Shimmering Flats who fixes goblin flying machines and swears "
         "at all of them. That's my idiot, I know it is. I'm going today, with you or without you, and I'd rather it "
         "was with you."),
    after=("I hit him, you saw. He's lucky I didn't break his arm, and he knows it, and he said thank you. I've got "
           "a year of letters for him to read, and he's going to read every one of them out loud to me."),
    people=[
        ("rq_william_grady", "William Grady", "Saltwheel", 46, 78, "human", "male", 4,
         "If you're here to tell me it's making a noise, I know it's making a noise. Hand me the wrench or keep "
         "walking."),
    ],
    fights={
        "rq_freja_the_crust": dict(
            zone="The Shimmering Flats", sub="The Crust", level=35, scales=True,
            waves=[["Saltcrust Skitterer", "Saltcrust Skitterer"],
                   ["Crustback Scorpid", "Glasswing Darter"],
                   ["Pan-Crawler Drone", "Pan-Crawler Drone", "Crustback Scorpid"]],
            intro=("Halfway across the crust the salt starts to crack and lift, and the skitterers that live under it "
                   "come up into the heat."),
            between=["A scorpid shoulders out of the salt behind you, and the darters that follow it everywhere "
                     "come shimmering in low.",
                     "The ground hums, and the drones from the nearest mound come out to see what all the noise is "
                     "about."],
            won=("The flats go still and white again. Freja doesn't even look back, and Saltwheel's tower is right "
                 "there on the edge of the salt."),
            where="the open crust between the Needles and Saltwheel"),
    },
    quests=[
        dict(id="rq_freja_rumour", title="The Rude American", giver="vot_goblin_tinkerer",
             turn_in="vot_goblin_tinkerer", zone="Valley of Trials",
             desc=("A trader passing through the Valley of Trials says there's an American working at a goblin "
                   "workshop out on the Shimmering Flats. He fixes their flying machines, and he's so rude to the "
                   "goblins that they've tried to sack him twice. Both times they hired him back the next morning, "
                   "because he's the best they've got. Freja knew who it was before the trader had finished talking. "
                   "Her husband William kept aeroplanes flying at Billund airport, he's from Washington, and he can't "
                   "stand stupid people of any species. Fizzcrank Sprocketspin, the valley's goblin tinkerer, sends "
                   "his work out to the Flats. Freja wants to know exactly where, and she wants it now."),
             objectives=[{"type": "dialogue", "topics": ["the_american", "where", "the_road"]}],
             accept=("The midwife wants to talk to me. That's never happened, and I'm suddenly worried about my "
                     "health."),
             done=("Saltwheel, then, at the racers' garage, and ask for Grizzik Vane, because she's the one who keeps "
                   "hiring your American back. And if he's your husband, lady, you tell him I said the gyro was a "
                   "prototype. He'll know which one."),
             line=("You ask him. If I ask, I'll shout, and goblins stop talking when you shout. Don't let him change "
                   "the subject."),
             topics={
                 "the_american": T(
                     "What do you know about the American mechanic?",
                     "I know he called my cousin's gyrocopter a lawnmower with ambition, and then he fixed it in an "
                     "afternoon, and now it's the only one in Saltwheel that comes down when you ask it to. He calls "
                     "everybody buddy and means it as an insult. He works with the radio on, except there's no "
                     "radio, so he hums. Tall, beard, swears in some language nobody's heard. My cousin says it's the "
                     "best money she ever spent and she hopes he falls in the salt."),
                 "where": T(
                     "Where exactly is he?",
                     "Saltwheel, on the far side of the Shimmering Flats, the old racing town. Grizzik Vane keeps "
                     "four hands on the payroll at the garage for a race that hasn't run since the worlds joined, and "
                     "your American's one of them. The racers haven't moved in years, but every flying machine on "
                     "the Flats goes to that garage when it breaks. It's a long way from here, lady. It's a long way "
                     "from anywhere."),
                 "the_road": T(
                     "How do we get there?",
                     "South through the Barrens, down into the Needles, and then straight out across the salt. The "
                     "caravans wait for the dry season to settle before they cross, because the crust hatches things "
                     "in the heat, and the things are hungry. The next one goes in about three weeks. You're going to "
                     "tell me you're not waiting three weeks. I can see it on your face."),
             }),
        dict(id="rq_freja_no_safer_road", title="No Safer Road", giver="vot_goblin_tinkerer", turn_in="sw_doctor",
             zone="The Shimmering Flats",
             desc=("The caravans won't cross the Shimmering Flats for another three weeks, because the crust is "
                   "hatching and the things that hatch are hungry. Freja isn't waiting three weeks. She hasn't waited "
                   "for anything since the night she landed, and she says she's not starting now when he's a few "
                   "days away. Cross the open crust with her to Saltwheel and keep her alive on the way, because "
                   "she's spending her mana on you and none of it on herself. When you reach the town, ask for "
                   "Grizzik Vane at the garage."),
             objectives=[{"type": "fight", "target": "rq_freja_the_crust", "count": 1,
                          "label": "Cross the Shimmering Flats to Saltwheel"}],
             accept=("Straight across the salt? With a priest who looks like she's about to bite somebody? I suppose "
                     "that's fine, then. Bring me back a racer part, if you live."),
             done=("You, the human with the robes, are you a healer? Are you any kind of healer? Grizzik's sister has "
                   "gone into labour three weeks early, upstairs at Vozzi's, and the baby's turned the wrong way, "
                   "and I fix salt sores, I don't do this. I've never done this. She's been at it since dawn and "
                   "she's getting tired, and Grizzik's just walking in circles. Please, whoever you're looking for "
                   "can wait an hour, can't they?"),
             line=("If something bites you, I'll fix it. If something bites me, you keep walking and I'll catch up. "
                   "That's an order, and I'll argue about it afterwards."),
             topics={}),
        dict(id="rq_freja_early", title="Early", giver="sw_doctor", turn_in="sw_doctor", zone="Saltwheel",
             desc=("Freja didn't even ask where William was. She heard the words early and turned the wrong way, and "
                   "she was up Vozzi's stairs before Doc Pellik had finished talking, cracking her knuckles as she "
                   "went. She took her old wooden horn out of her pocket on the landing, the one midwives in Denmark "
                   "use to listen for a baby's heartbeat. Now she's in there with Grizzik's sister Zizzi, and her voice has "
                   "gone very quiet and very calm, the way it does in a fight that's going badly. Doc Pellik is "
                   "outside the door with his hands full of towels, and he's going to tell you everything whether "
                   "you ask or not. Stay with him."),
             objectives=[{"type": "dialogue", "topics": ["whats_happening", "what_she_said", "the_doc"]}],
             accept=("Stand by the wall. No, over there, where she told me to stand. She said if anybody comes through "
                     "that door who isn't carrying hot water, she'll throw them back down the stairs."),
             done=("It's a girl. She's tiny and furious and perfect, and she came out yelling at all of us. The "
                   "human turned her, with her hands, and talked to the mother the whole time like they were sitting "
                   "over tea. Then she put that wooden horn on the baby's chest and listened for a long time, and "
                   "she cried, and she told me if I ever mentioned it she'd break my nose. Grizzik's in there "
                   "holding her niece and she won't let go of her. She wants to talk to you, both of you. She says "
                   "she knows who your healer's looking for."),
             line=("Keep the doc out of my way and keep the water coming. This one's going to take a while, and I "
                   "want quiet."),
             topics={
                 "whats_happening": T(
                     "What's happening in there?",
                     "The baby's lying wrong, feet down, and goblin babies are big in the head for goblins, and Zizzi's "
                     "been pushing since dawn with nothing happening. Your priest walked in, looked at her for about "
                     "four heartbeats, and said she was going to turn it. Turn it, from the outside, with her hands! "
                     "I've read about that in a book with pictures, and I didn't believe the book. Now she's doing it, "
                     "and talking to Zizzi about handball the whole time, whatever handball is."),
                 "what_she_said": T(
                     "What did she tell you to do?",
                     "Boil every pot of water in the inn, tear up the clean sheets, and get Grizzik out of the room "
                     "before she has to do it herself. She said it all in one breath without raising her voice, and "
                     "everybody just did it, me included. Then she said if the doctor faints, step over him. I'm the "
                     "doctor. I've decided not to faint, out of pride."),
                 "the_doc": T(
                     "Are you all right, Doc?",
                     "I fix salt sores and sunburn and the things the bugs do to a hand, and I've never once done "
                     "this, not ever. I came out to the Flats because nobody gets born here, nobody's been born in "
                     "Saltwheel for six years. I thought I'd be the doctor who never had to do the frightening part. "
                     "Ask me again in an hour."),
             }),
        dict(id="rq_freja_under_the_machine", title="Under the Machine", giver="sw_pit_boss",
             turn_in="rq_william_grady", zone="Saltwheel",
             desc=("Grizzik Vane hasn't put her niece down since the baby was born, and she's not going to put her "
                   "down now just because somebody wants to talk to her. She's the pit boss at Saltwheel's garage, and he "
                   "keeps four hands on the payroll for a race that hasn't run in years. One of them is a tall human "
                   "with a beard, from somewhere called Washington, who hums while he works and calls everybody "
                   "buddy. Freja has gone very still, and she hasn't said a word in a minute, which you've never "
                   "seen before. Talk to Grizzik, and then take her to the garage."),
             objectives=[{"type": "dialogue", "topics": ["your_niece", "the_mechanic", "where_he_is"]}],
             accept=("Quietly, she's asleep. If you wake her, I'll put you on the payroll and make you sweep the "
                     "straight."),
             done=("You took your time. No, don't, I'm covered in grease, you'll ruin your robes. Fine, then, do it, "
                   "I don't care about the robes either. Three years, Freja. I checked every list in every town between here and the "
                   "Barrens, and nobody keeps a list for Danes who get cranky in the morning. I've been fixing "
                   "goblin garbage so somebody would have to come find me. Ow, that really hurt. Yeah, okay, I earned that one. "
                   "Don't let go yet."),
             line=("He's in there, I know he is. I can hear somebody humming the wrong words to a song in that garage, and I'd know "
                   "that noise anywhere. Give me a minute before we go in."),
             topics={
                 "your_niece": T(
                     "How's your niece?",
                     "Perfect, loud, and holding my finger like she owns it, which she does. Zizzi's asleep and she's "
                     "fine, the human made sure of it, and she says Zizzi's to stay in bed for a week and I'm to do "
                     "everything. Zizzi's calling the little one Frizza, after your healer, if she'll allow it. Your "
                     "healer said she'd allow it if I stopped crying in the corridor. I haven't managed it yet."),
                 "the_mechanic": T(
                     "Tell her about your human mechanic.",
                     "Showed up the first spring, walking across the salt alone, carrying a toolbox he'd built himself "
                     "out of a racer's door. Looked at my gyrocopter for ten seconds and told me everybody who'd ever "
                     "touched it was an idiot, and he was right. He says my name wrong on purpose. He's the most "
                     "irritating human alive, and if anybody touches my garage, he's the first one out the door with "
                     "a wrench. He talks about his wife at night, when he thinks nobody's listening, and he never "
                     "says her name. Just my wife, like she's the only one."),
                 "where_he_is": T(
                     "Where is he right now?",
                     "Under the blue gyro at the back of the garage, where he's been since breakfast, swearing at the "
                     "rotor. You'll hear him before you see him. Lady, you've gone white, and you were steady as stone "
                     "an hour ago. Go on in there. I'll tell him nothing, I want to see his face."),
             }),
    ],
)

# =====================================================================================================================
# GRAHAM ASHWORTH (Warlock 52, the Pale Watch). Goal: to find Tom. The traveller's choir, the dying patrol on the road
# he sits with, singing at dusk. Ending (profile): Tom, leading a choir badly and loudly. Happy. (Tom's first words are
# changed from the profile's draft so they don't repeat William's.)
# =====================================================================================================================
RECRUITS["graham_warlock"] = dict(
    level=52,
    ask=("There's a traveller at the Pale Watch who says there's a choir at the Bulwark, transplant soldiers, led by "
         "an Englishman who sings terribly loud and makes everybody join in. That's my Tom, love. The road there's "
         "all plague country. Will you come with me?"),
    after=("We're going to plant the garden at the Pale Watch, me and Tom, and he's already singing to the seed "
           "packets. I'd like you to come and see it when it's up. I'd like that very much."),
    people=[
        ("rq_tom_whitlow", "Tom Whitlow", "The Bulwark", 72, 66, "human", "male", 15,
         "Choir's at dusk, love. You don't need to be able to sing. I can't, and I lead it."),
    ],
    fights={
        "rq_graham_slow_patrol": dict(
            zone="Western Plaguelands South", sub="Sorrow Hill", level=52, scales=True,
            waves=[["Plague-Ridden Wolf", "Plague-Ridden Wolf", "Plaguewing Vulture"],
                   ["Wandering Skeleton", "Wandering Skeleton", "Andorhal Skeleton"],
                   ["Diseased Black Bear", "Plague-Ridden Wolf", "Plaguewing Vulture"]],
            intro=("Graham kneels by the patrol and takes the nearest one's hand. The wolves have smelled the dying "
                   "from the road, and they come up the hill."),
            between=["Bones climb out of the old graves on Sorrow Hill, drawn by the same thing the wolves were, and "
                     "Graham doesn't look up.",
                     "A bear comes last, sick to the eyes, with the vultures circling above it. Behind you Graham's "
                     "talking softly, the way he talks to people who are going."],
            won=("The hill is quiet. Graham stays where he is until the last of the patrol has gone, and then he "
                 "closes their eyes, writes their three names on the back of his hand, and gets up."),
            where="Sorrow Hill, where the patrol is dying"),
    },
    quests=[
        dict(id="rq_graham_choir", title="A Choir at the Bulwark", giver="wpln_pf_scout", turn_in="wpln_pf_scout",
             zone="The Pale Watch",
             desc=("Graham has been looking for his husband Tom for three years. He goes through the lists in every "
                   "town he passes, and he hasn't missed one yet. Tom teaches music at a primary school outside "
                   "Preston, and he sings in the car whether you like it or not, very loudly and very badly. This "
                   "morning Scout Mateo Brandt came in off the south road talking about a choir at the Bulwark. It's "
                   "transplant soldiers, he says, led by an Englishman with a voice like a foghorn who makes "
                   "everybody join in. Graham went white and sat down on the step. Ask the scout everything he "
                   "saw, because Graham's hands are shaking too much to hold his cup."),
             objectives=[{"type": "dialogue", "topics": ["the_choir", "the_englishman", "the_road_south"]}],
             accept=("Graham's friend, are you? He's sat on that step like I told him his house was on fire. I only "
                     "mentioned some singing."),
             done=("Go, then, the pair of you, and go carefully. If it's his Tom, I'll want to hear about it. If it "
                   "isn't, I'll want to know that as well, so I don't tell anybody else about that choir until I've "
                   "made sure. I wouldn't do that to the next one."),
             line=("You ask him, love. I've got as far as sitting down, and I don't think I'll manage much more "
                   "until I know."),
             topics={
                 "the_choir": T(
                     "Tell me about this choir.",
                     "I was passing the Bulwark's chapel at dusk and the whole building was singing. Soldiers, "
                     "Forsaken guards, two orcs and a man with a bandaged face, all of them crammed in together and "
                     "singing a song I'd never heard. It sounded like a fight in a pub. I stood outside the door for "
                     "the whole thing and I couldn't have told you why. Chaplain Marchand lets them use the chapel "
                     "every evening."),
                 "the_englishman": T(
                     "What did the Englishman look like?",
                     "Round, cheerful, waving his arms like he was trying to land an aeroplane. He's got the worst "
                     "voice I've ever heard and he doesn't care, which is somehow the point. When the song finished "
                     "he told the orcs they'd been flat and he loved them for it. Somebody called him Tom, I think. I "
                     "didn't think it mattered until I saw Graham's face."),
                 "the_road_south": T(
                     "What's the road to the Bulwark like?",
                     "Bad, and getting worse. It runs south past Sorrow Hill, and the plague's thicker there than it's "
                     "been in a year. I passed a patrol from the Bulwark sat by the roadside, three of them, too sick "
                     "to walk and too stubborn to die. I couldn't do anything for them. If they're still there, "
                     "they won't be for long."),
             }),
        dict(id="rq_graham_slow_patrol", title="The Slow Ones", giver="wpln_pf_scout", turn_in="wpl_pf_chaplain",
             zone="Western Plaguelands South",
             desc=("The patrol Scout Brandt passed is still on Sorrow Hill, three soldiers from the Bulwark, dying "
                   "slowly of something nobody can treat. Graham could walk past them. He's been looking for Tom for "
                   "three years and the Bulwark is a few hours away. He won't walk past them. He spent nineteen years sitting with "
                   "people at the end, and he says the slow ones are the ones who most need somebody there. He's "
                   "going to stay with them until it's over, and the plague country around the hill isn't going to "
                   "leave him alone while he does it. Guard him on Sorrow Hill, and when it's done, take their names "
                   "to Chaplain Odile Marchand at the Bulwark."),
             objectives=[{"type": "fight", "target": "rq_graham_slow_patrol", "count": 1,
                          "label": "Guard Graham on Sorrow Hill"}],
             accept=("Sorrow Hill's south of the road, past the second milestone. Mind the graves, they don't stay "
                     "shut."),
             done=("Corporal Hesketh, Private Adebayo, Private Lusk. I'll write them in the book tonight, in the "
                   "proper place, and I'll say them at the tomb when I walk out tomorrow. They were mine, you know, "
                   "from Sorrow Hill, before we came in behind this wall. Your friend sat with them. Not many people "
                   "would have, with that road and that sickness. You'll be here for the choir, then. They start at "
                   "dusk, and you won't need telling where."),
             line=("I'm going to sit with them, love. It's what I'm for. Keep the dogs off and let me do it slowly, "
                   "because slow's the point."),
             topics={}),
        dict(id="rq_graham_dusk", title="Singing at Dusk", giver="wpl_pf_chaplain", turn_in="rq_tom_whitlow",
             zone="The Bulwark",
             desc=("You reach the Bulwark's chapel at dusk, and you hear the singing from the gate. Soldiers, "
                   "Forsaken guards, two orcs and a man with a bandaged face are crammed in shoulder to shoulder, "
                   "and somewhere at the front one voice is louder and worse than all of them put together. Graham "
                   "has stopped walking. He's standing in the road with his hand over the watch pinned upside down "
                   "on his chest, the one Tom gave him the year they married. Walk into the chapel with him."),
             objectives=[{"type": "explore", "target": "The Bulwark", "target_x": 72, "target_y": 66, "radius": 4,
                          "count": 1, "label": "Walk into the chapel with Graham"}],
             accept=("Go on in. They won't stop for you, they never stop for anybody, and I've given up asking."),
             done=("I saw him at the back. I knew him by the way he stands, like he's on a ward and somebody might "
                   "need him. I finished the verse, love, I had to, the lads would've been lost without me. Then I "
                   "walked down the aisle and he couldn't say a word, not one, and he's never once been short of "
                   "something to say. You're late, Graham. You're always late off nights. Now come here and sing the "
                   "harmony, I've kept it free for three years."),
             line=("That's him, love, that's his voice. Nobody else on either world sings that flat that proudly. Walk in "
                   "with me, love, and don't let go of my arm."),
             topics={}),
    ],
)

# =====================================================================================================================
# DIEGO SALAZAR (Tinker 5, Deathknell). Goal: to finish the beetle, and to open his own workshop. The beetle needs a
# heart: metal from deep in a dangerous mine, a core from a broken old machine guarded by the things that broke it.
# Ending (profile): the beetle walks, he cries for his mother for the first time; Luisa came through and is in Ratchet.
# Happy.
# =====================================================================================================================
RECRUITS["diego_tinker"] = dict(
    level=5,
    ask=("My friend, you know the beetle, the one I show everybody? I want to tell you what it really is, and then I "
         "want you to help me finish it. I've been saying nearly finished for eleven months, and it's time I stopped "
         "saying it."),
    after=("Snitch put my name on the traders' lists, like he said, and today a letter came. It's from Luisa, my "
           "sister Luisa, and she's in Ratchet, she's fine, she saw my name on a list and she wrote. I read it six "
           "times. Sure, sure, I'm crying again, so what."),
    people=[
        ("rq_luisa_salazar", "Luisa Salazar", "Ratchet", 36, 50, "human", "female", 8,
         "I keep the books for three goblin captains, and every one of them thinks he's my favourite. My little "
         "brother would have loved this town, it's all broken things and loud people."),
    ],
    fights={
        "rq_diego_overrun_claim": dict(
            zone="Deathknell", sub="The Overrun Claim", level=5, scales=True,
            waves=[["Claim Spider", "Claim Spider"],
                   ["Dead Digger", "Dead Digger", "Claim Spider"],
                   ["Dead Digger", "Claim Spider", "Claim Spider"]],
            intro=("Diego taps the wall of the old shaft, listening, and says she's in there, my friend, she's right "
                   "there. The spiders in the timbers hear him too."),
            between=["Something shuffles up out of the dark below, still carrying a pick, still wearing the "
                     "Deathknell crew's lamp on its head.",
                     "More of the dead diggers come up the shaft with the spiders riding the beams above them, and "
                     "Diego keeps chipping at the vein the whole time."],
            won=("Diego comes up out of the shaft with a lump of blue grey metal in both hands, laughing, and won't "
                 "let anybody else carry it."),
            where="the old claim shaft at Deathknell"),
        "rq_diego_sludge_fen": dict(
            zone="Northern Barrens", sub="Sludge Fen", level=14, scales=True,
            waves=[["Sludge Elemental", "Sludge Elemental"],
                   ["Pumpjack Guard", "Venture Co. Oil Driller", "Sludge Elemental"],
                   ["Sludge Elemental", "Sludge Elemental", "Pumpjack Guard"]],
            intro=("The old pumpjack stands rusted solid in the fen, and the sludge that broke it rises out of the "
                   "oil around its feet."),
            between=["The Venture Company's men come running to see who's touching their machine, even though "
                     "nobody's run it in years.",
                     "The fen heaves, and more of the sludge pulls itself up the pumpjack's legs while Diego works "
                     "the governor loose."],
            won=("Diego lifts the governor out of the pumpjack's heart, a brass drum the size of a fist, and holds "
                 "it up to his ear for a long time before he says she's still good."),
            where="the dead pumpjack in the Sludge Fen"),
    },
    quests=[
        dict(id="rq_diego_beetle", title="The Tin Beetle", giver="br_tf_market_goblin", turn_in="br_tf_market_goblin",
             zone="Brill",
             desc=("Diego has shown everybody his clockwork beetle, and nobody has ever seen it move. Today he told "
                   "you what it is. When he was seven, in Maracaibo, his mother bought him a wind up tin beetle from "
                   "a market stall, and he took it apart the same afternoon to see how it walked. He couldn't get "
                   "it back together, and he cried for a whole day, and his mother told him he'd fix it when he was "
                   "older. She died eight months before the Integration. The beetle is that one, rebuilt bigger and "
                   "better, and the only thing it's missing is a heart, a mainspring that won't ever wear out. "
                   "Snitch Bramblecog trades goblin parts in Brill's market, and Diego wants you to hear what he "
                   "says, because he thinks he already knows the answer and he doesn't like it."),
             objectives=[{"type": "dialogue", "topics": ["a_mainspring", "the_metal", "the_core"]}],
             accept=("The kid with the screws in his mouth has brought a friend. That usually means he wants "
                     "something I don't sell."),
             done=("Metal from the old claim at Deathknell and a governor out of a dead pumpjack, then. That's two "
                   "things nobody sane goes and gets, and he's going to go and get them, I can tell by the way he's "
                   "humming. If he pulls it off, I'll eat my hat. I don't own a hat, so I'll buy one first, out of "
                   "respect."),
             line=("Let Snitch talk. He loves to talk, and if you let him, he'll tell you what he knows by accident. "
                   "I'll pretend to look at his gears."),
             topics={
                 "a_mainspring": T(
                     "Do you sell a mainspring that won't wear out?",
                     "Nobody sells one of those, friend, because nobody makes one. Goblin springs are built to break "
                     "in a year so you come back and buy another, which is called business. A spring that lasts "
                     "forever needs two things nobody stocks. You'd want springsteel, which only comes out of the "
                     "ground in one or two places, and you'd want a proper governor to keep it honest. The kid "
                     "knows that already, you can see it on his face."),
                 "the_metal": T(
                     "Where would springsteel come from?",
                     "The old claim shaft at Deathknell. Foreman Gresk's crew struck a vein of it, blue grey and "
                     "springy as a willow, right before the spiders moved in and the crew died and got back up. "
                     "Now they're down there still digging, and the spiders are down there eating whatever comes "
                     "close. Gresk won't let anybody near it. He says it's because of the danger, and I think "
                     "it's because he's embarrassed."),
                 "the_core": T(
                     "And the governor?",
                     "There's an old Venture Company pumpjack out in the Sludge Fen, in the Northern Barrens, the "
                     "first one they ever built. It ran for twenty years on a goblin governor that never once "
                     "missed a beat, and then the sludge came up out of the oil and broke it. They never got it "
                     "back, because the sludge never left. If that governor's still in there, it's the best one on "
                     "this side of the sea."),
             }),
        dict(id="rq_diego_deep_metal", title="Springsteel", giver="br_tf_market_goblin", turn_in="dk_foreman_gresk",
             zone="Deathknell",
             desc=("The old claim shaft at Deathknell has a vein of springsteel in it, blue grey and springy as a "
                   "willow. Foreman Gresk's crew struck it the week the spiders came, and then the crew died, and "
                   "now they're down there digging still, with the spiders riding the beams over their heads. "
                   "Diego says he can hear the vein when he taps the wall, the way he used to hear a phone's "
                   "battery going bad in Maracaibo. Go down the shaft with him and keep the claim's leftovers off "
                   "him while he chips it loose. Then you'll have to explain yourselves to Foreman Gresk."),
             objectives=[{"type": "fight", "target": "rq_diego_overrun_claim", "count": 1,
                          "label": "Get the springsteel out of the old claim"}],
             accept=("Bring Gresk a lump of it, after. Not to apologise, just so he knows the vein was real."),
             done=("I told you not to touch the shaft. I told everybody not to touch the shaft, and you went down it "
                   "and came back up with my vein in a bag. Let me see it. That's the stuff, all right, blue as a "
                   "bruise. My crew died for that vein, you know, and they're still down there working it. Tell "
                   "the kid to make something good out of it, or I'll come and take it back."),
             line=("Hold the light steady for me, my friend. She's shy, this vein, she doesn't like to be rushed, "
                   "and I want to take her out in one piece."),
             topics={}),
        dict(id="rq_diego_governor", title="The Pumpjack's Heart", giver="dk_foreman_gresk",
             turn_in="br_tf_market_goblin", zone="Northern Barrens",
             desc=("The first pumpjack the Venture Company ever built still stands in the Sludge Fen in the Northern "
                   "Barrens. It ran for twenty years on a goblin governor that never missed a beat, until the sludge "
                   "came up out of the oil and broke it, and the sludge never left. Diego wants that governor. He "
                   "says a machine that good doesn't die, it just waits, and he talks about the pumpjack like it's an "
                   "old man in a hospital bed. Go out to the fen with him and hold off the sludge while he opens the "
                   "machine up. The Venture Company's men still guard it, though nobody's run it in years. Bring the "
                   "governor back to Snitch in Brill."),
             objectives=[{"type": "fight", "target": "rq_diego_sludge_fen", "count": 1,
                          "label": "Take the governor out of the dead pumpjack"}],
             accept=("The fen's a long way from here, and it smells worse than my crew. Watch your feet."),
             done=("Well, I'm going to have to buy a hat. That's a Breakwrench governor, first series, and I haven't "
                   "seen one outside a museum in Undermine. Look at the kid's hands, he's shaking. I'll clear the "
                   "counter. If he's going to build it, he's going to build it here, where somebody can see."),
             line=("He's tired, this old pumpjack, my friend, but he's not dead. Keep the sludge off me and I'll "
                   "get his heart out gently."),
             topics={}),
        dict(id="rq_diego_wind_it", title="Wind It", giver="br_tf_market_goblin", turn_in="br_tf_market_goblin",
             zone="Brill",
             desc=("Snitch has cleared his counter, and Diego has laid everything out on it in rows: the beetle, the "
                   "springsteel, the governor, a dozen tiny screws and the little blue spudger from his phone kiosk "
                   "in Maracaibo. He hasn't hummed once since he started, which you've never seen. Every few minutes he "
                   "picks up the spudger, turns it over in his fingers and puts it down again without using it. "
                   "He's building the heart, and it's going to take him most of the evening. Snitch will keep talking whether anybody "
                   "listens or not, so stay with them, and be there when he winds it."),
             objectives=[{"type": "dialogue", "topics": ["is_he_all_right", "what_snitch_saw", "a_workshop"]}],
             accept=("Don't lean on the counter. Don't breathe on the counter. Honestly, just stand over there and "
                     "watch, like I'm doing."),
             done=("He wound it, and it walked. It went right across my counter on its little legs, turned round at "
                   "the edge like it knew, and walked back to him. He laughed, and then he put his head down on the "
                   "counter and cried, and he kept saying mama, mama, for a long time. I didn't say anything, for "
                   "once in my life. I'm putting his name on the traders' lists tonight, the ones that go to "
                   "Ratchet and the Bay. A workshop needs customers, and a man who can do that needs a workshop."),
             line=("Don't talk to me for a while, my friend, okay? Not because I'm angry. I just need to hear this "
                   "one properly."),
             topics={
                 "is_he_all_right": T(
                     "Is he all right?",
                     "He's quiet, and I've never once heard him quiet. Normally he talks to a machine the whole time "
                     "he works on it, she's tired, she's being difficult, all of that. Tonight he's just looking at "
                     "the pieces. Every so often he stops and holds the beetle up to the lamp like he's checking it's "
                     "still there. I'd leave him be, if I were you."),
                 "what_snitch_saw": T(
                     "What's he actually doing?",
                     "He's winding the springsteel into a coil so tight you could set a clock by it, and he's seated "
                     "it in the governor so the governor lets it out one tick at a time, forever. I've been in this "
                     "trade forty years, and I've never seen anybody do it by hand. Undermine would pay him a "
                     "fortune for it. He'd tell them no, and he'd be polite about it, and then he'd go and fix "
                     "somebody's kettle for free."),
                 "a_workshop": T(
                     "Where's he going to work after this?",
                     "There's an empty shop on the market lane here, two doors down, with a good window and a roof "
                     "that only leaks on the left. I've already told him it's his if he wants it. He wants a sign "
                     "in two colours with the letters slightly crooked, he says, because that's how he likes it. "
                     "I said I'd paint it myself, badly, as a favour."),
             }),
    ],
)

# =====================================================================================================================
# AMA BOATENG (Priest 7, Razor Hill). Goal: to find her replacement, and let herself be replaced. The fever taking the
# children first, the herb she won't send anyone else for, the collapse she hid, Grasha's two days. Ending (profile):
# "You'll do." Happy. Her father and Kofi stay unknown.
# =====================================================================================================================
RECRUITS["ama_priest"] = dict(
    level=7,
    ask=("The red fever's come down the road from the Barrens, love, and it takes the children first. There's a herb "
         "that breaks it, and it only grows on Thunder Ridge. I'm going for it myself, and you're coming with me, "
         "and we're leaving in ten minutes."),
    after=("I slept for a day and a half and nobody woke me, because Grasha told them not to. I've never been so "
           "cross about anything in my life, and I've never felt better. She'll do, you know. She'll do very well."),
    people=[
        ("rq_grasha", "Grasha", "Razor Hill", 40, 48, "orc", "female", 5,
         "If you're bleeding, sit there. If you're not, you're in the way, and I'll thank you to stand somewhere "
         "else."),
        ("rq_shenra", "Shenra", "Razor Hill", 44, 49, "orc", "female", 11,
         "My daughter runs that infirmary now, more or less. The human still thinks she does, and we let her."),
    ],
    fights={
        "rq_ama_thunder_ridge": dict(
            zone="Durotar", sub="Thunder Ridge", level=8, scales=True,
            waves=[["Static Hatchling", "Static Hatchling", "Thunder Lizard"],
                   ["Crackling Thunderhide", "Thunder Lizard"],
                   ["Ridge Stormbinder", "Crackling Thunderhide"]],
            intro=("The thunderbloom grows in the scorched rings where lightning's struck, and the lizards that "
                   "graze it don't share. Ama's already on her knees in the first ring, cutting."),
            between=["A thunderhide comes over the ridge with the air crackling round it, and Ama doesn't even look "
                     "up.",
                     "The storm rolls in properly, and the stormbinder that calls it walks out of the rain toward "
                     "the last ring."],
            won=("Ama ties off the last bundle of thunderbloom and stands up too fast. She puts a hand on your arm "
                 "for a moment, says it's nothing, and starts walking home."),
            where="the lightning rings on Thunder Ridge"),
    },
    quests=[
        dict(id="rq_ama_fever", title="The Red Fever", giver="pt_razorhill_herbs", turn_in="pt_razorhill_herbs",
             zone="Razor Hill",
             desc=("The red fever came down the road from the Barrens five days ago, and it's the bad kind. It takes "
                   "the children first, and there are eleven of them in Ama's infirmary now, on cots in rows the way "
                   "she remembers them from a children's ward in London. She's been up for three nights, and the "
                   "orc women have stopped trying to walk her back to bed. There's a herb that breaks the fever, and "
                   "Apothecary Kagra knows where it grows. Ama won't send anybody else to fetch it. She's going "
                   "herself, and she's taking you, and she wants to know exactly what she's walking into before she "
                   "leaves."),
             objectives=[{"type": "dialogue", "topics": ["the_fever", "the_herb", "about_ama"]}],
             accept=("Ama sent you. Of course she did, she's sent everybody somewhere today except herself to bed."),
             done=("Thunder Ridge, then, in the lightning rings, and cut it at the root or it's no good to you. Bring "
                   "back as much as you can carry. And watch her on the road, will you? She's been healing every "
                   "child in that room with her hands for three nights, and she's got that look. My mother had that "
                   "look, before she fell over in the middle of the harvest."),
             line=("You ask him. I'm going to check the little ones one more time and tell Grasha what to do while "
                   "I'm gone. Ten minutes, love."),
             topics={
                 "the_fever": T(
                     "What is the red fever?",
                     "It comes off the Barrens in a dry year, on the wind or on the caravans, nobody's sure which. "
                     "The grown ones burn for a week and get up. The little ones burn hotter and faster, and if the "
                     "fever doesn't break in ten days, it doesn't break. Ama's holding eleven of them with the Light "
                     "and nothing else. She can't hold them forever, and she knows it better than anybody."),
                 "the_herb": T(
                     "What breaks it?",
                     "Thunderbloom, a grey little flower that only grows in the scorched rings on Thunder Ridge where "
                     "the lightning's struck. The thunder lizards graze it, and they're not pleased when anybody "
                     "else does. Steep it in boiled water and it breaks a red fever in a night. I've got none, because "
                     "the last dry year took all I had and nobody's been up the ridge since."),
                 "about_ama": T(
                     "How is Ama holding up?",
                     "She isn't, that's the trouble. She heals like there's no bottom to it, and there is, and one day "
                     "she's going to find it. Shenra picked her up off the floor once already, in the first year. "
                     "Shenra's daughter Grasha has been carrying water for her for a year and watching everything she "
                     "does. Ama hasn't noticed, or she's pretending not to."),
             }),
        dict(id="rq_ama_thunder_ridge", title="Thunderbloom", giver="pt_razorhill_herbs", turn_in="rq_grasha",
             zone="Durotar",
             desc=("Thunderbloom grows in the scorched rings on Thunder Ridge, where the lightning's struck, and the "
                   "thunder lizards that graze it don't share. Ama's going to cut it at the root herself, because "
                   "she says nobody else will do it properly, and she's probably right. Keep the lizards off her "
                   "while she works. She's been healing children with her hands for three nights straight, and "
                   "Kagra's asked you to watch her on the road. If she tells you she's fine, don't believe her."),
             objectives=[{"type": "fight", "target": "rq_ama_thunder_ridge", "count": 1,
                          "label": "Cut thunderbloom on Thunder Ridge"}],
             accept=("Cut it at the root, and keep it dry. Don't let her carry it all."),
             done=("Put her down there, on the cot by the window, gently. She fell on the road? She's been healing "
                   "on the walk back, I can see it on her hands, the Light burns them when you take too much. Give "
                   "me the thunderbloom. I know how to steep it, I've watched her do everything for a year, every "
                   "single thing. Go and sit with her. I've got eleven children and I'm not losing any of them."),
             line=("I'm fine, love. I'm tired, that's all, and tired never killed anybody who sat down afterwards. "
                   "Cut the bloom low and keep moving."),
             topics={}),
        dict(id="rq_ama_two_days", title="You'll Do", giver="rq_grasha", turn_in="rq_grasha", zone="Razor Hill",
             desc=("Ama collapsed on the road home from Thunder Ridge. She'd been healing on the walk, a little at a "
                   "time, the whole way, and she never said a word about it. She's been asleep on a cot in her own "
                   "infirmary for two days now, and for those two days the infirmary has been run by Grasha. Grasha "
                   "is Shenra's daughter, a young orc who's carried water and watched Ama work for a year, and who "
                   "Ama has never once looked at properly. Eleven children with the red fever, and one healer who "
                   "won't wake up. Stay, and see how Grasha's doing."),
             objectives=[{"type": "dialogue", "topics": ["the_children", "how_she_knew", "about_ama"]}],
             accept=("She's breathing, and she's sleeping, and that's what she needs. Keep your voice down, and "
                     "don't touch the kettle."),
             done=("She woke this morning, in daylight, and she knew it was daylight before she opened her eyes. "
                   "She counted the cots first, all eleven, then she looked at the cups and the cloths and the "
                   "chart I'd kept on the wall the way she keeps it. Then she looked at me for a long time, longer "
                   "than she's ever looked at me, and she said, \"You'll do.\" That's all she said. Then she turned "
                   "over and went back to sleep, and my mother says I'm to let her sleep as long as she likes."),
             line=("Somebody's talking in a level voice in the next room, and it isn't me, and it's the right voice. "
                   "That's the last thing I remember thinking, love."),
             topics={
                 "the_children": T(
                     "How are the children?",
                     "Every one of them's still here. The fever broke in nine of them the first night, with the "
                     "thunderbloom, and in the other two by this morning. Little Snarl tried to get up and go and "
                     "fight a demon, so I sat on him, gently. I count them every hour, the way she does. I've got "
                     "a chart on the wall with their names on it, the way she does too."),
                 "how_she_knew": T(
                     "How did you know what to do?",
                     "I've watched her for a year, every day, from behind the water buckets. She does the worst one "
                     "first without anybody telling her, she talks to the frightened ones in that flat level voice, "
                     "and she keeps a biscuit in her pocket for whoever's brave. I did all of it the way she does it. "
                     "The Light's a little different in me, it comes slower, but it comes. I didn't think I could. "
                     "I didn't have a choice, so I found out."),
                 "about_ama": T(
                     "Is Ama going to be all right?",
                     "She took more Light through her hands than anybody should, and her body said no for her. My "
                     "mother says she did the same thing in the first year, and that it took her a week to stand up "
                     "straight. She'll be all right if she sleeps. I'm going to make sure she sleeps, even if she "
                     "tells me off for it in her full name voice."),
             }),
    ],
)

# =====================================================================================================================
# MARCO ROSSI (Paladin 10, the Undercity). Goal: to stop putting it off. Reading the lists for the first time, Sara's
# name on a list from a Neapolitan camp at Tarren Mill, the road he won't let you walk ahead of him on, the camp.
# Ending (profile): Sara, and Matteo hiding behind her legs; Giulia and Carmela still unknown. Happy. (Sara and the
# boy stay at the camp through the winter here, and Marco goes back and forth, because the world doesn't move people
# when a quest ends.)
# =====================================================================================================================
RECRUITS["marco_paladin"] = dict(
    level=10,
    ask=("Ragazzo, I've fixed every lock in the Trade Quarter, and I've never once gone to read the lists. I'm going "
         "today, before I find another lock. Come and stand next to me while I read them, please."),
    after=("Matteo held my finger the whole way to the mill and back, and then he fell asleep on my shoulder, and I "
           "didn't move for an hour. I stopped counting how many times I've held him. Allora, I'll be going to Tarren "
           "Mill every week now, so you'll have to put up with an old man on the road."),
    people=[
        ("rq_lists_quince", "Clerk of Lists Bartholomew Quince", "Undercity", 102, 118, "forsaken", "male", 6,
         "Every camp's list comes through this desk, copied by hand, and I file them by name. The living read them "
         "faster than the dead do, and they cry more."),
        ("rq_sara_rossi", "Sara Rossi", "Tarren Mill", 30, 52, "human", "female", 14,
         "If you're looking for the Neapolitans, you've found what's left of us. Sit down, there's coffee, and it's "
         "terrible, and we drink it anyway."),
    ],
    fights={
        "rq_marco_mill_road": dict(
            zone="Eastern Hillsbrad", sub="Mudsnout Hollow", level=12, scales=True,
            waves=[["Worg Prowler", "Worg Prowler"],
                   ["Mudsnout Gnoll", "Mudsnout Gnoll", "Mudsnout Shaman"],
                   ["Syndicate Bandit", "Syndicate Bandit", "Syndicate Spellbinder"]],
            intro=("The worgs in the hedgerow have been following you since the bridge, and now they stop "
                   "pretending. Marco steps in front of you without a word."),
            between=["The gnolls of the hollow come up out of the ditch, yapping, and Marco plants his feet and "
                     "doesn't move a step back.",
                     "Syndicate cutthroats come out of the trees last, the kind who wait for travellers to be tired. "
                     "Marco tells them quietly that they've picked the wrong ones."],
            won=("The road goes quiet. Marco wipes his blade, checks the buckle on his shield, and walks on toward "
                 "the mill without saying anything."),
            where="the road past Mudsnout Hollow"),
    },
    quests=[
        dict(id="rq_marco_lists", title="The Lists", giver="rq_lists_quince", turn_in="rq_lists_quince",
             zone="Undercity",
             desc=("Marco has lived in the Undercity for three years, in two rooms off the Trade Quarter, and he's "
                   "fixed nearly every lock in it. In all that time he's never once gone to read the lists of the "
                   "people who came through. He'll tell you he's been busy, and it's true, and it's not why. While "
                   "he doesn't look, his wife Carmela, his daughters Giulia and Sara and his grandson Matteo are all "
                   "alive, and he's held Matteo four times. Today he's decided to stop putting it off. Clerk of Lists "
                   "Bartholomew Quince files every camp's list by name, and Marco has asked you to do the asking, "
                   "because his voice won't work."),
             objectives=[{"type": "dialogue", "topics": ["the_lists", "rossi", "about_marco"]}],
             accept=("So the locksmith has come at last. I wondered when you'd come in, signore, and I'm glad it's today."),
             done=("Sara Rossi, born in Naples, with one child, Matteo, aged three. Camp of Neapolitans at Tarren "
                   "Mill, by the millrace, copied out by a caravan master four months ago. I've written it on a card "
                   "for you, because he won't remember it, they never do. Take it to him. He's been standing very "
                   "still for a long time."),
             line=("You ask him. I'll stand here and look at the door, piano, piano. It's a good door."),
             topics={
                 "the_lists": T(
                     "How are the lists kept?",
                     "Every camp keeps its own, and every caravan that passes copies them out and brings them here. "
                     "I file them by name, then by city, then by camp, and I cross nobody out until somebody who knew "
                     "them tells me to. There are forty thousand names in these drawers. The living read them "
                     "faster than the dead. They stand where you're standing and they cry, or they don't, and the "
                     "ones who don't are worse."),
                 "rossi": T(
                     "Is there anybody called Rossi from Naples?",
                     "There are a lot of Rossis, signore, it's a common name in your world. From Naples, there are "
                     "four. There's no Carmela, I'm sorry, and there's no Giulia either. There's one more card, though, and "
                     "I'm reading it twice to be sure. You'd better tell him to sit down."),
                 "about_marco": T(
                     "Why has he never come before?",
                     "He fixed the lock on this drawer, you know, the first month he was here. He stood right beside "
                     "the cards with his name in them and fixed the lock and went home. He's done the same for every "
                     "door in this corridor since. I've seen it before in the ones who were the strong ones at home. "
                     "As long as they don't look, nobody's gone."),
             }),
        dict(id="rq_marco_mill_road", title="Piano, Piano", giver="rq_lists_quince", turn_in="tarren_mill_miller",
             zone="Eastern Hillsbrad",
             desc=("Sara Rossi is at Tarren Mill, in a camp of Neapolitans by the millrace, with a boy of three called "
                   "Matteo. Marco read the card four times and then put it in his waistcoat pocket, next to the half "
                   "cut key from his shop in Naples. The road through Hillsbrad runs past Mudsnout Hollow, and the "
                   "gnolls and the Syndicate both prey on travellers there. Marco won't let you walk ahead of him. "
                   "He's going to walk in front the whole way, and he's not going to discuss it. When you reach the "
                   "mill, ask Miller Aldous Reed where the Neapolitans keep their camp."),
             objectives=[{"type": "fight", "target": "rq_marco_mill_road", "count": 1,
                          "label": "Take the road to Tarren Mill"}],
             accept=("Mind the Syndicate on the hill road, they like travellers who look like they're in a hurry."),
             done=("You want the Neapolitans, then. They're down by the millrace, past the wheel, where the smoke is. They came in a year "
                   "ago with two carts and a lot of shouting, and they've been the loudest thing in Tarren Mill "
                   "since, which is saying something with the Forsaken next door. They make coffee out of roasted "
                   "barley because they can't get the real thing, and they complain about it every single morning. "
                   "There's a young woman with a little boy who helps my sister with the bread. Is that who he's "
                   "looking for? He's gone very quiet."),
             line=("I walk in front, ragazzo. It's not up for discussion, and I'd rather not say it twice."),
             topics={}),
        dict(id="rq_marco_the_camp", title="The Fifth Time", giver="rq_sara_rossi", turn_in="rq_sara_rossi",
             zone="Tarren Mill",
             desc=("The Neapolitan camp is two carts and a ring of tents by the millrace, with washing on a line and "
                   "a pot of barley coffee on the fire. A young woman is kneading bread on a board, and a small boy "
                   "with dark curls is under the cart, playing with a stick. Marco has stopped at the edge of the "
                   "camp, with his hand on the card in his pocket, and he hasn't moved. Sara looks up, and the dough "
                   "falls off the board. Speak to her."),
             objectives=[{"type": "dialogue", "topics": ["sara", "matteo", "the_others"]}],
             accept=("Who's that standing at the edge of the camp? Mamma mia, who is that?"),
             done=("He knelt down in the street, in the mud, and he didn't reach for him. He just let Matteo look at "
                   "him for as long as he wanted, the way you'd let a cat decide about you. Matteo looked for a long "
                   "time from behind my legs, and then he came out and put his hand on Papa's beard. Papa held him "
                   "that evening, and then again, and then he stopped counting. We'll come to the Undercity when the "
                   "winter's done, he says he's got half a quarter waiting for us. Until then he'll walk here every "
                   "week, and Matteo's going to learn to say nonno."),
             line=("That's Sara, ragazzo. That's my Sara, and that's the boy. Give me one minute, and then I'll walk "
                   "over there."),
             topics={
                 "sara": T(
                     "Sara, your father's here.",
                     "I can see him, I'm looking right at him, and he's standing there like a statue in a piazza. I "
                     "looked for him on every list for two years, and nobody ever had him, because he never put "
                     "himself on one. Of course he didn't. He was too busy fixing somebody's door. I'm going to "
                     "shout at him in a minute, and then I'm going to hold on to him."),
                 "matteo": T(
                     "Does Matteo know who he is?",
                     "He was a baby, he was four months old the last time Papa held him. He doesn't remember Naples "
                     "at all, or his grandfather, or anything except tents and the mill and the Forsaken who give him "
                     "sweets. I've told him about his nonno who fixes locks. Every night I've told him, so that if we "
                     "ever found him, the boy would know the name at least."),
                 "the_others": T(
                     "What about Giulia and your mother?",
                     "Giulia was in Rome that week, at a conference for her pharmacy, and I don't know. Mamma was at "
                     "home, at the haberdashery, and I've never found her on a list, not once. I tell myself that "
                     "means nothing. Tell Papa we'll look together now, properly, with both of us asking. He won't "
                     "be able to put it off with me standing beside him."),
             }),
    ],
)

# =====================================================================================================================
# CAROLINA SANTOS (Shaman 11, the Echo Isles). Goal: to find her river. The great river through Ashenvale nobody's
# piloted, its spirits angry at something fouling it upstream, the long night she talks to it. Ending (profile): the
# river lets her on, she runs a stretch nobody's run and laughs the whole way; a stilt house, and the Darkspear boy
# who was getting it comes to learn. Happy.
# =====================================================================================================================
RECRUITS["carolina_shaman"] = dict(
    level=11,
    ask=("There's a river in Ashenvale, a long one, wild, and the elves say nobody's ever piloted it properly. I've "
         "been dreaming about it for a month, querida. I'd like to go and meet it, and I'd like you there when I do."),
    after=("I've got a river, a real one, with seasons, and I'm going to spend twenty years learning it and it's "
           "still going to surprise me. Vovo Raimundo would have laughed himself sick. Zen'kai's coming over from the "
           "Isles next month to learn it with me."),
    people=[],
    fights={
        "rq_carolina_twilight_barrow": dict(
            zone="Ashenvale East", sub="Twilight Barrow", level=22, scales=True,
            waves=[["Twilight Acolyte", "Twilight Acolyte"],
                   ["Twilight Geomancer", "Buried Revenant"],
                   ["Twilight Acolyte", "Twilight Geomancer", "Buried Revenant"]],
            intro=("Behind the barrow the cultists have dug a channel down to the stream, and black water's running "
                   "out of it into the river. Carolina goes very quiet, and then she goes in."),
            between=["A geomancer drags something up out of the barrow with his hands in the earth, and the thing "
                     "climbs out wearing burial wrappings.",
                     "The last of them stand at the channel's mouth, chanting, with the dead from the barrow on "
                     "either side."],
            won=("Carolina kicks the channel's wall in with her heel, and the black water stops. She kneels by the "
                 "stream with both hands in it for a long time, and tells you it'll run clean by morning."),
            where="the channel behind the Twilight Barrow"),
    },
    quests=[
        dict(id="rq_carolina_river", title="A River Nobody's Run", giver="as_tf_lake_fisher",
             turn_in="as_tf_lake_fisher", zone="Astranaar",
             desc=("Carolina piloted cargo boats on the Amazon for twelve years, through channels two kilometres wide "
                   "that redraw themselves every season. Her grandfather taught her to feel the bottom through the "
                   "hull and read a river by the colour of the water and the way the birds sit on the banks. Since "
                   "the Integration she's lived on the Echo Isles, teaching Darkspear boatmen to read the reefs, and "
                   "she's been happy there. What she's never had is a river of her own, a long one, with seasons, "
                   "that she could learn for twenty years and still be surprised by. She's heard there's a wild river "
                   "running through Ashenvale that nobody's ever piloted. Fisher Dorian Leafbrook has fished "
                   "Astranaar's lake all his life, and he knows where it goes."),
             objectives=[{"type": "dialogue", "topics": ["the_river", "whats_wrong", "upstream"]}],
             accept=("You've the look of somebody who's come about water. Sit on the jetty, then, and keep your feet "
                     "out of my line."),
             done=("If you're going up to the barrow, go round by the ridge, not along the bank, they watch the "
                   "bank. Your friend's been standing at the end of my jetty with her hand in the lake this whole "
                   "time, you know, like she's taking its pulse. I've never seen a newcomer do that. I've only ever "
                   "seen my grandmother do it."),
             line=("Ask him where it runs and how it moves. I'll be at the end of his jetty, saying hello to his "
                   "lake, because it's only polite."),
             topics={
                 "the_river": T(
                     "Tell me about Ashenvale's great river.",
                     "It comes down out of the hills in the east, cuts the forest in two and runs to the sea past the "
                     "Zoram coast, and it's never the same two springs together. The rapids move. The deep pools "
                     "fill in and open somewhere else. My people have fished it for a thousand years and nobody's ever "
                     "run it end to end in a boat, because the river doesn't allow it. It isn't a thing, the river. "
                     "It's somebody, and it decides."),
                 "whats_wrong": T(
                     "Is something wrong with it?",
                     "This year it's gone sour. The fish came down belly up in the spring, the naiads stopped "
                     "singing at the fords, and the water's got a black skin on it in the mornings. The druids say "
                     "the river's angry, and I'd believe them. When I put my hand in it last week, it felt like "
                     "putting my hand on somebody with a fever."),
                 "upstream": T(
                     "What's fouling it?",
                     "Upstream, past the Splintertree road, there's an old barrow where the Twilight cultists dig. "
                     "They've cut a channel from it down to the stream, and whatever they're pouring out of that "
                     "barrow runs into the river. The Sentinels can't spare anybody for it. Everybody knows, and "
                     "nobody goes."),
             }),
        dict(id="rq_carolina_upstream", title="Black Water", giver="as_tf_lake_fisher",
             turn_in="astranaar_grove_warden", zone="Ashenvale East",
             desc=("The Twilight cultists at the old barrow upstream have cut a channel from their digging down to "
                   "the stream, and the black water running out of it has turned Ashenvale's river sour. The fish are dying at the fords. Carolina says a river with "
                   "a fever doesn't talk to anybody, and that she can't ask it anything until it's well. Go up to the "
                   "Twilight Barrow in Ashenvale East with her and stop whatever's pouring into the water. Then come "
                   "back to Grove Warden Pennarin in Astranaar, because she wants a druid to tell her if she's done "
                   "it right."),
             objectives=[{"type": "fight", "target": "rq_carolina_twilight_barrow", "count": 1,
                          "label": "Stop the black water at the Twilight Barrow"}],
             accept=("Round by the ridge, mind. And if you see a naiad on the way, tell her Dorian says sorry."),
             done=("I felt it from here, you know, an hour ago, when the black water stopped. Like a held breath "
                   "let go. The river's still angry, and it'll stay angry a while, rivers remember. Your friend wants "
                   "to sit with it tonight, at the long ford below the falls, and talk to it. I've told her the "
                   "druids have tried that for a thousand years and it's never once answered us. She laughed and "
                   "said maybe we've been asking the wrong questions."),
             line=("Whatever they're putting in my river, querida, I want to see it before I take it out. Then I "
                   "want to take it out."),
             topics={}),
        dict(id="rq_carolina_long_night", title="The Long Night at the Ford", giver="astranaar_grove_warden",
             turn_in="astranaar_grove_warden", zone="Astranaar",
             desc=("Carolina has gone down to the long ford below the falls with her grandfather's brass compass in "
                   "her pocket, and she's been sitting in the shallows since sunset. She's talking to the river. "
                   "Sometimes she sings, mostly in Portuguese, and sometimes she just sits with her hands in the "
                   "water and doesn't move for an hour. Grove Warden Pennarin has been keeping watch from the bank, "
                   "half curious and half sure nothing will happen. Sit with the Warden through the night, and see "
                   "what the river decides."),
             objectives=[{"type": "dialogue", "topics": ["whats_she_doing", "the_spirits", "will_it_answer"]}],
             accept=("Sit, if you're staying, and keep it quiet, please. I don't want to be the one who spoils it, if there's "
                     "anything to spoil."),
             done=("At dawn the mist came off the ford, and there was a boat drawn up on the bank that nobody had "
                   "put there, an old elven skiff that's been rotting in the reeds for years, sound as the day it "
                   "was made. She got in it like she'd been invited. She took it down the white stretch below the "
                   "falls, the one that's drowned every elf who ever tried, and she laughed the whole way down. I "
                   "heard her laughing from here. I've watched this river for six hundred years, and it's never "
                   "once let anybody on."),
             line=("Don't wait up for me, querida, but don't go too far either. I'll call if it says anything worth "
                   "hearing."),
             topics={
                 "whats_she_doing": T(
                     "What's she doing down there?",
                     "She's introducing herself, as far as I can tell. She told the river her name, and her "
                     "grandfather's name, and the name of a river in her world that's two kilometres wide. Then she "
                     "told it about every channel she ever ran on it, one after another, the way you'd tell a new "
                     "friend about an old one. It's been three hours. She's on the dry season now."),
                 "the_spirits": T(
                     "Can the river's spirits hear her?",
                     "Oh, they can hear her. The water's been moving wrong around her since midnight, curling back on "
                     "itself in the shallows, the way it does when something's paying attention. The naiads have "
                     "come down to the ford, all three of them, and they're sitting on the rocks listening. They "
                     "haven't done that for anybody in my lifetime, and my lifetime is long."),
                 "will_it_answer": T(
                     "Will it answer her?",
                     "I don't know, and I'm not used to not knowing. The druids have asked this river things for a "
                     "thousand years, and it's always answered us the way a river answers, with floods and droughts "
                     "and fish. We asked it for things. She's not asking it for anything. She's just telling it who "
                     "she is and waiting to see what it says."),
             }),
    ],
)

# =====================================================================================================================
# ESTEBAN RUIZ (Bloodmage 12, Orgrimmar). Goal: to make blood magic answer to rules. The camp bleeding prisoners for
# their power, the dying man he asks before he saves him, the leader and the eleven clauses taken to Orgrimmar.
# Ending (profile): Orgrimmar's healers argue three days, change two clauses, add one, and adopt them; he teaches the
# first class and starts with the prisoner on the Bloodsail ship. Happy.
# =====================================================================================================================
RECRUITS["esteban_bloodmage"] = dict(
    level=12,
    ask=("There's a camp on the Echo Isles where a man bleeds prisoners and sells what he takes. I'd like to stop him, "
         "and I'd like to bring him to Orgrimmar with my eleven clauses. I'm asking whether you'll come, and I'll "
         "accept either answer."),
    after=("Three young bloodmages sat in front of me this morning, and I told them about the prisoner on the "
           "Bloodsail ship before I told them anything else. They need to know why the first clause is there. I "
           "think they understood, and I think one of them will be better at this than I am."),
    people=[
        ("rq_healer_ushara", "Healer Ushara", "Orgrimmar", 84, 58, "orc", "female", 13,
         "The healers' house takes everyone who's bleeding and asks questions after. If you're not bleeding, ask "
         "your questions quickly."),
    ],
    fights={
        "rq_esteban_troll_camp": dict(
            zone="Echo Isles", sub="Troll Camps", level=14, scales=True,
            waves=[["Hex Troll", "Voodoo Troll"],
                   ["Zalazane Fetish-Carver", "Hex Troll", "Voodoo Troll"],
                   ["Zalazane Berserker", "Hex Troll", "Zalazane Fetish-Carver"]],
            intro=("The cages are at the back of the camp, and the hex trolls guarding them see you before you see "
                   "them. Esteban washes his hands in a rain barrel, and then he goes forward."),
            between=["The fetish carvers come out of the long hut with blood on their knives, shouting for the "
                     "human who pays them.",
                     "A berserker breaks out of the hut last, and behind him a pale man in a red coat runs for the "
                     "boats."],
            won=("The camp's quiet. You catch the man in the red coat at the waterline, and Esteban is already "
                 "kneeling in the cages beside a prisoner who isn't moving."),
            where="the troll camp where the prisoners are kept"),
    },
    quests=[
        dict(id="rq_esteban_camp", title="The Camp on the Isles", giver="echo_isles_camp_quartermaster",
             turn_in="echo_isles_camp_quartermaster", zone="Echo Isles",
             desc=("Esteban was a vascular surgeon in Valparaiso for nineteen years, and he thinks of blood magic the "
                   "way he thought of a scalpel. It's a procedure, it has a price, and the patient decides whether "
                   "to pay it. He's written eleven clauses for how it should be done, in a notebook he carries "
                   "everywhere, and the first one says you ask and you wait for an answer. Somebody on the Echo Isles "
                   "isn't asking. A human bloodmage has hired Zalazane's hex trolls to take prisoners, and he bleeds "
                   "them in cages and sells what he takes to anybody who'll pay. Rask'jin keeps the Darkspear camp "
                   "on the Isles, and he's lost two of his own people to it."),
             objectives=[{"type": "dialogue", "topics": ["the_camp", "the_man", "the_prisoners"]}],
             accept=("You come about de cages, mon? Good, because nobody else will, and I'm tired of counting."),
             done=("You go tonight, den, when de trolls are drinking. Bring my people home if dey're still breathing, "
                   "and if de red coat runs, catch him, because Orgrimmar will want him alive. Your doctor's been "
                   "sharpening a little knife and washing his hands for an hour. He's very calm, mon, and it's "
                   "frightening."),
             line=("Please ask him how many, and how long they've been held. I'd like the numbers before I see "
                   "them."),
             topics={
                 "the_camp": T(
                     "Tell me about the camp.",
                     "On de north side of de Isles, past de old altar, Zalazane's hex trolls have a camp wit' cages "
                     "at de back. Dey take whoever dey catch on de beach, trolls, fishermen, newcomers off de boats. "
                     "Dey used to sell dem as slaves. Now dey sell dem to one man, and he does de rest. You can hear "
                     "it at night from my side of de water."),
                 "the_man": T(
                     "Who's the man?",
                     "Pale man in a red coat, calls himself Ansel Mardrake, a bloodmage from de north. He bleeds de "
                     "prisoners slow, so dey last, and he puts what he takes in little glass bottles and sells it on "
                     "de Ratchet boat. Power in a bottle, he calls it. De buyers don't ask where it came from, and he "
                     "don't tell dem."),
                 "the_prisoners": T(
                     "How many prisoners are there?",
                     "Seven, last I counted from de reeds. Two of dem are my cousins, Zen'tabra and Kojo, taken three "
                     "weeks ago when dey were mending nets. Dey were alive four days ago. One of de others is a "
                     "newcomer, a young man who keeps singing to de rest of dem at night, to keep dem going. I don't "
                     "know what de song is."),
             }),
        dict(id="rq_esteban_cages", title="May I?", giver="echo_isles_camp_quartermaster",
             turn_in="echo_isles_camp_quartermaster", zone="Echo Isles",
             desc=("Ansel Mardrake's camp sits on the north side of the Echo Isles, with Zalazane's hex trolls "
                   "guarding seven prisoners in cages at the back. Rask'jin's two cousins are in there, and a young "
                   "newcomer who sings to the others at night. Break the camp, free the prisoners, and catch Mardrake "
                   "alive if he runs, because Esteban intends to take him to Orgrimmar to be judged. Esteban says "
                   "he'll do whatever's needed for the prisoners once the fighting's over. He also says he won't do "
                   "anything to any of them without asking first, and he'd like you to remember that he said so."),
             objectives=[{"type": "fight", "target": "rq_esteban_troll_camp", "count": 1,
                          "label": "Break the camp and free the prisoners"}],
             accept=("Tonight, when dey're drinking. Bring dem home."),
             done=("Six of dem walked out, and de seventh was de singer, and he was nearly gone. Your doctor knelt "
                   "in de mud next to him and said, may I, I can save you, but it will cost you, and it will cost me, "
                   "and I won't do it unless you tell me yes. De boy could hardly breathe, mon. He said yes, and your "
                   "doctor said thank you, and den he did something wit' his hands I never want to see again. De boy "
                   "is sleeping in my hut now, breathing like a baby. And de red coat's tied up in my canoe, and he "
                   "won't stop talking."),
             line=("When it's over, the prisoners first, then him. I'll need light, clean water and a minute to ask "
                   "each one what they want."),
             topics={}),
        dict(id="rq_esteban_clauses", title="The Eleven Clauses", giver="rq_healer_ushara",
             turn_in="rq_healer_ushara", zone="Orgrimmar",
             desc=("Esteban has brought Ansel Mardrake to Orgrimmar in chains, along with a crate of the little glass "
                   "bottles and a ledger of every buyer. He's also brought his notebook. Healer Ushara runs the "
                   "healers' house in the Valley of Spirits, and the Warchief's justice will deal with Mardrake. "
                   "What Esteban wants from Ushara is something else. He wants Orgrimmar's healers to read his "
                   "eleven clauses and decide whether blood magic in this city should answer to them. Hear what "
                   "Ushara has to say."),
             objectives=[{"type": "dialogue", "topics": ["mardrake", "the_clauses", "the_first_clause"]}],
             accept=("The newcomer doctor and his notebook. He's been sitting outside my door since dawn with his "
                     "hands folded, and it's very hard to ignore."),
             done=("We argued for three days, all of us, and some of it was loud. We changed two of his clauses "
                   "and we added one of our own, about children, and he thanked us for that one in particular. "
                   "Then we adopted them, all twelve, for every bloodmage who wants to work inside these walls. He's "
                   "teaching the first three himself, starting tomorrow. I asked him what he'd teach them first, "
                   "and he said he'd tell them about a prisoner on a Bloodsail ship. He didn't tell me any more than "
                   "that, and I didn't ask."),
             line=("Whatever she decides about the clauses, I'll accept it. I'd like her to decide it properly, "
                   "with the others, and not today."),
             topics={
                 "mardrake": T(
                     "What will happen to Mardrake?",
                     "The Warchief's justice will see him, and the bottles, and the names in that ledger. He'll be "
                     "made to explain himself, and he'll explain himself badly, because he thinks a prisoner's blood "
                     "belongs to whoever holds the knife. Half the buyers in his ledger are in Orgrimmar. I suspect "
                     "this city's going to have a few uncomfortable mornings."),
                 "the_clauses": T(
                     "What do you make of his clauses?",
                     "They're eleven rules for using blood on a living body, written like a surgeon writes. Name the "
                     "price before you begin. Take no more than you said. Stop when they tell you to stop, even if "
                     "you're nearly finished. Write down what you took and what it did. We've had bloodmages in "
                     "Orgrimmar for years and nobody's ever written anything down. I've read them four times."),
                 "the_first_clause": T(
                     "Why does the first clause matter so much to him?",
                     "The first clause says you ask, and you wait for the answer, and if there's no answer, you "
                     "don't. Every other clause is about how much and how long. That one's about whether. I asked "
                     "him why it comes first, and he said he learned it on a ship, and that he learned it too late "
                     "for the man who taught him. He doesn't talk about it."),
             }),
    ],
)

# =====================================================================================================================
# BERAT YILMAZ (Tinker 12, Brill). Goal: to find his family. The sickness at the Crossroads and every medic on his
# list, the Turkish nurse who knows the carpet Yilmazes from Karsiyaka, the tea house. Ending (profile): most of the
# family came through together; his mother slaps him and won't let go; one brother didn't make it. Happy.
# =====================================================================================================================
RECRUITS["berat_tinker"] = dict(
    level=12,
    ask=("Abi, the Crossroads has a sickness and its healers are drowning, and I've got forty medics in this notebook "
         "who owe me a favour. I'm calling in every one of them today. Come and help me get them there, will you?"),
    after=("Forty people at Sunday breakfast, far too much food, my grandmother telling every orc in the market I'm a "
           "doctor. I cried into the borek, canim, and nobody even noticed, because everybody else was crying too. "
           "I've got a door with my name on it now, and Mehmet's name is on the wall inside."),
    people=[
        ("rq_zeynep_kaplan", "Nurse Zeynep Kaplan", "Crossroads", 50, 62, "human", "female", 10,
         "Sit, show me the arm, and stop being brave about it. Bravery's wasted on a nurse, I've seen everything."),
        ("rq_emine_yilmaz", "Grandmother Emine Yilmaz", "Crossroads", 34, 46, "human", "female", 21,
         "Sit down, you're blocking my light. My grandson's a doctor, did you know? Everybody in this market knows, "
         "because I've told every one of them twice."),
        ("rq_hatice_yilmaz", "Hatice Yilmaz", "Crossroads", 38, 44, "human", "female", 18,
         "Tea's poured, sit down, you're too thin. Everybody who walks into this tea house is too thin, and I'm "
         "fixing it one glass at a time."),
    ],
    fights={
        "rq_berat_gold_road": dict(
            zone="Northern Barrens", sub="Gold Road", level=14, scales=True,
            waves=[["Road Bandit", "Road Bandit"],
                   ["Bandit Cutthroat", "Road Bandit", "Bandit Outrider"],
                   ["Bandit Outrider", "Bandit Cutthroat", "Bandit Cutthroat"]],
            intro=("The medics' wagons are halfway down the Gold Road when the bandits come out of the long grass, "
                   "thinking a cart full of bandages means a cart full of coin."),
            between=["More of them ride in from the south on stolen zhevra, and Berat shouts at the medics to get "
                     "under the wagons and keep their hands safe.",
                     "The outriders circle back for one more try, and Berat, laughing, tells them they've picked the "
                     "worst wagons in the Barrens to rob."],
            won=("The bandits scatter into the grass. Berat counts the medics twice, checks every one of their hands, "
                 "and waves the wagons on toward the Crossroads."),
            where="the Gold Road, where the medics' wagons are"),
    },
    quests=[
        dict(id="rq_berat_sickness", title="Everybody on the List", giver="xr_tf_healer_aide",
             turn_in="xr_tf_healer_aide", zone="Crossroads",
             desc=("Berat had a new dental surgery in Izmir, a bank loan, and a family so big and so loud that he was "
                   "never alone for a single day. Here he's been alone for three years, and he's dealt with it by "
                   "knowing everybody. He keeps a thick notebook of every medic he's ever met, from Earth or from "
                   "here, and he adds a name every week. Now a sickness has broken out at the Crossroads, the "
                   "healers there are drowning, and Berat's going to call in every name in the book. Aide "
                   "Morrowhoof has been binding wounds and holding heads at the Crossroads for nine days without "
                   "proper sleep. Find out from her what they need, so Berat knows who to send for."),
             objectives=[{"type": "dialogue", "topics": ["the_sickness", "what_they_need", "how_many"]}],
             accept=("Whatever you've come for, say it while I'm walking, because I can't stop walking."),
             done=("Bring them, then, every one of them, and tell them to come by the Gold Road, it's quickest. The "
                   "bandits on that road have got bold this year, so if your friend's medics are coming in carts, "
                   "somebody had better go and meet them. He's sitting on my step writing letters as fast as he can "
                   "move his pencil, and he's sent a runner to Ratchet already. I don't know who he is, but I'd like "
                   "to keep him."),
             line=("Find out what kind of sickness and how many beds, abi. I'll start writing to people while you "
                   "ask, because I write faster than I listen."),
             topics={
                 "the_sickness": T(
                     "What's the sickness?",
                     "It came in with a caravan from the south nine days ago. Fever and a cough that won't stop, then "
                     "the chest fills up, and the old ones and the very young go first. Thirty-one people in the "
                     "healers' tents now, orc and tauren and goblin and a few newcomers. We've lost four. We'd have "
                     "lost more without the shaman, and the shaman's not slept either."),
                 "what_they_need": T(
                     "What do you need most?",
                     "Hands, more than anything. Hands that know what they're doing, and that won't faint at the "
                     "smell, and that'll sit up at night with somebody who's frightened. We've got enough herbs, and "
                     "the shaman's got enough Light for the worst cases. What we haven't got is enough people who "
                     "know how to use any of it properly."),
                 "how_many": T(
                     "How many medics would help?",
                     "A dozen would turn it, if they're good. Six would keep us standing. Your friend says he's got "
                     "forty in that notebook and that half of them owe him a favour. I've never once heard a newcomer "
                     "say a thing like that and mean it. He means it."),
             }),
        dict(id="rq_berat_gold_road", title="The Medics' Wagons", giver="xr_tf_healer_aide",
             turn_in="rq_zeynep_kaplan", zone="Northern Barrens",
             desc=("Berat's letters went out to every medic in his notebook, and eleven of them have answered. They're "
                   "coming in from Ratchet in three wagons, down the Gold Road, with every bandage and splint they "
                   "could carry. The bandits on that road have grown bold this year, and a wagon full of supplies "
                   "looks a lot like a wagon full of coin. Ride out and meet the wagons with Berat, and see them "
                   "safely in. When they reach the Crossroads, the head nurse among them will want to know where "
                   "to start."),
             objectives=[{"type": "fight", "target": "rq_berat_gold_road", "count": 1,
                          "label": "See the medics' wagons safely down the Gold Road"}],
             accept=("Go and meet them. And tell whoever's in charge of them that I'll kiss them on both cheeks, if "
                     "they want."),
             done=("So you're a Yilmaz? You're one of the carpet Yilmazes, from Karsiyaka? Your grandmother sold my mother a kilim when I "
                   "was nine, and argued about the price for an hour, and then gave her a better one for less. I'd "
                   "know that nose anywhere, I'm sorry, it's your grandmother's nose. Sit down a minute before you "
                   "fall down. There's something I've got to tell you before we start on the sick."),
             line=("If anybody touches my medics, abi, I'm going to be very rude to them. Keep the bandits busy and "
                   "I'll keep the doctors' hands safe."),
             topics={}),
        dict(id="rq_berat_karsiyaka", title="The Carpet Yilmazes", giver="rq_zeynep_kaplan",
             turn_in="rq_hatice_yilmaz", zone="Crossroads",
             desc=("Nurse Zeynep Kaplan came from Izmir, on the other side of the bay from Karsiyaka, and she grew up "
                   "buying carpets from Berat's grandmother. She's been working the Crossroads road for a year. She "
                   "looked at Berat when she climbed down off the wagon, and she knew him by his grandmother's nose "
                   "before he'd said a word. Now she's sat him down on an upturned crate in the middle of the "
                   "sickness, with thirty-one patients waiting, because she says this can't wait either. Hear what "
                   "she has to tell him."),
             objectives=[{"type": "dialogue", "topics": ["the_family", "where_they_are", "who_is_missing"]}],
             accept=("Hold his hand, would you? He's going to need somebody to, and I need mine for the sick."),
             done=("He walked in and I dropped the tray. Every glass, abi, every single one, and nobody cared, "
                   "because by then the whole family was shouting and the orc guards came running in thinking "
                   "somebody was being murdered. I slapped him for not finding us sooner, and then I couldn't let go "
                   "of him, and I still can't, look, I'm holding his sleeve. His grandmother's told the whole market "
                   "he's a doctor. Mehmet should be here. Sit down, both of you, there's tea, and I'm not asking."),
             line=("Abi, I can't hear properly, everything's very loud and very far away at the same time. You "
                   "listen for me, okay?"),
             topics={
                 "the_family": T(
                     "What do you know about his family?",
                     "The carpet Yilmazes came through together, most of them, because it was a Sunday and they were "
                     "all at the big breakfast at the grandmother's house. Forty people at one table, the whole of "
                     "Karsiyaka knew about those breakfasts. They landed in a field in the Barrens all together, "
                     "shouting at each other about whose fault it was. I met them on the road the first year."),
                 "where_they_are": T(
                     "Where are they now?",
                     "Here, abi, they're here. They've got a carpet stall and a tea house in the Crossroads market, two "
                     "streets from where you're sitting, and his mother pours tea for every orc caravan that comes "
                     "through. They've been here for two years. I've drunk tea there a hundred times and never once "
                     "thought to ask if they'd lost a son who was a dentist."),
                 "who_is_missing": T(
                     "Is anybody missing?",
                     "His brother Mehmet didn't make it. He was hurt in the landing and he died in the first winter, "
                     "and they buried him on the hill above the market where he can see the road. His father's older "
                     "now, older than three years should make him, and he sits outside the tea house most days. "
                     "Everybody else is there. Tell him all of it, but tell him the good part first."),
             }),
    ],
)

# =====================================================================================================================
# SILAS VANCE (Rogue 14, Ratchet). Goal: to stop being the man who watches and says nothing. The sailor's young
# Belgian at Booty Bay, the coin you don't let him flip, the crew about to sell Jens out, and Silas stepping in.
# Ending (profile): on the pier he tells Jens about the cameras; Jens always knew, and isn't angry now; a beer; Jens
# comes back to Ratchet; Silas takes a cut of a pier without flipping for it. Happy.
# =====================================================================================================================
RECRUITS["silas_rogue"] = dict(
    level=14,
    ask=("Maggie Hart says there's a young Belgian at Booty Bay, quick with numbers and in trouble with the wrong "
         "crew. I've got a coin here that says I don't go. Don't let me flip it, mate. I mean that, for once."),
    after=("Grizzik gave me a cut of the middle pier and I said yes before I'd even thought about the coin. Jens "
           "says I looked like a man jumping off a roof. He's not wrong. Here, you have this, I don't trust myself "
           "with it any more."),
    people=[],
    fights={
        "rq_silas_pier_three": dict(
            zone="Booty Bay", near=(45, 34), level=40, scales=True,
            waves=[["Southsea Brigand", "Southsea Brigand"],
                   ["Raider's Rest Smuggler", "Southsea Cannoneer", "Southsea Brigand"],
                   ["Bloodsail Cutthroat", "Raider's Rest Smuggler", "Raider's Rest Smuggler"]],
            intro=("The Cutwater crew have Jens by the arms at the end of the pier, waiting for the Baron's men. "
                   "Silas stops reading the room, for once in his life, and walks straight down the planks."),
            between=["The crew's hired muscle comes off the moored boat with cudgels, shouting that this is none of "
                     "his business. Silas tells them it's been his business for about six years.",
                     "The crew's captain comes last with two of his own, and Silas puts himself between them and "
                     "Jens without even looking back."],
            won=("The crew go into the water one after another. Jens is standing at the end of the pier, rubbing "
                 "his wrists and staring at Silas like he's seen a ghost."),
            where="the end of the third pier"),
    },
    quests=[
        dict(id="rq_silas_belgian", title="A Belgian at Booty Bay", giver="rt_tf_az_sailor",
             turn_in="rt_tf_az_sailor", zone="Ratchet",
             desc=("Silas spent five years in the port of Antwerp watching manifests and camera feeds, and the docks "
                   "had an arrangement where everybody took a little. He never joined in, and he never reported it. "
                   "Jens did join in, and he was the young man Silas worked beside. Silas saw it coming on the "
                   "cameras for months and said nothing to anyone, and Jens went to prison for two years. They "
                   "hadn't spoken since the trial. Now Bosun Maggie Hart, back from the Booty Bay run, says there's "
                   "a young Belgian working the tally there, quick with numbers and in trouble with the wrong crew. "
                   "Silas has his two euro coin out already, and he's asked you not to let him flip it."),
             objectives=[{"type": "dialogue", "topics": ["the_belgian", "his_trouble", "the_coin"]}],
             accept=("You're the one Silas keeps talking about, so sit yourself down. If it's about the lad at the Bay, I'll tell you what I saw, and you "
                     "can decide what it's worth."),
             done=("Go on, then, and take the morning boat, it's quicker than the coast road. Tell Brek on the dock "
                   "that Maggie sent you, he owes me for a crate of oranges. And Silas, put that coin away before I "
                   "throw it in the harbour, I've watched you flip it for three years and I've never once seen you "
                   "happy about how it landed."),
             line=("Ask her what she saw, mate, all of it. I'll stand here and look at the boats and not flip "
                   "anything."),
             topics={
                 "the_belgian": T(
                     "Tell me about this Belgian.",
                     "Tall lad, fair hair, mid twenties, works the tally on the third pier for a crew called the "
                     "Cutwaters. Talks Dutch to himself when he's counting, the same way Silas swears in it. Quick, "
                     "too quick, the kind who sees the numbers don't add up and can't stop himself saying so. I "
                     "heard somebody call him Jens. Silas went a funny colour when I said it."),
                 "his_trouble": T(
                     "What kind of trouble is he in?",
                     "The Cutwaters have been skimming the Baron's cargo, a little at a time, and the Baron's started "
                     "counting. When the Baron starts counting, somebody has to be the thief. The crew's been "
                     "telling everybody who'll listen that the Belgian keeps the books, so it must be him. That kind "
                     "of talk only goes one way in Booty Bay."),
                 "the_coin": T(
                     "Silas wants to flip his coin about it.",
                     "Course he does, he flips that coin about what to have for breakfast. Heads he goes, tails he "
                     "doesn't, and either way it isn't him that decided, so it isn't his fault. I've known a lot of "
                     "sailors like that, and every one of them ended up alone on a pier somewhere wondering why. "
                     "Don't you let him flip it."),
             }),
        dict(id="rq_silas_booty_bay", title="The Cutwater Crew", giver="bootybay_dockmaster",
             turn_in="bootybay_dockmaster", zone="Booty Bay",
             desc=("Booty Bay has three piers and one crane, and everybody wants the middle pier. The Cutwater crew "
                   "work the third, and their tally clerk is a young Belgian called Jens. Silas has come off the "
                   "morning boat and stopped at the end of the jetty, reading the whole bay the way he used to read "
                   "a camera feed, without going any closer. Dockmaster Brek owes Maggie Hart for a crate of "
                   "oranges, and he knows everything that happens on his piers. Find out from him how bad it is, "
                   "and how long there is."),
             objectives=[{"type": "dialogue", "topics": ["jens", "the_crew", "tonight"]}],
             accept=("Maggie sent you? Then I owe her for the oranges and you get the truth, and I'd rather pay in "
                     "oranges."),
             done=("End of the third pier, at the change of the tide. If your friend's going to do something, he'd "
                   "better do it before the Baron's men get there, because after that it's the Baron's business and "
                   "nobody else's. I'll be looking the other way, which is what I'm good at. So is he, by the look "
                   "of him, though he looks like he's trying to stop."),
             line=("I know that walk, the one on the third pier, counting crates under his breath. That's him, "
                   "mate. Go and ask the dockmaster before I talk myself out of it."),
             topics={
                 "jens": T(
                     "What do you know about Jens?",
                     "Best tally clerk in the bay, and the worst liar. He came in a year ago with nothing, and the "
                     "Cutwaters took him on because he can add up a hold in his head. He's honest, that's his "
                     "trouble, and he's told the captain twice that the numbers are wrong. You don't tell a "
                     "Cutwater captain that twice. He keeps to himself and he doesn't drink, except one beer on "
                     "Fridays."),
                 "the_crew": T(
                     "What are the Cutwaters doing?",
                     "Skimming, same as every crew in the bay, a crate here and a barrel there. They got greedy this "
                     "season and took from the Baron's own cargo, and the Baron's started counting. So they need "
                     "somebody to hand over. They've picked the honest one with the books, because the books have "
                     "his handwriting on them."),
                 "tonight": T(
                     "How long does he have?",
                     "Tonight, at the change of the tide, end of the third pier. The crew'll hold him there and the "
                     "Baron's men will come and take him, and nobody will ever see him again. Everybody on these "
                     "docks knows it's coming. Everybody's going to watch and say nothing, because that's how you "
                     "stay alive in Booty Bay."),
             }),
        dict(id="rq_silas_steps_in", title="Not Watching This Time", giver="bootybay_dockmaster",
             turn_in="ratchet_dock_worker", zone="Booty Bay",
             desc=("At the change of the tide the Cutwater crew will hold Jens at the end of the third pier for the "
                   "Baron's men, and everybody on the docks will watch and say nothing. Six years ago in Antwerp, "
                   "Silas watched it coming on a screen for months and said nothing too. This time he isn't going to "
                   "watch. Go down the third pier with him and get Jens out before the Baron's men arrive. Then take "
                   "the boat home to Ratchet, where the goblin on the middle pier has been paying Silas for three "
                   "years to keep quiet about what he notices."),
             objectives=[{"type": "fight", "target": "rq_silas_pier_three", "count": 1,
                          "label": "Get Jens off the third pier"}],
             accept=("I'm looking the other way, so be quick about it."),
             done=("So you're back, and you've brought the kid, and Silas has stopped looking at the exits for the "
                   "first time since I've known him. They sat on the end of my pier half the night with a beer each, "
                   "and Silas told him something that took a long time. The kid said he always knew, and he'd have "
                   "done it anyway, and he isn't angry any more. Then Silas asked me for a cut of the middle pier, "
                   "flat out, no coin. I gave it him before he could change his mind, and the kid's doing my tally "
                   "starting tomorrow."),
             line=("I've watched this happen before, mate, on a screen, for months. I'm not watching it again. "
                   "Stay close, and don't let me stop halfway."),
             topics={}),
    ],
)

# =====================================================================================================================
# RYAN MURPHY (Warlock 12, the Echo Isles). Goal: to stop hiding from his son. His name on the lists at last, the
# demon that tries to bend its contract and the contract he breaks, the letter, Orgrimmar. Ending (profile): Conor is
# glad he's alive, has been fine without him, and doesn't want a father now. Sad. The letters don't come back.
# =====================================================================================================================
RECRUITS["ryan_warlock"] = dict(
    level=12,
    ask=("I've been on the Echo Isles three years and I've never once put my name on a list, because a man who isn't "
         "on a list can't be found by his son and told no. I'm going to put it on today. Come and watch me do it, "
         "so I can't back out."),
    after=("That was the most honest thing anybody's ever said to me, and the boy turned out better than me without "
           "any help at all. I'll write to him every month. He won't answer, and that's his right, but the letters "
           "won't come back either, and I've decided that's something."),
    people=[
        ("rq_conor_murphy", "Medic Conor Murphy", "Orgrimmar", 70, 66, "human", "male", 3,
         "If it's not bleeding and it's not broken, it can wait till the end of the line. I'm not being rude, it's "
         "just a long line."),
    ],
    fights={
        "rq_ryan_broken_contract": dict(
            zone="Central Barrens", sub="Dreadmist Peak", level=16, scales=True,
            waves=[["Dreadmist Imp", "Dreadmist Imp"],
                   ["Dreadmist Cultist", "Dreadmist Warlock"],
                   ["Voidwalker Minion", "Dreadmist Warlock", "Dreadmist Imp"]],
            intro=("Ryan tears the contract in half at the top of the peak and drops the pieces in the fire. The "
                   "demon's servants arrive before the paper's finished burning."),
            between=["The cultists who've been feeding the same demon come up the path, furious, because a broken "
                     "contract means somebody's going to have to pay the difference.",
                     "The air folds over itself, and the demon's own voidwalker steps out of it to collect, with a "
                     "warlock behind it holding the other copy of the terms."],
            won=("The peak's quiet, and the fire's gone out. Ryan sits down on a rock, lights a cigarette with a "
                 "shaking hand, and says that was the most expensive thing he's ever walked away from."),
            where="the top of Dreadmist Peak"),
    },
    quests=[
        dict(id="rq_ryan_name_on_the_list", title="Conor Murphy, Your Father Is on the Echo Isles",
             giver="rq_lists_quince", turn_in="rq_lists_quince", zone="Undercity",
             desc=("Ryan was a trader in Boston, the kind who wore a gold watch because he'd decided he was the kind of "
                   "man who wore one. He left his son Conor when the boy was small, and he's spent the years since "
                   "telling himself that a father who stayed away was doing the boy a kindness. In three years here "
                   "he's never put his own name on a list, though he reads every one. A man who isn't on a list can't "
                   "be found, and can't be told no. Today he's going to write his name down with a note for Conor. "
                   "Clerk of Lists Bartholomew Quince files every camp's list in the Undercity, and copies of his "
                   "notes go out on every caravan."),
             objectives=[{"type": "dialogue", "topics": ["how_notes_travel", "conor", "the_wording"]}],
             accept=("Another one who's read the lists for years and never written in them. Sit down, sir, and take "
                     "the good pen."),
             done=("It's written, and it's filed, and the copies go out on the morning caravans, north and south "
                   "and across the sea. Conor Murphy, your father is on the Echo Isles, and is well, and would like "
                   "to hear from you if you'd like to write. He crossed out three other versions before that one. "
                   "Now there's nothing to do but wait, and in my experience, waiting is when people do foolish "
                   "things."),
             line=("You do the talking with the clerk, I'll do the writing. I'm good with contracts and terrible at "
                   "letters, which tells you everything about me."),
             topics={
                 "how_notes_travel": T(
                     "How does a note reach somebody?",
                     "A note goes on the card under your name, and every time a caravan copies my drawers out for "
                     "another camp, your note goes with it. In a season it reaches every hub from the Bulwark to the "
                     "Shimmering Flats. If he reads lists, and most of the young ones do, he'll see it. What he does "
                     "with it afterwards is up to him, and I'd advise you to remember that."),
                 "conor": T(
                     "Is there a Conor Murphy on the lists?",
                     "There are three, sir, and he's asked me not to look, so I won't tell him which. One of them is "
                     "twenty two and works as a medic with a Horde unit, according to a card from Orgrimmar. I'll "
                     "tell you that much because you asked, and you can decide whether to tell him. I think he'd "
                     "rather the boy found him than the other way round."),
                 "the_wording": T(
                     "How should he word the note?",
                     "Short, and with nothing in it the boy has to answer. They always want to explain, and explaining "
                     "is for afterwards, if there's ever an afterwards. Where you are, that you're well, that you'd like "
                     "to hear from him if he'd like to write. No apologies on a list card, sir. An apology's a letter, "
                     "and it needs somebody to send it to."),
             }),
        dict(id="rq_ryan_broken_contract", title="Breach of Terms", giver="rq_lists_quince",
             turn_in="echo_isles_camp_quartermaster", zone="Central Barrens",
             desc=("While Ryan waits for an answer, the demon he's under contract to decides to renegotiate. Ryan's "
                   "power comes from a contract he reads twice every morning, and it's always been clear that what "
                   "he takes, he pays for himself. Now the demon wants the Dreadmist cultists in the Barrens to start "
                   "paying it in other people, and it wants Ryan to look the other way. He could keep his word to the "
                   "demon and let people be hurt, or break his word and pay for it. He's breaking it, at the top of "
                   "Dreadmist Peak, where its other servants gather. Stand with him when he does, and then go back to "
                   "the Echo Isles."),
             objectives=[{"type": "fight", "target": "rq_ryan_broken_contract", "count": 1,
                          "label": "Stand with Ryan when he breaks the contract"}],
             accept=("Mind the stairs going out. Nobody ever does, when they're in a hurry."),
             done=("You come back looking like you've been through de fire, both of you. Sit, mon, sit. A letter "
                   "came for you on de Ratchet boat while you were gone, sealed with army wax, and de boy who brought "
                   "it said it was from Orgrimmar. Your friend's been staring at it for ten minutes and he hasn't "
                   "opened it. I think you'd better read it to him."),
             line=("I read every contract twice, mate, and I've never once broken one. This is going to cost me, and "
                   "I'd like a witness to the fact that I paid it."),
             topics={}),
        dict(id="rq_ryan_conor", title="Conor", giver="rq_conor_murphy", turn_in="rq_conor_murphy",
             zone="Orgrimmar",
             desc=("The letter said three lines: that Conor had seen the note, that he'd be in Orgrimmar with his "
                   "unit this month, and that he'd meet his father at the medics' tents if his father wanted to come. "
                   "Ryan read it a dozen times on the way and checked his watch every time, which is what he does "
                   "when he's lying, though he wasn't. Conor Murphy is twenty two, tall and steady, and he's working "
                   "his way down a line of wounded grunts with a bag over his shoulder. Ryan has stopped at the end "
                   "of the line. Speak to Conor."),
             objectives=[{"type": "dialogue", "topics": ["you_came", "the_years", "what_he_wants"]}],
             accept=("Hang on, I'll be with you when this one's splinted. Hold that end of the bandage, would you?"),
             done=("I'm glad he's alive, I mean that. I listened to all of it, every word he had, and I think he's "
                   "been saving it for years. I've been fine without him, though, and I've got a unit and a job and "
                   "people who count on me. I don't want a father now, I'm sorry, I don't. I shook his hand and told "
                   "him so, and he didn't argue, which surprised me. Tell him he can write if he likes. I can't "
                   "promise I'll answer, but I won't send them back."),
             line=("That's him, the tall one with the bag. He's got his mother's way of standing. Give me a minute "
                   "and then walk over with me."),
             topics={
                 "you_came": T(
                     "Your father's here.",
                     "I know, I saw him at the end of the line, checking his watch. He looks older than I thought he "
                     "would and smaller, which is a strange thing to think about your own father. I came because I "
                     "said I would. I'd like to finish this line first, if he doesn't mind waiting, because these "
                     "lads have waited longer."),
                 "the_years": T(
                     "Do you remember him?",
                     "Barely, a man in a good suit in a doorway, smelling of aftershave, always going somewhere. Mam "
                     "never said a bad word about him, which I think was harder for her than saying a lot of them. I "
                     "used to wait for a birthday card, and then I stopped waiting, and then I was fine. I'm a medic "
                     "now, and I've got a unit, and I'm good at it."),
                 "what_he_wants": T(
                     "What do you want from him?",
                     "Honestly, nothing, and I don't say that to hurt him. I wanted him to be alive, and he is, and "
                     "I'm glad. I don't need him to make it up to me, because there's nothing to make up any more, I "
                     "grew up without it. I'd rather he heard that from me straight than spent years waiting the way "
                     "I did."),
             }),
    ],
)

# =====================================================================================================================
# AMBER WHITEHORSE (Druid 15, Central Barrens). Goal: to bring one oasis all the way back. The worst oasis, the one
# everybody's given up on; the corrupted spring feeding it from below; then the slow part, a whole season of waiting.
# Ending (profile): reeds, lilies, birds; her student does half the work; an elder asks her to do the next one. Happy.
# =====================================================================================================================
RECRUITS["amber_druid"] = dict(
    level=15,
    ask=("I'm going to fix the Forgotten Pools. The whole thing, start to finish, the one everybody's given up on. "
         "It's going to take a season, and I'd like you there for the fast part and the slow part both. Mostly the "
         "slow part, if I'm honest."),
    after=("Birds came to the Pools this morning, a whole flock of them, and Tala counted them without being asked. "
           "Thirty years I spent on the Oregon coast and never once finished a basin. I finished one. I'm going to "
           "sit here and look at it for a while."),
    people=[],
    fights={
        "rq_amber_poisoned_spring": dict(
            zone="Central Barrens", sub="The Forgotten Pools", level=17, scales=True,
            waves=[["Pool Murloc", "Murloc Flesheater"],
                   ["Water Elemental", "Drowned Pilgrim"],
                   ["Water Elemental", "Water Elemental", "Drowned Pilgrim"]],
            intro=("Amber follows the rot down to where the spring comes up out of the rock, black and oily, and "
                   "the things that have been living off it come out of the water."),
            between=["The water itself stands up, sick and grey, and the drowned come wading up out of the deep pool "
                     "behind it.",
                     "The spring heaves one more time, and everything it's been feeding comes up together. Amber "
                     "doesn't hurry, even now."],
            won=("Amber kneels by the spring and puts her soil knife into the crack it comes out of, very slowly. "
                 "Something lets go underground, and the water runs clear for the first time in years."),
            where="the spring under the Forgotten Pools"),
    },
    quests=[
        dict(id="rq_amber_worst_oasis", title="The One Nobody Wants", giver="cb_waterkeeper", turn_in="cb_waterkeeper",
             zone="Central Barrens",
             desc=("Amber spent her working life on the Oregon coast restoring tidal marsh, always three years into a "
                   "thirty year job, always losing the grant before the basin came back. She never once saw one "
                   "through. Here she's got power and time together, and for two years she's been working the "
                   "Barrens oases one at a time, slowly, while the tauren and the druids watch to see if she knows "
                   "what she's doing. Now she's chosen the worst of them, the Forgotten Pools, where the rot keeps "
                   "coming back no matter what anybody does. Waterkeeper Sanu Goldenhoof has looked after the "
                   "Barrens' water all his life. She'd like you to ask him what he knows, because she says he'll "
                   "talk longer to somebody who isn't her."),
             objectives=[{"type": "dialogue", "topics": ["the_pools", "why_given_up", "the_rot"]}],
             accept=("The druid from the coast of your world sent you, didn't she? She does that, sends people to ask "
                     "me things, and then she listens from behind the well."),
             done=("Go down to the spring, then, if she's set on it, and mind the drowned, they don't know they're "
                   "dead. I'll tell you something I haven't told her. I gave up on those Pools twenty years ago, "
                   "and I've been ashamed of it every day since. If she brings them back, I'll walk out there and "
                   "drink from them myself, in front of the whole Barrens."),
             line=("He'll tell you more than he'll tell me, he thinks I'm in a hurry, and I'm really not. I'll be behind the "
                   "well, not listening."),
             topics={
                 "the_pools": T(
                     "What were the Forgotten Pools like?",
                     "When I was a calf they were the sweetest water between the Crossroads and the sea. Seven pools "
                     "stepping down through the rocks, reeds to your shoulder, birds so thick on the water you could "
                     "hardly see it. The caravans planned whole journeys round them. Pilgrims came to drink there "
                     "before they went to the Shrine. Now nobody goes, and the pilgrims who went are still there, in "
                     "the deep pool."),
                 "why_given_up": T(
                     "Why did everyone give up on them?",
                     "Because every time we cleaned them, the rot came back by the next season. The druids cleared "
                     "them three times in my life, and once they grew a whole grove round the edge in a single "
                     "afternoon. It was beautiful. It was dead by the autumn, and the water was black again. After "
                     "the third time, we stopped wasting our strength on them."),
                 "the_rot": T(
                     "Where does the rot come from?",
                     "From below, I've always thought. The Pools are fed by a spring that comes up out of the rock at "
                     "the bottom, and whatever's wrong is in that spring, not in the pools. The druids cleaned the "
                     "water and never once went down to where it comes from. She's the first who's asked me that "
                     "question. I suppose that's the difference."),
             }),
        dict(id="rq_amber_poisoned_spring", title="Where the Water Comes From", giver="cb_waterkeeper",
             turn_in="cb_waterkeeper", zone="Central Barrens",
             desc=("The druids cleaned the Forgotten Pools three times and never once went down to the spring that "
                   "feeds them, where the water comes up out of the rock at the bottom. Amber says that's like "
                   "bailing a boat without looking for the hole. Whatever's poisoning the spring has been feeding "
                   "things for years, and they won't want it stopped. Go down to the spring under the Pools with her "
                   "and clear it. She'll do the clearing, you keep everything off her while she does, and she won't "
                   "be rushed."),
             objectives=[{"type": "fight", "target": "rq_amber_poisoned_spring", "count": 1,
                          "label": "Clear the spring under the Forgotten Pools"}],
             accept=("Mind the drowned in the deep pool. They were pilgrims once, and they still think they're on the "
                     "way to somewhere."),
             done=("It's clear, I can see it from here, the water coming down the steps clear, and I haven't seen that "
                   "since I was young. The druids would have grown a forest round it by now and called it done. "
                   "She's sitting on a rock with her hands in her lap, doing nothing, and I asked her when she'd "
                   "start, and she said she had. She says the rest is a season, and that she's not going anywhere. "
                   "She says you're not going anywhere either."),
             line=("Go slow, and don't waste anything. I want that spring to stay fixed this time, and fixed means "
                   "patient."),
             topics={}),
        dict(id="rq_amber_a_season", title="The Slow Part", giver="cb_waterkeeper", turn_in="cb_waterkeeper",
             zone="Central Barrens",
             desc=("The spring runs clear, and now Amber does the part she's waited thirty years to do. She doesn't "
                   "grow a grove in an afternoon. She plants reeds by hand, one plug at a time, with her student Tala "
                   "beside her, and then she sits and watches them for days. She'd like you to wait with her, a "
                   "whole season, from the first green shoot to whatever comes after. Sanu walks out to the Pools "
                   "every evening to see, and he talks to whoever's sitting there. Wait the season out, and hear "
                   "what he says."),
             objectives=[{"type": "dialogue", "topics": ["the_waiting", "the_student", "what_the_elders_say"]}],
             accept=("Sit down, if you're staying. You'll be sitting a while, and the rocks are warmer on this side."),
             done=("Reeds first, she said, and the reeds came. Then the water lilies, then the frogs, and then one "
                   "morning the birds, all at once, so many you couldn't see the water. Tala did half of it herself, "
                   "slowly and correctly, without anybody telling her, and Amber pretended not to notice and smiled "
                   "the whole time. The elders came out from the Crossroads to look. One of them asked her to do the "
                   "next oasis. She said she'd need a few years, and the elder said that was fine. I drank from the "
                   "Pools in front of all of them."),
             line=("This is the part, my friend. Nobody ever stays for this part. Sit down, get comfortable, and "
                   "don't touch anything."),
             topics={
                 "the_waiting": T(
                     "Why does she wait so long?",
                     "She says the druids always do the fast thing because they can, and the fast thing never holds. "
                     "She plants a reed and waits to see what the water does with it, and then she plants the next "
                     "one where the water wants it, not where she wants it. I asked her if she gets bored. She said "
                     "she spent thirty years being made to hurry by people with money, and she's never been less "
                     "bored in her life."),
                 "the_student": T(
                     "Who's the girl working beside her?",
                     "That's Tala, a young tauren from a herding family east of the Crossroads, who walked over "
                     "one morning to watch and attached herself to Amber the first week. Amber's been trying to teach her restraint, which is "
                     "a hard thing to teach anybody who can make a tree grow by asking it. For a year the girl kept "
                     "doing too much. This season she's doing exactly enough. I don't think Amber's told her yet."),
                 "what_the_elders_say": T(
                     "What do the tauren elders make of it?",
                     "They've watched her for two years, the way we watch anybody who says they can help the land. "
                     "Watching is how we decide. They've been out to the Pools three times this season, standing at "
                     "the edge with their hands behind their backs, saying nothing. That's a very good sign. If they "
                     "didn't think much of her, they wouldn't bother coming at all."),
             }),
    ],
)

# =====================================================================================================================
# IVAN PETROV (Warrior 15, Ragefire Chasm). Goal: to run a route. A fixed schedule from Orgrimmar to the Crossroads
# for one month on a bet; the raiders, the beasts and the bridge that's out; on the last run a Russian woman with two
# girls at the stop. Ending (profile): Natasha, Sonya and Katya; the bet paid; Ivan's road, never late. Happy.
# =====================================================================================================================
RECRUITS["ivan_warrior"] = dict(
    level=15,
    ask=("Urgha Redmane says nobody can run a fixed schedule from Orgrimmar to the Crossroads. I say I can, every "
         "day, on time, for a month, and she's bet me a year's wages I'll fail in a week. I'd like you on the "
         "wagon."),
    after=("Sonya's taller than Natasha now, and Katya still holds my sleeve when we cross the bridge. I stopped the "
           "wagon exactly at the marker, you saw. Thirty years I drove Route 13 and never missed a stop, and I'm not "
           "going to start missing them now."),
    people=[
        ("rq_urgha_redmane", "Caravan Boss Urgha Redmane", "Orgrimmar", 44, 92, "orc", "female", 9,
         "Wagons leave when they're loaded and get there when they get there. Anybody who tells you different is "
         "selling something, or he's Russian."),
        ("rq_natasha_petrova", "Natasha Petrova", "Crossroads", 58, 40, "human", "female", 16,
         "We're only waiting for the wagon. My girls say it's late, and I tell them wagons here are always late, "
         "and they say not this one."),
    ],
    fights={
        "rq_ivan_far_watch": dict(
            zone="Northern Barrens", sub="Far Watch Post", level=17, scales=True,
            waves=[["Kolkar Raider", "Kolkar Raider"],
                   ["Kolkar Scoutrider", "Kolkar Raider", "Kolkar Drudge"],
                   ["Kolkar Scoutrider", "Kolkar Scoutrider", "Kolkar Raider"]],
            intro=("The centaur raiders who've hit the last three wagons come over the rise at Far Watch, whooping, "
                   "and Ivan sets the brake, checks the time, and gets down."),
            between=["Their scoutriders circle the wagon, looking for the soft side, and Ivan tells you there isn't "
                     "one and plants his feet.",
                     "The raiders make one last run at the wagon, all of them together, and Ivan doesn't take a step "
                     "back from the wheel."],
            won=("The centaurs scatter into the grass. Ivan climbs back up, checks the time again, and says you're "
                 "four minutes behind and he'll make it up on the flat."),
            where="the road past Far Watch Post"),
        "rq_ivan_southfury": dict(
            zone="Central Barrens", sub="Southfury Banks", level=17, scales=True,
            waves=[["Riverbank Snapper", "Riverbank Snapper"],
                   ["Sunscale Screecher", "Pool Murloc", "Pool Murloc"],
                   ["Riverbank Snapper", "Sunscale Screecher", "Riverbank Snapper"]],
            intro=("The ford where the bridge used to stand is full of snappers that think the river's theirs, and "
                   "Ivan's already wading in with a rope over his shoulder."),
            between=["The murlocs come up out of the reeds, furious about the rope, and the screechers dive at "
                     "anybody holding it.",
                     "The biggest snappers come up last from the deep water, and Ivan ties the rope off without "
                     "looking at them."],
            won=("The ford's clear and the rope's across. Ivan stands in the river up to his waist, checking the "
                 "knots, and says the bridge will be up by the next run if somebody brings timber."),
            where="the Southfury ford where the bridge is out"),
    },
    quests=[
        dict(id="rq_ivan_the_bet", title="Route Thirteen", giver="rq_urgha_redmane", turn_in="rq_urgha_redmane",
             zone="Orgrimmar",
             desc=("Ivan drove a tram on Route 13 in Novosibirsk for nearly thirty years, through snow that would "
                   "stop a city, and he never once missed a stop. His wife Natasha and his daughters Sonya and Katya "
                   "were somewhere in that city when the worlds joined, and he's never found them on a list. He "
                   "talks about them in the present tense every day. Here he directs Orgrimmar's traffic at the worst "
                   "hour, because nobody else will, and the orcs do what he says. What he wants is a route, a fixed "
                   "schedule kept on time, every time. Caravan Boss Urgha Redmane runs the wagons out of Orgrimmar's "
                   "gate, and Ivan's just made her a bet."),
             objectives=[{"type": "dialogue", "topics": ["the_bet", "the_road", "the_timetable"]}],
             accept=("You're with the Russian? Then you know he's mad, and you came anyway, which makes you mad too."),
             done=("One month, every day, leaving at first light and in the Crossroads by dusk. If he does it, I'll "
                   "pay him a year's wages and paint his name on the wagon. If he doesn't, he directs my traffic for "
                   "free till winter. He's already nailed a timetable to my gate, look, with the stops on it. I've "
                   "never seen anybody so happy about losing a bet he hasn't lost yet."),
             line=("Let her talk, she enjoys it. I'll be checking the wagon's axles, because somebody should, and "
                   "nobody here ever does."),
             topics={
                 "the_bet": T(
                     "What exactly is the bet?",
                     "He says he can run a wagon from my gate to the Crossroads and back on a fixed schedule, leaving "
                     "at the same hour every day, for one whole month, and never be late. I told him nobody's ever "
                     "done it and nobody ever will, because the Barrens won't let you. He said that's what they told "
                     "him about the winter of nineteen ninety something. So now we've got a bet."),
                 "the_road": T(
                     "What's wrong with the road?",
                     "Everything, friend, it's the Barrens. Centaur raiders at Far Watch hitting every third wagon, "
                     "and the bridge over the Southfury's been down since the spring floods, so you ford it and pray "
                     "the snappers are asleep. Wagons get there in three days or five or not at all. Nobody runs it "
                     "the same way twice, because the road doesn't let you."),
                 "the_timetable": T(
                     "Why does a timetable matter so much to him?",
                     "I asked him that. He said if a thing comes at the same time every day, people can plan their "
                     "lives round it, and that's the kindest thing a driver can do for a city. Then he said his girls "
                     "used to wait for his tram at the stop by their school and wave. He didn't say anything else "
                     "after that, and I didn't ask."),
             }),
        dict(id="rq_ivan_far_watch", title="Every Third Wagon", giver="rq_urgha_redmane",
             turn_in="xr_tf_earth_engineer", zone="Northern Barrens",
             desc=("Ivan's schedule has held for nine days, and it's held because he's fought for every one of them. "
                   "The centaur raiders at Far Watch hit every third wagon on the road, and they've worked out his "
                   "timetable as well as anybody, because it's nailed to the gate. He's not going to change it. He "
                   "says a schedule you change for the raiders isn't a schedule, it's a suggestion. Ride the morning "
                   "run with him, and when the raiders come at Far Watch, break them. Then he'd like to talk to the "
                   "engineer at the Crossroads about the bridge."),
             objectives=[{"type": "fight", "target": "rq_ivan_far_watch", "count": 1,
                          "label": "Break the raiders at Far Watch"}],
             accept=("Nine days and he hasn't missed once. I'm starting to worry about my money."),
             done=("You're the ones keeping that wagon on time? Good, because the whole Crossroads sets its day by it "
                   "now, the orcs come out to the stop to watch it come in. Your driver's asked me about the bridge "
                   "over the Southfury. I built water systems in Lagos for fifteen years, and I've had the drawings "
                   "for a new one since the floods. Nobody's ever cleared the ford long enough for me to get a rope "
                   "across."),
             line=("They know the timetable, so they know where we'll be. Good, then I know where they'll be. Hold "
                   "the left side, I'll hold the wheel."),
             topics={}),
        dict(id="rq_ivan_southfury", title="The Bridge That's Out", giver="xr_tf_earth_engineer",
             turn_in="xr_tf_earth_engineer", zone="Central Barrens",
             desc=("The bridge over the Southfury went down in the spring floods, and every wagon since has had to "
                   "ford the river and hope the snappers are asleep. Femi Adeyemi built water systems in Lagos and "
                   "he's had the drawings for a new bridge since the floods, but nobody's ever cleared the ford long "
                   "enough to get a rope across. Ivan's going to wade in with the rope himself. He says he's crossed worse ice on foot to get a tram running in January, and he isn't afraid of a river. Keep the river's "
                   "residents off him while he ties it off, and then come back to Femi so the timber can go out on "
                   "the next run."),
             objectives=[{"type": "fight", "target": "rq_ivan_southfury", "count": 1,
                          "label": "Get a rope across the Southfury ford"}],
             accept=("Tie it to the big rock on the far bank, not the tree, the tree's rotten. I've been wanting to "
                     "say that to somebody for six months."),
             done=("The rope's across, so the timber goes out tomorrow and the bridge goes up the day after, and the "
                   "wagon won't lose a minute at the river ever again. Your driver's twenty days in and hasn't been "
                   "late once. There's a woman who's been sitting at the Crossroads stop every evening this week with "
                   "two girls, waiting for the wagon from Orgrimmar. She talks to the girls in Russian. I haven't "
                   "told him, because I wasn't sure, and I didn't want to be wrong."),
             line=("A bridge is just a schedule for a river, my friend. Keep the snappers busy and I'll give this "
                   "one a timetable."),
             topics={}),
        dict(id="rq_ivan_last_run", title="The Last Run of the Month", giver="rq_natasha_petrova",
             turn_in="rq_natasha_petrova", zone="Crossroads",
             desc=("It's the thirtieth day, and the last run of the month, and the wagon from Orgrimmar comes into the "
                   "Crossroads at dusk exactly on time, the way it has every day since the bet. There's a crowd of "
                   "orcs at the stop to watch it come in. At the front of them stands a woman with fair hair going "
                   "grey and two girls, one nearly as tall as her mother, both of them waving. Ivan stops the wagon "
                   "exactly at the marker, sets the brake, and doesn't move. Speak to the woman at the stop."),
             objectives=[{"type": "dialogue", "topics": ["who_she_is", "the_girls", "how_she_knew"]}],
             accept=("Is that him on the wagon? Don't tell me yet. Let me look first."),
             done=("He got down off the wagon very slowly, like an old man, and he didn't say anything, not one "
                   "word, for a long time. He just stood there with the girls holding on to him from both sides and "
                   "me holding on to the front. Then he checked his watch, and he said, on time, and I hit him, and "
                   "we both laughed till we cried. The girls want to finish the season at the camp school before we "
                   "move into the city, so he's going to bring them home on his own wagon. Ivan's road, the orcs are "
                   "calling it already."),
             line=("That's Natasha, and that's Sonya, and that's Katya, and they're both so much taller. Give me a minute before I "
                   "get down, please."),
             topics={
                 "who_she_is": T(
                     "Who are you?",
                     "Natasha Petrova, from Novosibirsk, from the flats on Krasny Prospekt, and that man on that wagon "
                     "is my husband. We've been living at a camp in the Barrens for two years, and every list I ever "
                     "read had no Ivan Petrov on it. Then a caravan guard told me there was a big Russian running the "
                     "Orgrimmar road on time, every day, never late. I knew who it was before he'd finished talking."),
                 "the_girls": T(
                     "Are these his daughters?",
                     "Sonya's fourteen now and Katya's eleven, and they've both grown so much he won't know them. Every "
                     "evening this week they've come down to the stop to wave at the wagon, the way they waved at his "
                     "tram outside their school. Katya made a sign. It says Route 13 on it, in Russian and in Orcish, "
                     "because she wanted the orcs to understand too."),
                 "how_she_knew": T(
                     "How did you know it was him?",
                     "A wagon in the Barrens that comes at the same time every day? Nobody else in two worlds would do "
                     "that. Ivan drove the same route for nearly thirty years and never once missed a stop, not in "
                     "snow, not in anything. If a thing was on time, it was him. I told the girls that if their papa "
                     "was alive, he'd be keeping a timetable somewhere."),
             }),
    ],
)
