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
