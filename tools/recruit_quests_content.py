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
        ("rq_agnes_pike", "Weaver Agnes Brockhurst", "Brill", 64, 52, "forsaken", "female", 3,
         "The woman upstairs mends half the coats in Brill and I weave the other half. Between us, nobody in this town "
         "has any excuse to go about in rags."),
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
        ("rq_paco_ibarra", "Paco Lozano", "Astranaar", 63, 84, "human", "male", 8,
         "Cards at the fire on Fridays, Earth rules, which means everybody cheats and nobody minds. Bring coppers, "
         "not gold, we're not animals."),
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
        ("rq_captain_fizzwick", "Captain Fizzwick Sprue", "Ratchet", 40, 52, "goblin", "male", 2,
         "Best medic I ever hired set my arm on this dock and called me a soft lad. Never found another one like her, "
         "and I've looked."),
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
        ("rq_hettie_reed", "Hettie Bramwell", "Tarren Mill", 32, 48, "human", "female", 6,
         "Bread for the living, bread for the Forsaken who like the smell, and bread for the Neapolitans, who tell me "
         "every morning it's wrong. They're right, and they eat it anyway."),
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
        dict(id="rq_marco_mill_road", title="Piano, Piano", giver="tarren_mill_miller", turn_in="tarren_mill_miller",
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
        dict(id="rq_berat_gold_road", title="The Medics' Wagons", giver="rq_zeynep_kaplan",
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
        dict(id="rq_ryan_broken_contract", title="Breach of Terms", giver="echo_isles_camp_quartermaster",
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

# =====================================================================================================================
# LUCIA FERREIRA (Sun Cleric 15, the Crossroads). Goal: to find a church where someone will sing with her. The tauren
# of Camp Taurajo sing to the sun every dawn; the road; earning a wary camp's trust through its wounded; the dawn song.
# Kyle, 3 Dec 2026: "Camp T is fine, just don't send them to Eclipsed T". Ending (profile): she sings in Portuguese
# with the tauren and the sun answers both; an old tauren woman tells her to come every dawn; the candle wall. Happy.
# =====================================================================================================================
RECRUITS["lucia_suncleric"] = dict(
    level=15,
    ask=("Querido, a tauren guard told me the people at Camp Taurajo sing to the sun every single morning. A whole "
         "camp, singing, every dawn! Three years I've prayed on my own at this crossroads. I want to hear it, and "
         "I want you to come with me."),
    after=("I've got a door now, a real one that shuts, and a mirror that isn't a bucket. On the wall there's a candle "
           "for everybody on Vovo Zuleide's list, and one for every tauren of the old city whose name Grandmother "
           "Weshi has told me so far. She's told me forty. Nossa, I'm going to need a bigger wall."),
    people=[],
    fights={
        "rq_lucia_blackthorn": dict(
            zone="Southern Barrens", sub="Blackthorn Ridge", level=17, scales=True,
            waves=[["Razormane Stalker", "Blackthorn Boarhound"],
                   ["Razormane Skinner", "Razormane Stalker", "Razormane Seer"],
                   ["Blackthorn Boarhound", "Razormane Skinner", "Razormane Seer"]],
            intro=("The quilboar who've been cutting off Taurajo's scouts come down off the ridge, and Lucia touches "
                   "her saint's medal, says something quick to it in Portuguese, and lights up like a lamp."),
            between=["Their boarhounds come round both sides of the road, and Lucia keeps praying out loud the whole "
                     "time, louder, like she's trying to drown them out.",
                     "A seer up on the rocks starts chanting back at her, and Lucia tells him, very politely, that "
                     "she can keep this up all day."],
            won=("The ridge goes quiet. Lucia finds two of Taurajo's scouts in the thorns, cut up and furious, and "
                 "she's already got her hands on the worse one before he can tell her to go away."),
            where="the road under Blackthorn Ridge"),
    },
    quests=[
        dict(id="rq_lucia_dawn_song", title="They Sing to the Sun", giver="xr_tf_healer_aide",
             turn_in="xr_tf_healer_aide", zone="Crossroads",
             desc=("Lucia had a two chair salon in Goiania with pink tiles and a radio that only got one station. On "
                   "Sundays she sang at church with her grandmother, Dona Zuleide, who kept a list of everybody on "
                   "their street and lit a candle for each of them. Here she sits by the Crossroads inn with a stool "
                   "and a bowl of water, cutting hair and healing cuts, and she prays out loud every day on her own. "
                   "Light comes when she does. Nobody's ever sung with her. A tauren caravan guard told her yesterday "
                   "that the people of Camp Taurajo sing to the sun every dawn, all of them together. Aide Morrowhoof "
                   "is tauren, and Lucia wants to know everything before she goes."),
             objectives=[{"type": "dialogue", "topics": ["the_dawn_song", "the_camp", "strangers"]}],
             accept=("The hairdresser who prays. She's been looking at me all morning like I'm a hymn book. What is "
                     "it she wants to know?"),
             done=("Go, then, but go the long way round Blackthorn Ridge if you've any sense, the quilboar have been "
                   "ambushing Taurajo's scouts all season. If she wants the camp to trust her, she won't do it by "
                   "asking. Earthsong Mara keeps their healers' tent, and she's run off her hooves. Your friend's "
                   "already packing her scissors."),
             line=("You ask her, querido, I'll only start talking and not stop. I'm going to pack my scissors. You "
                   "never know who needs a haircut."),
             topics={
                 "the_dawn_song": T(
                     "Tell me about the dawn song at Camp Taurajo.",
                     "Every morning, just before the sun clears the hills, the whole camp comes out to the drum circle "
                     "and sings it up. It's an old song, older than the city we lost, and nobody stands outside it "
                     "who's inside the camp. The sun hears it, we say. I haven't sung it since I came to the "
                     "Crossroads, and I miss it more than I miss my own bed."),
                 "the_camp": T(
                     "What's Camp Taurajo like now?",
                     "Full of people who lost a city and are holding on to everything that's left. Every kodo in the "
                     "pens has a dead tauren's name. The drums beat every evening so the spirits of our dead know "
                     "where we are. They're kind there, kinder than anywhere, but they're tired, and they're careful "
                     "with anybody they don't know."),
                 "strangers": T(
                     "Will they let an outsider sing with them?",
                     "Not because she asks, no. Since we lost the city, the camp's closed itself up like a fist, and "
                     "strangers who come asking for things get given tea and sent on. But a stranger who comes and "
                     "gives something without asking is a different story. Their scouts keep coming back from the "
                     "south cut to pieces. Their healer can't keep up."),
             }),
        dict(id="rq_lucia_blackthorn", title="The Long Way Round", giver="taurajo_healer",
             turn_in="taurajo_healer", zone="Southern Barrens",
             desc=("The road south from the Crossroads to Camp Taurajo runs under Blackthorn Ridge, and the quilboar "
                   "there have been ambushing the camp's scouts all season. Morrowhoof said to take the long way round. "
                   "Lucia heard that two of Taurajo's scouts went out three days ago and never came back, and now "
                   "she's going the short way on purpose, because that's where they'll be if they're alive. She's "
                   "praying out loud already. Clear the ridge road with her, find the scouts, and bring them in to "
                   "Earthsong Mara at the camp."),
             objectives=[{"type": "fight", "target": "rq_lucia_blackthorn", "count": 1,
                          "label": "Clear the ridge road and find Taurajo's scouts"}],
             accept=("The long way, I said. She's not going the long way, is she? No, of course she isn't."),
             done=("Two of my scouts, carried in by a human woman who never stopped talking the whole time she "
                   "healed them, and she didn't ask for a single thing. They told me she cut the thorns out of "
                   "Hantu's leg and sang to him in her own tongue while she did it. I've got eleven more in my tent "
                   "and two hands. If she wants to help, there's a bowl and a cloth by every cot, and I won't stop "
                   "her. Stay with her. She'll need somebody to bring water."),
             line=("If the scouts are still out there, querido, they're on that road and they're frightened. Meu "
                   "Deus, let's go the short way."),
             topics={}),
        dict(id="rq_lucia_the_wounded", title="A Bowl and a Cloth by Every Cot", giver="taurajo_healer",
             turn_in="tj_tf_grandmother", zone="Camp Taurajo",
             desc=("Earthsong Mara's healers' tent at Camp Taurajo holds thirteen wounded now, scouts and herders cut up "
                   "by the quilboar and the centaurs, and Mara has two hands. Lucia didn't ask whether she could help. "
                   "She rolled up her sleeves and took the first cot. Three days later she's still going, healing "
                   "and cleaning and cutting the hair of anybody who'll sit still for it, talking the whole time. The "
                   "camp has noticed, and the camp is careful. Earthsong Mara will tell you what it's been saying, "
                   "and then Grandmother Weshi would like a word."),
             objectives=[{"type": "dialogue", "topics": ["the_tent", "what_the_camp_says", "the_old_ones"]}],
             accept=("Three days and she hasn't slept more than an hour at a time. I know that look, I wear it."),
             done=("She asked me my name, and then my mother's, and then my mother's mother's, and she wrote all of "
                   "them down on a little folded paper with somebody else's names on it, from her world. She said "
                   "there was a candle for every one. I was born in the city that fell, child, and I've buried most "
                   "of everybody who walked out with me. Nobody's asked me their names in a long while. Tell her to "
                   "be at the drum circle before the sun tomorrow. She's to stand next to me."),
             line=("Pass me that bowl, would you? And the scissors. This one's been growing his mane since before "
                   "the city fell, and he's going to look so handsome."),
             topics={
                 "the_tent": T(
                     "How's the tent been these three days?",
                     "Better than it's been all season. Nobody's died since she came, and two of mine who should have "
                     "are sitting up and complaining. She heals with that sunlight of hers, and then she sits and "
                     "talks to them, about her mother's bakery and her grandmother's saints and a radio that only got "
                     "one station. They don't understand half of it. They listen anyway."),
                 "what_the_camp_says": T(
                     "What has the camp been saying about her?",
                     "At first, that she'd want something, because strangers always do. Then that she was strange, "
                     "because she wanted nothing. Then the children started following her round with combs. Little "
                     "Rundu had his mane braided like a warrior's and wouldn't take it out to sleep. Yesterday the "
                     "elders came and watched her work for an hour without saying anything. That's how we decide."),
                 "the_old_ones": T(
                     "Why does Grandmother Weshi want to see her?",
                     "Weshi's the oldest of us, she was born in the city before it fell, and she leads the dawn song. "
                     "She sat by one of my cots last night while Lucia was praying over it. Your friend prays in her "
                     "own tongue, out loud, every time, and her prayers have a tune to them. Weshi says it's a song "
                     "for the sun, whatever language it's in."),
             }),
        dict(id="rq_lucia_the_dawn", title="Dawn at Camp Taurajo", giver="tj_tf_grandmother",
             turn_in="tj_tf_grandmother", zone="Camp Taurajo",
             desc=("It's the last hour before dawn at Camp Taurajo, and the whole camp is walking out to the drum "
                   "circle, quietly, in the cold. Grandmother Weshi is already there, leaning on her stick, with a "
                   "space beside her that she's keeping for Lucia. Lucia has her saint's medal in one hand and Dona "
                   "Zuleide's candle list in the other, and for once in her life she isn't saying anything at all. The drummers are already sitting down, and the sky over the hills is going from black to grey. "
                   "Walk out to the drum circle with her, and stand where Weshi tells you."),
             objectives=[{"type": "explore", "target": "Camp Taurajo", "target_x": 25, "target_y": 26, "radius": 4,
                          "count": 1, "label": "Walk out to the drum circle before dawn"}],
             accept=("Quietly, now, the sun's listening. You stand behind her, child, and she stands next to me."),
             done=("We sang it up, the way we've sung it every morning since before the city fell. She didn't know "
                   "the words, and it didn't matter. She sang in her own tongue, something about the light, and her "
                   "voice went up under ours and held there, and the sun came over the hills and answered both of "
                   "us. I've never seen a stranger cry at the dawn song before. Half the camp cried with her. I've "
                   "told her she's to come back every dawn she can, and that I'll tell her the names of the city's "
                   "dead, one morning at a time, for her candles."),
             line=("Don't say anything to me, querido, I can't talk. Nossa, I can't believe I can't talk. Just stand "
                   "with me."),
             topics={}),
    ],
)

# =====================================================================================================================
# MARCUS OKAFOR (Stormbringer 8, Durotar). Goal: to be listened to in time. His notes on the great storm; proof the
# orcs will accept, readings from a high crag and the word of the coast's oldest shaman; Razor Hill gets ready and the
# coast camps don't. Ending (profile): Razor Hill holds, the coast camps are lost, he pulls an orc boy out alive; the
# shaman keeps his notes; he learns to live with "some". Sad.
# =====================================================================================================================
RECRUITS["marcus_stormbringer"] = dict(
    level=8,
    ask=("Sorry, have you got a minute? Pressure's been dropping for nine days, and I've seen this pattern before, "
         "back home, the week before the worst storm of my career. It's coming at the coast in days, not weeks. "
         "Nobody's going to listen to a newcomer's numbers, so I need your help to make them."),
    after=("I was right early again, and this time it changed some things. Razor Hill stood, and little Garok's alive. I'm going "
           "to have to learn to live with some, I think. Ghanna's got my notes now, so the next one won't need "
           "a newcomer to see it coming."),
    people=[
        ("rq_seer_ghanna", "Seer Ghanna", "Durotar", "Scuttle Coast", None, "orc", "female", 7,
         "Nobody comes out here unless the sea's told them to, or they're lost. Which is it? Speak up, the gulls "
         "are louder than you."),
    ],
    fights={
        "rq_marcus_crag": dict(
            zone="Durotar", sub="Kolkar Crag", level=10, scales=True,
            waves=[["Kolkar Outrunner", "Kolkar Pack Runner"],
                   ["Kolkar Wrangler", "Kolkar Warrider"],
                   ["Kolkar Windchaser", "Kolkar Warrider", "Kolkar Outrunner"]],
            intro=("The highest point in Durotar is the top of Kolkar Crag, and the centaurs who hold it don't care "
                   "what the barometer says. Marcus sets his notebook on a rock, says sorry to them, and starts."),
            between=["Their wranglers come up the far side while Marcus is still writing, and he finishes the line "
                     "before he lets go of the pencil.",
                     "A windchaser rides in calling down a gust of its own, and Marcus, delighted, tells you that's "
                     "a really good reading."],
            won=("Marcus reads the wind on the top of the crag three times, writes the numbers down twice, and goes "
                 "a little pale. He says it's worse than he thought, and it's coming faster."),
            where="the top of Kolkar Crag"),
        "rq_marcus_scuttle": dict(
            zone="Durotar", sub="Scuttle Coast", level=10, scales=True,
            waves=[["Coastal Murloc", "Murloc Netcaster"],
                   ["Murloc Tidehunter", "Saltcrust Crab", "Coastal Murloc"],
                   ["Drowned Deckhand", "Murloc Oracle", "Murloc Tidehunter"]],
            intro=("The way to the old shaman's hut is along the tideline, and the murlocs that own the tideline come "
                   "up out of the surf, gurgling."),
            between=["The surf rolls in higher than it should for the hour, and Marcus notes it out loud between "
                     "spells, and the crabs come in with it.",
                     "Something drowned walks up out of the shallows with an oracle chanting behind it, and Marcus "
                     "says sorry, we're in a hurry, and calls down the lightning."],
            won=("The tideline's clear. At the end of it there's a hut of driftwood and whale bone, and an old orc "
                 "woman sitting in its doorway, watching the sky the same way Marcus does."),
            where="the tideline below the old shaman's hut"),
    },
    quests=[
        dict(id="rq_marcus_notes", title="Pressure's Dropping", giver="razorhill_elder_orc",
             turn_in="razorhill_elder_orc", zone="Razor Hill",
             desc=("Marcus forecast weather in Toronto for fifteen years, and he learned there to be ignored politely. "
                   "He'd write a warning, people would thank him, and then they'd do nothing until it was too late. "
                   "Here the storms answer him when he calls, and for the first time in his life he can do something "
                   "about the sky. For nine days the pressure's been dropping on the Durotar coast in a pattern he "
                   "saw once before, the week before the worst storm of his career. He thinks it'll hit the coast "
                   "road and Razor Hill in days. Grandmother Ulaka is the oldest orc in Razor Hill, and when she "
                   "talks the town listens. Marcus would like you to show her his notes, because he says he's very "
                   "bad at being believed."),
             objectives=[{"type": "dialogue", "topics": ["the_notes", "what_it_takes", "the_old_shaman"]}],
             accept=("The polite newcomer with the notebook. He's been standing at the edge of my yard all morning, "
                     "apologising to the clouds."),
             done=("Bring me the crag's numbers and Ghanna's word, then, and I'll put both in front of the whole hill "
                   "myself. I'll tell you something, though. I've seen three great storms on this coast in my life. "
                   "The sky the day before the last one looked like the sky this morning, and I'd forgotten that "
                   "until he made me look up. Go quickly, both of you."),
             line=("Sorry, could you show her? I'll only explain the isobars and she'll stop listening, everybody "
                   "does. Just tell her what's coming."),
             topics={
                 "the_notes": T(
                     "What do his notes say?",
                     "Pages of numbers, little drawings of the sky, arrows going round in circles. He says the "
                     "pressure's falling the way it falls before a great storm, and that it'll come off the sea "
                     "inside a week and hit the coast road first. He drew me the coast with the water over the road. "
                     "I don't read numbers, child, but I read faces, and his is frightened."),
                 "what_it_takes": T(
                     "What would make Razor Hill believe him?",
                     "There are two things. Our people believe what they can see from a height, so take his little instruments "
                     "to the top of Kolkar Crag, the highest point in Durotar, and get his numbers from there. And "
                     "they believe the sea's oldest shaman, if she'll speak. If those two agree with him, the hill "
                     "will move. If they don't, nothing will move it."),
                 "the_old_shaman": T(
                     "Who's the coast's oldest shaman?",
                     "Ghanna, who lives on the Scuttle Coast in a hut of driftwood, past the murlocs, because she says "
                     "people talk too much and the sea doesn't. She's read the weather off that water for sixty "
                     "years. She doesn't like visitors and she likes newcomers even less. If she says a storm's "
                     "coming, every orc on this coast will start nailing down their roofs."),
             }),
        dict(id="rq_marcus_crag", title="Readings from the Crag", giver="razorhill_elder_orc",
             turn_in="razorhill_elder_orc", zone="Durotar",
             desc=("Grandmother Ulaka says Razor Hill believes what it can see from a height. The highest point in "
                   "Durotar is the top of Kolkar Crag, and the Kolkar centaurs who hold it won't care that Marcus has "
                   "come to read the wind. He needs a full set of readings from the summit: wind, pressure and the "
                   "shape of the clouds over the sea. His handheld weather meter died in the first month, so he'll "
                   "read the wind with his own magic instead. Keep the centaurs off him while he works, and bring "
                   "the numbers back to Ulaka."),
             objectives=[{"type": "fight", "target": "rq_marcus_crag", "count": 1,
                          "label": "Take Marcus's readings from the top of Kolkar Crag"}],
             accept=("The crag, then. Mind the Kolkar, they ride fast and they don't like anybody higher than they "
                     "are."),
             done=("Worse than he thought and coming faster, you say. I can see it in him, he's stopped apologising. "
                   "That frightens me more than his numbers do. Now go and get Ghanna, quickly, because the hill "
                   "won't move on a newcomer's word and mine together, not all of it. It'll move on hers."),
             line=("Front's coming in from the south east, I can feel it on the back of my neck. Keep them busy for "
                   "four minutes, sorry, five."),
             topics={}),
        dict(id="rq_marcus_seer", title="The Oldest Shaman on the Coast", giver="razorhill_elder_orc",
             turn_in="rq_seer_ghanna", zone="Durotar",
             desc=("Seer Ghanna has read the weather off the Durotar coast for sixty years, from a driftwood hut on the "
                   "Scuttle Coast past the murlocs. She doesn't like visitors, and she likes newcomers less. If she "
                   "says a storm's coming, every orc on the coast will believe it. Marcus has his readings from the "
                   "crag in his notebook, and he's been rehearsing what he'll say to her all the way down the beach. "
                   "Get him through the murlocs to her door."),
             objectives=[{"type": "fight", "target": "rq_marcus_scuttle", "count": 1,
                          "label": "Get Marcus through to Seer Ghanna's hut"}],
             accept=("Tell Ghanna I sent you, and tell her I said she was right about the year of the red tide. She "
                     "likes that."),
             done=("Show me what you saw. No, not the numbers, I can't read your numbers. Show me with your hands, where the wind's "
                   "going. Yes, round, like that, the wrong way round. I've seen the sea do this twice before, the "
                   "water climbing higher on every tide when there's no moon to pull it. You're right, newcomer. "
                   "It's coming in three nights, and it's coming for the coast road. I'll go to Razor Hill myself."),
             line=("Sorry, sorry, I'm going to have to get a bit rude with these murlocs. The surf's too high for "
                   "this hour, and I'd like to tell her why."),
             topics={}),
        dict(id="rq_marcus_the_storm", title="Some", giver="rq_seer_ghanna", turn_in="rq_seer_ghanna",
             zone="Durotar",
             desc=("Ghanna walked into Razor Hill with Marcus beside her and told the whole hill a storm was coming. "
                   "Razor Hill nailed down its roofs, filled its cisterns and brought its herds in behind the walls. "
                   "The camps along the coast road didn't listen. They'd lived through storms before, they said, and "
                   "they weren't going to run from a newcomer's notebook. Three nights later the storm came off the "
                   "sea exactly when Marcus said it would. He spent the whole night in the water on the coast road. "
                   "It's morning now, and Ghanna has walked out to find him."),
             objectives=[{"type": "dialogue", "topics": ["the_night", "the_boy", "the_notes"]}],
             accept=("Sit by me, out of the wind, what's left of it. He's down there still, on the road, looking at "
                     "where the camps were."),
             done=("He gave me the notes, every page, and the little drawings of the sky with the arrows going round. "
                   "I asked if I could keep them, so the young ones learn the pattern before the next one comes, and "
                   "he put them in my hands and didn't say a word. He won't talk today, I think. Let him not talk. "
                   "Razor Hill stood because he was right early, and the coast road fell because nobody else "
                   "believed him in time. That's a heavy thing for a gentle man, and he's going to carry it whether "
                   "we tell him to or not."),
             line=("Sorry, I can't, not yet. Just give me a minute. I'll be all right in a minute."),
             topics={
                 "the_night": T(
                     "What happened in the night?",
                     "The sea came up over the coast road like it had somewhere to be. Razor Hill held, every roof, "
                     "every wall, every herd behind it, because it was ready. The camps on the road weren't ready. "
                     "Nine families, mostly gone by morning, and he'd named three of those camps by name on his "
                     "drawing. He knew exactly where the water would go, and it went there."),
                 "the_boy": T(
                     "Did he save anyone?",
                     "He went into the water at midnight and he didn't come out until dawn. He brought out an old "
                     "fisherman and two women, and then a boy, Garok, maybe seven, tangled in a net under the wreck of "
                     "a hut. The boy's alive and asleep at Razor Hill with half the town sitting round him. Your friend "
                     "carried him the whole way up the hill and wouldn't let anybody take him."),
                 "the_notes": T(
                     "What will you do with his notes?",
                     "Keep them, if he'll let me. I've read this sea sixty years with my eyes and my bones, and when I "
                     "die, my eyes and my bones go with me. His notes stay. The next time the pressure drops like that, "
                     "some young shaman will open them and know what's coming in time. I'd like his name on the front, "
                     "so they know who saw it first."),
             }),
    ],
)

# =====================================================================================================================
# DAN OKAFOR (Warrior 13, Orgrimmar). Goal: to find Jade, his sister, a paramedic who married a Dawson. Every list,
# Dawson and Okafor; a memory at Ratchet of a young English paramedic who left with a caravan; the trail to an abandoned
# camp in the Southern Barrens. Ending (profile): no answer; she's out there doing the job, and that'll have to do; a
# note at every hub under both names; he's got a crew now, the party. Still unknown.
# =====================================================================================================================
RECRUITS["dan_warrior"] = dict(
    level=13,
    ask=("Our Jade married a lad called Dawson, so she's a Dawson on the lists now. I've got to the D's about forty "
         "times on my own. I'd like to go through every list I can reach, properly, Dawson and Okafor both, and I'd "
         "like a hand with it, if you've got one spare."),
    after=("I've left notes at every hub I could reach, under both names, saying where I am. She's a paramedic, she's "
           "tough, she's out there doing the job somewhere. I've stopped trying to build the old crew back. I've got a "
           "crew, and you know who I mean. I still check the D's."),
    people=[],
    fights={
        "rq_dan_caravan_route": dict(
            zone="Southern Barrens", sub="Raptor Grounds", level=16, scales=True,
            waves=[["Sunscale Lashtail", "Sunscale Lashtail"],
                   ["Sunscale Stalker", "Sunscale Lashtail", "Sunscale Stalker"],
                   ["Sunscale Stalker", "Sunscale Stalker", "Sunscale Lashtail"]],
            intro=("The caravan's old route runs straight through the raptor grounds, which tells Dan everything about "
                   "who planned it. The raptors come out of the grass in a line."),
            between=["More of them come in low from the left, and Dan steps into them like he's stepping up to a "
                     "furnace door.",
                     "The stalkers come last, the big ones, and Dan says right then, and doesn't say anything else."],
            won=("The grass goes quiet. Dan finds an old wagon wheel in the dirt with a caravan's mark burned into it, "
                 "and stands looking at it for a while."),
            where="the old caravan route through the raptor grounds"),
    },
    quests=[
        dict(id="rq_dan_lists", title="Dawson and Okafor", giver="rq_lists_quince", turn_in="rq_lists_quince",
             zone="Undercity",
             desc=("Dan was a steelworker in Sheffield until the works shut, and then for four years he wasn't anything, "
                   "and it nearly finished him. His little sister Jade came round every Sunday and made him eat. She's "
                   "the reason he got through it, and he's never told her. She was working as a paramedic in Leeds, "
                   "and she'd married a lad called Craig Dawson the year before, so she'll be a Dawson on the lists. "
                   "Dan has got to the D's at the Orgrimmar hub about forty times. Clerk of Lists Bartholomew Quince "
                   "keeps every camp's list in the Undercity, and Dan wants to go through all of them, both names, "
                   "properly, with somebody else reading too."),
             objectives=[{"type": "dialogue", "topics": ["dawson", "okafor", "a_paramedic"]}],
             accept=("Another one for the D's. Sit, sir, and I'll bring the whole drawer, and we'll go slowly."),
             done=("There's a woman in Ratchet who keeps the books for three goblin captains, a Luisa Salazar, and her "
                   "books go back to the first year. If a paramedic worked those docks and left with a caravan, it'll "
                   "be in her ledgers. That's the best I can give you. Your friend's said thank you four times, very "
                   "quietly, and he's put the card in his boot."),
             line=("You read one drawer and I'll read the other. I'm not fast at reading, me, but I'm thorough."),
             topics={
                 "dawson": T(
                     "Is there a Jade Dawson on any list?",
                     "There are eleven Dawsons, sir, from that island of yours, and none of them is a Jade. There's a "
                     "Craig Dawson from Leeds on a card from the Bulwark, which made your friend sit down. He's a "
                     "soldier, and the card says he's looking for his wife too. So she isn't with her husband, "
                     "wherever she is. I'm sorry to be the one telling him."),
                 "okafor": T(
                     "What about Okafor?",
                     "There are two of those. A Marcus Okafor from Toronto, in Durotar, who forecasts the weather and is no relation, he's "
                     "asked me that twice himself. And your friend, Daniel, from Sheffield. No Jade Okafor anywhere. "
                     "If she's looking for him under his own name, she hasn't put a note on his card."),
                 "a_paramedic": T(
                     "Any mention of a paramedic from England?",
                     "Not on a list, no. But I do keep the caravan masters' gossip in the margins, because people "
                     "turn up in gossip long before they turn up on lists. There's a note from Ratchet, two years old. "
                     "A young Englishwoman, a medic of some kind, very good, worked the docks for a month and then "
                     "went south with a caravan. Nobody wrote down her name."),
             }),
        dict(id="rq_dan_ratchet", title="The Books at Ratchet", giver="rq_luisa_salazar", turn_in="rq_luisa_salazar",
             zone="Ratchet",
             desc=("Two years ago a young Englishwoman, a medic and a very good one, worked the Ratchet docks for a month "
                   "and then went south with a caravan. That's all Quince's margins said, and it's more than Dan has "
                   "had in three years. Luisa Salazar keeps the books for three goblin captains in Ratchet, and her "
                   "ledgers go back to the first year. Dan's standing on the dock looking at every face that goes "
                   "past, in case. Ask Luisa what her books say."),
             objectives=[{"type": "dialogue", "topics": ["the_medic", "the_caravan", "where_it_went"]}],
             accept=("Quince sent you? He sends me the lost ones, and I always look. Give me a minute with the old "
                     "ledgers."),
             done=("The caravan's route sheet has three stops on it, and the last one's a camp in the Southern Barrens "
                   "that the Thornwatch rangers will know, past the raptor grounds. That was two years ago, and I don't "
                   "know if it's still there. Tell your friend I'm sorry it isn't more. I know what it's like to look for a "
                   "name on every list there is. I'd like him to find his."),
             line=("Ask her careful, mate. If she says something, I'd like to hear it from you first, not over your "
                   "shoulder."),
             topics={
                 "the_medic": T(
                     "Do your books mention an English medic?",
                     "Here, in Captain Fizzwick's book, two years back. A medic hired for a month to patch up his dock "
                     "crew, paid in silver and a crate of bandages. He's written her down as the English one, no name, "
                     "because Fizzwick never writes names, only what people cost. Underneath he's written, best "
                     "money I ever spent, she set my arm and called me a soft lad."),
                 "the_caravan": T(
                     "Which caravan did she leave with?",
                     "The Dustroad caravan, a mixed lot of traders going south with a load of salt and lamp oil. They "
                     "needed a medic for the road, and they offered her twice what Fizzwick paid. She went with them "
                     "at the end of the month. I've got their route sheet here, because they owed one of my captains "
                     "money and he kept it as a promise."),
                 "where_it_went": T(
                     "Where did the caravan go?",
                     "South through the Barrens, through the raptor grounds, which is a stupid way to go, to a camp "
                     "where they meant to trade the salt. After that there's nothing. No more payments, no more "
                     "letters, nothing to any of my captains. That happens on the Barrens roads more than anybody "
                     "likes to say."),
             }),
        dict(id="rq_dan_caravan_route", title="The Dustroad Caravan", giver="rq_luisa_salazar",
             turn_in="sb_thornwatch", zone="Southern Barrens",
             desc=("The Dustroad caravan went south two years ago with a load of salt and lamp oil and an English "
                   "medic who called goblins soft lads. Its route ran straight through the raptor grounds in the "
                   "Southern Barrens, which Dan says tells him everything about whoever planned it. Follow the route "
                   "with him. Thornwatch Ranger Oggra keeps watch on the road south of Camp Taurajo, and she'll know "
                   "the camp at the end of it if anybody does. Dan hasn't said a word since Ratchet that wasn't about "
                   "the road."),
             objectives=[{"type": "fight", "target": "rq_dan_caravan_route", "count": 1,
                          "label": "Follow the caravan's old route through the raptor grounds"}],
             accept=("Mind the raptors, the both of you. Nobody sensible goes that way."),
             done=("The Dustroad lot? I remember them, they came through here two summers back and I told them not to "
                   "take the raptor road, and they took it. They were making for the old trading camp out past the "
                   "Field of Giants, where the kodo bones are. Nobody's camped there since that summer. I went out once "
                   "and found it empty, with the fires cold. I'm sorry, big man. I'll walk you out there if you want."),
             line=("If she came this way, she'd have been patching people up the whole road. Right then, let's see "
                   "where it goes."),
             topics={}),
        dict(id="rq_dan_empty_camp", title="Where the Trail Stops", giver="sb_thornwatch", turn_in="sb_thornwatch",
             zone="Southern Barrens",
             desc=("The Dustroad caravan was making for an old trading camp out past the Field of Giants, among the kodo "
                   "bones, and nobody's camped there since that summer. Oggra went out once and found the fires cold. "
                   "Dan wants to see it himself. He hasn't said much since Ratchet, and on the walk out he says even "
                   "less. Go with him to the empty camp."),
             objectives=[{"type": "explore", "target": "Southern Barrens", "sub": "Field of Giants", "radius": 5,
                          "count": 1, "label": "Walk out to the empty camp with Dan"}],
             accept=("Out past the bones, then. I'll come as far as the ridge, and then I'll leave you two be."),
             done=("He stood in the middle of it a long time, by the cold fire, with his hands in his pockets. There "
                   "was nothing there, no graves, no wreck, just a camp that somebody left. Then he said she's a "
                   "paramedic, she's tough, and she's out there somewhere doing the job, and that'll have to do. He "
                   "asked me for a scrap of paper and wrote a note to leave at every hub, under both names. He didn't "
                   "cry, not that I saw. He just said right then, and turned round and walked back to you lot."),
             line=("I'll just have a look round, if that's all right. On my own, for a minute."),
             topics={}),
    ],
)

# =====================================================================================================================
# SONDRE HAUGEN (Stormbringer 8, the Scarlet Crypt). Goal: to find his family from Bergen. A trader's word of a
# settlement of Norwegians on a cold coast; the storm caught in the open with a caravan, when he has to use everything
# without any distance; the settlement's book. Ending (profile): his parents and Ingrid are in the second part of the
# book; the past tense the next morning; he isn't afraid of the wind any more. Sad.
# =====================================================================================================================
RECRUITS["sondre_stormbringer"] = dict(
    level=8,
    ask=("A trader says there's a settlement of Norwegians on the Arathi coast, and that some of them are from "
         "Bergen. It's a long road, and a cold one, and I'm going. Would you come with me? I'd like somebody there "
         "who isn't afraid of what I can do."),
    after=("My parents were teachers, both of them. Ingrid was going to be a vet. I'm saying it the right way now, "
           "the way the book says it. And I held off a storm for a whole caravan, so I think I can probably manage "
           "a barn."),
    people=[
        ("rq_solveig_bratland", "Solveig Bratland", "Arathi East", "Saltspur Landing", None, "human", "female", 17,
         "Everybody from home who comes up this coast gets a bowl of fish soup and a seat by the stove. Then they "
         "ask me for the book, and I give them that too."),
    ],
    fights={
        "rq_sondre_open_moor": dict(
            zone="Arathi East", sub="The Southern Moor", level=40, scales=True,
            waves=[["Shorewrack Hound", "Shorewrack Hound"],
                   ["Storm Petrel Swarm", "Coastal Erne", "Shorewrack Hound"],
                   ["Barrow Shade", "Storm Petrel Swarm", "Shorewrack Hound"]],
            intro=("The storm comes off the sea all at once, with the caravan caught in the open on the moor, and "
                   "everything that lives out here comes with it. Sondre stops holding back."),
            between=["The wind goes sideways and the birds come down in it like thrown stones. Sondre's hands are "
                     "crackling, and he puts himself between the wagons and the sea.",
                     "Something rises out of the barrow mounds with the lightning, and Sondre throws everything he "
                     "has at it, close, closer than he's ever let himself."],
            won=("The storm blows itself out over the moor. Every wagon's standing and every driver's breathing, and "
                 "Sondre's sitting in the heather with his hands in his lap, laughing and shaking at the same time."),
            where="the open moor, in the storm"),
    },
    quests=[
        dict(id="rq_sondre_bergen", title="Some of Them Are from Bergen", giver="br_tf_hall_clerk",
             turn_in="br_tf_hall_clerk", zone="Brill",
             desc=("Sondre taught sailing on the Hardangerfjord for four summers and was studying marine biology in "
                   "Bergen when the worlds joined. He was twenty four. His parents and his sister Ingrid were in "
                   "Bergen that week, and he still talks about them in the present tense. His first year here wasn't "
                   "fine. There was a barn, and the storm in his hands got away from him, and nobody died, and he's "
                   "been afraid of his own power ever since. Now a caravan trader has left word at Brill's Town Hall "
                   "about a settlement of Norwegians on the Arathi coast, some of them from Bergen. Clerk Josiah Pell "
                   "took the message down, and Sondre would like to hear it read out properly."),
             objectives=[{"type": "dialogue", "topics": ["the_message", "the_settlement", "the_road"]}],
             accept=("The polite young man from the crypt, with the hands that hum. Sit, I've got your message here, "
                     "and I've read it to myself twice already."),
             done=("Take the copy, then, and take the road east with a caravan if you can find one, it's safer. The "
                   "Arathi moors are open country, and the weather comes off that sea without asking anybody's "
                   "permission. Your friend went very still when I said the word book. I've seen that stillness in "
                   "this hall a great many times."),
             line=("Would you ask him? I'd like to hear it from somebody else first, the whole thing, before I let "
                   "myself think about it."),
             topics={
                 "the_message": T(
                     "What does the trader's message say?",
                     "I wrote it down as he said it. A settlement of Northmen from the newcomers' world, on the Arathi "
                     "coast at Saltspur Landing, fishing and salting and doing well enough. Some from a city called "
                     "Bergen, he said, and a woman there called Solveig keeps a book of everybody from that city who "
                     "came through. He was going the other way, so he left the word here, for anyone it was meant for."),
                 "the_settlement": T(
                     "What's the settlement at Saltspur Landing like?",
                     "Cold, wet and stubborn, the trader said, like the people. They came through on a ferry together, "
                     "most of them, and they found a coast that reminded them of home and wouldn't leave it. They "
                     "built boats before they built houses. They take in anybody from their own country who finds "
                     "them, he said, and feed them fish soup until they can't move."),
                 "the_road": T(
                     "How far is the road?",
                     "A long way, east through Hillsbrad and over the Arathi highlands to the sea. It's open moor "
                     "most of the way, with nowhere to shelter when the weather turns, and it turns quickly out there. "
                     "The caravans run it in convoy for exactly that reason. I'd go with one, if I were you, and I'd "
                     "keep an eye on the sky."),
             }),
        dict(id="rq_sondre_storm", title="Without Any Distance", giver="br_tf_hall_clerk",
             turn_in="rq_solveig_bratland", zone="Arathi East",
             desc=("You've joined a salt caravan heading for the Arathi coast, four wagons and a dozen drivers, and "
                   "for three days the weather has held. Sondre has watched the sky the whole time. He says he can "
                   "feel it building over the sea, the way he used to feel a squall coming down the fjord, and he's "
                   "kept stepping away from the wagons when his hands start to crackle. On the open moor the storm "
                   "finally comes. There's nowhere to shelter, and the only thing between the caravan and the sea is "
                   "Sondre, with no distance at all. Stand with him, and get everybody through to Saltspur Landing."),
             objectives=[{"type": "fight", "target": "rq_sondre_open_moor", "count": 1,
                          "label": "Get the caravan through the storm on the moor"}],
             accept=("Keep to the convoy, and keep your hood up. The sea out there has opinions."),
             done=("You came through that? We watched it from the landing, the whole sky going white over the moor, "
                   "and we thought nobody on that road would be left. The drivers say a young man held the wind off "
                   "them with his bare hands, standing right in among the wagons. Come in, both of you, get by the "
                   "stove. There's fish soup, and there's always fish soup. When you've eaten, he'll want the book, "
                   "and I'll bring it."),
             line=("If I tell you to get down, get down, and don't wait to ask why. I'm going to be very close to "
                   "you, and I'm sorry."),
             topics={}),
        dict(id="rq_sondre_book", title="The Book at Saltspur Landing", giver="rq_solveig_bratland",
             turn_in="rq_solveig_bratland", zone="Arathi East",
             desc=("Solveig Bratland keeps a book in a wooden box by the stove at Saltspur Landing. In the front are "
                   "the names of everybody from Bergen who came through and is living, and in the back are the names "
                   "of everybody who came through and didn't make it. She writes in both parts in the same careful "
                   "hand. Sondre has eaten his soup and washed his bowl, which is what he does, and now he's sitting "
                   "very straight with the box on the table in front of him. Speak to Solveig."),
             objectives=[{"type": "dialogue", "topics": ["the_book", "haugen", "what_happened"]}],
             accept=("Let him sit with it as long as he likes. Nobody here will hurry him. We've all sat where he's "
                     "sitting."),
             done=("He read it, the whole page, and then he read it again with his finger under every word, the way "
                   "a careful person reads. He sat with it till the stove burned down, and I didn't put more wood on. "
                   "This morning he made the fire before anybody was up. He told me his mother taught geography and "
                   "his father taught music, and Ingrid wanted to be a vet. He said taught, and wanted, and then he "
                   "stopped and listened to himself say it. He'll be all right, I think, though it won't be soon."),
             line=("I'm going to read it now. Would you stay at the table? You don't have to say anything at all."),
             topics={
                 "the_book": T(
                     "Tell me about the book.",
                     "We started it the first winter, when people kept coming up the coast asking about their own. "
                     "Every name anybody brings me goes in, with where they landed and who saw them, if anybody did. "
                     "The living in the front, the dead in the back, the same ink for both. Three hundred and eleven "
                     "names. I'd give anything for the back part to be shorter."),
                 "haugen": T(
                     "Is there anyone called Haugen?",
                     "There are three. Knut Haugen and Marit Haugen, both teachers at the school in Fyllingsdalen, and "
                     "their daughter Ingrid, nineteen. They're in the back part of the book, all three of them, in my "
                     "hand. I'm so sorry. I'll tell him myself, if you'd like me to, or you can, but somebody should "
                     "tell him before he reads it."),
                 "what_happened": T(
                     "What happened to them?",
                     "They landed together, the three of them, which is more than most families got. They came down in "
                     "a bad place in the first week, in the ruins north of the Plaguelands, where the dead were still "
                     "walking then. A fisherman from Askoy saw them there and got away, and he told me. It was quick, "
                     "he said, and they were together. Tell him that part, it's true."),
             }),
    ],
)

# =====================================================================================================================
# SEBASTIAN CRUZ (Bloodmage 8, Western Tirisfal). Goal: to find his family. A camp of Argentines in Tanaris with a
# family from Buenos Aires running a grill; the long road, cooking for every camp on the way; strangers who've never
# heard of the Cruz family. Ending (profile): no answer; he cooks with the strangers anyway, and on the way home decides
# not to wait any longer to live; the grill in Brill, asado for twenty, an empty chair. Still unknown.
# =====================================================================================================================
RECRUITS["sebastian_bloodmage"] = dict(
    level=8,
    ask=("Che, Hiram says a caravan told him there's a camp of Argentines in Tanaris, with a family from Buenos Aires "
         "running a grill. A grill, my friend! It's somebody I know, I know it is. Come with me, and I'll feed you "
         "the whole way there."),
    after=("I'm opening the grill in Brill, the one I keep talking about. First Sunday, asado for twenty: you, the "
           "others, the Doyles, the three Forsaken who come every week. And then I'm going to sit down at my own table "
           "for the first time in my life. There'll be an empty chair, every Sunday, in case."),
    people=[
        ("rq_ruben_ojeda", "Ruben Ojeda", "Northern Tanaris", "The Caravan Road", None, "human", "male", 11,
         "Grill's lit from noon to midnight and nobody leaves hungry, that's the only rule. You look like a man who "
         "eats his meat bloody, sit there."),
    ],
    fights={
        "rq_seb_caravan_road": dict(
            zone="Northern Tanaris", sub="The Caravan Road", level=42, scales=True,
            waves=[["Bonefield Hyena", "Bonefield Hyena"],
                   ["Dunecrest Raptor", "Thornback Scorpid", "Bonefield Hyena"],
                   ["Dunecrest Raptor", "Dunecrest Raptor", "Thornback Scorpid"]],
            intro=("Sebastian's been cooking at every camp between here and the Needles, and the smell has followed "
                   "you onto the caravan road. So has everything in the desert that's hungry."),
            between=["Raptors come in over the dunes at a run, and Sebastian, cheerful, says they'll do nicely with a "
                     "bit of salt, before his hands go red.",
                     "The last of them come in from both sides at once, and Sebastian keeps one eye on them and one on "
                     "the smoke he can see on the horizon."],
            won=("The road goes quiet. Sebastian sniffs the air, turns toward the smoke on the horizon, and says that's "
                 "a real grill, my friend, that's a parrilla, and starts walking very fast."),
            where="the caravan road, near the smoke"),
    },
    quests=[
        dict(id="rq_seb_tanaris", title="A Grill in the Desert", giver="br_tf_farmer", turn_in="br_tf_farmer",
             zone="Brill",
             desc=("Sebastian ran a busy grill kitchen in Buenos Aires and every Saturday cooked asado for twenty, his "
                   "whole family, without ever once sitting down. He landed among the Forsaken in Western Tirisfal "
                   "with his grandmother Nelida's chimichurri recipe in his wallet, and the dead don't eat much, which "
                   "was the hardest thing he's ever had to accept. He hasn't found one of his twenty people on any "
                   "list, and he doesn't talk about it. He talks about food instead. Farmer Hiram Doyle grows grey "
                   "pumpkins that taste of nothing, and Sebastian's been trying to cook him something he can taste. "
                   "Yesterday Hiram mentioned something a caravan told him, and Sebastian dropped a whole tray."),
             objectives=[{"type": "dialogue", "topics": ["the_camp", "the_grill", "the_road"]}],
             accept=("Your friend dropped a tray of my pumpkins, you know. I don't mind, they don't taste of anything. "
                     "He's been pacing my field since."),
             done=("Go on, then, the both of you, and don't let him stop at every campfire on the way, though he will. "
                   "He made me a stew last week, out of these pumpkins, and I tasted it. I tasted it, for the first "
                   "time since I came back, and Clara cried into her apron. If those people in the desert are his, they're lucky, and if "
                   "they're not, they will be, once he's cooked for them."),
             line=("You ask him, my friend. I'll just stand here and try not to drop anything else. Dale, ask him "
                   "everything."),
             topics={
                 "the_camp": T(
                     "What did the caravan say about the camp?",
                     "A goblin caravan came up from the south selling salt, and the driver said there's a camp of "
                     "newcomers in the Tanaris desert, by the old caravan road, all from a country called Argentina. "
                     "Thirty of them or more, he said, loud as a fairground. He said they argue about football at night "
                     "and you can hear it from the dunes. Your friend's face did something I've never seen it do."),
                 "the_grill": T(
                     "Tell me about the grill.",
                     "There's a family among them from Buenos Aires who run a grill, out in the open, over a pit, with "
                     "meat on crosses round the fire. The driver said he'd never eaten anything like it and he's been "
                     "trying to get back there for a year. When I told your friend that, he said a name, a family name, "
                     "under his breath, and then he dropped the tray. He's not dropped a thing in all the months "
                     "I've known him, and I've watched him juggle hot coals for the children."),
                 "the_road": T(
                     "How far is it to Tanaris?",
                     "As far as you can go and still be on this side of the sea. South through the Barrens, down the "
                     "Needles, and out into the desert past the Shimmering Flats. There are camps the whole way, "
                     "goblins and tauren and newcomers. He'll want to cook at every one of them, I'd bet a field on it, "
                     "and I wouldn't try to stop him."),
             }),
        dict(id="rq_seb_caravan_road", title="He Cooks for Every Camp", giver="br_tf_farmer",
             turn_in="rq_ruben_ojeda", zone="Northern Tanaris",
             desc=("The road to Tanaris is long, and Sebastian has cooked at every camp along it, because he can't help "
                   "himself. He grilled for a goblin road crew in the Barrens, made soup for a tauren family in the "
                   "Needles and fed a whole salt caravan on the Shimmering Flats out of one pot. Now you're on the old "
                   "caravan road in Northern Tanaris, and there's smoke on the horizon that he swears is a proper "
                   "parrilla. The smell of his cooking has been following you for days, and so have the desert's "
                   "hungry things. Get him to the smoke."),
             objectives=[{"type": "fight", "target": "rq_seb_caravan_road", "count": 1,
                          "label": "Get Sebastian down the caravan road to the camp"}],
             accept=("Don't let him stop at every campfire. He will anyway. Bring me back the recipe, whatever it is."),
             done=("Who's this, then, with the red hands and the face like he's seen a ghost? From Buenos Aires? Sit, "
                   "sit, che, there's meat on the fire and wine that isn't really wine. We're the Ojedas, from "
                   "Mataderos, my wife and my kids and my wife's whole family, and we've run this grill since the "
                   "first week. Cruz, you said? Give me a minute, I'll get my wife, she knows everybody."),
             line=("That smoke, my friend, that's not a campfire, that's a parrilla. I'd know it with my eyes shut. "
                   "Dale, let's go."),
             topics={}),
        dict(id="rq_seb_strangers", title="An Empty Chair", giver="rq_ruben_ojeda", turn_in="rq_ruben_ojeda",
             zone="Northern Tanaris",
             desc=("The Ojedas are from Buenos Aires, from Mataderos, and they've run their grill in the Tanaris desert "
                   "since the first week of the Integration. There are thirty of them in the camp, loud and warm and "
                   "arguing about football. Sebastian is standing by their fire with his hands at his sides, waiting. "
                   "Ruben Ojeda has gone to fetch his wife, because she knows everybody, and he's come back with her "
                   "and a bundle of creased lists. Hear what they've got to say."),
             objectives=[{"type": "dialogue", "topics": ["the_cruz_family", "the_lists", "stay_the_night"]}],
             accept=("Sit down before you fall down, che. My wife's coming, and she never forgets a face or a name."),
             done=("We didn't know them, and I'm sorry for it. He took it standing up, and then he asked if he could use "
                   "the fire. We said yes, and he cooked for all thirty of us until the stars came out, and he made a "
                   "chimichurri from a little card in his wallet that made my mother in law cry. Then he sat down to "
                   "eat with us, and my wife says that was the strangest part, the way he sat like he'd never done it "
                   "before. He left at dawn. He said he was going home to open a grill and stop waiting."),
             line=("They're from home, my friend, they're from Mataderos, I used to buy chorizo there. Ask them for me, please. I "
                   "can't ask them, my mouth won't work."),
             topics={
                 "the_cruz_family": T(
                     "Do you know the Cruz family?",
                     "Cruz, from where? From the grill on Avenida Rivadavia, the big family, twenty of them? No, che, "
                     "I'm sorry, we never knew them. Buenos Aires is a big city, bigger than you'd think if you've "
                     "never been. My wife knows half of Mataderos and she's never heard the name either. I wish I could "
                     "tell him different."),
                 "the_lists": T(
                     "Have you seen any lists with the name Cruz?",
                     "We've got lists from three other camps of ours, Argentines all over this world, one in the Barrens, "
                     "one on the coast and one up north by the cold. We've read every name a hundred times looking for "
                     "our own. My wife's going through them again now, slowly, for Cruz. She's shaking her head, look. "
                     "None of them have his people on them."),
                 "stay_the_night": T(
                     "Can he stay the night?",
                     "Stay the night? He'll stay the week if he wants, there's always room at an Argentine fire, you "
                     "know that. Look at him, he's already looking at my grill like it owes him money. If he wants to "
                     "cook, let him cook. I've got a feeling he cooks better when he's sad than most people do when "
                     "they're happy."),
             }),
    ],
)

# =====================================================================================================================
# SOPHIA DIAS (Mage 11, the Undercity). Goal: to cross the mountains and find her parents. A Greek trader's list from a
# Thessaloniki settlement with her mother's name on it; the crossing; the settlement. Ending (profile): her mother is
# alive and can't speak for gladness; her father is alive and doesn't know her; on the last day he calls her by her
# mother's name; she comes back, and writes every week. Sad.
# =====================================================================================================================
RECRUITS["sophia_mage"] = dict(
    level=11,
    ask=("A Greek trader left a list at Quince's desk, from a settlement of people from Thessaloniki on the far side of "
         "the mountains. My mother's name is on it. I'd like to go, and I'd rather not cross the mountains on my own. "
         "Would you come?"),
    after=("On the last morning my father called me Eleni, which is my mother's name. I've decided to take it as the "
           "best he can give me, and I think it was. I write to her every week now. The grammar's at sixty pages, "
           "and I've stopped apologising for it."),
    people=[
        ("rq_eleni_dias", "Eleni Dias", "Southshore", 46, 70, "human", "female", 19,
         "Come in, come in, there's coffee on the stove and it's the real thing, the trader brings it. Sit, you look "
         "like somebody who's walked a long way."),
        ("rq_joao_dias", "Joao Dias", "Southshore", 48, 71, "human", "male", 20,
         "Good afternoon to you, and welcome. Are you here to see my wife? She's inside, I think. It's a lovely day for it, isn't it, "
         "the sun's very warm."),
    ],
    fights={
        "rq_sophia_crossing": dict(
            zone="Silverpine South", sub="Berard's Talon", level=14, scales=True,
            waves=[["Crag Stalker", "Crag Stalker"],
                   ["Talon Wraith", "Rotting Ghoul", "Crag Stalker"],
                   ["Talon Wraith", "Talon Wraith", "Crag Stalker"]],
            intro=("The pass over Berard's Talon is narrow and high, and the crag stalkers that hunt it come down the "
                   "rocks toward you. Sophia stops, takes a breath, and doesn't doubt herself this time."),
            between=["Something cold drifts out of the rocks above the pass, and Sophia murmurs the shape of the "
                     "spell under her breath before she casts it, the way she used to mouth a sentence before she "
                     "translated it.",
                     "The wraiths of the Talon come together at the top of the pass, and Sophia, very quietly, tells "
                     "them in three languages to get out of her way."],
            won=("The pass is clear, and from the top of it you can see the sea and the roofs of Southshore below. "
                 "Sophia touches the blue lanyard round her neck and starts down without a word."),
            where="the high pass over Berard's Talon"),
    },
    quests=[
        dict(id="rq_sophia_list", title="Her Mother's Name", giver="rq_lists_quince", turn_in="rq_lists_quince",
             zone="Undercity",
             desc=("Sophia was a conference interpreter in Brussels for fourteen years, the invisible voice in the "
                   "headset, and very good at it. Her father is Portuguese and her mother is Greek, from Thessaloniki, "
                   "and her father was diagnosed with dementia when she was thirty nine. Her mother looked after him, "
                   "and Sophia flew home every month. When the worlds joined, Greece and Belgium came down on different "
                   "sides of a mountain range, and she's worked out what that means more carefully than she's admitted "
                   "to anyone. Now a Greek trader has left a list at Clerk Quince's desk, from a settlement of people "
                   "from Thessaloniki on the far side of the mountains. Quince sent word that her mother's name is on it."),
             objectives=[{"type": "dialogue", "topics": ["the_list", "the_settlement", "her_father"]}],
             accept=("You must be the interpreter. Sit down, madam. I've got the list out already, and I've put a marker in it so "
                     "you don't have to look for long."),
             done=("Southshore, then, on the coast below the mountains, and the pass over Berard's Talon is the only "
                   "way across that doesn't take a month. She's written down every word I've said, in a notebook, in "
                   "two languages, which I find oddly touching. Go carefully, the two of you. That pass doesn't care how clever anybody "
                   "is."),
             line=("Would you ask him to read it out? I'll write it down. I write things down when I don't trust my "
                   "own ears, and I don't trust them today."),
             topics={
                 "the_list": T(
                     "What does the list say?",
                     "It's a list of everyone from the city of Thessaloniki in a settlement on the coast below "
                     "Southshore, copied out by a Greek trader who's been running coffee up from the south. Two hundred "
                     "and six names. One of them is Eleni Dias, born in Thessaloniki, aged sixty eight, living, with her "
                     "husband. I've read it four times to be sure, madam, and it's her."),
                 "the_settlement": T(
                     "Where is the settlement?",
                     "On the far side of the mountains from here, south of the Alterac peaks, on the coast just below "
                     "Southshore. They came through together, the trader says, a whole neighbourhood of them, and they "
                     "went to the sea because that's what people from Thessaloniki do. They grow tomatoes in a place "
                     "nobody thought would take them, and they argue about everything. The trader says the coffee's the best on this side of the sea, which is why he goes."),
                 "her_father": T(
                     "Does it say anything about her husband?",
                     "With her husband, it says, and nothing more, because the lists never say more. Living, the list "
                     "says, for both of them. She asked me if it says anything about how he is, and I told her the truth, "
                     "which is that it doesn't. She wrote that down as well. I don't think she knows she did."),
             }),
        dict(id="rq_sophia_crossing", title="The Crossing", giver="rq_eleni_dias", turn_in="rq_eleni_dias",
             zone="Silverpine South",
             desc=("Her parents are on the far side of the mountains, on the coast below Southshore, and the only way "
                   "across that doesn't take a month is the high pass over Berard's Talon. For two years Sophia was "
                   "competent and assumed she wasn't, and she's still frightened of how strong her magic is. She's "
                   "decided she's not going to be frightened on this road. Cross the pass with her, and get her down to "
                   "the coast. At the bottom there's a house with a coffee pot always on the stove."),
             objectives=[{"type": "fight", "target": "rq_sophia_crossing", "count": 1,
                          "label": "Cross the pass over Berard's Talon"}],
             accept=("Go carefully, madam. I'd like to hear how it ends, whichever way."),
             done=("Is that you, Sophia? Sophia mou, koukla mou, is it you? Come here, come here, let me look at you. I didn't think, "
                   "I didn't dare think. Three years I've read every list for your name and you weren't on any of them, "
                   "because you'd never put yourself on a list, would you, you'd think you were bothering somebody. "
                   "Your father's outside, in the sun. Go slowly with him, my love. Go very slowly."),
             line=("I'm not going to doubt myself on this road. If I start to, tell me, and I'll stop. I mean that."),
             topics={}),
        dict(id="rq_sophia_her_father", title="A Polite Visitor", giver="rq_eleni_dias", turn_in="rq_eleni_dias",
             zone="Southshore",
             desc=("Eleni Dias is thin and tired and so glad to see her daughter that she couldn't speak for a long time, "
                   "and then couldn't stop. Joao Dias is sitting on a chair outside the house in the sun, with a blanket "
                   "over his knees, watching the boats. He was polite to Sophia when she walked up. He was polite to "
                   "her the way he'd be polite to any visitor, and he asked her if she'd come to see his wife. Sophia "
                   "has decided to stay a week. Sit with Eleni while she does."),
             objectives=[{"type": "dialogue", "topics": ["joao", "the_week", "the_last_day"]}],
             accept=("Sit with me, would you? She's out there with him again. I can't watch, and I can't not watch."),
             done=("She's going back with you, she says, because her work's on your side of the mountains, and she's "
                   "right, it is. She's going to write to me every week, she says, and she will, she's always done "
                   "exactly what she says. On the last morning he looked at her a long time and called her Eleni. That's "
                   "my name. She said thank you, papa, and kissed his head. I think she knows it was the best he had to "
                   "give her. Bring her back to me, when you can."),
             line=("He's polite to me, like a waiter. I used to translate for people who were polite to me like that. "
                   "I'm going to sit with him anyway."),
             topics={
                 "joao": T(
                     "How is Joao?",
                     "He's well in his body, better than me, he eats and he walks to the harbour every morning. He's "
                     "lost the last thirty years, more or less. He knows me some days, and other days I'm a kind lady "
                     "who brings him coffee. He thinks Sophia's still a little girl at school in Lisbon. He talks about "
                     "her all the time, to anybody, how clever she is, how many languages. He told her about herself "
                     "this morning, for an hour, and she listened to all of it."),
                 "the_week": T(
                     "How has the week been?",
                     "She sits with him every morning in the sun and reads to him, Portuguese poems his mother liked, "
                     "and he says what lovely Portuguese you speak, where did you learn it. In the afternoons she helps "
                     "me in the garden and doesn't say anything, and in the evenings she writes in that notebook of "
                     "hers. Last night I heard her crying through the wall. In the morning she was up before me with "
                     "the coffee made."),
                 "the_last_day": T(
                     "What will she do when the week's over?",
                     "Go back over the mountains with you, because she has to, and because I've told her to. Her life's "
                     "over there now, her work, the grammar she's writing that she won't let me read. There's nothing "
                     "for her to do here but watch him not know her. I'd rather she lived. I'd rather she wrote to me "
                     "every week and lived."),
             }),
    ],
)

# =====================================================================================================================
# HANA TAMIHANA (Shaman 12, Western Hillsbrad). Goal: to find her whanau. The big lists at Astranaar, with no
# Tamihanas on any of them; the Ashenvale coast anyway; a ship wrecking on the reef in a storm, and Hana in the water.
# Ending (profile): she gets every one of them out; on the black rocks she says out loud that her family's somewhere and
# she won't find them standing still; she stays on that coast and teaches sailors to swim. Still unknown.
# =====================================================================================================================
RECRUITS["hana_shaman"] = dict(
    level=12,
    ask=("Mate, the big lists go up at Astranaar, from every camp anybody knows about, the Kiwi camps too. I've been "
         "putting it off. I'm done putting it off. Come with me, and then we'll go and look at the coast, because I "
         "always feel better near the sea."),
    after=("Nine sailors, and not one of them could swim, can you believe that? I'm teaching them now. I've written my "
           "own list, every name in my whanau, Mum and Dad and the boys and Uncle Rawiri, so I'll know them when they "
           "turn up. They're out there somewhere, and I'm just not going to find out where by standing still."),
    people=[],
    fights={
        "rq_hana_wreck": dict(
            zone="Ashenvale West", sub="Zoram Coast", level=24, scales=True,
            waves=[["Tide-Wrecker Crab", "Murloc Spearfisher"],
                   ["Naga Coastguard", "Murloc Spearfisher", "Tide-Wrecker Crab"],
                   ["Naga Tidecaller", "Naga Coastguard", "Tide-Wrecker Crab"]],
            intro=("The ship's breaking up on the reef in the storm, with sailors in the water. Hana flips her cap "
                   "backwards, says hold the beach, mate, and goes straight in. The shore crawls with things come to "
                   "pick the wreck."),
            between=["Hana's dragging the first two in through the surf, one under each arm, and the naga come up "
                     "the beach to take them off her.",
                     "A tidecaller stands up in the shallows calling the waves higher, and Hana's already back out "
                     "past the break, going for the last of them."],
            won=("The beach is yours. Hana walks out of the surf with the last sailor over her shoulder, counts every "
                 "one of them twice, and sits down very suddenly on the black rocks."),
            where="the Zoram coast, where the ship's on the reef"),
    },
    quests=[
        dict(id="rq_hana_lists", title="No Tamihanas", giver="as_tf_hall_scribe", turn_in="as_tf_hall_scribe",
             zone="Astranaar",
             desc=("Hana was a surf lifeguard at Port Waikato for fourteen summers, in a red and yellow cap that the sun "
                   "has faded nearly pink. Her parents, her little brothers and her uncle Rawiri were all at the beach "
                   "for her birthday the morning the worlds joined, and she was on patrol a hundred metres down the "
                   "sand. She hasn't seen any of them since. She's been putting off the big lists at Astranaar for "
                   "three years, because while she doesn't look, everybody's still on the beach. Scribe Ilthara keeps "
                   "the Sentinels' records and every newcomer list that comes into Ashenvale. Hana's asked you to stand "
                   "next to her and do the asking."),
             objectives=[{"type": "dialogue", "topics": ["the_lists", "tamihana", "new_zealand"]}],
             accept=("The young shaman with the faded cap. Sit, both of you. The newcomer lists are in the long cabinet, "
                     "and I know them better than I'd like."),
             done=("I'm so sorry, there was nothing. I read every one twice, and she read them a third time over my shoulder. She's gone out "
                   "to stand by the lake, and she's looking at the water the way she always does, counting. She said "
                   "she's going on to the coast anyway, to look at the sea, because it's what she does when she can't "
                   "do anything else. There's a storm coming in off the ocean tonight. You'd better go with her."),
             line=("You read them, mate. I'll stand here. If you find a Tamihana, any Tamihana, just say it out loud, "
                   "alright?"),
             topics={
                 "the_lists": T(
                     "Which lists do you keep here?",
                     "Every list of newcomers anybody's ever carried into Ashenvale, and copies of a great many more. "
                     "They come from the hubs, from the camps, from caravans and ships. I file them by the land they "
                     "came from, because that's how newcomers look for each other. There are more than nine hundred "
                     "lists in that cabinet. I wish there were fewer people who needed them."),
                 "tamihana": T(
                     "Is there anyone called Tamihana?",
                     "There isn't, I'm afraid. I've read every list from every camp of people from her islands that anybody knows about, "
                     "eleven camps, and there isn't a single Tamihana on any of them. Not her mother, not her father, "
                     "not her brothers, not her uncle. Not even somebody with the same name who isn't hers. I'm sorry, "
                     "truly. That's a hard thing to tell someone."),
                 "new_zealand": T(
                     "How many people from New Zealand came through?",
                     "Eleven camps that we know of, mostly on the coasts, because she says her people go to the sea the "
                     "way some go to temples. A few thousand names in all. There'll be camps nobody's found yet. The "
                     "lists only ever know about the people who walked somewhere with a pen. She wrote down the camps "
                     "she hasn't heard of yet, so she can look for them."),
             }),
        dict(id="rq_hana_wreck", title="Between the Flags", giver="as_tf_hall_scribe",
             turn_in="astranaar_sentinel_liaison", zone="Ashenvale West",
             desc=("Hana went on to the Zoram coast anyway, because she always feels better near the sea, and the storm "
                   "came in off the ocean the way Scribe Ilthara said it would. There's a ship breaking up on the reef, "
                   "a goblin trader with its sails in rags, and there are sailors in the water. Nobody on that ship can "
                   "swim. Hana's already got her cap on backwards and her boots off. Hold the beach while she goes in "
                   "for the crew, because everything on that coast that feeds on wrecks is coming down to the water. "
                   "Afterwards, the Sentinels will want to know what happened."),
             objectives=[{"type": "fight", "target": "rq_hana_wreck", "count": 1,
                          "label": "Hold the beach while Hana goes in for the crew"}],
             accept=("The coast in a storm. Keep away from the water, both of you. She won't, will she?"),
             done=("Nine goblin sailors carried up off the Zoram coast this morning, every one alive, and the Sentinels "
                   "on the bluffs watched the whole thing. They say the newcomer girl went into the surf eleven times. "
                   "They say she shouted at the sailors to stop struggling, the same way, every time, short and loud, "
                   "and that they did what she said. Our scouts have pulled people off that reef before. They've never "
                   "pulled off everyone. Go and sit with her."),
             line=("Stay out of the water, mate, I mean it. If anybody else goes in, I've got one more to pull out. "
                   "Hold the beach and keep the crabs off them."),
             topics={}),
        dict(id="rq_hana_black_rocks", title="Somewhere", giver="astranaar_sentinel_liaison",
             turn_in="astranaar_sentinel_liaison", zone="Astranaar",
             desc=("Every sailor came off the reef alive, and Hana carried most of them. Afterwards she sat down on the "
                   "black rocks above the tideline with a blanket round her shoulders, and she hasn't moved much since. "
                   "The goblins brought her a mug of something hot, and she's holding it without drinking it. Sentinel "
                   "Shalasyr came down from the bluffs with the morning patrol, and she's been watching Hana the way the "
                   "Sentinels watch anybody they've decided to keep. Talk to the Sentinel about what happens now."),
             objectives=[{"type": "dialogue", "topics": ["the_sailors", "hana", "the_coast"]}],
             accept=("She's still on the rocks. I've told my scouts to leave her be. She's earned the rocks."),
             done=("She came up from the rocks about midday and said, out loud, to nobody, that her family's somewhere, "
                   "and that she's not going to find out where by standing still. Then she asked me if the Sentinels "
                   "wanted somebody to teach the coast patrol to swim, and I said yes before she'd finished asking. "
                   "She's keeping her own list now, every name of her family, so she'll know them when they turn up. "
                   "She'll check the big lists every season. I think she'll be checking them for a long time."),
             line=("I'm alright, mate. I'm just sitting here. Give me a bit, and then I'll get up, I promise."),
             topics={
                 "the_sailors": T(
                     "How are the sailors?",
                     "Cold, bruised, swallowed half the sea between them, and alive, all nine. The captain's a goblin who "
                     "hasn't stopped talking since they put him down, and every second word is about the girl. He's "
                     "offered her a share of his next cargo, his ship when it's fixed and his first child, in that order. "
                     "She told him to learn to swim."),
                 "hana": T(
                     "How's Hana holding up?",
                     "Tired in the arms, the way you'd expect, and quieter than I've ever seen her. She went to the lists "
                     "yesterday and found nothing, and then she went into the sea eleven times for strangers. I think "
                     "she's working something out on those rocks. I've seen recruits do it after their first real "
                     "battle, sitting very still while the world rearranges itself."),
                 "the_coast": T(
                     "Will she stay on this coast?",
                     "I hope so. Every season the reefs off Zoram take a ship or two, and our scouts are good on the "
                     "bluffs and useless in the water. She knows the sea like a druid knows a grove. If she wants a place "
                     "on this coast, she can have one, and I'll argue with anybody who says otherwise. I think she does "
                     "want one, though she hasn't said it yet."),
             }),
    ],
)

# =====================================================================================================================
# ROSA DELGADO (Hunter 14, Central Barrens). Goal (profile): to stop being outclassed, to stop tracking and start
# anticipating. The caravan masters' bounty on the hyena matriarch who knows what a caravan is; outthought twice; the
# third time she gets ahead of it. Ending (profile): she doesn't shoot, because hunger isn't personal; she drives the
# pack off the road for good; the caravan masters are furious about the bounty; she walks into the sea at Ratchet for
# the first time in her life, laughing. Happy.
# =====================================================================================================================
RECRUITS["rosa_hunter"] = dict(
    level=14,
    ask=("Dogan's put a bounty on the hyena matriarch who's been taking the Crossroads caravans. She's beaten me "
         "twice, joder, twice. I'm going after her again, and this time I'm going to think like her. Come with me, "
         "pole pole, and keep quiet."),
    after=("I've seen the sea now, you were there, and I'm still not over it. Eight years guiding in Tanzania and I "
           "never once went to the coast. I'm owed one more thing, I've decided. The far side of the mountain, "
           "someday."),
    people=[],
    fights={
        "rq_rosa_matriarch": dict(
            zone="Central Barrens", sub="Kodo Graveyard", level=16, scales=True,
            waves=[["Barrens Hyena", "Barrens Hyena"],
                   ["Barrens Hyena", "Boneyard Vulture", "Barrens Hyena"],
                   ["Barrens Hyena", "Barrens Hyena", "Barrens Hyena"]],
            intro=("Rosa reached the graveyard four seconds before the pack did, for once, and she's waiting where they "
                   "planned to be. The first of them come round the kodo bones and find her already there."),
            between=["The flankers come in from downwind exactly where Rosa said they would, and she's already turned "
                     "to meet them before they're out of the grass.",
                     "The pack's last trick is the one that beat her twice, the rush from both sides at once, and this "
                     "time she's standing in the one place it doesn't work."],
            won=("The matriarch's in Rosa's sights, scarred and lean and standing on a kodo skull. Rosa lowers her bow, "
                 "lights the grass between the pack and the road, and shouts until the whole pack runs south and keeps "
                 "running."),
            where="the Kodo Graveyard, ahead of the pack"),
    },
    quests=[
        dict(id="rq_rosa_bounty", title="She Knows What a Caravan Is", giver="cb_caravan_master",
             turn_in="cb_caravan_master", zone="Central Barrens",
             desc=("Rosa guided safaris in the Tanzanian bush for eight years, and she learned there that a predator "
                   "isn't cruel and hunger isn't personal. Here the animals think, and her first year was the worst of "
                   "her life, because she was outclassed by quilboar, of all things. She's better now, mostly. But a "
                   "hyena matriarch has been taking caravans on the Crossroads road all season, and she's made a fool "
                   "of Rosa twice. Caravan-Master Dogan Ironcart has put a bounty on her head, and Rosa's going back "
                   "for her. She'd like you to hear what Dogan knows, because she says she's too angry to listen "
                   "properly."),
             objectives=[{"type": "dialogue", "topics": ["the_matriarch", "the_bounty", "the_two_times"]}],
             accept=("The tracker again? Twice she's gone out, and twice that hyena's walked rings round her. Come to "
                     "collect, or come to be embarrassed?"),
             done=("Bring me her ears and the bounty's yours, that's the deal, and I've got four caravan masters who'll "
                   "add to it. The pack beds down near the Kodo Graveyard, my outriders say. Your tracker's sitting on "
                   "my water barrel with her eyes shut, not moving at all. I asked her what she was doing and she said "
                   "she was being a hyena. I'll never understand newcomers."),
             line=("Ask him how she hit the last three caravans, exactly, in order, with every detail he's got. I'm going to sit "
                   "over here and not shout at anybody."),
             topics={
                 "the_matriarch": T(
                     "Tell me about the matriarch.",
                     "Big female, scarred across the face, leads a pack of a dozen. She hits caravans on the Crossroads "
                     "road and nowhere else, and only the ones with meat in them. She knows what a caravan is, that's "
                     "the problem. She knows the drivers, the guards and which wagon the food rides in. My outriders "
                     "swear she can count."),
                 "the_bounty": T(
                     "What's the bounty?",
                     "Fifty gold for her ears, from me, and another twenty each from four caravan masters who are sick "
                     "of losing salt pork. A hundred and thirty gold, which is more than I've paid for any beast in "
                     "this Barrens. And I'll pay it gladly, because she's costing me twice that every month in meat "
                     "and nerves. I've got drivers who won't take the Crossroads road at all any more."),
                 "the_two_times": T(
                     "What happened the two times Rosa went after her?",
                     "First time, your tracker followed her trail for two days and the trail led her in a circle back "
                     "to my water barrel, while the pack took a caravan on the far side of the road. Second time she set "
                     "an ambush, and the pack came at the ambush from behind. She's good, your tracker. But that hyena's "
                     "always four seconds ahead of her, and four seconds is the whole game out here."),
             }),
        dict(id="rq_rosa_matriarch", title="Four Seconds Ahead", giver="cb_caravan_master",
             turn_in="cb_caravan_master", zone="Central Barrens",
             desc=("Twice Rosa tracked the matriarch, and twice the matriarch led her in a circle or came at her from "
                   "behind. This time she's not tracking. She's sat on Dogan's water barrel for an hour with her eyes "
                   "shut, working out where a clever, hungry hyena would want to be tomorrow, and then she's going to be "
                   "there first. The pack beds down near the Kodo Graveyard. Go with her, keep very quiet, and be ready "
                   "when the pack finds out it's been outthought."),
             objectives=[{"type": "fight", "target": "rq_rosa_matriarch", "count": 1,
                          "label": "Get ahead of the matriarch's pack"}],
             accept=("Her ears, mind. Not a story about her ears."),
             done=("You let her go? You had her, and you let her go? A hundred and thirty gold, and you set fire to the "
                   "grass instead! My outriders say the whole pack ran south past the Field of Giants and hasn't come "
                   "back, and the road's been clean for six days, and that's the only reason I'm not throwing you out. "
                   "Four caravan masters want their bounty money back. Your tracker says hunger isn't personal. I said "
                   "neither is a bounty, and she laughed at me."),
             line=("Pole pole, both of you. Don't talk, don't rustle, don't think too loud. She'll hear you thinking."),
             topics={}),
        dict(id="rq_rosa_the_sea", title="The First Time", giver="cb_caravan_master", turn_in="rt_tf_az_sailor",
             zone="Ratchet",
             desc=("The road's clean, the pack's gone south, and four caravan masters are furious with Rosa for not "
                   "collecting the bounty. She doesn't care in the slightest. She grew up in Madrid, spent eight years "
                   "in the Tanzanian bush and three years in the Barrens, and she's never once seen the sea, not "
                   "properly, not up close. She's walking to Ratchet, which is the nearest bit of coast, and she says "
                   "she's going to take her boots off. Walk down to the water with her."),
             objectives=[{"type": "explore", "target": "Ratchet", "near_npc": "rt_tf_az_sailor", "radius": 6,
                          "count": 1, "label": "Walk down to the water at Ratchet with Rosa"}],
             accept=("Go and look at your sea, then. And tell her the next time a beast needs killing, I'm calling "
                     "somebody else."),
             done=("Is that your friend, the one in the water up to her knees with her boots in her hand? She walked "
                   "straight down the beach past my boat, dropped her pack, and just kept going in. Then she started "
                   "laughing, and she hasn't stopped. A sailor asked her if she was all right, and she told him she'd "
                   "been owed this for thirty eight years. I've been at sea since I was twelve, and I'd forgotten what "
                   "it looks like the first time. Thanks for reminding me."),
             line=("I'm going in, and I don't care how cold it is. Hold my binoculars, and don't you dare laugh at "
                   "me. Fine, laugh, I'm laughing too."),
             topics={}),
    ],
)

# =====================================================================================================================
# PAVLO HRYN (Knight of Xoroth 14, Silverpine North). Goal: to find his son. A Pale Flame scout's word of a young
# Ukrainian engineer rising fast in the Scarlet Crusade; the road to the Crusade's lines under truce; Andriy. Ending
# (profile): Andriy believes all of it; two hours of everything Pavlo knows about how ordinary people end up doing
# terrible things; a hug, I love you, and he goes back inside; the next day Pavlo asks the two children who stopped
# coming why, and teaches the six of them harder than ever. Sad.
# =====================================================================================================================
RECRUITS["pavlo_knight"] = dict(
    level=14,
    ask=("A Pale Flame scout's report says there's a young Ukrainian in the Scarlet Crusade, an engineer, rising "
         "fast. Andriy studied engineering in Krakow. I'd like to go and see him under a truce flag, and I'd like "
         "somebody with me who'll stop me if I try to carry him home."),
    after=("I went to the two children who stopped coming and asked them why. One was frightened of the road, and one "
           "thought history was for people who'd won. We talked about it for an hour. All six were there this morning, "
           "and I taught them harder than I've ever taught anybody."),
    people=[
        ("rq_andriy_hryn", "Brother Andriy Hryn", "Western Tirisfal", "Crusader Outpost", None, "human", "male", 22,
         "I'm under truce, so I'll speak with you. Say what you've come to say, and say it plainly, please."),
    ],
    fights={
        "rq_pavlo_truce_road": dict(
            zone="Western Tirisfal", sub="Nightmare Vale", level=16, scales=True,
            waves=[["Bleak Worg", "Bleak Worg"],
                   ["Scarlet Convert", "Scarlet Convert", "Bleak Worg"],
                   ["Scarlet Convert", "Young Nightcrawler", "Scarlet Convert"]],
            intro=("Pavlo carries the white truce flag on his shield, and the worgs in the vale don't care what it "
                   "means. He sets his feet and asks you how long you need him to hold."),
            between=["A handful of the Crusade's newest converts see the flag and charge it anyway, shouting about "
                     "the dead. Pavlo, quietly, calls them very young.",
                     "The last of the converts come at him together, and Pavlo takes every blow on the shield with "
                     "the flag on it, and doesn't hit back harder than he has to."],
            won=("The vale's quiet. Pavlo straightens the truce flag on his shield, wipes the mud off it with his "
                 "sleeve, and walks on toward the outpost very slowly."),
            where="the road through Nightmare Vale, under the truce flag"),
    },
    quests=[
        dict(id="rq_pavlo_report", title="An Engineer, Rising Fast", giver="sep_tf_keep_scribe",
             turn_in="sep_tf_keep_scribe", zone="Sepulcher",
             desc=("Pavlo taught history to fourteen year olds in Lviv for sixteen years, the same four wars every "
                   "spring, and he knows how ordinary people end up doing terrible things. His wife Oksana died when "
                   "their son Andriy was fifteen, and Pavlo raised the boy alone. They argued about history at dinner "
                   "every night. Andriy was studying engineering in Krakow when the worlds joined, and Pavlo has looked "
                   "for him on every list since. Now a Pale Flame scout's report has come through the Sepulcher, and "
                   "Scribe Hester Vale has read it twice. Pavlo would like you to hear it with him, because he says his "
                   "hands won't hold the paper still."),
             objectives=[{"type": "dialogue", "topics": ["the_report", "the_crusade", "a_truce"]}],
             accept=("The big gentle one who holds the south road. Sit down, sir, before I read this to you. I'd rather "
                     "you were sitting for it."),
             done=("I'll write you a truce letter under the Commander's seal, for whatever a Forsaken seal is worth to "
                   "those people. They've honoured truces before for prisoner exchanges, mostly, though not always. He's been "
                   "sitting with his tea flask in both hands this whole time, and he hasn't drunk from it once. I've "
                   "seen the living do that when they're very frightened, and trying not to be."),
             line=("Would you ask her to read it from the beginning? I'd like to hear all of it in order, the way you'd "
                   "read a primary source."),
             topics={
                 "the_report": T(
                     "What does the scout's report say?",
                     "It's a Pale Flame scout's report from the Tirisfal border. She says the Scarlet Crusade has a new "
                     "engineer at its outpost in Western Tirisfal, a young man from your world, from a country called "
                     "Ukraine. He's built them a gate that holds and a well that doesn't foul. She says he's rising fast "
                     "and that the brothers call him Andriy. She wrote the name down twice, to be sure."),
                 "the_crusade": T(
                     "What's the Scarlet Crusade like now?",
                     "They believe every one of us should be burned, and they mean it kindly, which is the worst of it. "
                     "They take in the lost and frightened and give them a reason and an enemy. Newcomers have joined "
                     "them, more than you'd think. They're very good at finding people who've lost everything and "
                     "telling them it was somebody's fault."),
                 "a_truce": T(
                     "Can we meet him under a truce?",
                     "The Crusade has met the Sepulcher under a white flag before, three times, for prisoners. They keep "
                     "their word when they give it, I'll say that for them, though their converts don't always know the "
                     "rules yet. If you carry a flag openly and ask for him by name at the outpost, they'll most likely "
                     "let him come out and talk. I wouldn't promise more than that."),
             }),
        dict(id="rq_pavlo_truce_road", title="Under a White Flag", giver="sep_tf_keep_scribe",
             turn_in="rq_andriy_hryn", zone="Western Tirisfal",
             desc=("Pavlo has the Sepulcher's truce letter in his jacket and a white flag tied across his shield. The "
                   "road to the Crusade's outpost in Western Tirisfal runs through Nightmare Vale, where the worgs hunt "
                   "and where the Crusade's newest converts haven't always learned what a white flag means. Pavlo won't "
                   "put the flag down, and he won't hit anybody harder than he has to while it's on his shield. Get him "
                   "through the vale to the outpost, and ask for Andriy by name. Pavlo's been quiet the whole way from the Sepulcher, and he's carrying the flag very carefully."),
             objectives=[{"type": "fight", "target": "rq_pavlo_truce_road", "count": 1,
                          "label": "Get Pavlo through Nightmare Vale under the truce flag"}],
             accept=("Carry it openly, and ask for him by name. And come back, sir. The children would miss you."),
             done=("Is that you, Papa, is it really you? I thought you were dead, I was certain, the brothers said the dead walk in "
                   "Silverpine and I prayed for you every night. Look at you, you're huge, you're carrying a shield. "
                   "Under truce, yes, of course, I'll sit with you as long as they allow. There's so much I want to tell "
                   "you, Papa. The Crusade saved my life."),
             line=("If anything comes at us, I'll hold it. That's all I'm good for these days, so let me be good at "
                   "it."),
             topics={}),
        dict(id="rq_pavlo_andriy", title="How Ordinary People", giver="rq_andriy_hryn", turn_in="rq_andriy_hryn",
             zone="Western Tirisfal",
             desc=("Andriy Hryn is twenty six now, in Scarlet tabard and engineer's apron, with his mother's eyes and his "
                   "father's broken way of laughing. He's alive, and he's well, and he's so glad to see his father that "
                   "he can't sit still. The brothers at the outpost gate have given them two hours under the white "
                   "flag. Pavlo has sat down on a log across from his son, the way he used to sit across a dinner table "
                   "from him, and he's put his tea flask down between them. Speak to Andriy."),
             objectives=[{"type": "dialogue", "topics": ["what_happened", "why_the_crusade", "come_home"]}],
             accept=("Sit with us, please, you're his friend. He's going to argue with me, I can tell, he's got his "
                     "history face on."),
             done=("Two hours, and he used everything, every war he ever taught me, every speech, every list of names. "
                   "He told me how the good men in the books always believed they were the good men. I listened to "
                   "every word, I promise you I did, he's my father. But he's wrong about this. I hugged him, and I told "
                   "him I love him, and I do. Then I went back inside, because the bell was ringing. Look after him. He "
                   "walks like an old man now, and he never used to."),
             line=("I'm going to try, and I'm going to use everything I know. If I fail, it won't be for not trying "
                   "hard enough. Stay close to me while I do it."),
             topics={
                 "what_happened": T(
                     "What happened to you after the Integration?",
                     "I landed in Tirisfal in the middle of the dead, Papa's friend, the walking dead, and they came for "
                     "me and I ran. For a week I hid in a ditch eating roots, and the dead walked past every night. Then "
                     "the brothers found me. They fed me and washed me and gave me a bed and a reason to get up. They "
                     "never once asked what I was before. They just asked if I could help."),
                 "why_the_crusade": T(
                     "Why did you join the Crusade?",
                     "Because they were right about what I saw in that ditch, and because they gave me a reason to live "
                     "when everything else was gone. Mama's dead, Papa was dead, Krakow was gone, everything I'd studied "
                     "for was gone. The Crusade said the dead were the enemy and the living were worth saving. I believe "
                     "that. I build their walls, and the walls keep people alive."),
                 "come_home": T(
                     "Will you come home with your father?",
                     "He's asking me that, isn't he, with everything he's got. I love him, I love him more than anybody "
                     "alive, but I can't go and live among the dead. He holds the road at a Forsaken fortress, he says, "
                     "and teaches their children. I don't understand how he can. I'm not going to leave the only people "
                     "who saved me, not even for him."),
             }),
    ],
)

# =====================================================================================================================
# HARUTO NAKAMURA (Runemaster 15, Silverpine South). Goal: to finish the reference before the stones fade. The shake in
# his right hand he hasn't told his students about; the last and oldest stones, close to the keep; the stroke that goes
# wrong. Ending (profile): Edrin cuts the last rune; Haruto praises him, for the first time, and lets someone see him
# cry; he gives the reference to his students to finish; that night he tells you about Kenji. Sad.
# =====================================================================================================================
RECRUITS["haruto_runemaster"] = dict(
    level=15,
    ask=("My right hand has started to shake. Only a little, and only when I'm tired. I haven't told my students. The "
         "oldest stones are near the keep, and they must be copied before they fade. Will you take me there?"),
    after=("His name was Kenji Mori. He was a potter in Kyoto, and for twenty years I took the train to his workshop "
           "every month and never once said aloud what he was to me. I'm saying it now, to you, because I've decided "
           "not to waste any more time. That was careless of me, for twenty years."),
    people=[
        ("rq_edrin", "Edrin Corve", "Silverpine South", 79, 56, "forsaken", "male", 5,
         "Master Nakamura says I hold the chisel like a spoon, and he's right about it. I'm practising on the fence posts, so "
         "please don't lean on them."),
    ],
    fights={
        "rq_haruto_oldest_stones": dict(
            zone="Silverpine South", sub="Pyrewood Village", level=18, scales=True,
            waves=[["Feral Worgen", "Worgen Ambusher"],
                   ["Pyrewood Cultist", "Feral Worgen", "Pyrewood Cultist"],
                   ["Worgen Ambusher", "Worgen Ambusher", "Pyrewood Cultist"]],
            intro=("The last stones stand at the edge of burned Pyrewood, in the keep's shadow, their runes nearly worn "
                   "away. Haruto kneels with his brush roll open and doesn't look up when the worgen come."),
            between=["The cultists of Pyrewood come out of the ash to see who's touching their stones, and Haruto grinds "
                     "his ink without hurrying.",
                     "The ambushers come last, out of the trees on both sides, and behind you Haruto lays his first "
                     "stroke with a perfectly steady hand."],
            won=("The ruins are quiet. Haruto has copied every stone but the last. He lifts the chisel to cut the final "
                 "rune himself, and his hand shakes, and the stroke goes wrong."),
            where="the oldest stones, at the edge of Pyrewood"),
    },
    quests=[
        dict(id="rq_haruto_hand", title="Only When I'm Tired", giver="sp_pyre_cipher_clerk",
             turn_in="sp_pyre_cipher_clerk", zone="Silverpine South",
             desc=("Haruto practised calligraphy in Kanazawa for thirty one years, and his master didn't praise him once "
                   "for the first eleven. Here an old tauren carver called Hrunn taught him runework for a year, then "
                   "died of his wounds, and Haruto finished the rest alone from notes. Now he copies the standing stones "
                   "of Silverpine before the dark from the keep wears their runes away, and his copies will be the only "
                   "record that exists. This morning he told you his right hand has started to shake. Cipher-Clerk Avery "
                   "Lusk was sent from the Undercity to copy every marking in the south, and Haruto would like to know "
                   "what he's found near the keep."),
             objectives=[{"type": "dialogue", "topics": ["the_oldest_stones", "the_fading", "his_copies"]}],
             accept=("Master Nakamura's friend. He doesn't bring friends, so you'll forgive me for staring. What does he "
                     "need?"),
             done=("I'll lend you my rubbings of the approach, though they're poor next to his. Take him in the "
                   "morning, when he's rested, if you can. I've watched him work for a year, and I've never once seen "
                   "his hand do anything it didn't mean to. Last week I did, for a moment. I didn't say anything, and "
                   "I'm not going to."),
             line=("Please ask him. I'd rather not explain why I'm in a hurry. I'll wait by the fence and correct "
                   "Edrin's grip."),
             topics={
                 "the_oldest_stones": T(
                     "Where are the oldest stones?",
                     "At the edge of Pyrewood, in the shadow of the keep, where the village burned. There are seven, older "
                     "than any of the others by a long way, older than the village or the keep. I've only dared go close "
                     "twice, because Pyrewood isn't safe, and the things that walk there don't like being looked at. I "
                     "copied two. They're the oldest runes in Silverpine, and I can't read a single one."),
                 "the_fading": T(
                     "Why are the runes fading?",
                     "Whatever lives in that keep leaks out into the ground, and the stones drink it, and the runes wear "
                     "away a little more every season. The ones near the keep fade fastest because they're closest. I "
                     "give them a year, perhaps two. After that there'll be nothing left to copy, and nobody will ever "
                     "know what they said."),
                 "his_copies": T(
                     "What do you make of Haruto's copies?",
                     "They're better than the stones, if I'm honest, and I don't say that lightly. Every stroke is exactly "
                     "where the carver put it, with the depth marked and the weathering noted. Loremaster Sennarath wept "
                     "when I sent her one. He's building a reference of every rune form he's ever seen. If he finishes it, "
                     "the discipline survives him. If he doesn't, I don't think anyone else could."),
             }),
        dict(id="rq_haruto_oldest_stones", title="The Last Stroke", giver="sp_pyre_cipher_clerk", turn_in="rq_edrin",
             zone="Silverpine South",
             desc=("The seven oldest stones stand at the edge of burned Pyrewood, in the shadow of the keep, and their "
                   "runes have a year left, perhaps two. Haruto means to copy all seven and cut the last rune of his "
                   "reference into the seventh himself, as his master would have. He's brought his brush roll and a "
                   "chisel, and he's rested, and he's told you nothing more about his hand. Keep Pyrewood's things off "
                   "him while he works. Afterwards, his student Edrin is waiting back at the camp."),
             objectives=[{"type": "fight", "target": "rq_haruto_oldest_stones", "count": 1,
                          "label": "Guard Haruto at the oldest stones"}],
             accept=("Go in the morning. And whatever happens with his hand, don't look at it while he's working."),
             done=("He came back with the copies of six stones, perfect, and a seventh with one stroke gone wrong in "
                   "it, a little crooked line where his hand shook. He gave me the chisel and the copy and said cut it. "
                   "So I cut it, while he watched, and it was right. He said it was very good. He's never said that to "
                   "anybody, not once, Master Hrunn's notes say he never heard it either. Then he turned away from me, "
                   "but I could see his shoulders."),
             line=("Do not watch my hand, please. Watch the trees. If anything comes, tell me once, early, and I'll put "
                   "the brush down."),
             topics={}),
        dict(id="rq_haruto_reference", title="Good Enough", giver="rq_edrin", turn_in="rq_edrin",
             zone="Silverpine South",
             desc=("Edrin is a young Forsaken who's been Haruto's student for a year, and he cut the last rune of the "
                   "reference into the seventh stone while his master watched. Haruto praised him for it, which he has "
                   "never done for anyone, and then turned away. Now Haruto's sitting by the fire with his right hand "
                   "folded inside his left, drinking tea in silence, and Edrin keeps looking at him and then at the "
                   "reference on the table. The reference is six hundred pages in Haruto's hand, and it isn't finished. Talk to Edrin, who's been waiting for somebody to ask."),
             objectives=[{"type": "dialogue", "topics": ["the_reference", "his_hand", "the_students"]}],
             accept=("Sit down, if you like. He won't mind. He's been very quiet, quieter than usual, which is very quiet."),
             done=("He gave it to us tonight, the whole reference, to me and to Sorrel, and he said we're to finish it, "
                   "every rune form that's left, and that he'll check our work until his hand won't hold a brush. He "
                   "said four students would be better, and that he'd take two more if they were good enough. I think "
                   "he means it. I think he's frightened, and I've never seen him frightened. Then he asked me to leave "
                   "you two by the fire. He said there was something he'd waited twenty years to say out loud."),
             line=("Edrin did well. I said so, and I meant it. Let me sit for a while, please. I've got something to tell "
                   "you, afterwards, and I'd like to tell it properly."),
             topics={
                 "the_reference": T(
                     "What's in the reference?",
                     "Every rune form he's ever seen, cut or copied, on six hundred pages in his own hand, with the stroke "
                     "order and the depth and what each one does when you cut it into stone. Master Hrunn's notes are in "
                     "it too, where Hrunn left gaps. He says there are forty forms missing. He says it's incomplete in "
                     "ways he could list for you, and then he lists them."),
                 "his_hand": T(
                     "Did you know about his hand?",
                     "I'd seen it, a month ago, when he was tired, and I didn't say anything, because you don't. He's never "
                     "made a careless stroke in my sight. When it went wrong today, he didn't say anything at all, he just "
                     "held out the chisel. It's going to get worse, isn't it? He knows that. I think that's why he gave it "
                     "to me."),
                 "the_students": T(
                     "Can you and Sorrel finish it?",
                     "With him checking every line, perhaps. He says I hold the chisel like a spoon, and Sorrel cuts too "
                     "deep, and both of those things are true. But he's never said we couldn't do it. When he doesn't think "
                     "you can, he simply doesn't teach you any more. He's teaching us harder than ever, so I suppose he "
                     "thinks we can."),
             }),
    ],
)

# =====================================================================================================================
# MARTA KOWALSKI (Tinker 15, the Boulder Lode Mine). Goal: to stop waiting, without giving up. The mine's failing main
# pump the goblins have given up on; the workshop by the pumps with her name over it; every hub she can reach, one more
# time. Ending (profile): nothing on any list; Tomasz would sing in any kitchen, and she's going to stop waiting at the
# door; the sign says M. Kowalska, Mechanic; a note at every hub; she still listens for singing. Still unknown.
# =====================================================================================================================
RECRUITS["marta_tinker"] = dict(
    level=15,
    ask=("The main pump's dying, deep down, and the goblins have given up on it. I can fix it, I can hear exactly "
         "what's wrong, but somebody has to clear the lower levels first. That's you, then. Come on, I haven't got all day."),
    after=("The sign's up, it says Kowalska, Mechanic, with my whole name, not just Marta like the managers in Lodz. Tomasz always "
           "sang in the kitchen, badly, every morning. He'll be singing in some kitchen, wherever he is. I've stopped "
           "waiting at the door. I still listen, though, kurwa, of course I still listen."),
    people=[],
    fights={},
    quests=[
        dict(id="rq_marta_pump", title="The Main Pump", giver="nb_assayer", turn_in="nb_assayer",
             zone="Northern Barrens",
             desc=("Marta fixed industrial sewing machines in a plant in Lodz for nineteen years, diagnosing them by the "
                   "sound, and in all that time the managers called her by her first name and nothing else. Her husband "
                   "Tomasz worked the other shift for fifteen of those years, and he sang badly in the kitchen every "
                   "morning while she pretended to hate it. He was on his way to work when the worlds joined. Now she "
                   "keeps the pumps and carts of the Boulder Lode Mine running for a third of what the goblins charge, "
                   "and the main pump, deep in the lower levels, is dying. Assayer Brindle Tock reads the rig gauges and "
                   "has threatened her twice and sent her work three times. Hear what he says about it."),
             objectives=[{"type": "dialogue", "topics": ["the_pump", "the_lower_levels", "about_marta"]}],
             accept=("The Polish one sent you? Course she did. She thinks I can't read my own gauges, and she's right, "
                     "which is worse."),
             done=("Clear the deep workings, then, the Company's overseer and that rock thing that's been chewing the "
                   "pipes, and let her at the pump. If she fixes it, I'll eat my own gauges. And tell her there's a "
                   "workshop by the pumps that's been empty since the last mechanic ran off screaming. I'm not offering "
                   "it to her, you understand. I'm just saying it exists."),
             line=("You ask him, please. If I ask, I'll swear at him, and then he'll sulk, and then nothing gets fixed for a week. "
                   "Go on and ask him."),
             topics={
                 "the_pump": T(
                     "What's wrong with the main pump?",
                     "Everything, and it's been wrong for a month. It keeps the lower workings dry, and every day it pumps "
                     "a little less, and the water climbs a little higher. Two of my mechanics went down to look at it, and "
                     "one came back. The other one's still running, last I heard, somewhere near Ratchet. I've written it "
                     "off. Another season and the bottom of the Lode's a lake."),
                 "the_lower_levels": T(
                     "What's down in the lower levels?",
                     "The Venture Company's overseer, for one, who thinks the deep workings are his because he dug them, "
                     "and his miners who agree with him. And a rock elemental that woke up when they blasted too deep and "
                     "has been chewing on my pipes ever since like they're biscuits. Nobody goes down there without a "
                     "reason, and a pump isn't a reason to most people. She's the first who's ever asked to go."),
                 "about_marta": T(
                     "What do you make of Marta?",
                     "She undercuts me by a third and does it properly, which is very bad for business. She listens to a "
                     "machine for ten seconds and tells you what's broken, and she's never once been wrong. She swears in a "
                     "language nobody here speaks. Every single morning she stands at the mine door for a minute before she "
                     "goes in, like she's waiting for somebody, and then she goes in."),
             }),
        dict(id="rq_marta_lower_levels", title="Somebody Has to Clear It First", giver="nb_assayer",
             turn_in="nb_assayer", zone="Boulder Lode Mine",
             desc=("The main pump sits in the deepest workings of the Boulder Lode Mine, and the water's climbing toward it "
                   "a little more every day. The Venture Company's overseer thinks the deep workings are his, and a rock "
                   "elemental that woke when they blasted too deep has been chewing the pipes for a month. Marta's going "
                   "down with her toolbag and her brass oil can. Clear the way, and stand by her at the pump while she "
                   "listens to it. She says it's going to take her an hour and that she doesn't want to be talked to for "
                   "any of it."),
             objectives=[{"type": "kill", "target": "Venture Co. Overseer", "count": 1, "zone": "boulder_lode_mine"},
                         {"type": "kill", "target": "Cavern Rock Elemental", "count": 1, "zone": "boulder_lode_mine"},
                         {"type": "explore", "target": "Boulder Lode Mine", "target_x": 30, "target_y": 14, "radius": 3,
                          "count": 1, "label": "Stand by Marta at the main pump"}],
             accept=("Mind the water, it's deeper than it looks. And if she fixes it, don't tell her I was surprised."),
             done=("It's running again, I can hear it from up here, like it's new, which it isn't, it's older than me. She "
                   "took it apart in the dark, up to her knees in water, and put it back together with a bent nail and "
                   "something she pulled off the overseer's lamp. Fine, I said it existed, the workshop, and now it's hers. Bench, "
                   "tools, window, and a hook for a sign. She asked me if she could put her whole name on the sign, and I "
                   "didn't understand the question."),
             line=("Quiet now, please. She's telling me where it hurts. Keep the rocks and the Company off me for an hour and "
                   "don't say a word."),
             topics={}),
        dict(id="rq_marta_hubs", title="One More Time", giver="nb_assayer", turn_in="as_tf_hall_scribe",
             zone="Northern Barrens",
             desc=("Marta has the workshop by the pumps, with a bench and a window and a hook for a sign. She hasn't put the "
                   "sign up yet. Before she does, she wants to go to every hub she can reach and read the lists one more "
                   "time, for Tomasz and for their boys, Kuba and Piotr. She's checked the Polish lists every season for "
                   "three years. This time she wants somebody with her, because she says she's tired of reading them on "
                   "her own. Go with her to the lists at the Crossroads, at Ratchet and at Astranaar."),
             objectives=[{"type": "explore", "target": "Crossroads", "near_npc": "xr_tf_healer_aide", "radius": 5,
                          "count": 1, "label": "Read the lists at the Crossroads with Marta"},
                         {"type": "explore", "target": "Ratchet", "near_npc": "rq_luisa_salazar", "radius": 5,
                          "count": 1, "label": "Read the lists at Ratchet with Marta"},
                         {"type": "explore", "target": "Astranaar", "near_npc": "as_tf_hall_scribe", "radius": 5,
                          "count": 1, "label": "Read the lists at Astranaar with Marta"}],
             accept=("Go on, then. And tell her the pump hasn't missed a beat since. She'll pretend she doesn't care."),
             done=("Nothing, I'm afraid, not on any list I keep. No Tomasz Kowalski, no Kuba, no Piotr, not here and not on "
                   "the copies from the other hubs either. She stood at my cabinet a long time after I'd finished, with her "
                   "hand on the drawer. Then she said her husband always sang in the kitchen, badly, and that he'd sing in "
                   "any kitchen, wherever he is. She said she's going to stop waiting at the door. She asked me for paper "
                   "and wrote a note for every hub, under her own whole name, saying where she'll be."),
             line=("Three hubs, then. If they're not on any of them, I'm putting up the sign anyway. Don't argue with "
                   "me about it."),
             topics={}),
    ],
)

# =====================================================================================================================
# MINH TRAN (Chronomancer 16, Northern Barrens). Goal: to find out what happened to Linh, and to hand over the watch. A
# list from a camp of Australians he holds for a full day without opening; the time slip in the dry riverbed grows
# dangerous and something comes through, and he has to let you hold one side; then he opens the list. Ending (profile):
# Linh is among those who didn't survive the first winter; the A note until it fades; the watch handed to two young
# orc shamans for a whole day, his first day off in twenty years; nothing goes wrong. Sad.
# =====================================================================================================================
RECRUITS["minh_chronomancer"] = dict(
    level=16,
    ask=("Nix has brought me a list from a camp of Australians, and some of them are from Melbourne. I haven't opened "
         "it. I'm going to hold it until I'm ready. While I do, the riverbed's slipping worse than I've ever seen it. "
         "I'd be grateful for a second pair of hands on the ridge."),
    after=("I took a whole day off. Kazra and Thokk kept the watch, and nothing went wrong, nothing at all. That's the "
           "worst part, and it's the best part. I struck Linh's fork this morning and listened to the A until it was "
           "gone. I'm going to do it every morning, I think, for a while."),
    people=[
        ("rq_kazra", "Kazra Stormvigil", "Northern Barrens", "Dry Hills", None, "orc", "female", 4,
         "Old Minh's ridge. He says we keep the watch in pairs, one to look and one to doubt the first one. I'm "
         "the doubter this week."),
    ],
    fights={
        "rq_minh_riverbed": dict(
            zone="Northern Barrens", sub="Dry Hills", level=18, scales=True,
            waves=[["Hillcrest Stalker", "Stonepeck Vulture"],
                   ["Witchwing Harpy", "Witchwing Slayer", "Hillcrest Stalker"],
                   ["Witchwing Windcaller", "Witchwing Slayer", "Witchwing Harpy"]],
            intro=("Water from some year long gone comes roaring down the dry riverbed, and with it things that were "
                   "hunting on these hills a decade ago and haven't noticed it's over. Minh takes the left bank and asks "
                   "you, very calmly, to take the right."),
            between=["The slip widens, and a whole flock of harpies from a spring long past comes through it in mid "
                     "dive. Minh holds the near side of the slip shut with his hands, shaking.",
                     "The last of them come through as the water starts to run backwards, and Minh tells you he can't "
                     "hold both sides. He tells you, out loud, that he's trusting you with yours."],
            won=("The water drains back into whatever year it came from, and the riverbed's dry again. Minh sits down on "
                 "the bank, takes the unopened list out of his coat, and looks at it for a long time."),
            where="the dry riverbed below the ridge, where the time slips"),
    },
    quests=[
        dict(id="rq_minh_list", title="A Full Day Unopened", giver="nb_sludge_inspector",
             turn_in="nb_sludge_inspector", zone="Northern Barrens",
             desc=("Minh was an air traffic controller in Ho Chi Minh City for twenty years, in a dark room, with forty "
                   "aircraft at a time in his care. He was in the middle of a handover when the worlds joined, and he'd "
                   "just said you have control. His daughter Linh is a violinist who went to study in Melbourne, and "
                   "before she left she gave him a tuning fork, so he'd always have her A. Here he keeps a watch over a "
                   "dry riverbed in the Northern Barrens where time slips, a rota of one that nobody asked for. Salvager "
                   "Nix Cogsprocket brought him a list yesterday, from a camp of Australians that includes people from "
                   "Melbourne. Minh's held it for a full day without opening it. Ask Nix where it came from."),
             objectives=[{"type": "dialogue", "topics": ["the_list", "minh", "the_riverbed"]}],
             accept=("You're with the time man? He's still holding that list, isn't he. He's been holding it since noon "
                     "yesterday like it's going to go off."),
             done=("Look, I'll level with you. I don't know what's on it, I didn't read it, I'm a salvager, not a "
                   "busybody. Go and sit on that ridge with him. The riverbed's been doing something new this week, "
                   "water coming down it that isn't there, and things in the water, and I don't like any of it. He's "
                   "been up there alone for three years. Somebody should be with him when he opens it."),
             line=("Would you ask him? I'm going to stay up on the ridge. I've got the list in my coat, and I'm not "
                   "ready, and I don't want to explain why I'm not."),
             topics={
                 "the_list": T(
                     "Where did the list come from?",
                     "Salvaged it off a caravan that went into the Sludge Fen, poor souls, nobody survived it. In the strong "
                     "box there was a bundle of lists from all over, being carried to the hubs. One of them's from a camp "
                     "of Australians on the Ashenvale coast, the one they call Southern Cross. A lot of them from a city "
                     "called Melbourne. I remembered the time man asking every trader on this road about Melbourne, so I "
                     "brought it to him."),
                 "minh": T(
                     "How did he take it?",
                     "He thanked me, very properly, the way he does, and asked me to put it on the table. Then he looked at "
                     "it. He didn't pick it up for an hour. When he did, he put it in his coat and went back up to his "
                     "ridge, and he's been up there since, watching his riverbed. He hasn't opened it. I'd know, he folds "
                     "everything into exact squares."),
                 "the_riverbed": T(
                     "What's happening in the riverbed?",
                     "It's been strange as long as I've known it. Water running an hour from some year long gone, a caravan "
                     "arriving before it set out, that sort of thing, and Minh stops anybody walking into it. This week it's "
                     "worse. There've been animals in the water that shouldn't be there, harpies from some other season, "
                     "and the hole the water comes out of is getting bigger every night."),
             }),
        dict(id="rq_minh_riverbed", title="You Have Control", giver="nb_sludge_inspector", turn_in="rq_kazra",
             zone="Northern Barrens",
             desc=("The time slip in the dry riverbed below Minh's ridge is growing every night, and now whole stretches of "
                   "some other year are coming through it, water and beasts and harpies in mid dive. Minh has held that "
                   "riverbed alone for three years, and he's never once let anybody else take a side. Tonight he can't "
                   "hold both. Take the right bank while he holds the left, and keep whatever comes through off him while "
                   "he closes it. He's training two young orc shamans to help him, and one of them is waiting on the "
                   "ridge to see if he comes back."),
             objectives=[{"type": "fight", "target": "rq_minh_riverbed", "count": 1,
                          "label": "Hold the right bank while Minh closes the slip"}],
             accept=("Go on up. And if he says he's fine, he isn't. He always says he's fine."),
             done=("You came back, the both of you. I watched from up here and I couldn't help, he made me promise to stay "
                   "on the ridge. He's never let anybody hold a side before, not me, not Thokk, nobody. He's sitting by the "
                   "fire now with the list in his hands, and he's opened the first fold. Sit with him, please. I'll keep "
                   "the watch."),
             line=("I'm going to hold the left side. I need you to hold the right, and I need to trust that you will. "
                   "You have control, as we used to say."),
             topics={}),
        dict(id="rq_minh_opens_it", title="The A Note", giver="rq_kazra", turn_in="rq_kazra", zone="Northern Barrens",
             desc=("The riverbed's closed, and Minh is sitting by the fire on his ridge with the list from the Southern "
                   "Cross camp open on his knees. He's read it once already. He's reading it again, with his finger under "
                   "every line, the way he used to check a flight strip. The tuning fork is in his other hand. Kazra, the "
                   "young orc shaman he's been training, is keeping the watch for him, and keeps looking back at the fire. "
                   "Talk to her."),
             objectives=[{"type": "dialogue", "topics": ["the_list", "the_fork", "the_watch"]}],
             accept=("Keep your voice down, please. He's reading it again. I don't think he knows I can see his face from here."),
             done=("He didn't say anything for a very long time. Then he took the fork off his neck, and struck it on his "
                   "knee, and held it up, and we all listened to the note until it was gone. After that he stood up and "
                   "asked me and Thokk if we'd keep the watch tomorrow, the whole day, without him. He's never asked that. "
                   "We said yes. He went down to the river in the morning and sat on a rock all day, and nothing went "
                   "wrong, and that was the worst thing and the best thing, he said."),
             line=("Please don't talk to me for a while. I'm going to read it again, properly, from the top. I always "
                   "read twice."),
             topics={
                 "the_list": T(
                     "What does the list say?",
                     "He showed me, after. Everybody from the Southern Cross camp, living, and then a second part, for the "
                     "first winter, for the ones who didn't see the spring. There's a name in the second part. Linh Tran, "
                     "Melbourne, aged twenty three, violinist. The camp's healer wrote a line by it. She played for them "
                     "every night until she couldn't."),
                 "the_fork": T(
                     "What's the fork he's holding?",
                     "A tuning fork, steel, on a cord round his neck. His daughter gave it to him when she went away to study, "
                     "so he'd have her note with him always, he says. A, the note the whole orchestra tunes to. He touches it "
                     "every morning before he looks at the river. I never asked what it was. I thought it was a weapon."),
                 "the_watch": T(
                     "Who keeps the watch now?",
                     "Me and Thokk, when he lets us, which is never. He's trained us for a year, one to look and one to doubt "
                     "the first, and he's never once left us alone with it. He says a handover goes wrong when the man "
                     "handing over isn't sure of the one taking it. I think he's sure of us. I think he's just never been "
                     "sure he was allowed to stop."),
             }),
    ],
)

# =====================================================================================================================
# BAKYT ASANOV (Hunter 17, Eastern Hillsbrad). Goal: to finish his route and hand it on. The third leg crosses high
# ground where something's been taking the herders' animals; a pack driven down by something worse above, tracked with
# Jeldyz; the full route walked for the first time with Wil, a young orphan herder from Tarren Mill. Ending (profile):
# the route is whole; he teaches Wil to hunt with an eagle and gives him the route by walking it; the seventh
# generation of the route. Happy.
# =====================================================================================================================
RECRUITS["bakyt_hunter"] = dict(
    level=17,
    ask=("Kel, come and sit, drink tea first, and then I ask. My route has two legs. The third crosses the high ground, and "
         "something takes the herders' animals there. I go to find it. You come, aga? Jeldyz says you walk well."),
    after=("The route is whole now, three legs, spring and autumn. Wil walks it with his eyes closed, almost. It isn't the seventh generation of Asanovs, but it's the seventh generation of the route, and that's what matters. Jakshy, that's good. Drink your tea."),
    people=[
        ("rq_wil", "Wil Thatcher", "Tarren Mill", 44, 40, "human", "male", 23,
         "I'm minding Gil's flock this week, and they're minding me, mostly. The old man with the eagle says I walk "
         "too loud for the hills."),
    ],
    fights={
        "rq_bakyt_high_pass": dict(
            zone="Eastern Hillsbrad", sub="Nethander Stead", level=20, scales=True,
            waves=[["Worg Prowler", "Worg Prowler"],
                   ["Worg Prowler", "Worg Prowler", "Nethander Ogre"],
                   ["Ogre Maul-Hand", "Nethander Ogre"]],
            intro=("Jeldyz circles over the high ground and drops toward the stead, and the worgs that have been taking "
                   "the herders' goats come out of the bracken below her, thin and frightened."),
            between=["The worgs aren't hunting, they're running, and Bakyt says so quietly. The ogres that drove them "
                     "down off the tops come lumbering after them.",
                     "The ogre who took the high pasture for his own comes last, swinging a maul made from a fence post, "
                     "and Jeldyz goes for his eyes."],
            won=("The pass is clear. Bakyt crouches and touches the ground for a long while, then stands and says the "
                 "herds can cross in the spring. Jeldyz comes back to his empty glove."),
            where="the high ground at Nethander Stead"),
    },
    quests=[
        dict(id="rq_bakyt_third_leg", title="The Third Leg", giver="tm_tf_hill_shepherd", turn_in="tm_tf_hill_shepherd",
             zone="Tarren Mill",
             desc=("Bakyt took herds up to the high pastures of the Tian Shan for forty years, the sixth generation of his "
                   "family to walk that route. His sons went to Bishkek and wouldn't take it on, and his first eagle, "
                   "Ak-Kanat, died the year before the worlds joined. He landed in the Hillsbrad hills with his eagle "
                   "glove on his hand, empty. Now he has a young eagle called Jeldyz, and he's mapped a route of his own "
                   "across the high pasture of Eastern Hillsbrad, spring and autumn, walked often enough that somebody "
                   "could follow it after him. Two legs are done. The third crosses high ground where something has been "
                   "taking the herders' animals. Shepherd Gil keeps a flock out of Tarren Mill, and he knows what's been "
                   "lost."),
             objectives=[{"type": "dialogue", "topics": ["the_losses", "the_high_ground", "about_bakyt"]}],
             accept=("The old man with the eagle sent you up? He doesn't send people, he goes himself. You must be a "
                     "friend."),
             done=("Go up by the stead, then, and take that bird of his, she sees further than any of us. If he's right "
                   "and something's driving the worgs down, I'd like to know what's up there before it comes down after them. "
                   "Mind you take Wil's flock round the long way while you're gone. The lad's been following the old man "
                   "about for a year, and he'd follow him up there if nobody stopped him."),
             line=("You ask him, I listen. My English is for trading, not for asking. Jeldyz and I watch the hills."),
             topics={
                 "the_losses": T(
                     "What's been taking the herders' animals?",
                     "Worgs, on the face of it. Eleven goats this season, and four sheep, and a dog that went after them. "
                     "But the worgs never used to come down this far, not in all my years, and they're thin and they run "
                     "the wrong way. The old man looked at the tracks and said something to his bird in his own tongue. "
                     "Then he said they weren't hunting at all, they were running from something."),
                 "the_high_ground": T(
                     "What's up on the high ground?",
                     "The old Nethander stead, up past where the grass gives out, that the ogres took years back. Nobody "
                     "herds up there any more. The old man wants his third leg to cross it, because it's the only way over "
                     "to the autumn grass on the far side. He says a route with a gap in it isn't a route, it's a wish."),
                 "about_bakyt": T(
                     "What do the herders think of Bakyt?",
                     "When he turned up, we thought he was a mad old foreigner with a bird. Within a week he'd worked out "
                     "how we move the flocks, and within a month we were asking him where to move them. He's never been "
                     "wrong about the weather yet. He makes everybody drink tea before he'll talk to them, every time. "
                     "We've all got used to it."),
             }),
        dict(id="rq_bakyt_high_pass", title="Jeldyz", giver="tm_tf_hill_shepherd", turn_in="tm_tf_hill_shepherd",
             zone="Eastern Hillsbrad",
             desc=("The worgs taking the herders' animals aren't hunting, Bakyt says, they're running, and something worse "
                   "up on the high ground has driven them down. The third leg of his route crosses that high ground, at "
                   "the old Nethander stead, and he won't call it a route until it's crossable. Go up with him and Jeldyz. "
                   "Let the eagle find them, follow where she drops, and clear the pass so the herds can cross in the spring. Bakyt's put his old empty glove in his coat, and the new one on his hand."),
             objectives=[{"type": "fight", "target": "rq_bakyt_high_pass", "count": 1,
                          "label": "Clear the high pass with Bakyt and Jeldyz"}],
             accept=("Go round by the stones, not the stream, the stream's soft up there. And bring that bird back in one "
                     "piece."),
             done=("Ogres, then, driving the worgs down off the tops, I knew it was something. And the pass is clear? The "
                   "old man says the herds can cross in spring, and if he says it, they can. He came down the hill and the "
                   "first thing he did was go and find Wil, and the second was to tell the lad to fetch his boots. They're "
                   "going to walk the whole route tomorrow, all three legs, the old man says. The lad's beside himself."),
             line=("Jeldyz goes first. Where she drops, we go. You walk behind me and very quiet, aga. The worgs are "
                   "afraid, and afraid things bite."),
             topics={}),
        dict(id="rq_bakyt_route", title="The Seventh Generation", giver="rq_wil", turn_in="rq_wil",
             zone="Eastern Hillsbrad",
             desc=("The route is whole for the first time: three legs across the high pasture of Eastern Hillsbrad, from "
                   "Tarren Mill up over the Nethander stead and along the wall to the autumn grass. Bakyt is going to walk "
                   "all of it, and he's taking Wil, a young orphan herder from Tarren Mill who's been following him about "
                   "for a year. His father gave him the Tian Shan route by walking it beside him until he could do it "
                   "blind. He's going to give this one the same way. Walk it with them."),
             objectives=[{"type": "explore", "target": "Eastern Hillsbrad", "sub": "Tarren Mill", "radius": 6, "count": 1,
                          "label": "Walk the first leg from Tarren Mill"},
                         {"type": "explore", "target": "Eastern Hillsbrad", "sub": "Nethander Stead", "radius": 6,
                          "count": 1, "label": "Walk the second leg over the high pass"},
                         {"type": "explore", "target": "Eastern Hillsbrad", "sub": "Thoradin's Wall", "radius": 6,
                          "count": 1, "label": "Walk the third leg along the wall"}],
             accept=("Off you go, the three of you. Wil, put your boots on the right feet this time."),
             done=("We walked all of it, the whole route, and he made me walk in front for the last leg, and he didn't say "
                   "anything when I went the wrong way, he just waited till I worked it out. At the end he gave me a glove, "
                   "a new one he'd made, and said he'd teach me to hunt with an eagle when I'm ready, which I'm not yet. Then "
                   "he said it isn't the seventh generation of Asanovs, it's the seventh generation of the route. I didn't "
                   "understand him. I think I do now."),
             line=("Wil walks beside me, not behind. You walk behind us both. Kel, we go slow, the first time is for "
                   "remembering."),
             topics={}),
    ],
)

# =====================================================================================================================
# MATIAS FUENTES (Reaper 17, the Sunken Grotto of the Deep). Goal: to finish the letter, and to find his family. The
# letter to his father, in this world's script, that he asks you to read; a camp of Chileans across the sea; its list of
# everyone from Santiago. Ending (profile): his mother and Benjamin came through together and died together in the
# first winter; a whole night outside the camp; a page for all three, and he burns the letter; he talks more after. Sad.
# =====================================================================================================================
RECRUITS["matias_reaper"] = dict(
    level=17,
    ask=("I've finished it, the letter, in the script, the way Sylthressa taught me. I'd like you to read it. You're "
         "the one I trust, and I need to know if it makes sense. Then there's a camp of Chileans across the sea, ya, "
         "and I'm going."),
    after=("I talk more now, you've noticed, weon. There's nobody left to save the words for. Papa's letter went up "
           "with the smoke, all three of them in it, and I think that's the only post it'll ever get. I'm finished "
           "starting shifts."),
    people=[
        ("rq_isidora_contreras", "Isidora Contreras", "Northern Stranglethorn", "The Vine Road", None, "human",
         "female", 13,
         "Bienvenido, sit down, there's tea and there's bread, and if you're from home there's a list. If you're not, "
         "there's still bread."),
    ],
    fights={
        "rq_matias_vine_road": dict(
            zone="Northern Stranglethorn", sub="The Vine Road", level=30, scales=True,
            waves=[["Vinecrest Raptor", "Vinecrest Raptor"],
                   ["Greenpelt Panther", "Coilvine Python", "Vinecrest Raptor"],
                   ["Thornback Ape", "Greenpelt Panther", "Thornback Ape"]],
            intro=("The Vine Road from Grom'gol runs straight through the jungle, and the jungle doesn't move for anybody. "
                   "Matias clicks his father's ticket punch twice and steps to the front."),
            between=["Something heavy moves in the canopy, and the cats drop out of it. Matias says one word, left, and "
                     "it's exactly the right word.",
                     "Apes come crashing down off the green cut, furious, and Matias holds the front without a sound, the "
                     "way he held a crowded bus in the rain."],
            won=("The road goes quiet, and through the trees there's smoke and a Chilean flag hung from a pole made of a "
                 "bamboo cane. Matias stops and looks at it for a while before he goes on."),
            where="the Vine Road through the jungle"),
    },
    quests=[
        dict(id="rq_matias_letter", title="A Letter in the Script", giver="durotar_beltelf_merchant",
             turn_in="durotar_beltelf_merchant", zone="Durotar",
             desc=("Matias punched tickets on the Santiago buses from the age of nineteen, and his father had driven them "
                   "before him. Matias thought the job was beneath him, said so, and they didn't speak for two years. His "
                   "father died of a heart attack in 2019, and Matias found out by phone at the end of a shift. He landed "
                   "in Durotar with his father's brass ticket punch on his belt, and for most of the first year he didn't "
                   "speak at all. Since then he's been learning this world's script from Sylthressa Windmourne, a trader "
                   "who charges him nothing and corrects him constantly. He's finished the letter he's been writing to his "
                   "father. He wants you to read it with Sylthressa there, because she'll know if it's right."),
             objectives=[{"type": "dialogue", "topics": ["the_letter", "what_it_says", "sending_it"]}],
             accept=("The quiet one's finally finished it, then. He's been carrying it about for a week, folding and "
                     "unfolding it. Sit down, I'll fetch my lenses."),
             done=("It makes sense, every word of it, and the grammar's better than half my customers'. I told him so, and "
                   "he went red to the ears. He says he's heard of a camp of his people across the sea, in the jungle south "
                   "of Grom'gol, with a list of everyone from his city. Take the zeppelin from Orgrimmar. And watch him on "
                   "the Vine Road, he goes first and he doesn't look behind him."),
             line=("Read it with her, please. She'll tell you where I got it wrong. I want it to be right, for him."),
             topics={
                 "the_letter": T(
                     "May I read the letter?",
                     "Here, read it slowly, his hand's careful but small. He's written it four times. The first three he "
                     "burned himself, he says, because they were angry. This one isn't. It took him a year of lessons to be "
                     "able to write it at all, and he never once told me what it was for. I only found out last week."),
                 "what_it_says": T(
                     "What does it say?",
                     "It says, Papa, I was wrong about the buses. It says he punches the ticket twice before every fight the "
                     "way his father did at the start of every shift, and that it's the only thing that makes him brave. It "
                     "says he's sorry he didn't call. It says he hopes his father didn't die thinking his son hated him, "
                     "because he never did, not for a single day. That's most of it."),
                 "sending_it": T(
                     "Where will he send it?",
                     "Nowhere, and he knows it. His father died before the worlds joined, so there's no list, no hub, no "
                     "camp that will ever have his name. He said he wanted to write it anyway. I asked him why, and he said "
                     "because the words had to go somewhere, and he'd been keeping them for six years."),
             }),
        dict(id="rq_matias_vine_road", title="Across the Sea", giver="durotar_beltelf_merchant",
             turn_in="rq_isidora_contreras", zone="Northern Stranglethorn",
             desc=("There's a camp of Chileans across the sea in Northern Stranglethorn, in the jungle south of Grom'gol, "
                   "and Sylthressa says they keep a list of everyone from Santiago. Matias's mother and his little brother "
                   "Benjamin were in Santiago when the worlds joined. He hasn't found them on any list in three years. "
                   "He's taken the zeppelin with you, said almost nothing the whole way over, and now he's walking the "
                   "Vine Road at the front, clicking his father's punch. Get him through the jungle to the camp."),
             objectives=[{"type": "fight", "target": "rq_matias_vine_road", "count": 1,
                          "label": "Get Matias down the Vine Road to the Chilean camp"}],
             accept=("Watch him on the road, he never looks behind him. Bring him back to me, I've got verbs to teach him."),
             done=("Another one from home, by the look of him, I can always tell, it's in how you stand. Bienvenido, sit, "
                   "sit, have tea. You've come for the list, haven't you? Everybody who walks out of that jungle comes for "
                   "the list. Tell me your name and where you're from, and give me a moment to bring it out."),
             line=("I'll go first. I always go first, cachai? From the front you can see everybody. Stay close behind me."),
             topics={}),
        dict(id="rq_matias_list", title="The Second List", giver="rq_isidora_contreras",
             turn_in="rq_isidora_contreras", zone="Northern Stranglethorn",
             desc=("Isidora Contreras keeps the Chilean camp's book: everyone from Santiago who's come through the camp, "
                   "and a second list at the back of everyone the first winter took. Matias gave her his name and his "
                   "mother's and his brother's, Puente Alto, and then he sat down on a crate with his hands between his knees. He's clicked his father's ticket punch twice, the way he does before a fight. She's gone to fetch the book. Stay with them."),
             objectives=[{"type": "dialogue", "topics": ["fuentes", "the_winter", "the_letter"]}],
             accept=("I've found the page. Sit with him, por favor. I'll tell it plainly, it's kinder."),
             done=("He sat outside the camp all night, by himself, and nobody bothered him, because everybody here has sat "
                   "out there at least once. In the morning he asked me for a pen, and he wrote another page on his "
                   "father's letter, for all three of them now. Then he put it in the cooking fire and watched it go. He "
                   "said there's nowhere to send it, and that it's the only way he knows how to send it anyway. At "
                   "breakfast he talked more than I've heard him talk. He said there's nobody left to save the words for."),
             line=("Ask her, please. My English isn't working today, and my Spanish isn't either."),
             topics={
                 "fuentes": T(
                     "Is there anyone called Fuentes from Puente Alto?",
                     "There are two, in the back of the book, in my handwriting. Carmen Fuentes, sixty one, and Benjamin "
                     "Fuentes, twenty eight, from Puente Alto, both of them. They came through together, and they reached "
                     "the camp together in the first autumn. I'm so sorry. I remember them, I remember them both."),
                 "the_winter": T(
                     "What happened to them?",
                     "The first winter was very bad, the fever went through the camp and took forty of us. Carmen nursed "
                     "people until she caught it, and Benjamin nursed her, and then he caught it too. They died in the same "
                     "week. Benjamin talked about his big brother on the buses, the quiet one, every day. He was sure his "
                     "brother was alive somewhere, standing at the front of something."),
                 "the_letter": T(
                     "What will Matias do now?",
                     "I don't know, and I'd never presume to say. He asked me if there was anywhere he could sit on his own, "
                     "and I said the whole jungle's yours, mijo, but stay where we can see the fire. He's got a letter in his "
                     "hand that he hasn't let go of since he sat down. I think he'll need tonight, and I think you should let "
                     "him have it."),
             }),
    ],
)

# =====================================================================================================================
# TOMAS HAVEL (Warrior 18, Fenris Isle). Goal: to build something that stays up. A proper bridge from Fenris Isle to
# the shore, where the old ones keep falling; the iron and timber from dangerous places, and the things in the water
# kept off while he works; the storm on the night it's finished. Ending (profile): it holds; people cross it without
# looking down; he says he isn't leaving, and seems surprised to hear himself. Happy.
# =====================================================================================================================
RECRUITS["tomas_warrior"] = dict(
    level=18,
    ask=("Every bridge to this island falls down, because everybody here ties off like they're wrapping a present. I'm "
         "going to build one that stays up. I'll need iron and good timber from places nobody wants to go, and a crew. "
         "You're the crew, ahoj."),
    after=("It held, all night, in that storm, and this morning people walked across it without looking down. That's "
           "the best thing anybody can say to a rigger. It's the first thing I ever built that'll still be there when "
           "I leave. Except I'm not leaving, I think. Funny, hearing myself say that."),
    people=[],
    fights={
        "rq_tomas_drowned_docks": dict(
            zone="Fenris Isle", sub="The Drowned Docks", level=20, scales=True,
            waves=[["Drowned Sailor", "Bilge Rat Swarm"],
                   ["Waterlogged Wretch", "Drowned Sailor", "Drowned Harpooner"],
                   ["Drowned Harpooner", "Waterlogged Wretch", "Drowned Sailor"]],
            intro=("The wrecks at the Drowned Docks are full of good ship's iron, chain and bolts and knees, and full of "
                   "the crews who never left them. Tomas clips his carabiner to the first wreck's rail and starts "
                   "cutting."),
            between=["The drowned come up out of the hold as the chain comes free, and Tomas says, cheerfully, that "
                     "they're tying off worse than the islanders.",
                     "The harpooners climb out of the water onto the wreck's deck, and Tomas tells you to hold that side "
                     "while he lowers the last load, and not to shout while he does it."],
            won=("The docks go quiet. Tomas has a pile of good iron on the pier, chain and bolts and a ship's knee as "
                 "thick as his leg, and he's grinning up at the sky like he's already standing on the bridge."),
            where="the wrecks at the Drowned Docks"),
    },
    quests=[
        dict(id="rq_tomas_bridge", title="Something That Stays Up", giver="fenris_pier_warden",
             turn_in="fenris_pier_warden", zone="Fenris Isle",
             desc=("Tomas spent eighteen years up in the grid of Prague's concert halls, hanging tons of lights and speakers "
                   "over thousands of people, and nothing he rigged ever fell. He arrived in this world forty feet up, in "
                   "the air over Fenris Isle, and landed in a tree, and he'll tell you about it once per trip. Here he fixes "
                   "whatever scaffolding he can reach, because people build fast and tie off badly. For three years he's "
                   "never stayed anywhere this long, and he's started to like it. Now he wants to build a proper bridge "
                   "from the island to the shore, one that stays up. Pier-Warden Hask has watched the last three fall."),
             objectives=[{"type": "dialogue", "topics": ["the_old_bridges", "why_they_fall", "what_he_needs"]}],
             accept=("You've come with the rigger, then. He's been staring at my pier for a week, like it owes him money. What does he want?"),
             done=("Iron from the Drowned Docks, then, and he wants timber from the dead pines on the north shore, which "
                   "I'll have hauled for him if he gets the iron. If he can put a bridge across that channel that's still "
                   "standing in the spring, I'll walk across it first, and I'll do it without holding the rail. I've "
                   "never seen anybody so happy about a pile of rope."),
             line=("You ask him what went wrong with the old ones. I'll look at his pier. Somebody's tied it off with a "
                   "granny knot, look at that."),
             topics={
                 "the_old_bridges": T(
                     "What happened to the old bridges?",
                     "Three bridges to the shore in my time, and every one of them in the water within a year. The first the "
                     "worgen pulled down. The second rotted, because they built it from green wood. The third just fell in a "
                     "storm one night, with a cart on it. Since then it's the ferry or nothing, and the ferry goes when the "
                     "lake lets it."),
                 "why_they_fall": T(
                     "Why do they keep falling?",
                     "Your rigger says it's because everybody here builds fast and ties off like they're wrapping a present. "
                     "He walked the wreck of the third one at low water and came back laughing, then swearing in his own "
                     "tongue. He says the pilings were set too shallow and the joints were held with rope that should have "
                     "been iron. I've no reason to think he's wrong."),
                 "what_he_needs": T(
                     "What does he need to do it properly?",
                     "Iron, and plenty of it, chain and bolts and the heavy knees from a ship's frame. There's only one place "
                     "on this island with that much iron, and that's the wrecks at the Drowned Docks, where the drowned crews "
                     "still keep their posts. Nobody goes there. Then timber, seasoned, which the dead pines on the north "
                     "shore have plenty of."),
             }),
        dict(id="rq_tomas_drowned_docks", title="Good Ship's Iron", giver="fenris_pier_warden",
             turn_in="fenris_pier_warden", zone="Fenris Isle",
             desc=("The only iron on Fenris Isle heavy enough for a real bridge is in the wrecks at the Drowned Docks: chain, "
                   "bolts, and the knees of a ship's frame as thick as a man's leg. The drowned crews still keep their "
                   "posts on those wrecks, and they don't let anything leave. Tomas is going to cut the iron free himself, "
                   "with his carabiner clipped to the rail. He gives instructions before the work and never during, and "
                   "he's given them already. Keep the drowned off him while he works."),
             objectives=[{"type": "fight", "target": "rq_tomas_drowned_docks", "count": 1,
                          "label": "Get the iron out of the Drowned Docks"}],
             accept=("The Drowned Docks. Rather you than me. Bring it back to the pier, and I'll have the timber waiting."),
             done=("That's ship's iron, all right, and plenty of it. The timber's on the pier, the north shore pines, "
                   "seasoned grey. He started setting pilings the minute you got back, deep, deeper than I've ever seen "
                   "anybody set them, and he's been at it nine days. It's finished tonight, he says. There's a storm coming "
                   "in off the lake tonight as well, and he's delighted about it. He says it'll save him testing it."),
             line=("Hold that side, and don't shout while I'm lowering. Shouting's how people get hurt. I'll tell you "
                   "when it's safe."),
             topics={}),
        dict(id="rq_tomas_storm", title="Without Looking Down", giver="fenris_pier_warden",
             turn_in="fenris_pier_warden", zone="Fenris Isle",
             desc=("The bridge is finished, timber and iron, set on pilings deeper than anybody on Fenris Isle has ever set "
                   "them, and on the night it's finished the storm comes in off the lake the way Hask said it would. The "
                   "wind's pulling the roofs off the island's sheds. Tomas is sitting on the pier in the rain with his back "
                   "to a post, watching his bridge, and he hasn't moved for an hour. The lantern on the far end of the bridge is swinging like a pendulum. Wait out the storm with Hask."),
             objectives=[{"type": "dialogue", "topics": ["the_storm", "the_bridge", "tomas"]}],
             accept=("Sit, if you can sit in this. He's been out there an hour. He says he'll know if anything goes before "
                     "it goes."),
             done=("It held, every piling, every joint, the whole night through. This morning the fisherfolk walked across "
                   "it to the shore without looking down, not once, and a child ran the whole length of it, and nobody "
                   "shouted at her. He sat under it with a beer and said it was the first thing he'd ever built that would "
                   "still be there when he left. Then he said he wasn't leaving. He looked surprised to hear it, like "
                   "somebody else had said it. I walked across it first, as promised, without holding the rail."),
             line=("Listen to her. That's a good sound, that creak, she's taking the load. I'll worry when she goes "
                   "quiet."),
             topics={
                 "the_storm": T(
                     "How bad is the storm?",
                     "The worst I've seen in two years. It's taken the roof off the net shed and half the boats are on the "
                     "beach. The lake's come up over the low end of the pier. The last bridge went down in a storm smaller "
                     "than this, with a cart on it, and the driver's name's on a stone up by the chapel."),
                 "the_bridge": T(
                     "Is the bridge holding?",
                     "So far, it is, and I've been watching the lantern on the far end all night. It sways, it creaks, it "
                     "groans like an old ship, and every time it does your rigger smiles. He says a bridge that doesn't move "
                     "in a wind is a bridge that breaks. I've decided to believe him, because I've no other choice."),
                 "tomas": T(
                     "How is Tomas?",
                     "Soaked, and happier than I've ever seen anybody look in a storm. He's clipped himself to a post with "
                     "that little metal ring of his, and every now and then he rolls his bad shoulder and says something to "
                     "the bridge in his own tongue. I think he's talking to it, the way you'd talk to a horse. He's stayed on "
                     "this island three years, you know, and he still talks like he's about to leave."),
             }),
    ],
)

# =====================================================================================================================
# CRISTOBAL MUNOZ (Knight of Xoroth 19, Camp Taurajo). Goal: to train a brigade that can hold a fire without him, and
# to get word to his mother. The early dry season and a firestorm rolling across the Barrens toward Camp Taurajo; the
# breaks, the line, and going back in for the people on the wrong side; the line holds and the brigade did most of it.
# Ending (profile): a letter from a camp across the sea; Ines is alive and tells him to be careful; three years of
# letters in a sack. Happy. Kyle, 3 Dec 2026: Camp Taurajo yes, Eclipsed Taurajo never.
# =====================================================================================================================
RECRUITS["cristobal_knight"] = dict(
    level=19,
    ask=("Hermano, the dry season's come six weeks early and the grass to the south is like paper. When it goes, it "
         "goes toward Taurajo, and it'll go any day now, po. My brigade's ready, mostly. I need one more pair of hands "
         "on the line."),
    after=("A Chilean trader came up from the sea with a letter, hermano. My mother's alive, she's at a camp across the "
           "water, and she's heard about a crazy Chilean fighting fires in the Barrens. She says be careful. Three years "
           "of letters I sent her, all at once, in a sack. She's going to kill me."),
    people=[
        ("rq_ines_munoz", "Ines Munoz", "Northern Stranglethorn", "The Vine Road", None, "human", "female", 21,
         "Sit, eat, you're too thin. My son's too thin as well, wherever he is. He fights fires, that one, he never "
         "once listened when I told him to be careful."),
    ],
    fights={
        "rq_cristobal_fire_line": dict(
            zone="Southern Barrens", sub="Field of Giants", level=21, scales=True,
            waves=[["Giantbone Hyena", "Giantbone Hyena"],
                   ["Barrens Kodo", "Aged Kodo"],
                   ["Bone-Dust Wraith", "Giantbone Hyena", "Giantbone Hyena"]],
            intro=("The fire's a wall of orange across the Field of Giants, and every living thing on the plain is running ahead of it, straight at the line. Cristobal sets his helmet on straight and laughs."),
            between=["A herd of kodo comes through the smoke at a stampede, mad with fear, and Cristobal shouts at his "
                     "brigade to hold the break and let them past, not to stop them.",
                     "Something old and dry rises out of the bones as the fire reaches them, and Cristobal calls his own "
                     "fire into his hands for the first time today and goes to meet it."],
            won=("The fire reaches the break and stops, hissing, and dies down into the bare earth. Cristobal is already "
                 "running back into the smoke on the far side, because there were herders out there."),
            where="the fire line across the Field of Giants"),
    },
    quests=[
        dict(id="rq_cristobal_dry_season", title="Six Weeks Early", giver="taurajo_hunter_1", turn_in="taurajo_hunter_1",
             zone="Camp Taurajo",
             desc=("Cristobal fought wildfires in the hills above Valparaiso for twelve years, and in 2024 he spent four days "
                   "on the line above his mother's house while the city burned below. He landed in the Barrens in the "
                   "middle of a grass fire, in his yellow helmet, and he was the only one who walked out of it. Now the fire "
                   "is inside him, and he uses it to light people's camps and to teach a dozen young tauren at Camp Taurajo "
                   "how to cut a firebreak. The dry season has come six weeks early. Windrunner Kala has been out on the "
                   "plains to the south, and she's come back smelling of smoke."),
             objectives=[{"type": "dialogue", "topics": ["the_fire", "the_wind", "the_brigade"]}],
             accept=("You're with the fire man. Good, he'll want to hear this from somebody who's seen it, and he'll want "
                     "it fast."),
             done=("Tell him the Field of Giants, then, and tell him today, not tomorrow. He'll want his young ones cutting "
                   "the break by noon, I'd bet my bow on it. The camp's afraid of fire, you understand. A lot of us came "
                   "here because of fire, one way and another. He's the only reason anybody here sleeps in the dry season."),
             line=("Ask her where it's burning and which way the wind's going, hermano. I'll get the brigade's tools out, they "
                   "always leave the axes in a heap."),
             topics={
                 "the_fire": T(
                     "Where's the fire?",
                     "South, past the Field of Giants, where the grass is high and dry as tinder. It started two days ago, "
                     "lightning on the hills, and nobody was there to stop it while it was small. Now it's half a day wide "
                     "and moving. I watched it eat a whole herd's grazing in an hour. I've never seen grass burn like that."),
                 "the_wind": T(
                     "Which way is the wind blowing?",
                     "North, toward us, and it's been north for three days. If it holds, the fire reaches the Field of "
                     "Giants tomorrow and Taurajo the day after. There's nothing between the field and the camp but grass "
                     "and the herders' tents. Some of the herders are still out there with their kodo, and they don't know."),
                 "the_brigade": T(
                     "Is his brigade ready?",
                     "Twelve young ones, the oldest barely full grown, who've spent a season cutting practice breaks and "
                     "laughing at his terrible singing. They've never held a real fire. He says they're ready, and he says it "
                     "loudly, which is how he says everything. I've seen his face when he thinks nobody's looking, though."),
             }),
        dict(id="rq_cristobal_fire_line", title="Hold the Line", giver="taurajo_hunter_1", turn_in="taurajo_elder",
             zone="Southern Barrens",
             desc=("The firestorm is coming across the Southern Barrens toward Camp Taurajo, half a day wide on a north wind, "
                   "and it'll reach the Field of Giants by morning. Cristobal and his twelve young tauren have cut a break "
                   "across the field overnight, bare earth as wide as a road. Now they've got to hold it, while everything "
                   "running ahead of the fire comes straight at them. Some of the herders are still on the wrong side. "
                   "Hold the line with the brigade, and go back in with Cristobal when he goes."),
             objectives=[{"type": "fight", "target": "rq_cristobal_fire_line", "count": 1,
                          "label": "Hold the fire line across the Field of Giants"}],
             accept=("The Field of Giants by morning. Go, and bring the young ones home."),
             done=("Taurajo still stands. I watched from the roundhouse all day, the smoke coming up over the hills, and then it "
                   "stopped coming. They tell me the line held. They tell me that for the last hour, while the newcomer was "
                   "back in the smoke pulling herders out, the young ones held it on their own, with nobody telling them "
                   "what to do. Six herders and forty kodo came home. The fire man came back black from head to foot, "
                   "laughing. He's asked to speak with me."),
             line=("Hermano, when I go back in, the brigade holds without me. That's the whole point. Don't let them "
                   "follow me, cachai?"),
             topics={}),
        dict(id="rq_cristobal_brigade", title="Without Him", giver="taurajo_elder", turn_in="taurajo_elder",
             zone="Camp Taurajo",
             desc=("Camp Taurajo is standing, every tent, every pen, because a break cut overnight held a firestorm on the "
                   "Field of Giants. For the last hour of it Cristobal wasn't even on the line. He was back in the smoke "
                   "pulling herders out, and twelve young tauren held the fire on their own. Elder Longtread has called him "
                   "to the roundhouse, and he's standing there now, black with soot, with his helmet under his arm, more "
                   "nervous than he was in the fire. Hear what the elder has to say."),
             objectives=[{"type": "dialogue", "topics": ["the_brigade", "the_camp", "his_mother"]}],
             accept=("Come in, both of you, and sit. He's never once been inside the roundhouse, you know. He says he's not "
                     "the type."),
             done=("I told him what I've told nobody since we left the old city. That we came here because of fire, one way "
                   "and another, and that for three dry seasons we've slept because of him. I told him his brigade will be "
                   "Taurajo's own now, and that we'll send them to train the young ones at the Crossroads and Freewind if "
                   "he'll go with them. He cried, and laughed while he did it. Then he asked me if anybody here had a sack. "
                   "He says he has three years of letters to send his mother, if he ever finds out where she is."),
             line=("He wants to talk to me in there, hermano? I'd rather go back in the fire. Come with me, cachai, I "
                   "won't know what to say."),
             topics={
                 "the_brigade": T(
                     "How did the brigade do?",
                     "They held, every one of them. When he went back into the smoke, they wanted to follow him, every one of them, and the "
                     "oldest girl, Ayita, told them no, the line first, the way he taught them. They held the break for an "
                     "hour with wet hides and axes while the fire stood up on the other side taller than the roundhouse. "
                     "Not one of them ran."),
                 "the_camp": T(
                     "What does the camp think of him now?",
                     "We were afraid of fire before we came here, and he knows why, though he's never once asked. The first "
                     "season he arrived, the children ran when he lit his hands. Now they follow him round asking him to do "
                     "it again. After yesterday, the whole camp would follow him into a fire, and he'd tell them not to."),
                 "his_mother": T(
                     "Has he ever found his mother?",
                     "He writes to her every week, and he's never been able to send a single letter. He keeps them all in "
                     "a chest in his tent. He talks about her cooking, her house on a hill, her telling him to be careful, "
                     "every evening at the fire. I've told him the traders go everywhere. Somebody, somewhere, will know "
                     "her."),
             }),
    ],
)

# =====================================================================================================================
# CALLUM REID (Venomancer 20, Southern Barrens). Goal: to reach the bottom of the Caverns and meet what lives there. All
# the way down the Wailing Caverns, past everything; a great serpent at the bottom, old and enormous and sick with the
# dream-sickness, half mad with it; it bites him and he survives, and understands. Ending (profile): it can't be
# healed; he asks you to hold it while he does it quickly, the way he would for a sanctuary animal; an hour talking to
# it afterwards; he keeps going back in, quieter. Sad.
# =====================================================================================================================
RECRUITS["callum_venomancer"] = dict(
    level=20,
    ask=("Mate, I want to go all the way down the Wailing Caverns, past everything, right to the very bottom, and meet "
         "whatever lives there. I promised the Crossroads I'd never bring anything out alive again. I didn't promise "
         "I wouldn't go and say hello."),
    after=("Most interesting thing I've ever met, and I'm the one who had to do it. I sat with her an hour after, same "
           "as I sat with every animal I ever lost at the sanctuary. I'll still go down there. I'll just be a bit "
           "quieter about it, I reckon."),
    people=[],
    fights={},
    quests=[
        dict(id="rq_callum_promise", title="All the Way Down", giver="xr_tf_healer_aide", turn_in="xr_tf_healer_aide",
             zone="Crossroads",
             desc=("Callum kept reptiles at a sanctuary in Queensland for sixteen years, taipans and death adders mostly, "
                   "and he'll roll up his sleeves to show you the scars from every one that got him. Here he spent eighteen "
                   "months poisoning himself on purpose until nothing in the Barrens could kill him with a bite, and he goes "
                   "into the Wailing Caverns regularly and comes out reliably. The one time he brought something out alive, "
                   "the Crossroads made him promise never to do it again. Now he wants to go all the way to the bottom and "
                   "meet whatever lives there. Aide Morrowhoof made him make the promise, and she'd like a word first."),
             objectives=[{"type": "dialogue", "topics": ["the_promise", "the_caverns", "the_sickness"]}],
             accept=("He's going down there again, isn't he? All the way this time, by the look on his face. Sit, I'm not "
                     "letting either of you go without hearing this."),
             done=("Go on, then, and keep your word to me, both of you. Nothing comes out of that cave alive on a lead. If "
                   "you find what's at the bottom, and if it's sick the way the druids say everything down there is, you "
                   "may have to make a hard choice. He's the gentlest creature I've met with that many scars. I'd rather "
                   "he didn't make that choice alone."),
             line=("Ask her what she's heard about the bottom. I'll be over here talking to my scorpion, he gets nervous "
                   "before a big trip."),
             topics={
                 "the_promise": T(
                     "What did Callum promise the Crossroads?",
                     "Last spring he came up out of the Caverns with a deviate raptor on a rope, a young one, because he said "
                     "it was lost and frightened and he could calm it down. It calmed down in the middle of the Crossroads "
                     "market and ate a goblin's cart. Nobody was hurt, but it was close. I made him swear on his scorpion "
                     "never to bring anything up out of there alive again."),
                 "the_caverns": T(
                     "What's at the bottom of the Wailing Caverns?",
                     "Nobody knows for sure, because nobody's come back from the very bottom to tell us. The druids of the "
                     "Fang went down there to heal the land, and the land made them into what they are now. The tauren tell "
                     "stories of a great serpent, older than the caves, that sleeps at the bottom and dreams. The stories are "
                     "old. They're not happy stories."),
                 "the_sickness": T(
                     "What's the dream-sickness?",
                     "Something in the Caverns gets into you when you sleep there, into your dreams, and you wake up wrong, "
                     "and then you don't wake up. It's what turned the druids. It's in the animals too, every deviate thing "
                     "in there's sick with it, half mad, which is why they're so dangerous. If a great serpent's been dreaming down there in it for a hundred years, I don't like to think what it's become."),
             }),
        dict(id="rq_callum_descent", title="Past Everything", giver="sb_thornwatch", turn_in="xr_tf_healer_aide",
             zone="Wailing Caverns",
             desc=("The Wailing Caverns go down a long way, and everything in them is sick with the dream: the deviate "
                   "raptors, the pythons, and the Druids of the Fang who went down to heal the land and were changed by it. "
                   "Callum wants to reach the bottom, and he wants to get past everything on the way without killing more "
                   "than he has to. Lady Anacondra and Lord Cobrahn hold the deep passages, and they won't let anybody by. "
                   "Get him past them, all the way down, to where the tauren say the great serpent sleeps. Callum's been humming the whole way down, which he says calms the pythons."),
             objectives=[{"type": "kill", "target": "Lady Anacondra", "count": 1, "zone": "wailing_caverns"},
                         {"type": "kill", "target": "Lord Cobrahn", "count": 1, "zone": "wailing_caverns"},
                         {"type": "kill", "target": "Druid of the Fang", "count": 4, "zone": "wailing_caverns"}],
             accept=("Mind the druids, they don't know they're sick. That's what makes them so hard to talk to."),
             done=("You came up, both of you, and you look like you've seen something. He says you got past the druids and "
                   "into the deep water, and that there's a passage at the very bottom you didn't go into yet, because "
                   "something enormous was breathing in it. He came straight up here to tell me, because he promised he'd "
                   "tell me first. He's going back down. I can see it. I'm not going to try to stop him."),
             line=("Quiet as you can, mate. These things aren't evil, they're sick and they're frightened, and we're "
                   "enormous. Only the ones that won't let us past."),
             topics={}),
        dict(id="rq_callum_great_serpent", title="The Thing at the Bottom", giver="sb_thornwatch",
             turn_in="xr_tf_healer_aide", zone="Wailing Caverns",
             desc=("At the very bottom of the Wailing Caverns, in a passage full of black water, something enormous has been "
                   "breathing for a hundred years. The tauren call it the great serpent, older than the caves, and it's "
                   "been dreaming in the sickness the whole time. Callum's going in to meet it. He's rolled down his "
                   "sleeves for once, and he's checked his snake hook three times, and he's told you that if it bites him "
                   "you're not to do anything stupid. He's not going in to kill it. He's going in to understand it, and "
                   "then he'll decide."),
             objectives=[{"type": "kill", "target": "Dreadfang", "count": 1, "zone": "wailing_caverns",
                          "label": "Hold the great serpent at the bottom of the Caverns for Callum"}],
             accept=("Bring him back up, whatever happens down there. Promise me that."),
             done=("He came up carrying nothing, and he sat on my step for an hour without saying anything, which I've never "
                   "seen him do. Then he told me. It was a serpent as long as the Crossroads, older than anything, sick with "
                   "the dream right through, in agony and half mad. It bit him, and he lived, barely, and while it had hold "
                   "of him he understood it. It couldn't be healed. He asked you to hold it while he did it quickly, the way "
                   "he'd have done for an animal at his sanctuary. Then he sat with it an hour in the dark, talking to it."),
             line=("If she bites me, let her. I'll be fine, probably. Don't kill her unless I ask. I need to understand "
                   "her first, mate, that's the whole point."),
             topics={}),
    ],
)

# =====================================================================================================================
# GIORGI BERIDZE (Primalist 21, Tarren Mill). Goal: a herd, and to stop walking down to nothing. Tarren Mill's sheep
# keep being taken from the hills; he clears the hills and the mill gives him the flock for the summer. Ending
# (profile): in autumn, on the right day, he brings the flock down with the bell untied and ringing; nobody's waiting;
# every autumn he'll ring it, so if they're near, they'll hear. Still unknown.
# =====================================================================================================================
RECRUITS["giorgi_primalist"] = dict(
    level=21,
    ask=("The mill's sheep go missing from the hills, one a night. No blood, no wool on the thorns. Something takes them. "
         "I clear the hills, I keep the flock up there all summer, I keep it safe. Reed will listen if you ask him with "
         "me."),
    after=("I'll bring them down every autumn, on the right day, with the bell ringing. If Nino and the girls are anywhere "
           "near, they'll hear it. It's a good bell, it carries. I'm still listening."),
    people=[],
    fights={
        "rq_giorgi_rustlers": dict(
            zone="Eastern Hillsbrad", sub="Gavin's Naze", level=23, scales=True,
            waves=[["Syndicate Bandit", "Syndicate Bandit"],
                   ["Syndicate Spellbinder", "Syndicate Bandit", "Syndicate Bandit"],
                   ["Syndicate Spellbinder", "Syndicate Spellbinder", "Syndicate Bandit"]],
            intro=("The trail of cut fences and quiet hoofprints ends at the Syndicate camp on Gavin's Naze, where eleven "
                   "of Tarren Mill's sheep are penned behind a wagon, waiting to be driven to Durnholde. Giorgi stands up "
                   "out of the bracken and doesn't hide."),
            between=["The Syndicate's men come out from the wagons with their knives, and Giorgi says, slowly, that the "
                     "sheep are going home.",
                     "Their spellbinders try to put the flock to sleep and scatter it at once, and Giorgi whistles, once, "
                     "and every sheep in the pen turns to face him."],
            won=("The camp's broken. Giorgi opens the pen and walks out first, and the sheep follow him in a line down the "
                 "hill without anybody driving them, like they've been waiting for him all along."),
            where="the Syndicate's camp on Gavin's Naze"),
    },
    quests=[
        dict(id="rq_giorgi_missing_sheep", title="No Blood on the Thorns", giver="tarren_mill_miller",
             turn_in="tarren_mill_miller", zone="Tarren Mill",
             desc=("Giorgi kept sheep on the high pastures above Kazbegi in the Caucasus, half the year alone in the mountains "
                   "and half at home with his wife Nino and their two girls in the village below. He landed in the hills "
                   "above Hillsbrad with the lead ewe's bell in his hand, and the flock and the dog were gone. He's knotted "
                   "the bell to his belt so it can't ring, and every autumn on roughly the right day he walks down to lower "
                   "ground for no reason anybody can see. He wants a herd, and nobody takes him seriously. Now Tarren Mill's "
                   "sheep are disappearing from the hills one a night, and Miller Aldous Reed is beside himself."),
             objectives=[{"type": "dialogue", "topics": ["the_losses", "the_trail", "giorgis_offer"]}],
             accept=("The shepherd with the bell he never rings. He's been up on my hill reading the grass all week."),
             done=("Go and find them, then, and if he brings my sheep home, I'll give him the whole flock to keep for the "
                   "summer, on the high pasture, the way he's been asking. The Forsaken won't go up there, and my sister's "
                   "lads are useless with sheep. He's never once asked me for anything else, you know, in three years. He "
                   "just asks for the flock, every spring, very politely, and every spring I say no."),
             line=("You ask him, please. When I ask, he hears a foreigner who talks slow. When you ask, he hears a question."),
             topics={
                 "the_losses": T(
                     "What's been happening to the sheep?",
                     "One a night for a month, then two, then four last night, all from the high fold. No blood, no wool on "
                     "the thorns, no tracks of anything that eats sheep. They're just gone in the morning, and the fold's "
                     "gate is shut. My sister thinks it's the dead. The dead in this town have better things to do."),
                 "the_trail": T(
                     "Is there any trail to follow?",
                     "Your shepherd went up at dawn and came back with a cut fence post and a face like thunder. He says the "
                     "fences are cut, not broken, and that there are hoofprints going away from the fold in a line, quiet, "
                     "like sheep that are being driven by somebody who knows how. He says it's people, not beasts. He says "
                     "it like he's known it a long time."),
                 "giorgis_offer": T(
                     "What is Giorgi offering?",
                     "He says if he clears the hills of whoever's doing it, he'll take my flock up to the high pasture himself "
                     "for the summer and keep it safe, every last ewe. He's asked me that every spring for three years, and "
                     "I've always said no, because who gives a flock to a man nobody knows? I've been watching him on that "
                     "hill all week, though. I've never seen anybody read grass like that."),
             }),
        dict(id="rq_giorgi_rustlers", title="Driven by Somebody Who Knows How", giver="tarren_mill_miller",
             turn_in="tarren_mill_miller", zone="Eastern Hillsbrad",
             desc=("The fences on Tarren Mill's high fold were cut, not broken, and the sheep were driven away in a quiet line "
                   "by somebody who knew how. Giorgi followed the trail at dawn across the hills to Gavin's Naze, where the "
                   "Syndicate keeps a camp, and he came back sure. They're taking the mill's sheep to sell at Durnholde, a "
                   "few at a time so nobody notices. Go up to the Naze with him and bring the flock home. He says the sheep "
                   "will follow him if he can get to them."),
             objectives=[{"type": "fight", "target": "rq_giorgi_rustlers", "count": 1,
                          "label": "Bring Tarren Mill's sheep home from Gavin's Naze"}],
             accept=("The Syndicate, of all people. I'd have sworn they only stole things that didn't bleat."),
             done=("Eleven of my sheep, home, walking down the hill behind him in a line like they were his own, and not a "
                   "dog among them. I've never seen anything like it. He didn't drive them, he just walked, and they came. "
                   "The flock's his for the summer, the whole high pasture, I said so and I meant it. He took them up this "
                   "morning. He's untied that bell of his from his belt, and he hung it on my lead ewe."),
             line=("They follow the one who walks first. Clear me a path to the pen, and I'll walk them home. Slowly, "
                   "so nobody falls."),
             topics={}),
        dict(id="rq_giorgi_autumn", title="The Right Day", giver="tarren_mill_miller", turn_in="tarren_mill_miller",
             zone="Eastern Hillsbrad",
             desc=("Giorgi kept the mill's flock on the high pasture all summer, and not one ewe was lost. Now the autumn's "
                   "come, and on the right day, the day he's walked down to lower ground every year for three years, he's "
                   "bringing the flock down for the first time. The old bell from Kazbegi hangs on the lead ewe's neck, "
                   "untied, ringing. In Kazbegi, Nino and the girls would be waiting at the bottom of the path. Walk the "
                   "flock down to Tarren Mill with him."),
             objectives=[{"type": "explore", "target": "Eastern Hillsbrad", "sub": "Tarren Mill", "radius": 6,
                          "count": 1, "label": "Bring the flock down to Tarren Mill with Giorgi"}],
             accept=("He's coming down today, then. I could hear that bell from the mill an hour ago."),
             done=("He brought every one of them down, fat and well, with that bell ringing so you could hear it across the "
                   "valley. He stood at the bottom of the path a long time afterwards, looking back up the hill. There was "
                   "nobody there to meet him, and I think he knew there wouldn't be. Then he told me that every autumn he'll "
                   "bring the flock down on this day and ring the bell, so that if his family's anywhere near, they'll hear "
                   "it. The flock's his, for as long as he wants it. I'd like him to stay."),
             line=("Listen to it, how far it goes. In Kazbegi you could hear this bell from the village. Walk down with "
                   "me, slowly."),
             topics={}),
    ],
)

# =====================================================================================================================
# CAMILLE ROUSSEL (Ranger 22, the Wailing Caverns). Goal: to find out what happened to Theo, though she'd never say it
# that way. A goblin trader complains about a French courier for a rival company who won't take a message he hasn't
# read; the road he's mapped as well; an ambush in the Barrens. Ending (profile): it's Theo, alive and just as
# annoying; the swapped shift, and he laughs and says he was always going to take the Part-Dieu road; they argue about
# the fastest route to the Crossroads the whole way back. Happy.
# =====================================================================================================================
RECRUITS["camille_ranger"] = dict(
    level=22,
    ask=("Kravel's whining about some French courier who works for a rival outfit, delivers faster than anybody and won't "
         "carry a message he hasn't read, yes? I want to see this courier. Just to see. Don't make a face, putain, I "
         "can see you making it."),
    after=("He says the Gold Road's faster than the Southfury crossing, and he's wrong, and I'm going to prove it every "
           "single week until one of us dies of old age. Don't tell anybody I'm happy, yes? I've got a reputation, "
           "allez."),
    people=[
        ("rq_theo_roussel", "Courier Theo Roussel", "Crossroads", 46, 34, "human", "male", 7,
         "Is there a package for you? If not, then out of my way, I've got eleven stops and the goblins time me with a sand glass, so allez, allez."),
    ],
    fights={
        "rq_camille_ambush": dict(
            zone="Central Barrens", sub="Raider's Rest Oasis", level=24, scales=True,
            waves=[["Bandit Outrider", "Bandit Cutthroat"],
                   ["Raider's Rest Smuggler", "Bandit Cutthroat", "Bandit Outrider"],
                   ["Bandit Bombardier", "Bandit Cutthroat", "Bandit Cutthroat"]],
            intro=("A courier's bicycle is lying on its side in the road by the oasis, its wheel still spinning, and the "
                   "bandits have a lanky young man on his knees by the water. Camille stops dead, and then she's off the "
                   "road and running before you've seen his face."),
            between=["More of them come out from behind the smugglers' wagons, and Camille is shouting at the courier in "
                     "French, and he's shouting back at her, and they're both furious.",
                     "A bombardier lights a fuse on the rocks above, and Camille puts an arrow through it without breaking "
                     "stride, swearing the whole time."],
            won=("The bandits scatter into the grass. The courier gets up off his knees, looks at Camille, and says, in "
                 "French, very calmly, that she's late."),
            where="the road by Raider's Rest Oasis, where the courier's been ambushed"),
    },
    quests=[
        dict(id="rq_camille_courier", title="He Reads Every Message", giver="razorhill_goblin_trader",
             turn_in="razorhill_goblin_trader", zone="Razor Hill",
             desc=("Camille was a bike courier in Lyon for nine years, the fastest in the city, twenty two minutes from the "
                   "Croix-Rousse to Villeurbanne on a fixed gear she'd built twice. Her little brother Theo rode for the "
                   "same company. On the morning of the Integration he was riding the Part-Dieu road, because she'd swapped "
                   "shifts with him the night before so she could sleep in. She's said this out loud twice and regretted it "
                   "both times. She's never looked for him on the lists. Kravel Coinsnatch, Razor Hill's goblin trader, "
                   "has been complaining all week about a French courier, and Camille has gone very quiet."),
             objectives=[{"type": "dialogue", "topics": ["the_courier", "his_habits", "his_road"]}],
             accept=("Oh, now she wants to talk to me. All year she's ignored me, and now there's a Frenchman in it, she's "
                     "all ears."),
             done=("He rides the Southfury crossing down past Raider's Rest, twice a week, every week, and he's due through "
                   "there today, if the bandits at the oasis haven't caught up with him yet, which between you and me "
                   "they've been trying to. I'd go now, if I were her. I'm only saying it because he owes me a sand glass."),
             line=("You ask him, yes? I'm busy drawing a map. Don't look at me, I'm drawing a map."),
             topics={
                 "the_courier": T(
                     "Tell me about this French courier.",
                     "Tall, skinny, mouth on him like a dockhand, rides some kind of two wheeled contraption he built out of a "
                     "cart axle and spite. Works for the Steamwheedle's rival, out of Ratchet. Delivers faster than anybody in "
                     "the Barrens, including me, which is a disgrace, and I've told him so. Rides like the road owes him money."),
                 "his_habits": T(
                     "What's this about reading messages?",
                     "He won't carry a letter he hasn't read, won't do it, not for any money. Says he needs to know it's not a "
                     "threat or a death notice before he carries it, because he's had to carry one of each and won't ever do "
                     "it blind again. Very bad for business. Half my clients only use him because he's honest about it. "
                     "Your friend went white as paper when I told her that part."),
                 "his_road": T(
                     "Which road does he ride?",
                     "Ratchet to the Crossroads by the Southfury crossing and down past Raider's Rest Oasis, which nobody sane "
                     "does, because the bandits at the oasis eat couriers. He says it's the fastest road in the Barrens. Your "
                     "friend's been riding exactly the same road for a year, I've seen her map of it. She says it's the fastest "
                     "too. That's not a coincidence, is it?"),
             }),
        dict(id="rq_camille_ambush", title="The Fastest Road", giver="razorhill_goblin_trader", turn_in="rq_theo_roussel",
             zone="Central Barrens",
             desc=("The French courier rides the Southfury crossing past Raider's Rest Oasis twice a week, because it's the "
                   "fastest road in the Barrens, and the bandits at the oasis have been trying to catch him for a month. "
                   "Camille rides exactly the same road, and she's mapped every stone of it, and she's never once met him "
                   "on it. She hasn't said his name out loud. She's gone off down the road so fast you'll have to run to keep "
                   "up. If the bandits have caught him, get him out."),
             objectives=[{"type": "fight", "target": "rq_camille_ambush", "count": 1,
                          "label": "Get the courier out of the ambush at Raider's Rest"}],
             accept=("Go, go, before she leaves you behind. And tell the Frenchman he owes me a sand glass."),
             done=("You're late, Camille. Three years, and you're late, of course you are, you were always late, you swapped "
                   "a shift so you could sleep in and now look at you. Who's this, your friend? You have friends? Allez, "
                   "help me get my bicycle up, the wheel's out of true and I'm not letting her touch it. She'll say she "
                   "trued it better than me, and she'll be right, and I'll never hear the end of it."),
             line=("Keep up, yes? I'm not waiting. If that's him, I'm not waiting for anybody, putain."),
             topics={}),
        dict(id="rq_camille_swapped_shift", title="The Part-Dieu Road", giver="rq_theo_roussel",
             turn_in="rq_theo_roussel", zone="Crossroads",
             desc=("Theo Roussel is alive. He landed somewhere else entirely, became a courier again because what else would "
                   "he do, and for three years he's been reading every message he carries for exactly the reason Camille "
                   "reads hers. They've walked his bicycle all the way back to the Crossroads arguing about spokes. Now "
                   "they're sitting on the edge of the well, and Camille has gone quiet again, and Theo keeps looking at her "
                   "sideways. Talk to Theo."),
             objectives=[{"type": "dialogue", "topics": ["the_landing", "the_messages", "the_shift"]}],
             accept=("Sit down, my sister's friend. She's about to say something serious, I can tell, she's got her serious "
                     "face on, the one she uses for flat tyres."),
             done=("She told me about the shift. She told me she swapped it to sleep in, and that she thought she'd killed me "
                   "on the Part-Dieu road, and that she's thought it every day for three years. I laughed at her, I'm sorry, I "
                   "did. I was always going to take the Part-Dieu road, it's the best road in Lyon, I'd have swapped with her "
                   "myself if she'd asked. Then we argued about the fastest way back to the Crossroads, which is the Gold "
                   "Road, and she's wrong. She hasn't stopped smiling. Don't tell her I told you."),
             line=("I'm going to tell him something. Don't watch, yes? Look at the sky or something. It's very interesting, "
                   "the sky."),
             topics={
                 "the_landing": T(
                     "Where did you land, Theo?",
                     "On a beach near Ratchet, still on my bicycle, still pedalling, into the sea. I rode out again, soaking, "
                     "and the goblins on the dock laughed so much one of them offered me a job. I've been carrying things for "
                     "goblins ever since. It's exactly the same as Lyon, except the clients are greener and the hills are "
                     "worse."),
                 "the_messages": T(
                     "Why do you read every message?",
                     "The first winter I carried a letter for a woman that told her her husband was dead. I didn't know what "
                     "it said, and I handed it to her and watched her read it, and then I had to ride away. I swore I'd never "
                     "carry one blind again. Camille says she does the same, exactly the same, for the same reason. We never "
                     "talked about anything, the two of us, and it turns out we didn't need to."),
                 "the_shift": T(
                     "What happened with the swapped shift?",
                     "She swapped my shift so she could sleep in, the night before, and I took the Part-Dieu road that morning, "
                     "and then the world ended. She's carried that like a sack of stones for three years, she just told me. I "
                     "never once thought of it. I always took the Part-Dieu road if I could get it. It's the best road in Lyon, "
                     "everybody knows that."),
             }),
    ],
)

# =====================================================================================================================
# LIAM HARTIGAN (Sun Cleric 23, Ashenvale East). Goal: a crew that can do it without him. A wave of corruption worse than
# anything before, and for once he asks for help; three villagers trained on his four-line protocol; the two kids
# missing into the corrupted forest, and this time he lets you come. Ending (profile): the crew handled it; the girl
# asleep against his arm, his first night's sleep in three years; he takes the children in; the protocol, five lines
# now, one about not going in alone. Happy.
# =====================================================================================================================
RECRUITS["liam_suncleric"] = dict(
    level=23,
    ask=("Mate, it's coming through the village again, the corruption, and it's worse than anything I've seen. I can't do "
         "it on my own this time. That's hard to say out loud, so I'll only say it once. Will you come?"),
    after=("Five lines now, the protocol. The fifth one says nobody goes in alone, and I wrote it about myself. Kurz and "
           "Ishka are asleep in the next room. I slept last night, mate, the whole night, sitting up against a wall. "
           "First time since 2019."),
    people=[
        ("rq_elder_morgha", "Elder Varza", "Ashenvale East", "Warsong Lumber Camp", None, "orc", "female", 3,
         "The demon blood's still coming out of some of us, slow, like a splinter. The newcomer with the sun in his "
         "hands sits with the ones it's worst in."),
    ],
    fights={
        "rq_liam_wastes": dict(
            zone="Ashenvale East", sub="The Demon Wastes", level=25, scales=True,
            waves=[["Fel Imp", "Fel Imp"],
                   ["Felstalker", "Demonspawn Grunt", "Fel Imp"],
                   ["Felstalker", "Felstalker", "Demonspawn Grunt"]],
            intro=("The corruption comes up out of the Demon Wastes like smoke, and the things that live in it come with it, "
                   "straight for the village. Behind you, three villagers Liam trained this morning are kneeling over the "
                   "sick with shaking hands."),
            between=["Liam holds the line with the sun in both hands and doesn't once look back at his crew. He's told them "
                     "what to do, and he's trusting them to do it.",
                     "The felstalkers come last, and Liam calls out a protocol line to the village without turning round, "
                     "and somebody behind you calls it back, steady."],
            won=("The corruption falls back into the Wastes. Liam turns round to the village for the first time, and every "
                 "sick villager is breathing, and his crew is still kneeling there, working. Then somebody shouts that the "
                 "children are gone."),
            where="the edge of the Demon Wastes, between the corruption and the village"),
        "rq_liam_kids": dict(
            zone="Ashenvale East", sub="Satyr's Throne", level=25, scales=True,
            waves=[["Satyr Trickster", "Satyr Trickster"],
                   ["Satyr Soulstealer", "Satyr Trickster"],
                   ["Satyr Ravager", "Satyr Soulstealer"]],
            intro=("The children's footprints go into the corrupted forest toward the satyrs' ground, and the tricksters "
                   "have been leading them deeper with voices that sound like their mother's. Liam goes in, and for once he "
                   "says come on, mate, and means it."),
            between=["A soulstealer has the boy by the arm, and Liam's voice drops lower and slower, the crisis voice, as he "
                     "tells the boy to look at him and nobody else.",
                     "The ravager comes out of the dark between you and the girl, and Liam puts himself in front of her "
                     "without thinking, and lets you take the other side."],
            won=("The forest goes quiet. Liam carries the girl, and the boy walks holding your hand and doesn't let go once "
                 "the whole way back."),
            where="the satyrs' ground in the corrupted forest"),
    },
    quests=[
        dict(id="rq_liam_wave", title="Four Lines", giver="rq_elder_morgha", turn_in="rq_elder_morgha",
             zone="Ashenvale East",
             desc=("Liam fought bushfires and then drove ambulances in New South Wales for seventeen summers, and in 2019 the "
                   "fires took two of his crew and something in him with them. He hasn't slept through a night since. Here "
                   "the sun answers him the way a good crew does, and he works the village by the Warsong camp, where the "
                   "demon blood burns out of the orcs slowly and nobody has a protocol for it. He's written one. It's four "
                   "lines long and wrong in at least one place, and it's the only one there is. Now a wave of corruption is "
                   "coming, worse than anything, and for once he's asked for help. Elder Varza will tell you what's coming."),
             objectives=[{"type": "dialogue", "topics": ["the_wave", "the_protocol", "the_children"]}],
             accept=("You're the one he asked. He's never once asked anybody for anything in fourteen months, so I'd like "
                     "to look at you properly."),
             done=("Three of ours have stood up to learn his four lines this morning: my nephew Durg, old Tasha, and the "
                   "smith's girl, who faints at blood but says she'll get over it. He drilled them for an hour, calm as "
                   "anything, and then he went white and sat down by himself. I think teaching them was harder than the "
                   "fighting will be. Stand with him at the edge of the Wastes. He'll want to look forward, not back."),
             line=("Ask her about the wave, would you? I'll get the three volunteers lined up. They're terrified, and "
                   "honestly, mate, so am I."),
             topics={
                 "the_wave": T(
                     "What's coming tonight?",
                     "The corruption rises out of the Demon Wastes every season, like a tide, and it brings the old fever back "
                     "into the ones it touches. This season it's higher than I've ever seen it, and it's coming tonight. "
                     "There are twenty in the village with the blood still in them. Last season he had six to sit with, and "
                     "he did it alone, and it nearly broke him."),
                 "the_protocol": T(
                     "What's his protocol?",
                     "Four lines, scratched on a board by the well. Keep them warm, keep them talking, keep the light on the "
                     "chest, and never let them sleep till the fever turns. He says one of the lines is wrong and he doesn't "
                     "know which. It's the only thing anybody's ever written down for us. Our own shamans only ever told us "
                     "to pray."),
                 "the_children": T(
                     "Who are the children he looks after?",
                     "Kurz and Ishka, brother and sister, eight and six. Their mother didn't come out of the corruption last "
                     "winter, and he sat with her till the end. He's been bringing them their supper every night since, and "
                     "teaching the boy card tricks, and plaiting the girl's hair badly. Everybody in this camp can see what's "
                     "happened, except him."),
             }),
        dict(id="rq_liam_wastes", title="The Crew", giver="rq_elder_morgha", turn_in="rq_elder_morgha",
             zone="Ashenvale East",
             desc=("The corruption is rising out of the Demon Wastes tonight, higher than anybody's ever seen it, and twenty "
                   "villagers have the old fever coming back into them. Liam has trained three of them on his four lines this "
                   "morning: Durg, old Tasha and the smith's girl who faints at blood. They'll treat the sick, and Liam will "
                   "hold the line at the edge of the Wastes with you, and he won't look back at them once, because that's how "
                   "you trust a crew. The smith's girl has been sick twice already, and she's still there. Hold the line, and let them work."),
             objectives=[{"type": "fight", "target": "rq_liam_wastes", "count": 1,
                          "label": "Hold the edge of the Demon Wastes while Liam's crew works"}],
             accept=("Go on, then. The three of them are at the well with their hands shaking. They'll steady once it starts."),
             done=("Every one of the twenty is breathing, and the crew did it, all of it, and the smith's girl didn't faint "
                   "once. But Kurz and Ishka are gone. They slipped out while everybody was busy, and their tracks go into the "
                   "forest toward the satyrs, where the voices are. The children say they hear their mother out there some "
                   "nights. He's already pulling his boots back on. This time he looked at you before he went."),
             line=("I'm not looking back, mate. They know what to do. If I look back, they'll think I don't believe they "
                   "can."),
             topics={}),
        dict(id="rq_liam_kids", title="Not Alone", giver="rq_elder_morgha", turn_in="rq_elder_morgha",
             zone="Ashenvale East",
             desc=("Kurz and Ishka slipped out of the village while everybody was fighting the corruption, and their tracks "
                   "go into the corrupted forest toward the satyrs' ground, where the tricksters call in voices that sound like "
                   "people you've lost. The children have been hearing their mother out there for weeks. Liam has gone in alone "
                   "after people a hundred times. This time he turned round at the edge of the trees and asked you to come. Go "
                   "in with him and bring them home."),
             objectives=[{"type": "fight", "target": "rq_liam_kids", "count": 1,
                          "label": "Bring Kurz and Ishka home from the satyrs' ground"}],
             accept=("Bring them home. All four of you."),
             done=("You brought them home, and the crew had the whole village settled by the time you came back. Ishka fell "
                   "asleep against his arm by the fire, and he didn't move all night, not once, sitting up against the wall "
                   "with his eyes shut. I've never once seen him sleep. In the morning we asked him to take the children in. "
                   "He said yes before I'd finished asking. Then he went to the board by the well and scratched a fifth line on "
                   "his protocol. It says nobody goes in alone."),
             line=("Come on, mate. With me, this time. I've gone in on my own enough times to know I shouldn't."),
             topics={}),
    ],
)

# =====================================================================================================================
# ORLANDO RIVERA (Witch Doctor 23, the Shadowpine Altar). Goal: to find out if he can get home. The Puerto Rican trader
# in Booty Bay who told him the island came through, with more to say; it came through whole, far across a sea no ship
# has crossed; the farthest point any ship will sail, and the sea turns you back and nearly sinks you. Ending (profile):
# he can't get home; the rail; he takes the next building he's offered and his hands don't shake; Casa Rivera, an empty
# chair for Don Beni, and everybody who sits in it is family. Sad.
# =====================================================================================================================
RECRUITS["orlando_witchdoctor"] = dict(
    level=23,
    ask=("Papi, I found him, the trader who told me the island came through. He's in Booty Bay, and the message he sent "
         "says he's got more to tell me. I'd like you there when he tells it, because I've got a feeling about it."),
    after=("Casa Rivera, I'm calling it, after Mami's house in Santurce. There's a chair in the corner for Don Beni, and "
           "nobody sits in it but whoever needs it most. Everybody who sits in my chairs is family now, papi. It's the "
           "only family I can reach, so I'm keeping all of them."),
    people=[
        ("rq_wilfredo_ocasio", "Trader Wilfredo Ocasio", "Booty Bay", 44, 30, "human", "male", 12,
         "Coffee from the south, salt from the north, and gossip from everywhere, at a fair price. Sit, have a cafecito, "
         "you look like somebody who's crossed water to get here."),
    ],
    fights={
        "rq_orlando_far_sea": dict(
            zone="Southern Stranglethorn", sub="The Drowned Coast", level=40, scales=True,
            waves=[["Saltscale Salvager", "Saltscale Salvager"],
                   ["Saltscale Reaver", "Saltscale Siren", "Saltscale Salvager"],
                   ["Saltscale Siren", "Saltscale Reaver", "Saltscale Reaver"]],
            intro=("At the farthest point Wilfredo's captain will sail, the sea turns black and starts to climb, and the "
                   "things that sink ships come up over the rails. Orlando stands at the bow with his razor in his teeth and "
                   "the spirits in his hands."),
            between=["The ship heels over in a wave as tall as a house, and the reavers climb aboard with it. Orlando "
                     "shouts at the captain to keep going, and the captain shouts back that he can't.",
                     "A siren sings from the water, and the whole crew turns toward her. Orlando sings louder, a bolero, "
                     "badly, and the crew turns back."],
            won=("The ship limps back toward the coast, half its rigging gone, with the sea still climbing behind it. "
                 "Orlando stands at the stern rail looking at the place where the horizon was, and doesn't move."),
            where="the farthest point a ship will sail, where the sea turns back"),
    },
    quests=[
        dict(id="rq_orlando_trader", title="The Island Came Through", giver="rq_wilfredo_ocasio",
             turn_in="rq_wilfredo_ocasio", zone="Booty Bay",
             desc=("Orlando cut hair in Santurce for eleven years, in a shop where the neighbourhood came to talk, and his whole "
                   "family lived within four streets of it: his mother, his sister Yari, Don Beni who came in for a cut every "
                   "week whether he needed one or not. He landed on Fenris Isle with his pearl handled razor in his sleeve, and "
                   "he was running a chair in a tent within a month. He's always said his family's fine, because a Puerto "
                   "Rican trader once told him the island came through whole. It's thin, and everybody lets him have it. Now "
                   "he's found the trader, in Booty Bay, and the trader says he's got more to tell."),
             objectives=[{"type": "dialogue", "topics": ["the_island", "the_sea", "the_voyage"]}],
             accept=("You must be the barber, sientate, sit down. I've been waiting a year for you to come and find me, and I've been "
                     "dreading it a little, I'll be honest."),
             done=("My captain will take you as far as he'll go, which is the farthest anybody goes, and then he'll turn round, "
                   "because he wants to live, and so do I. I told your barber that, and he just smiled and said he'd like to "
                   "see it with his own eyes. I know that smile. My father had it, the day he bought a boat he couldn't afford."),
             line=("You ask him, papi, I'll only cry. I've been crying since I read his message, and I haven't even heard "
                   "anything yet."),
             topics={
                 "the_island": T(
                     "Did Puerto Rico really come through?",
                     "Whole, mi hermano, the whole island, from Rincon to Fajardo, I saw it with my own eyes from the deck of a "
                     "ship. The lights of San Juan at night, the hills, the smoke from the kitchens. People on the beaches waving. "
                     "We got close enough to hear a radio playing salsa across the water. I've never told anybody that last "
                     "part, because nobody would believe me."),
                 "the_sea": T(
                     "Why has nobody reached it?",
                     "Because the sea between here and the island's full of things that sink ships, and it doesn't let anybody "
                     "through. Storms out of a clear sky. Water that climbs. Things that come up over the rails at night. My "
                     "ship got closer than any other has, and we lost half the crew getting back. No ship's tried since. No "
                     "captain will."),
                 "the_voyage": T(
                     "Can anyone take him there?",
                     "My captain will take him as far as the line, the farthest point any ship sails, where the water turns "
                     "black. Past that, nobody goes. Your barber wants to try anyway, he says he has to see it, the place where "
                     "the sea stops letting you. I understand him. I wish I didn't."),
             }),
        dict(id="rq_orlando_far_sea", title="Where the Sea Turns Back", giver="rq_wilfredo_ocasio",
             turn_in="rq_wilfredo_ocasio", zone="Southern Stranglethorn",
             desc=("Wilfredo's captain has agreed to sail out to the farthest point any ship will go, past the Drowned Coast, "
                   "where the water turns black and starts to climb. Beyond it, somewhere, is the whole island of Puerto Rico, "
                   "lights and hills and kitchens, and Orlando's family in it. Nobody's ever got through. Orlando insists on "
                   "trying, because he says he has to see the place where the sea stops letting you. Sail with him, and keep "
                   "the ship afloat when the sea pushes back."),
             objectives=[{"type": "fight", "target": "rq_orlando_far_sea", "count": 1,
                          "label": "Keep the ship afloat at the farthest point"}],
             accept=("Hold on to something, the both of you, and don't listen to anything that sings."),
             done=("We made it back, just, and I'll be patching that ship till spring. My captain says he's never seen the sea "
                   "climb like that, and he's seen it twice. Your barber stood at the stern the whole way home, looking back. He "
                   "didn't say a word. Not to me, not to the crew, not even to the spirits he talks to. Go and stand with him at "
                   "the rail. I'd go myself, but I've already stood where he's standing."),
             line=("I've got to see it, papi. Just once, with my own eyes, the place where I can't go any further. Then "
                   "I'll know."),
             topics={}),
        dict(id="rq_orlando_the_rail", title="Casa Rivera", giver="rq_wilfredo_ocasio", turn_in="rq_wilfredo_ocasio",
             zone="Booty Bay",
             desc=("The ship's back in Booty Bay with half its rigging gone, and Orlando has been standing at the end of the "
                   "pier for an hour, looking out at the sea. His family is probably alive, all of them, on an island he can "
                   "never reach. He hasn't cried, which isn't like him. Wilfredo has brought two cups of coffee down the pier "
                   "and stopped halfway, unsure whether to go on. Talk to Wilfredo."),
             objectives=[{"type": "dialogue", "topics": ["the_rail", "his_family", "what_now"]}],
             accept=("Take one of these cups to him, would you? I can't bring myself to. I keep thinking he'll ask me if I'm sure about what I "
                     "saw."),
             done=("He drank the coffee and gave me the cup back and said thank you, very politely, and then he said he was "
                   "going back to Fenris Isle to take the next building anybody offered him. He's been offered six, he told me, "
                   "and turned every one down, because taking a building meant he wasn't going home. He held his hands out and "
                   "looked at them, and they weren't shaking. He's going to call it Casa Rivera, after his mother's house, and "
                   "keep a chair in the corner empty for an old man called Don Beni."),
             line=("Give me a minute at the rail, papi. Just a minute. I want to look at it properly before I turn round."),
             topics={
                 "the_rail": T(
                     "How's Orlando holding up?",
                     "Very still, which frightens me more than if he was shouting. He's got his hand on his razor in his sleeve, "
                     "the way a man touches a rosary. When the ship turned, he didn't fight the captain. He just went to the "
                     "stern and held the rail and watched. I think he knew before we sailed. I think he needed to see it."),
                 "his_family": T(
                     "Is his family really alive?",
                     "Probably, all of them. The island came through whole, and the people I saw on the beaches were living, "
                     "cooking, playing radios. His mother, his sister, his old regulars, they're very likely all there, alive "
                     "and well and thinking about him. That's the hardest part, isn't it? They're probably fine, and they're just somewhere "
                     "nobody can get to."),
                 "what_now": T(
                     "What will he do now?",
                     "I asked him that, and he said he'd been offered six buildings on Fenris Isle for a shop, and he'd turned "
                     "every one of them down, because taking one meant admitting he wasn't going home. He said that the "
                     "next one he's offered, he'll take. He said it calmly, like a man deciding what to have for dinner. I believed him."),
             }),
    ],
)

# =====================================================================================================================
# OWEN PRYCE (Cultist 24, the Azurelode Mine). Goal: to find out what the voice wants. It finally gives him more than
# hints: the deepest part of the mine, and something sealed to open; on the way down it offers him his mother, singing,
# knowing him again; his hand on the seal. Ending (profile): he tells it no, out loud, and asks you to help make the seal
# stronger; the voice goes silent forever and it's the loneliest he's ever been; he gives his record of everything it
# said to the Forsaken apothecaries. Sad. What's behind the seal is never named.
# =====================================================================================================================
RECRUITS["owen_cultist"] = dict(
    level=24,
    ask=("It's given me more than hints, now then, for the first time in three years. It wants me to go to the deepest "
         "part of the mine and open something. I'd like you to come down with me, mind. I'd like somebody there who "
         "isn't in my head."),
    after=("It's quiet in here now, all the way down. Nobody's said a word to me in my own head for a week, and it's the "
           "loneliest I've ever been, and I'm ashamed of that. I promised myself I'd always say the worst thing first, so "
           "there it is. I'll miss it. I'd rather talk to you."),
    people=[],
    fights={
        "rq_owen_descent": dict(
            zone="Western Hillsbrad", sub="Azurelode Mine", level=26, scales=True,
            waves=[["Azurelode Kobold", "Kobold Tunneler"],
                   ["Giant Spider", "Azurelode Kobold", "Kobold Tunneler"],
                   ["Syndicate Prospector", "Kobold Tunneler", "Kobold Tunneler"]],
            intro=("The deeper you go into the Azurelode workings, the heavier the air gets, and the kobolds down here dig "
                   "toward the same place Owen's walking, with their eyes shut. He stops sometimes, mid sentence, "
                   "listening."),
            between=["Owen tells you quietly that it's offering him his mother now, singing in the chapel at home, knowing "
                     "who he is. He keeps walking, and his voice doesn't change.",
                     "The last of the diggers come out of a side tunnel, and behind them the passage ends at a wall of old "
                     "stone with something cut into it that hurts to look at."],
            won=("At the bottom of the mine there's a seal in the rock, old and cracked. Owen puts his hand flat on it. For a "
                 "long time he doesn't move. Then he says no, out loud, to nobody you can see, and takes his hand away."),
            where="the deepest workings of the Azurelode Mine"),
    },
    quests=[
        dict(id="rq_owen_voice", title="More Than Hints", giver="hbw_mine_surveyor", turn_in="hbw_mine_surveyor",
             zone="Western Hillsbrad",
             desc=("Owen drove a lorry through the Welsh nights for eight years, talking into his CB radio to nobody, after his "
                   "mother went into a home and forgot who he was. He landed in Hillsbrad with the handset still in his fist, "
                   "and in his first week he went into the Azurelode Mine for shelter. In the dark something answered when he "
                   "talked to himself, and it's been talking to him ever since. For three years it's given him hints. Now it's "
                   "told him plainly: go to the deepest part of the mine and open what's sealed there. Surveyor Pell Iversen "
                   "mapped those workings before they flooded, and Owen would like to see the map before he goes down."),
             objectives=[{"type": "dialogue", "topics": ["the_deep_workings", "the_seal", "about_owen"]}],
             accept=("So you're Owen's friend. He's never brought anybody up here before. He usually just nods at me and goes back down."),
             done=("Take the copy of the lower sheet, then. If you're going down to that wall, go together and come back "
                   "together, and if he starts walking toward it with his eyes shut, you stop him, whatever he tells you. I "
                   "like him. He's the most honest man I've met on this side of the sea. He told me the worst thing about "
                   "himself the first day I met him, before he told me his name."),
             line=("You look at the map, and I'll look at the wall. It's very quiet up here, isn't it? It's never quiet "
                   "down there."),
             topics={
                 "the_deep_workings": T(
                     "What's in the deepest workings?",
                     "The old Azurelode crews followed the silver down further than any mine in the valley, and then the water "
                     "came in and they stopped. I mapped everything before it flooded. The deepest levels are dry again now, "
                     "for some reason nobody can explain, and the kobolds have moved in. They dig toward one place, all of "
                     "them, all the time, and they don't eat while they do it."),
                 "the_seal": T(
                     "Is there something sealed down there?",
                     "On my lower sheet there's a wall at the very bottom, the end of the last gallery, that the old crew "
                     "didn't cut. It's older than the mine, and there are marks on it I didn't draw, because they gave me a "
                     "headache when I tried. The crew foreman wrote one line in his book about it: don't. That's the whole "
                     "entry."),
                 "about_owen": T(
                     "What do you make of Owen?",
                     "He's been living down there three years, deeper than anybody, in air that makes most people sick, and "
                     "he comes up once a week for bread and to talk to me. He stops in the middle of sentences, listening to "
                     "something. He told me once that eight years of talking to nobody was good preparation for talking to "
                     "something. I've thought about that a great deal."),
             }),
        dict(id="rq_owen_descent", title="The Deepest Gallery", giver="hbw_mine_surveyor", turn_in="hbw_mine_surveyor",
             zone="Western Hillsbrad",
             desc=("A wall older than the mine stands at the bottom of the Azurelode workings, with marks on it that hurt to look "
                   "at, and the voice in Owen's head wants him to open it. The kobolds in the deep workings dig toward it with "
                   "their eyes shut. Owen's going down. He's told you that whatever the voice offers him on the way, he'll tell "
                   "you, out loud, because he's always said the worst thing first. Go down with him and get him to the wall. "
                   "What he does at the wall is up to him."),
             objectives=[{"type": "fight", "target": "rq_owen_descent", "count": 1,
                          "label": "Get Owen to the seal at the bottom of the mine"}],
             accept=("Together down, together up. I'll be at the mouth of the mine until you come out."),
             done=("He said no to it. He told me, he put his hand on it, and it offered him his mother, singing, knowing him, "
                   "and he said no, out loud. Then he came up and asked me what it would take to make that wall stronger, "
                   "properly, so nothing could dig through it. The kobolds are tunnelling round it, I said, from the side. "
                   "He's going back down to stop them. He asked me to give you this sheet of the side galleries, and to tell "
                   "you he's sorry for asking twice."),
             line=("It's talking to me now, louder than it ever has. I'll tell you everything it says. Keep walking, "
                   "now then, and don't let me stop."),
             topics={}),
        dict(id="rq_owen_seal", title="Tidy", giver="hbw_mine_surveyor", turn_in="hbw_southpoint_apothecary",
             zone="Western Hillsbrad",
             desc=("Owen told the voice no, and now he wants the seal at the bottom of the mine made stronger, so nothing can "
                   "ever open it. The kobold tunnelers have been digging round it from the side galleries, eyes shut, for "
                   "longer than anybody knew. Stop them, every one you can find, and collapse their tunnels behind them. Owen's carrying a notebook he hasn't let anybody see. When it's done, he has something to take to the Forsaken apothecary at Southpoint Tower."),
             objectives=[{"type": "kill", "target": "Kobold Tunneler", "count": 6, "zone": "western_hillsbrad",
                          "label": "Stop the tunnelers digging round the seal"}],
             accept=("Six of them at least, by my count of the side galleries. Mind the roof, it's older than it looks."),
             done=("He walked up from the mine and put a notebook on my table, three years of it, every word the voice ever "
                   "said to him, in a lorry driver's handwriting, with dates. He said somebody should have the route, so the "
                   "next one who hears it knows where it leads. Then he said it had gone silent the moment the last tunnel "
                   "came down, completely, not even a whisper. He said it was the loneliest he's ever been, and that he was ashamed of "
                   "missing it, and that he was telling me because he always says the worst thing first."),
             line=("It's gone very quiet, mind, very quiet. Let's make it tidy, the both of us. Then I'm never coming back "
                   "down here."),
             topics={}),
    ],
)

# =====================================================================================================================
# ANJALI NAIR (Druid 24, Ashenvale West). Goal: a safe copy of her notebook, and a student. Specimens from the worst of
# the forest's sickness to finish the record; a copy kept at Kael's Bastion, where the elves keep everything; the
# student, Ilyara, who has to agree. Ending (profile): the Bastion takes a copy for its gallery; Ilyara agrees, and on the
# first day corrects her spelling of a night elf plant name, and Anjali is delighted. Happy.
# =====================================================================================================================
RECRUITS["anjali_druid"] = dict(
    level=24,
    ask=("The sickness in the forest is moving faster this season, and I need specimens from the worst of it to finish "
         "my record. Gently, mind, and slowly. Will you come into the groves with me? I'd value the company, and the "
         "second pair of eyes."),
    after=("Ilyara corrected my spelling this morning, a night elf plant name I've had wrong for two years, and I was so "
           "pleased I made her write it out three times. I'll be read in two hundred years now. Ilyara will still be "
           "alive to check my footnotes, which is a comfort and a terror."),
    people=[],
    fights={
        "rq_anjali_highlands": dict(
            zone="Ashenvale West", sub="Ragged Highlands", level=26, scales=True,
            waves=[["Furbolg Den Watcher", "Furbolg Ravager"],
                   ["Furbolg Shaman", "Furbolg Ravager", "Furbolg Den Watcher"],
                   ["Furbolg Ravager", "Furbolg Ravager", "Furbolg Shaman"]],
            intro=("In the worst of the sick groves the leaves grow in the wrong spiral and the moss is warm to the touch, and "
                   "the furbolg who live there have gone the same way as the trees. Anjali kneels, takes out her hand lens, "
                   "and keeps working while you hold them off."),
            between=["Anjali asks you, quite calmly, what you notice about the ravagers' fur, and then answers herself, and "
                     "writes it down.",
                     "The shaman comes chanting through the sick trees with the bark splitting round him, and Anjali seals "
                     "her last specimen jar before she looks up."],
            won=("The grove's quiet. Anjali has eleven jars, a pressed leaf from every sick tree in the highlands, and a page "
                 "of notes on the furbolg that no one has ever written down. She says, gently, that the record's complete."),
            where="the sick groves of the Ragged Highlands"),
    },
    quests=[
        dict(id="rq_anjali_spreading", title="A Patterned Sickness", giver="maestras_post_sentinel",
             turn_in="maestras_post_sentinel", zone="Ashenvale West",
             desc=("Anjali taught botany at a university in Pune for thirty years and filled forty field notebooks, and she was "
                   "a strict professor and, for one good year, a happy wife. She landed in Ashenvale with her brass hand lens "
                   "on a cord, and she treated the first year as a field season. Now she keeps the only systematic record of "
                   "Ashenvale's understory that exists in any language, and she regards it as a draft. The sickness in the "
                   "forest is patterned, she says, and the night elves know it in their bones without ever having written it "
                   "down. It's spreading faster this season. Sentinel Maestra has watched it reach the Ragged Highlands."),
             objectives=[{"type": "dialogue", "topics": ["the_spreading", "the_furbolg", "her_record"]}],
             accept=("The newcomer with the notebook. My scouts bring her a leaf, she asks them twenty questions about it. "
                     "What does she need now?"),
             done=("The highlands, then, and the worst of the groves, where the furbolg have gone wrong. Two of my scouts went "
                   "up there last week and came back with claw marks and nothing else. If she can tell us how it spreads, "
                   "we'll know where to stand. I didn't trust her for two years, you know. Now I keep the specimens she asks "
                   "for in a box by my bed."),
             line=("Ask her about the pattern, please. And what do you notice, when she talks about it? I'd like to hear "
                   "what you see."),
             topics={
                 "the_spreading": T(
                     "How is the sickness spreading?",
                     "From the highlands down, along the streams, the way water goes. Every season it takes a few more trees, "
                     "and the trees it takes grow wrong, warm and twisted, before they die. This season it's taken three "
                     "times as many. The newcomer says it's following a pattern, and she drew it for me on a map. I'd never "
                     "seen it drawn. It frightened me."),
                 "the_furbolg": T(
                     "What's happened to the furbolg?",
                     "They used to leave us be, the furbolg of the highlands. They lived in those groves for a thousand years, "
                     "and the sickness got into the groves, and then it got into them. Now they attack anything that comes up "
                     "the slopes. I don't hate them for it. I'd like to know if it can be stopped before it gets into us."),
                 "her_record": T(
                     "What is Anjali's record?",
                     "A notebook as thick as my arm, every plant in the understory of this forest, drawn and named, with where "
                     "it grows and how it's changing. The elves never needed to write it down, because we remember. She says "
                     "memory isn't a record, and that one bad season could take it all. She's right, and I don't enjoy "
                     "admitting it."),
             }),
        dict(id="rq_anjali_highlands", title="Specimens from the Worst of It", giver="maestras_post_sentinel",
             turn_in="maestras_post_sentinel", zone="Ashenvale West",
             desc=("The sickness has reached the groves of the Ragged Highlands, where the leaves grow in the wrong spiral and "
                   "the moss is warm to the touch, and the furbolg who live there have gone the way of the trees. Anjali needs "
                   "a specimen from every sick tree to finish the record. She's going to take them herself, slowly and "
                   "properly, with her hand lens and her jars. Keep the furbolg off her while she works. She won't hurry, and "
                   "she'd like you to stop telling her to."),
             objectives=[{"type": "fight", "target": "rq_anjali_highlands", "count": 1,
                          "label": "Guard Anjali in the sick groves of the Ragged Highlands"}],
             accept=("Bring my scouts' respect back with you, would you? They've lost a little of it up there."),
             done=("Eleven jars, and a page on the furbolg no elf has ever written, and she says the record's complete. She "
                   "sat on my step for an hour copying the last of it into the notebook in a very small hand. Then she asked "
                   "me where in this world a book might be kept so that it lasts. I told her the elves at Kael's Bastion keep "
                   "everything, and that their Codex is older than most of the trees she's been drawing."),
             line=("Gently, please, and slowly. I'm going to take the leaves and you're going to keep the furbolg off me. Slowly, "
                   "and properly."),
             topics={}),
        dict(id="rq_anjali_copy", title="Somewhere It Will Last", giver="maestras_post_sentinel", turn_in="kb_archivist",
             zone="Kael's Bastion",
             desc=("Anjali's notebook is finished: every plant in Ashenvale's understory, how it grows and how the sickness "
                   "changes it, in forty years of a botanist's discipline. She wants to be read in two hundred years, and that "
                   "means a copy somewhere safe, in a language that'll survive. She's spent a week making a fair copy by "
                   "lamplight. The elves at Kael's Bastion keep everything in their Codex galleries. Take the copy to Archivist "
                   "Nessaly with her, and ask."),
             objectives=[{"type": "explore", "target": "Kael's Bastion", "near_npc": "kb_archivist", "radius": 4,
                          "count": 1, "label": "Bring Anjali's copy to Archivist Nessaly"}],
             accept=("Kael's Bastion, then. Mind the Codex-Master, he likes paperwork more than people."),
             done=("A record of the Ashenvale understory, in a newcomer's hand, with the sickness drawn as it spreads. I've "
                   "never seen anything like it, and I've seen everything this gallery holds. The Codex keeps only what's "
                   "given freely and kept properly, and this is both. It'll go on the shelf in Gallery Two, by the old "
                   "herbals, and we'll keep it as long as we keep anything. She asked me if she could see the shelf. She stood "
                   "in front of it a long time."),
             line=("I'd like to hand it over myself, if you don't mind. Stand beside me, though. I'm more nervous than I "
                   "was at my viva."),
             topics={}),
        dict(id="rq_anjali_student", title="A Student Who Cares", giver="kb_archivist", turn_in="astranaar_grove_singer",
             zone="Astranaar",
             desc=("The copy's safe on a shelf in Kael's Bastion. Now Anjali wants the other thing she's hoped for, a student, "
                   "somebody who cares about the record enough to carry it on after her. She has one in mind: Grove Singer "
                   "Ilyara Moonbrook, who sings to the grove at Astranaar and has been bringing Anjali specimens for a year "
                   "without being asked. Ilyara has to agree, though, and Anjali won't ask her alone. Go with her to "
                   "Astranaar."),
             objectives=[{"type": "explore", "target": "Astranaar", "near_npc": "astranaar_grove_singer", "radius": 4,
                          "count": 1, "label": "Go with Anjali to ask Ilyara"}],
             accept=("Go and ask her student, then. If the girl says yes, the Codex would like a second copy in her hand, in "
                     "time."),
             done=("She asked me to be her student, the newcomer, properly, with her hands folded like she was asking for "
                   "something very large. I said yes before she'd finished. Then I looked at her notebook and told her she'd "
                   "spelled moonroot wrong on every page for two years, it's two words in our tongue, not one. She was so "
                   "delighted I thought she'd cry. She made me write it out three times. I've a feeling I'm going to be "
                   "correcting her footnotes for a very long time."),
             line=("I'm going to ask her properly, the way my professor asked me. Stand near, please. If she says no, I'd "
                   "like somebody to walk home with."),
             topics={}),
    ],
)

# =====================================================================================================================
# EMRE KAYA (Rogue 25, Eastern Hillsbrad). Goal: to meet the lock that beats him, and to pass on the trade. A door at the
# very bottom of Durnholde, older than the keep, never opened; a whole night working it, and the question the thing
# behind the first door asked him; near dawn, it beats him. Ending (profile): he doesn't try anything else, and laughs,
# the happiest you've seen him; he'll never know what's behind it and doesn't want to; he's opening doors for whoever
# comes after him; Mae, the Forsaken girl who's been picking his pockets, becomes his apprentice. Still unknown.
# =====================================================================================================================
RECRUITS["emre_rogue"] = dict(
    level=25,
    ask=("There's a door at the very bottom of Durnholde that's older than the keep. Nobody's ever opened it. I'd like to "
         "spend a night with it, and I'd like you there to keep things off my back while I listen. Let me do the "
         "talking with the door, yes?"),
    after=("Bir kapi kapanir, bir kapi acilir, my mother used to say. One door closes, another opens. I finally met the "
           "lock that beats me, and I've never been happier in my life. Mae's on her third deadbolt this week. She's "
           "better than I was at her age, and I'm not going to tell her that for years."),
    people=[
        ("rq_mae", "Mae Hollins", "Tarren Mill", 40, 44, "forsaken", "female", 8,
         "I don't know what you think you saw, I've just got very fast hands, and your purse was nearly falling out anyway, so you're welcome."),
    ],
    fights={
        "rq_emre_durnholde": dict(
            zone="Eastern Hillsbrad", sub="Durnholde Keep", level=27, scales=True,
            waves=[["Durnholde Watchman", "Syndicate Bandit"],
                   ["Syndicate Spellbinder", "Durnholde Watchman", "Syndicate Bandit"],
                   ["Durnholde Watchman", "Durnholde Watchman", "Syndicate Spellbinder"]],
            intro=("At the bottom of Durnholde's oldest stair there's a door that was here before anybody built a keep on top "
                   "of it, and Emre kneels in front of it with his uncle's roll of picks open on the stone. The keep's "
                   "watchmen hear the first click."),
            between=["Emre doesn't turn round. He tells you, conversationally, that the lock has seven wards and that he's "
                     "met five of them before.",
                     "More of the Syndicate come down the stair with lanterns, and behind you Emre's picks go still, and he "
                     "starts talking quietly, to you or to the door."],
            won=("The stair's quiet, and Emre's still kneeling at the door, working. He says he'll be all night, and he asks "
                 "you to sit down where he can hear you breathing."),
            where="the bottom of Durnholde's oldest stair"),
    },
    quests=[
        dict(id="rq_emre_mae", title="Very Fast Hands", giver="rq_mae", turn_in="rq_mae", zone="Tarren Mill",
             desc=("Emre opened locks in the old bazaar quarter of Istanbul from the age of nine, first in his uncle's shop and "
                   "then his own, and he watched four crafts in his quarter die in his lifetime. He's content here, which makes "
                   "him odd company among transplants, and he keeps the reason to himself. He reads Durnholde Keep the way a "
                   "scholar reads a book, which lock came first and which were added after somebody got in. Now he's found a "
                   "door at the very bottom, older than the keep, that nobody's ever opened. He's not the only one who's been "
                   "down there. Mae Hollins, a young Forsaken in Tarren Mill, has been following him for a month and picking "
                   "his pockets, and she knows more than she should."),
             objectives=[{"type": "dialogue", "topics": ["the_door", "following_him", "about_emre"]}],
             accept=("Oh, it's you, with the locksmith. I haven't touched his purse today, though yesterday's possible."),
             done=("Go on, then, the both of you, and mind the third landing, the Syndicate sleep there. I'd come, but he'd only "
                   "tell me to go home, he always does. He says it like he means it, and then he leaves the back gate of the "
                   "mill unlocked so I can follow him. He thinks I don't notice. I notice everything. It's my best quality, "
                   "after the hands."),
             line=("Ask the girl. She's been following me so long, she probably knows the door better than I do by now. Don't "
                   "let her near your purse."),
             topics={
                 "the_door": T(
                     "What do you know about the door in Durnholde?",
                     "It's at the bottom of the oldest stair, under the cells, under everything, and it's not even the same stone as the keep, it's older and darker. It's got a lock in it the size of my head, and seven little holes round "
                     "it. I sat and watched him look at it for three hours once, and he didn't touch it. He just looked, and "
                     "smiled, like it was a girl he fancied."),
                 "following_him": T(
                     "Why have you been following Emre?",
                     "Because he's the best at something I've ever seen, and I wanted to know how. He opens a door like he's "
                     "asking it a question and it's answering him. I came back from dying with nothing, no family, no trade, no "
                     "memory of what I did before. I'd like to be good at one thing, properly. I've been practising on his "
                     "pockets, because they're the hardest pockets in Hillsbrad."),
                 "about_emre": T(
                     "What do you make of Emre?",
                     "He's the calmest man in two worlds, and he laughs at things nobody else thinks are funny. He told me once "
                     "that the trade dies with him if nobody learns it, the way he watched it happen four times back home. He "
                     "said it like he was talking about the weather. Then he looked at me for a long time, and asked me if I "
                     "liked puzzles."),
             }),
        dict(id="rq_emre_durnholde", title="The Bottom of the Oldest Stair", giver="rq_mae", turn_in="rq_mae",
             zone="Eastern Hillsbrad",
             desc=("The door at the bottom of Durnholde is older than the keep, set in a different stone, with a lock the size "
                   "of a man's head and seven wards round it. Emre has met five of those wards in his life. He's going to "
                   "spend the whole night with the door, kneeling, listening, and the keep's watchmen and the Syndicate who "
                   "camp in it won't leave him alone to do it. Go down with him and keep things off his back. Mae says she'll be waiting at the mill gate, and she doesn't look like she means to sleep."),
             objectives=[{"type": "fight", "target": "rq_emre_durnholde", "count": 1,
                          "label": "Keep Durnholde off Emre's back while he works the door"}],
             accept=("Keep him safe down there. I've got plans for him, and he doesn't know about them yet."),
             done=("He came up at dawn laughing, I've never heard him laugh like that, and he walked straight past me and then "
                   "turned round and came back. He said, Mae, I met it, the lock that beats me, and then he laughed again. He "
                   "said he's not going back to try anything else on it, not ever, and he doesn't want to know what's behind "
                   "it. I asked him if he was ill. He said he'd never been better in his life."),
             line=("Let me do the talking with the door, yes? You do the talking with everybody else. I'll be all night."),
             topics={}),
        dict(id="rq_emre_question", title="Who Are You Opening It For?", giver="rq_mae", turn_in="rq_mae",
             zone="Tarren Mill",
             desc=("Emre worked the door at the bottom of Durnholde all night, and sometime after midnight he told you, without "
                   "turning round, what the thing behind the first door asked him three years ago. Who are you opening it for. "
                   "He didn't answer then, because he didn't know. Near dawn his picks went still, and he sat back and laughed. "
                   "The door beat him, and he's happier than you've ever seen him. Now he's back at Tarren Mill, and Mae's "
                   "waiting by the mill gate, and he's got something to say to her."),
             objectives=[{"type": "dialogue", "topics": ["the_night", "the_question", "the_answer"]}],
             accept=("He's coming over here. Why's he coming over here? He's got a face like he's about to tell me off, and he "
                     "never tells me off."),
             done=("He asked me to be his apprentice, properly, with his hand out like a merchant closing a deal. He said I'd "
                   "have to stop picking his pockets, and I said I'd think about it. Then he took me back down to that door, "
                   "the one that beat him, and put a pick in my hand, and said we'd start there, because I'd never meet a better "
                   "teacher than a lock nobody can open. He told me the answer to some question, too. He said he's opening "
                   "doors for whoever comes after him, and that I'm who comes after him."),
             line=("I'll talk to the girl myself. Stay close, though. I've never asked anybody for anything in my life, and "
                   "I'd like a witness."),
             topics={
                 "the_night": T(
                     "What happened at the door?",
                     "He told me he worked it all night, ward by ward, and got five of the seven before midnight, the ones he'd "
                     "met before. The sixth took him till nearly dawn. The seventh, he said, he couldn't even hear. He put his "
                     "ear to it and there was nothing, no click, no catch, just the door. He sat back and laughed so loud the "
                     "Syndicate on the stair woke up."),
                 "the_question": T(
                     "What question was he asked?",
                     "He told me last night. Years ago, early on, he opened a door in some old ruin and the thing behind it asked "
                     "him a question while his picks were still in the lock. It asked him who he was opening it for. He got the "
                     "door open and never answered, because he didn't know. He said he's been thinking about it every time he's "
                     "touched a lock since."),
                 "the_answer": T(
                     "Has he found the answer?",
                     "He says he has. He says he spent his whole life opening doors for his uncle's name and his mother's "
                     "proverbs, and then for nobody, here, because nobody was left to want anything from him. Last night, with "
                     "that door, he worked it out. He said he's opening them for whoever comes after him. Then he looked at me."),
             }),
    ],
)

# =====================================================================================================================
# SAOIRSE NI BHRAONAIN (Starcaller 25, Shadowfang Keep). Goal: to find out what happened to the girls from the minibus,
# and to coach again. A trader's word of Irish teenage girls living with a farming family in Hillsbrad; the farm
# raided, the girls hiding in the hills; four of them holding the rest behind them, sticks in their hands, the way she
# taught them. Ending (profile): seven of her eleven; the other four never with them; a team again, on the training
# ground at seven the next morning. Happy.
# =====================================================================================================================
RECRUITS["saoirse_starcaller"] = dict(
    level=25,
    ask=("Gil says there's a gang of Irish girls up at a farm near Southshore, teenagers, came through together. I've had "
         "eleven names in my head for three years. I'm going now. You coming, or are you going to stand there?"),
    after=("Seven of my eleven, and four Sepulcher lads who can't catch to save their lives, on the training ground at seven this morning, complaining. Best day I've had in three years. The other four are out there somewhere, and I'll find them, grand. Pass me that hurl."),
    people=[],
    fights={
        "rq_saoirse_foothills": dict(
            zone="Western Hillsbrad", sub="The Foothill Pastures", level=27, scales=True,
            waves=[["Worg Prowler", "Worg Prowler"],
                   ["Mountain Yeti", "Worg Prowler"],
                   ["Mountain Yeti", "Mountain Yeti", "Worg Prowler"]],
            intro=("High in the foothills you find them in a fold of rock, seven girls, the four biggest standing in front of "
                   "the others with sticks in their hands, feet set, exactly the way she taught them. The worgs have them "
                   "cornered. Saoirse doesn't say a word. She just gets in front."),
            between=["A yeti comes down off the snowline after the worgs, and behind you one of the girls shouts Saoirse's "
                     "name like she can't believe it.",
                     "The last of them come at the fold together, and Saoirse tells the girls to hold their shape, and they "
                     "do, sticks up, without a single one breaking."],
            won=("The hillside's quiet. Seven girls lower their sticks one by one. The tallest of them, Aoife, says, Miss, you "
                 "missed the bus, and then all seven of them are holding on to Saoirse at once."),
            where="a fold of rock high in the foothills"),
    },
    quests=[
        dict(id="rq_saoirse_word", title="Eleven Names", giver="tm_tf_hill_shepherd", turn_in="tm_tf_hill_shepherd",
             zone="Tarren Mill",
             desc=("Saoirse coached girls' camogie in Kilkenny for twelve years, and she was driving the minibus to an away "
                   "match at seven in the morning, with eleven girls in the back, when the worlds joined. She landed alone in "
                   "Silverpine with her sliotar in her pocket, and she doesn't know where the girls landed. That's the part "
                   "she can't put down. She's checked every list she can reach for eleven names. At the Sepulcher she takes "
                   "the hits in Shadowfang Keep with a cheerfulness people find unsettling, and coaches four transplant "
                   "teenagers at seven every morning. Shepherd Gil just mentioned something a trader told him, and she's "
                   "already packing."),
             objectives=[{"type": "dialogue", "topics": ["the_girls", "the_farm", "the_raid"]}],
             accept=("The Irish one? She went white as milk when I said it. Sit down, I'll tell you what I heard, all of it."),
             done=("Up into the foothills, the boy said, the high pastures past the Southshore road, where the yetis come down "
                   "in the cold. She's gone already, hasn't she? I can see her from here, going up the road like a hare. Go "
                   "after her. And tell her the trader said the tall one had a voice on her like a sergeant."),
             line=("Ask him, and quick. I'll lace my boots. Eleven names, three years, and if one of them's up there, I'm not "
                   "waiting another hour."),
             topics={
                 "the_girls": T(
                     "What did the trader say about the girls?",
                     "Irish girls, teenagers, half a dozen or more, came through together the first week and fetched up at the "
                     "Holloway farm near Southshore. Farmer Tom took them in, and they've been working his fields two years, "
                     "loud as crows, he said. They play some game with sticks on Sundays that frightens the sheep. The boy said the tallest one shouts like a sergeant."),
                 "the_farm": T(
                     "Where's the farm?",
                     "Tom Holloway's place, on the Southshore road, west of here, apples and barley and a few sheep of mine he "
                     "bought off me cheap. Good man, Tom, slow to talk. If he took in a gang of foreign girls, he'll have looked "
                     "after them like his own. He doesn't do anything halfway."),
                 "the_raid": T(
                     "Has something happened at the farm?",
                     "That's the bad part, and I'm sorry to say it. The trader came back through yesterday and said the farm was "
                     "raided two nights ago, worgs down off the hills and something bigger behind them, and the girls ran up "
                     "into the foothills to hide. Tom and his wife held the house. Nobody's gone up after the girls."),
             }),
        dict(id="rq_saoirse_foothills", title="The Way She Taught Them", giver="hbw_ss_farmer_holloway",
             turn_in="hbw_ss_farmer_holloway", zone="Western Hillsbrad",
             desc=("The Holloway farm was raided two nights ago, worgs down off the hills and something bigger behind them, and "
                   "the Irish girls who live there ran up into the foothills to hide. Nobody's gone up after them. Saoirse is "
                   "going, and she's reading the ground the way she used to read a pitch, where they'd run, where they'd stop, "
                   "where they'd make a stand. Track them with her up into the Foothill Pastures, and bring them home to Tom Holloway. She hasn't said a word since Tarren Mill."),
             objectives=[{"type": "fight", "target": "rq_saoirse_foothills", "count": 1,
                          "label": "Find the girls in the foothills and bring them home"}],
             accept=("Mind the snowline, the yetis don't. Bring them back to Tom."),
             done=("Seven of them, walking in through my gate with your friend in front and every one of them holding on to her "
                   "somehow. My wife's crying in the kitchen. They told me they held the worgs off with sticks, in a shape, the "
                   "four big ones in front, and that their coach taught them to stand like that back home. And then their coach "
                   "walked up the hill. I don't follow half of it. I don't need to."),
             line=("Quiet now, and look at the ground. They'd run uphill, they'd find a wall, they'd turn round and stand. "
                   "I taught them to."),
             topics={}),
        dict(id="rq_saoirse_team", title="Seven O'Clock", giver="hbw_ss_farmer_holloway",
             turn_in="hbw_ss_farmer_holloway", zone="Southshore",
             desc=("Seven of Saoirse's eleven girls are home at the Holloway farm, older and taller and still standing in front "
                   "of each other. The other four were never with them, and none of the seven knows where they landed. Saoirse "
                   "has spent the evening at the Holloways' kitchen table with all seven of them talking at once. Tom Holloway "
                   "has been sitting on the porch the whole time, listening, with his pipe gone out. Talk to Tom."),
             objectives=[{"type": "dialogue", "topics": ["the_seven", "the_four", "what_now"]}],
             accept=("Sit with me out here. It's loud in there, loud and happy. I'd forgotten the house could sound like that."),
             done=("She's taking them to the Sepulcher after the harvest's in, all seven, if they want to go, and they want to "
                   "go. She says she's got four lads there already who can't catch, and now she's got a team. This morning at "
                   "seven she had them out in my bottom field, running, complaining, and the sheep scattering. She stood on the "
                   "side with her arms folded, shouting, and I've never seen anybody look so happy. My wife says we'll miss the noise, and she's right."),
             line=("I'm going to sit with them a while, if you don't mind. I haven't heard their voices in three years. Let "
                   "them talk."),
             topics={
                 "the_seven": T(
                     "How are the girls?",
                     "Older, every one of them, the youngest was twelve when they came and she's fifteen now. They've worked my "
                     "fields two years and never once complained about the work, only about each other. Aoife, the tall one, "
                     "kept them together, and drilled them on Sundays with sticks, the way their coach used to. I never knew "
                     "what for. Now I do."),
                 "the_four": T(
                     "What about the four who weren't with them?",
                     "They don't know. They came through in the bus together, the seven of them, and the other four were in the "
                     "back seats and weren't there when they woke up. They've looked on every list, same as she has. She asked "
                     "them every question she could think of tonight, every detail. Then she went quiet for a bit, and then she "
                     "made them all laugh."),
                 "what_now": T(
                     "What happens now?",
                     "She's asked if they'll go with her to the Sepulcher, after the harvest, and coach with her. They said yes "
                     "before she'd finished. I'll be sorry to lose them, and I won't stand in their way. She's got a team again, "
                     "she says. She says it like it's the only thing she's ever wanted, and I think it might be."),
             }),
    ],
)

# =====================================================================================================================
# PASANG LAMA (Primalist 27, the Aspen Wilderness). Goal: the highest summit in the Aspen country. He takes you instead
# of going alone; days of storms and the high slopes' creatures; near the top, a frozen tent on a ledge, a transplant
# climber who tried first; Pasang knows him. Ending (profile): his cousin Dawa, the youngest of four, died on the ledge a
# year ago, a day from the top; an hour with him; the summit nobody's stood on, Dawa's prayer flag and Nima's and
# Lhakpa's names; never alone again, and he starts teaching the young people of the high camps to guide. Sad.
# =====================================================================================================================
RECRUITS["pasang_primalist"] = dict(
    level=27,
    ask=("Nobody's stood on top of the Rim's high peak. I was going to go alone. I told clients for nineteen years not to "
         "want that. So, I'm asking you to rope up with me instead, bistarai, slowly. It'll take days."),
    after=("Dawa's prayer flag is on the top now, with Nima's name and Lhakpa's. Nobody climbs alone on this mountain again, "
           "not while I'm here. Four young ones from the high camp start with me tomorrow. They're tired already, and they're very good, ramro."),
    people=[],
    fights={
        "rq_pasang_rim": dict(
            zone="The Aspen Wilderness", sub="The Rim", level=29, scales=True,
            waves=[["Rimcliff Harpy", "Ashcrown Raven"],
                   ["Rimcliff Harpy", "Rimcliff Harpy Windcaller", "Ashcrown Raven"],
                   ["Rimcliff Harpy Windcaller", "Rimcliff Harpy", "Rimcliff Harpy"]],
            intro=("Three days up, roped together, through two storms, and the harpies of the high rim have been following you "
                   "since the second camp. On the last steep pitch below the summit ridge they finally come in. Pasang sets "
                   "his ice axe and doesn't hurry."),
            between=["The windcallers throw the wind at the rope, and Pasang braces for both of you without a word, the way "
                     "he must have braced for a hundred clients.",
                     "The last of them come screaming off the ridge, and Pasang says, very quietly, that he can see a tent on "
                     "the ledge above."],
            won=("The ridge goes quiet. On the ledge, a day from the summit, there's a small tent frozen into the rock, and a "
                 "climber inside it, a year dead. Pasang kneels and opens the flap, and then he sits down in the snow and "
                 "doesn't get up for an hour."),
            where="the last pitch below the summit, and the ledge"),
    },
    quests=[
        dict(id="rq_pasang_rope", title="Rope Up", giver="asp_rope_master", turn_in="asp_rope_master",
             zone="The Aspen Wilderness",
             desc=("Pasang carried other people's ambition up nineteen mountains over eight thousand metres in Nepal. Two of his "
                   "cousins, Nima and Lhakpa, died on them, and the clients got the credit for every summit. Here there's a "
                   "mountain he could climb for himself, the high peak above the Rim that nobody's ever stood on, and he's "
                   "heard a great deal of talk from people who've been halfway. He was going to go alone, and he knows that's "
                   "exactly what he spent nineteen years telling clients not to want. Instead, he's asked you to rope up with "
                   "him. Fizzik Quickline sells rope on the rim and knows every route down off it."),
             objectives=[{"type": "dialogue", "topics": ["the_peak", "the_routes", "who_tried"]}],
             accept=("Rope, is it? For the big one? Then you want the good rope, not the cheap rope, and you want to hear the "
                     "rest of it first."),
             done=("Sixty fathoms of my best, then, and I'm only charging you for fifty, because I'd like to see somebody come "
                   "back down from up there for once. Your guide's already sorting it, look, coiling it the way I've never seen "
                   "anybody coil rope. Who taught him that? Three days up, he says, and three down. Bring my rope back. Bring "
                   "yourselves back too."),
             line=("Ask him about the ones who tried. I'd like to know how far they got, and why they turned back. "
                   "Bistarai, I'll check his rope."),
             topics={
                 "the_peak": T(
                     "Tell me about the high peak above the Rim.",
                     "Tallest thing in the Aspen country, and maybe the tallest thing on this side of the sea. Snow on top all "
                     "year, gold aspens up the lower half, and above the aspens it's rock and ice and wind and harpies. The "
                     "tauren call it the one that doesn't answer. Nobody's ever stood on the top, and not for want of trying."),
                 "the_routes": T(
                     "What routes are there up it?",
                     "There's one route that might go, up the north ridge, three days of climbing, two camps, and a ledge a day "
                     "below the summit where you can sit out the night if the wind lets you. The other routes are just ways to "
                     "die faster. Your guide looked at my sketch of the north ridge for two minutes and told me where I'd drawn "
                     "it wrong. He was right."),
                 "who_tried": T(
                     "Who's tried to climb it?",
                     "A dozen, maybe more, and most turned round at the first camp, which is sense. One went higher. A newcomer, "
                     "a young fellow, small and quick, from the same country as your guide, I'd guess by his face. Bought rope "
                     "off me a year ago, said he was going to the top on his own, and wouldn't take advice. He never came back "
                     "down."),
             }),
        dict(id="rq_pasang_rim", title="One Who Doesn't Answer", giver="asp_rope_master", turn_in="asp_camp_elder",
             zone="The Aspen Wilderness",
             desc=("The north ridge of the high peak is three days of climbing, two camps, and a ledge a day below the summit, "
                   "through storms and the harpies of the high rim. Pasang leads every pitch, roped to you, slowly. He judges "
                   "people by how they act when they're tired, and he hasn't said a word about how you're doing, which you're "
                   "beginning to think is a compliment. Fizzik said a young newcomer went up a year ago and never came down. "
                   "Pasang hasn't mentioned it since."),
             objectives=[{"type": "fight", "target": "rq_pasang_rim", "count": 1,
                          "label": "Climb the north ridge to the ledge below the summit"}],
             accept=("That's sixty fathoms of my best rope, so bring it back."),
             done=("You came down, both of you, which nobody has. Your guide came into my camp and sat by the fire without a "
                   "word, and then he told me. There was a tent on the ledge, a day from the top, and a young man inside it, a "
                   "year dead, frozen. His cousin, Dawa, the youngest of four. He tried it alone. Your guide sat with him an hour. "
                   "Then he went on and stood on the top, he says, with you. He left a little flag there. He'd like to speak to "
                   "me, he says, about the young ones."),
             line=("Clip in, and stay three metres behind me. If I say stop, stop. If you're tired, tell me. Nobody climbs "
                   "tired with me."),
             topics={}),
        dict(id="rq_pasang_guides", title="Never Alone", giver="asp_camp_elder", turn_in="asp_camp_elder",
             zone="The Aspen Wilderness",
             desc=("Pasang stood on the summit nobody's stood on, with you, and he left his cousin Dawa's prayer flag there and "
                   "Nima's and Lhakpa's names, and came down. On the way down he said he'll never climb alone again, and he'll "
                   "never let anyone else climb alone either. Elder Mura Longstand keeps the high camp, where the young tauren "
                   "are learning to live on the mountain as fast as they can. Pasang wants to ask her something, and he's "
                   "nervous, which you've never seen. Hear what Mura says."),
             objectives=[{"type": "dialogue", "topics": ["dawa", "the_summit", "the_young_ones"]}],
             accept=("Sit by the fire, both of you, and warm up. You've been somewhere nobody's been. Let your hands come back."),
             done=("He asked me if he could teach our young ones to guide on the mountain, properly, the way they taught him in "
                   "his own country. Ropes and weather and turning round, he said, especially turning round. I said yes before "
                   "he'd finished. Four of them start with him tomorrow, before dawn, carrying loads uphill for no reason except "
                   "to learn how. He told them the first rule is that nobody climbs alone. Then he told them the second rule is "
                   "the first rule again."),
             line=("I'm going to ask the elder something. I'm not good at asking. I spent nineteen years being told, so stay "
                   "close."),
             topics={
                 "dawa": T(
                     "Who was the climber on the ledge?",
                     "His cousin, Dawa, he told me, the youngest of four cousins, and the only one besides him who ever came "
                     "through. Two of the others died on the great mountains of their own world, carrying loads for other "
                     "people. Dawa came here and tried the peak alone, because nobody here would tell him not to. He was a day "
                     "from the top."),
                 "the_summit": T(
                     "What did Pasang do at the summit?",
                     "He says he stood there a long time with you, and didn't feel what he'd thought he'd feel. He left Dawa's "
                     "prayer flag tied to a rock, and scratched Nima's and Lhakpa's names beside it, the two who died at home. "
                     "Then he turned round, because the weather was coming, and a guide always turns round. He says that's the "
                     "most important thing he knows."),
                 "the_young_ones": T(
                     "What does he want for the young ones?",
                     "He wants to teach them to guide, the way his people did it, so nobody goes up that mountain alone and "
                     "nobody dies a day from the top. Our people were plains people a very short time ago. We've been learning "
                     "this mountain by losing people to it. He says that's the worst way to learn, and he'd know."),
             }),
    ],
)

# =====================================================================================================================
# NICOLAS ARCE (Bloodmage 27, Splintertree Post). Goal: to find Gladys Huaman. A note pinned at a hub he hadn't checked:
# Arce, Comas, ask for the woman who swears at the healers; a war camp where a healer like her is pinned down with the
# wounded in an attack; in, toward what everyone else runs from. Ending (profile): it's Gladys, older and greyer and
# swearing; three years, and then her hands on his face; they get the wounded out together; a crew again; he was always
# the slow one. Happy.
# =====================================================================================================================
RECRUITS["nicolas_bloodmage"] = dict(
    level=27,
    ask=("Oe, pata, there's one hub east of here I've never checked, at Far Watch, because the road's bad. I'm going today. "
         "Promise me something first: if I go down, don't drag me. Then come with me."),
    after=("She says I was always the slow one, and she's right, causa, three years slow. We got every one of the wounded "
           "out, the two of us, the way we used to on the bike. She'd left a note at every hub too. We just kept missing "
           "each other's boards. A crew of two again, chevere."),
    people=[
        ("rq_gladys_huaman", "Gladys Huaman", "Northern Barrens", "Mor'shan Base Camp", None, "human", "female", 15,
         "If you're bleeding, sit down and shut up. If you're not, hold this and shut up. The grunts call me the "
         "newcomer who swears, and they're not wrong."),
    ],
    fights={
        "rq_nico_morshan": dict(
            zone="Northern Barrens", sub="Mor'shan Base Camp", level=29, scales=True,
            waves=[["Kolkar Raider", "Kolkar Scoutrider"],
                   ["Kolkar Warbrand", "Kolkar Raider", "Kolkar Drudge"],
                   ["Kolkar Warbrand", "Kolkar Scoutrider", "Kolkar Raider"]],
            intro=("The centaurs have broken into the camp, and everybody who can run is running out. In the middle of it, "
                   "behind an overturned wagon with six wounded grunts, a grey haired woman is swearing at all of them in "
                   "Spanish. Nicolas goes in, toward it, the way he always did."),
            between=["Nicolas plants himself in front of the wagon, soaking up every spear thrown at it, and behind him the "
                     "woman tells him he's late in words you've never heard.",
                     "The warbrands come round the wagon from both sides, and Nicolas and the woman move together without a "
                     "word, her hands on a grunt's wound, his body between her and the centaurs."],
            won=("The camp's held. Gladys Huaman stands up from behind the wagon, wipes her hands on her apron, looks at Nicolas, "
                 "and swears at him for a full minute. Then she takes his face in both her hands."),
            where="the war camp at Mor'shan, behind the wounded's wagon"),
    },
    quests=[
        dict(id="rq_nico_note", title="Ask for the Woman Who Swears", giver="farwatch_officer",
             turn_in="farwatch_officer", zone="Northern Barrens",
             desc=("Nicolas rode a motorbike ambulance through Lima's traffic for nine years, and for six of them his partner was "
                   "Gladys Huaman, ten years older, a former nurse with a filthy mouth and the fastest hands he's ever seen. She "
                   "trained him from nothing and swore at him every day, and he loved her like an older sister. When the worlds "
                   "joined they were two streets apart, racing to the same call. He's checked every hub he's reached and keeps "
                   "a list of the ones he hasn't. Far Watch Post is the last on his list, because the road east is bad. Outrider "
                   "Kelsara keeps the board there."),
             objectives=[{"type": "dialogue", "topics": ["the_board", "the_note", "the_camp"]}],
             accept=("Another newcomer for the board. They come in, read it, go quiet, go out. Go on, read it, it's all there "
                     "is."),
             done=("Mor'shan, then, and quickly. If she's the one in the note, she's the healer they all talk about, and the "
                   "centaurs hit that camp yesterday and they're still hitting it. The grunts who came back from there say she "
                   "wouldn't leave the wounded. Your friend's already walking. He read the note and folded it and walked out "
                   "the gate without saying thank you, which isn't like him."),
             line=("Ask her about the board, pata. I'll read it. I've read a hundred boards. I'm very fast at it now."),
             topics={
                 "the_board": T(
                     "What's on the board at Far Watch?",
                     "Notes from newcomers for other newcomers, three years of them, pinned on top of each other. Names, towns, "
                     "where they've gone. Most people who pin a note never come back to see if anybody answered it. I take the "
                     "old ones down only when they fall off. There's one at the bottom your friend's been staring at."),
                 "the_note": T(
                     "What does the note say?",
                     "It says Arce, Comas, ask for the woman who swears at the healers. That's all, in a hand that pressed so hard it "
                     "tore the paper. It's been there two years, maybe more, faded, nearly gone. Your friend touched it like it "
                     "might bite. Then he laughed, once, and said that's her, that's exactly her."),
                 "the_camp": T(
                     "Where's the woman who swears at the healers?",
                     "There's only one healer in the north Barrens every grunt knows, and that's the newcomer woman at the "
                     "Mor'shan war camp, grey hair, mouth like a sergeant, hands like lightning. The healers there say she shouts "
                     "at them all day and they've never been better at their jobs. The centaurs hit Mor'shan yesterday. She's "
                     "still in there with the wounded."),
             }),
        dict(id="rq_nico_morshan", title="Toward It", giver="farwatch_officer", turn_in="rq_gladys_huaman",
             zone="Northern Barrens",
             desc=("The centaurs hit the war camp at Mor'shan yesterday, and they're still hitting it. Everybody who can run is "
                   "running out, and the healer every grunt in the north Barrens knows, the newcomer woman who swears, is pinned "
                   "behind a wagon with the wounded and won't leave them. Nicolas and Gladys used to ride toward what everybody "
                   "else was running away from. He's going in. Go with him."),
             objectives=[{"type": "fight", "target": "rq_nico_morshan", "count": 1,
                          "label": "Get to the wounded at Mor'shan with Nicolas"}],
             accept=("Go on, then. And if she is who he thinks she is, tell her Far Watch could use her too."),
             done=("Three years it's taken you, three years, you slow, beautiful idiot, and you walk in here like you're late for a shift. I "
                   "pinned a note at every board between here and the sea, did you know that? Every single one. You were always the slow one, always, so come here. Now hold this grunt's leg and don't you dare faint, we've got six of them to get out "
                   "and you're going to do it the way I taught you."),
             line=("Toward it, pata, not away. That's the job. Stay behind me and I'll take what comes at us."),
             topics={}),
        dict(id="rq_nico_crew", title="A Crew of Two", giver="rq_gladys_huaman", turn_in="rq_gladys_huaman",
             zone="Northern Barrens",
             desc=("Gladys Huaman is alive, older and greyer and swearing at everyone, and she and Nicolas got all six wounded out "
                   "of Mor'shan together, the way they used to work a crash on the Panamericana. Now the camp's quiet, and she's "
                   "sitting on the wagon's tailboard with a cup of something strong, and Nicolas is sitting next to her not "
                   "saying anything, which she's complaining about. Every few minutes she reaches over and straightens his collar without looking. He lets her, every time. Talk to Gladys."),
             objectives=[{"type": "dialogue", "topics": ["the_landing", "the_notes", "the_crew"]}],
             accept=("Sit down, sit. You're the one who brought him? Then you're the one I've got to thank, and I hate thanking "
                     "people."),
             done=("We're a crew again, he says, and he says it like I might say no. I've told him he'll have to get a new kit, "
                   "because his is a disgrace. I told him he's going to be my partner till one of us dies, and that it'll "
                   "probably be him, because he's slow. He laughed, the idiot. Look after him when I'm not there, will you? He "
                   "always was the slow one. He was always the best one too, and I'll deny I said that."),
             line=("I'm just going to sit next to her for a bit, pata. She'll complain, and I'll let her. I've missed it."),
             topics={
                 "the_landing": T(
                     "Where did you land, Gladys?",
                     "In the Barrens, on my knees, with a stranger's blood on my hands from the call we were both racing to. I "
                     "never found out if that one lived. The orcs found me patching up one of theirs with my scarf a week later and "
                     "took me home. I've been at Mor'shan ever since, shouting at their healers, and they've never once told me to "
                     "stop."),
                 "the_notes": T(
                     "Did you leave notes for him?",
                     "At every board I could reach, two years ago, the same note. Arce, Comas, ask for the woman who swears at the "
                     "healers. I knew he'd understand it and nobody else would. Then I stopped, because I couldn't stand pinning "
                     "another one. Turns out he was reading boards in the other direction the whole time."),
                 "the_crew": T(
                     "What happens to the two of you now?",
                     "We ride together again, or walk, since there's no bike. Two people going toward whatever everybody else is "
                     "running from, the way we did for six years. He'll want to bring his bloody magic into it, and I'll swear at "
                     "him for it, and he'll do it anyway. That's how it works."),
             }),
    ],
)

# =====================================================================================================================
# IKER ETXEBERRIA (Guardian 30, Arathi West). Goal: to find his kids, and to build a fronton. Every list in reach for
# ninety names he's written from memory; a sighting of Basque children on the Stromgarde road two years ago; the trail
# cold at the ruins. Ending (profile): no answer, not one of the ninety, not Unai, not his mother; very quiet in the ruins;
# then the fronton against a barn, pelota for the farmhands' kids; somebody's coaching his ninety, and he hopes that
# somebody's loud. Still unknown.
# =====================================================================================================================
RECRUITS["iker_guardian"] = dict(
    level=30,
    ask=("Come on, come on, I've got ninety names in my pocket, every kid from my school, written from memory, and I'm "
         "going through every list in reach today. Hammerfall, the Undercity, Astranaar, all of them. You keep score, "
         "I'll read!"),
    after=("The fronton's up against Ada's barn, stone by stone, and twelve farm kids are hitting a ball against it badly "
           "and shouting. Somebody's coaching my ninety, somewhere. I hope they're loud. I hope they're louder than me, "
           "come on!"),
    people=[],
    fights={
        "rq_iker_stromgarde": dict(
            zone="Arathi West", sub="Stromgarde Keep", level=32, scales=True,
            waves=[["Syndicate Footpad", "Syndicate Watchman"],
                   ["Syndicate Shadowmage", "Syndicate Prowler", "Syndicate Footpad"],
                   ["Syndicate Watchman", "Syndicate Prowler", "Syndicate Shadowmage"]],
            intro=("The road the children were seen on ends at the ruins of Stromgarde, and the Syndicate squat in them. Iker "
                   "goes in shouting the children's school song, loud, in case any of them are inside and can hear it."),
            between=["Iker shouts every name on his list into the ruins between swings, one after another, the whole school, "
                     "and nobody answers but the Syndicate.",
                     "The last of them come out of the old gatehouse, and Iker stands in front of you and shouts come on, "
                     "come on, like he's on a touchline."],
            won=("The ruins are quiet. Iker walks through every room the Syndicate left, calling names, and then he stops in "
                 "the middle of the courtyard and stands there, very quiet, which is the strangest thing you've ever seen him "
                 "do."),
            where="the ruins of Stromgarde"),
    },
    quests=[
        dict(id="rq_iker_lists", title="Ninety Names", giver="arathi_wall_warden", turn_in="arathi_wall_warden",
             zone="Arathi West",
             desc=("Iker coached pelota and taught games at a school in Lekeitio on the Basque coast, loud, relentless and loved, "
                   "and the whole school was in session the day the worlds joined, all ninety kids. He landed alone in Arathi in the "
                   "rain with his grandfather's black txapela on his head, and he doesn't know where any of them landed, or his "
                   "partner Unai, or his mother. He's written all ninety names down from memory. Now he wants to go through every "
                   "list in reach, properly, all at once: the war hall at Hammerfall, the Undercity's drawers, the cabinet at "
                   "Astranaar. Warden Ada Rook has known him since he arrived, and she'll be waiting when you come back."),
             objectives=[{"type": "explore", "target": "Hammerfall", "near_npc": "hmf_tf_hall_scribe", "radius": 5,
                          "count": 1, "label": "Read the lists in Hammerfall's war hall with Iker"},
                         {"type": "explore", "target": "Undercity", "near_npc": "rq_lists_quince", "radius": 5,
                          "count": 1, "label": "Read Quince's drawers in the Undercity with Iker"},
                         {"type": "explore", "target": "Astranaar", "near_npc": "as_tf_hall_scribe", "radius": 5,
                          "count": 1, "label": "Read the cabinet at Astranaar with Iker"}],
             accept=("Go on, the both of you, and keep him fed. He forgets to eat when he's got a list in his hands."),
             done=("There was nothing, not one of the ninety, anywhere? I'm so sorry, Iker. Sit down, you're shaking. Listen to me, "
                   "there's something I should have told you before and I didn't think it mattered. Two years ago, on the "
                   "Stromgarde road, I saw a string of children walking with a couple of grown ones, singing in a tongue I didn't "
                   "know, sharp and fast. They were heading for the ruins. I never saw them come back."),
             line=("Hammerfall first, then the Undercity, then Astranaar, come on! You keep count, I'll read. If I go quiet, shout at me, come on."),
             topics={}),
        dict(id="rq_iker_stromgarde", title="The Stromgarde Road", giver="arathi_wall_warden",
             turn_in="arathi_stromgarde_antiquarian", zone="Arathi West",
             desc=("Two years ago Warden Ada Rook saw a string of children on the Stromgarde road with a couple of grown ones, "
                   "singing in a sharp, fast language she didn't know, heading for the ruins. She never saw them come back. Iker "
                   "is already on the road, singing his school's song as loud as he can, in case anybody who knows the words is "
                   "near enough to hear it. The Syndicate squat in Stromgarde's ruins now. Go in with him and search them, and "
                   "ask Antiquarian Vesh, who's been digging under Stromgarde for two years, whether she remembers any children."),
             objectives=[{"type": "fight", "target": "rq_iker_stromgarde", "count": 1,
                          "label": "Search the ruins of Stromgarde with Iker"}],
             accept=("Go and look, and come back, the pair of you. I'll be at my gap."),
             done=("Children, two years ago? No, and I've been here every day of those two years, digging under the inner keep. "
                   "I'd have noticed children, they're very noisy and they touch everything. The Syndicate were here before me, "
                   "and they don't keep children. If the little ones came this way, they went on past the ruins, or they went "
                   "somewhere the road doesn't go. Your friend's standing in the courtyard and he hasn't moved for a long time."),
             line=("They'd sing it back if they heard it. Every one of them knows it, I made them sing it every morning, so come on!"),
             topics={}),
        dict(id="rq_iker_fronton", title="Somebody Loud", giver="arathi_stromgarde_antiquarian",
             turn_in="arathi_wall_warden", zone="Arathi West",
             desc=("There's no answer. Not one of the ninety on any list, not Unai, not his mother, and the children on the "
                   "Stromgarde road walked past the ruins and out of anybody's memory. Iker stood in the courtyard for a long time, "
                   "silent, which nobody who knows him has ever seen. Then he turned round and started walking back to Arathi. "
                   "He's asked Warden Ada Rook if she's got a barn with a good flat wall. Go back with him."),
             objectives=[{"type": "explore", "target": "Arathi West", "near_npc": "arathi_wall_warden", "radius": 5,
                          "count": 1, "label": "Walk back to Ada Rook's farm with Iker"}],
             accept=("Go back with him, would you? I don't think he should walk that road quiet."),
             done=("He built it against my barn, a fronton, he calls it, stone by stone, with the farmhands carrying. Took a week. "
                   "Now there are twelve farm kids out there every evening hitting a ball against my barn with their hands, badly, "
                   "and he's shouting at all of them, come on, come on, and they love him. He told me he's going to coach every "
                   "kid he can reach. He said some of his ninety are out there being coached by somebody, and he hopes that "
                   "somebody's loud. He keeps the list of names in his pocket."),
             line=("Ada's got a barn. I'm going to need stone, and a lot of farmhands, and a ball. Come on, there's kids here "
                   "who need coaching."),
             topics={}),
    ],
)

# =====================================================================================================================
# MATEO ROJAS (Starcaller 31, Southern Thousand Needles). Goal: to finish the map, and to find his family. The finished
# star map, copied for every caravan leader so they can cross by night the way the old navigators did; a caravan lost
# in a storm, followed by his own stars; raiders in the dunes. Ending (profile): in the back of the caravan, Paula,
# Antonia and Josefa, heading for Freewind because they'd heard of a mad Chilean who maps the sky, following his map
# without knowing it was his; the goblin tower, and nobody's bored. Happy.
# =====================================================================================================================
RECRUITS["mateo_starcaller"] = dict(
    level=31,
    ask=("It's finished, the map of this sky, every star, every season. And it's not just a map, you see, it's a clock "
         "and a compass. Caravans could cross the Needles at night by it, the way the old navigators did at home. Come "
         "and help me give it away?"),
    after=("Josefa says the stars here are actually quite good. Antonia says the tower's too cold and then stays up till "
           "four in the morning. Paula says I'm still impossible. Look up, will you, tonight? There's a comet coming in "
           "the east, and I'd like to show you."),
    people=[
        ("rq_paula_rojas", "Paula Rojas", "Freewind Post", 70, 92, "human", "female", 18,
         "We came up the ramp on Bohl's caravan, my girls and I, and the tauren have been kind. I'm a nurse, if anybody "
         "needs one. I always seem to end up being the one who's needed."),
    ],
    fights={
        "rq_mateo_windward": dict(
            zone="Southern Thousand Needles", sub="The Windward Road", level=33, scales=True,
            waves=[["Galak Outrider", "Galak Windcatcher"],
                   ["Galak Khan's Chosen", "Galak Outrider", "Galak Outrider"],
                   ["Galak Khan's Chosen", "Galak Windcatcher", "Galak Khan's Chosen"]],
            intro=("By midnight Mateo has found the lost caravan by the stars alone, wagons circled in a hollow on the Windward "
                   "Road with the Galak riding round them, waiting for dawn. He switches off his red headlamp, says the moon's "
                   "on our side, and calls it down."),
            between=["The windcatchers throw sand into the air to blind the drivers, and Mateo laughs, because he doesn't need "
                     "to see the ground to know where he is.",
                     "The khan's chosen ride in last, and in the moonlight Mateo stands in front of the wagons with his arms "
                     "up, the sky pouring down on the centaurs."],
            won=("The Galak break and ride for the hills. The wagons open, the drivers climb out shaking, and from the back of "
                 "the last wagon a woman with two teenage girls climbs down and stops dead, looking at Mateo in the moonlight."),
            where="the Windward Road, where the lost caravan's circled"),
    },
    quests=[
        dict(id="rq_mateo_map", title="A Map That Is Also a Clock", giver="fw_caravan_master",
             turn_in="fw_caravan_master", zone="Freewind Post",
             desc=("Mateo kept the instruments running at a mountaintop observatory above the Elqui valley in Chile for "
                   "seventeen years. Technician, not astronomer, and he'll correct you. He went up the mountain every month, two "
                   "weeks up and two down, while his wife Paula held everything together and his daughters Antonia and Josefa "
                   "thought it was boring. He landed under the wrong stars and spent his first winter learning them from scratch. "
                   "Now he's finished a map of this sky, and he's realised caravans could use it to cross the Needles at night. "
                   "Caravan-Master Bohl runs four caravans a week up the Freewind ramp."),
             objectives=[{"type": "dialogue", "topics": ["the_map", "the_caravans", "bohl"]}],
             accept=("The star man. He's been talking at me about navigation for a week, and I've understood one word in "
                     "five."),
             done=("Fine, I'll give his copies to every caravan I send out, and they can try it on the night crossings. He's "
                   "made twenty, by hand, in that red light of his. If it gets even one of my caravans in on time, I'll buy him a "
                   "telescope, whatever a telescope is. He told me. I didn't follow it. He was very happy telling me, though."),
             line=("You ask him what his drivers need, and I'll explain the rest. I'll try to explain only some of the rest. "
                   "That's a promise."),
             topics={
                 "the_map": T(
                     "What's Mateo's star map?",
                     "A great sheet of every star in this sky, drawn by hand, with lines and circles and numbers, and the seasons "
                     "marked round the edge. He says it's a calendar and a clock and a compass all at once. He held it up to the "
                     "sky last night and showed me where the road to the Shimmering Flats lies by the stars. I've driven that road "
                     "forty years and never once looked up."),
                 "the_caravans": T(
                     "Why would caravans use it?",
                     "Because the day crossings are murder in the heat, and the night crossings get lost. My drivers follow the "
                     "road, and when the road's buried by a sandstorm, they stop and wait and lose a day, or don't stop and lose a "
                     "wagon. He says with his map a driver can cross the Needles in the dark and never lose the way. If he's right, "
                     "it changes everything."),
                 "bohl": T(
                     "What do you make of Mateo?",
                     "Harmless, my drivers said, when he first came, and the goblins on the flats let him climb their towers to "
                     "look up all night. He talks more than anybody I've met, and every second thing is about the sky. Twice a "
                     "year he walks into Freewind with two names folded in his pocket, reads the whole list at the hub, and walks back without saying a word. On the way out he talks about the stars. On the way back he doesn't."),
             }),
        dict(id="rq_mateo_windward", title="By His Own Stars", giver="fw_caravan_master", turn_in="rq_paula_rojas",
             zone="Southern Thousand Needles",
             desc=("One of Bohl's caravans took Mateo's map on a night crossing, and a sandstorm came down on the Windward Road, "
                   "and the caravan never arrived. Bohl's drivers won't go out after it in the dark. Mateo will, navigating by "
                   "his own stars, because he says if the map's good, it'll find the caravan, and if it isn't, he wants to know. "
                   "The Galak centaurs ride the Windward Road at night. Go out with him."),
             objectives=[{"type": "fight", "target": "rq_mateo_windward", "count": 1,
                          "label": "Find the lost caravan on the Windward Road"}],
             accept=("Bring my wagons home. Bring the star man home too. I've grown used to him."),
             done=("It's you, Mateo Rojas, look at you, look at your hair, you look like you've been living on a mountain. We've "
                   "been following a map, did you know that? A goblin trader sold me a copy of a star map in Ratchet, and said "
                   "some mad Chilean on the Needles had drawn it, and I knew. I knew from the handwriting on the edge, you write your sevens like your father did. The girls didn't believe me, so come here and show them."),
             line=("The storm's moved the road, but it hasn't moved the sky. That's the whole point. Follow me, and look up "
                   "every so often."),
             topics={}),
        dict(id="rq_mateo_look_up", title="Look Up", giver="rq_paula_rojas", turn_in="rq_paula_rojas",
             zone="Freewind Post",
             desc=("Paula, Antonia and Josefa came through together, and they've been living at a camp in the Barrens, and when "
                   "Paula heard about a mad Chilean on the Needles who maps the sky, she knew. They followed his own map across "
                   "the desert without knowing the map was his. Now they're at Freewind, and the girls are taller than Mateo "
                   "remembers, and they keep looking at him sideways like they're checking he's real. Josefa's holding his sleeve and pretending she isn't. Talk to Paula."),
             objectives=[{"type": "dialogue", "topics": ["the_girls", "the_map", "the_mountain"]}],
             accept=("Sit, please, you're his friend. He's been introducing you as the person who looked up. I don't know what "
                     "that means, and I'm not going to ask."),
             done=("He took them up the goblin tower last night, both of them, the way he always wanted to take them up the "
                   "mountain, and made them look up. Josefa said the stars here are actually quite good. Antonia said the tower "
                   "was too cold, and then she stayed up till four in the morning asking him the names of things. Neither of them was bored, not once. I stood at the bottom and listened to the three of them talking, and I cried, and I "
                   "didn't let any of them see."),
             line=("I'm going to be quiet now, for once. I'd like to listen to them talk. They've got such grown up voices."),
             topics={
                 "the_girls": T(
                     "How are Antonia and Josefa?",
                     "Seventeen and fifteen now, and taller than me, and furious with their father for taking three years, and so "
                     "relieved they can't stop touching his sleeve. They used to say the mountain was boring, every month, when he "
                     "went up. He used to agree with them, and go anyway. I think they've forgiven him for that, mostly."),
                 "the_map": T(
                     "How did you find his map?",
                     "A goblin trader in Ratchet was selling copies of a star map for crossing the desert at night. I looked at it "
                     "and knew the handwriting on the edge, the way he makes his sevens. The trader said some mad Chilean on the "
                     "Needles drew it. We joined the first caravan going to Freewind and followed his stars across the dark, the "
                     "girls holding the map, without either of them knowing their father drew it."),
                 "the_mountain": T(
                     "Is he going to keep looking at the sky?",
                     "Of course he is, he's Mateo. He chose the sky over us for seventeen years, two weeks of every month, and I "
                     "let him, because it made him happy and because I'm stubborn too. He says he's been thinking for three years "
                     "about which one he really wanted. I told him he doesn't have to choose any more. We'll just all go up the "
                     "tower together."),
             }),
    ],
)

# =====================================================================================================================
# IMELDA SALONGA (Primalist 31, Freewind Post). Goal: a proper fight, and her mother in the crowd. The Gurbashi Arena
# will host a bout under rules if somebody can find a fighter worth it; the road to Stranglethorn made safe for her
# mother; ten rounds against an orc champion with a count and a timekeeper. Ending (profile): she wins in the ninth; her
# mother shouts, the only time Imelda's ever heard her shout, wraps her hands and says it was never a phase; that winter
# her mother dies in her sleep, having seen what she came to see; Imelda wraps her hands the way her mother did, too
# loose, and won't fix it. Sad.
# =====================================================================================================================
RECRUITS["imelda_primalist"] = dict(
    level=31,
    ask=("Dorka says the Gurbashi Arena will run a real bout, rules, a count, a timekeeper, if somebody finds a fighter "
         "worth it. Ay, I'm worth it. And 'Nay's coming to watch, the whole way to Stranglethorn. You're coming too, "
         "sige?"),
    after=("'Nay went in her sleep, at Freewind, in the winter. She was tired from the road, and she'd seen what she came "
           "to see. I wrap my hands the way she wrapped them in the arena now, too loose. I'm not going to fix it, so don't "
           "tell me to."),
    people=[
        ("rq_bout_keeper", "Bout-Keeper Rhaza", "Gurbashi Arena", 50, 50, "troll", "female", 6,
         "Da arena runs on blood most nights. Once in a while, somebody wants a fight wit' rules in it, and I keep da "
         "count. Dose are da good nights, mon."),
    ],
    fights={
        "rq_imelda_green_cut": dict(
            zone="Northern Stranglethorn", sub="The Green Cut", level=33, scales=True,
            waves=[["Thornback Ape", "Greenpelt Panther"],
                   ["Coilvine Python", "Thornback Ape", "Vinecrest Raptor"],
                   ["Thornback Ape", "Thornback Ape", "Greenpelt Panther"]],
            intro=("Imelda's mother is on the wagon behind you, wrapped in a shawl, complaining about the heat, and the Green "
                   "Cut is the last stretch of jungle before the arena. Imelda goes ahead to clear it, bouncing on her toes "
                   "like she's already in the ring."),
            between=["The apes come down out of the trees, and Imelda takes the first one with a combination she says is "
                     "from the tyre shop gym in Navotas, and her fists come away glowing.",
                     "The jungle sends its biggest last, and Imelda tells you to watch her footwork, because her mother will "
                     "be watching it tomorrow."],
            won=("The Cut's clear. Imelda's mother climbs down off the wagon at the arena gate, looks up at the great broken "
                 "stone bowl of it, and says, in Tagalog, that it's very big and very dirty."),
            where="the Green Cut, the last stretch before the arena"),
    },
    quests=[
        dict(id="rq_imelda_bout", title="A Fight With Rules", giver="fwp_tf_caravan_orc", turn_in="fwp_tf_caravan_orc",
             zone="Freewind Post",
             desc=("Imelda sold fish in the market at Navotas in the mornings and boxed in a gym above a tyre shop in the "
                   "evenings, and her mother called it a phase for nineteen years. Her mother saw her fight once, early, and "
                   "walked out after the first round. Here Imelda found her fists can heal, and two summers ago her mother "
                   "turned up at Freewind on a goblin barge, having asked after her in four languages the whole way down the "
                   "coast. She still calls it a phase. Imelda wants a proper fight, with rules and a count and somebody keeping "
                   "time, and her mother in the crowd. Caravan Guard Dorka has heard something about the Gurbashi Arena."),
             objectives=[{"type": "dialogue", "topics": ["the_arena", "the_champion", "her_mother"]}],
             accept=("The fish woman with the healing fists. She's been hitting my practice post every morning for a year, and "
                     "it's started to splinter."),
             done=("Go and tell her yes, then, and tell the bout-keeper at the arena that Dorka of Freewind vouches for her. "
                   "The road to Stranglethorn's long, and the last stretch through the jungle's the worst, so somebody had better "
                   "go ahead of her mother's wagon. If she wins, I want to hear about every round. If she loses, I want to hear "
                   "about it too."),
             line=("You ask her, sige. I'll keep hitting the post. If I stop hitting it, I'll start hoping, and I don't like "
                   "hoping."),
             topics={
                 "the_arena": T(
                     "What's happening at the Gurbashi Arena?",
                     "Most nights it's blood and money and no rules at all, whoever's left standing. But once a season the old "
                     "bout-keeper there, Rhaza, runs a fight with rules in it, a count, a timekeeper, ten rounds, the way the old "
                     "trolls used to fight before the arena went bad. She needs a fighter worth it. I told her about your friend. "
                     "She laughed, and then she asked how far away Freewind is."),
                 "the_champion": T(
                     "Who would Imelda fight?",
                     "Grukk Ironjaw, an orc out of Grom'gol, who's won every fight with rules for three seasons and broken the "
                     "jaw of everybody he's beaten. Big, slow and very hard to knock down. Your friend's small and fast and hits "
                     "like a falling rock. I'd pay to see it. Most of Stranglethorn would."),
                 "her_mother": T(
                     "Will her mother come?",
                     "The little old lady at the Post who calls it a phase? She'll come, if your friend asks her right. "
                     "She came halfway across this world on a barge to find her daughter, asking every goblin she met. A trip to "
                     "Stranglethorn won't frighten her. It's what she'll see at the end of it that frightens her, I think."),
             }),
        dict(id="rq_imelda_green_cut", title="The Green Cut", giver="fwp_tf_caravan_orc", turn_in="rq_bout_keeper",
             zone="Northern Stranglethorn",
             desc=("Imelda's mother has agreed to come and watch, after a long silence and a longer argument in Tagalog. She's "
                   "travelling by caravan wagon with a shawl over her head, complaining about the heat and the food and the "
                   "boat. The road from Grom'gol to the Gurbashi Arena runs through the Green Cut, the worst stretch of jungle, "
                   "and Imelda wants it cleared before the wagon gets there. Go ahead of the wagon with her and clear the Cut, "
                   "then find the bout-keeper at the arena. Her mother has told her twice that the jungle's a sign."),
             objectives=[{"type": "fight", "target": "rq_imelda_green_cut", "count": 1,
                          "label": "Clear the Green Cut ahead of her mother's wagon"}],
             accept=("Mind the apes in the Cut. They throw things, and they're very accurate."),
             done=("Dorka's fighter, is it? Small, mon, very small, and Grukk's da size of a door. But I've seen your friend's "
                   "hands, and dey glow when she hits, and I like dat. Ten rounds, a count, a timekeeper, rules. Tomorrow at "
                   "noon. And da little lady in da shawl, she can sit in da front row, I'll keep it for her. She's already told me da arena's dirty, and she's right."),
             line=("Clear it before 'Nay gets here, ay? I don't want her seeing a single monkey. She'll only say it's a sign."),
             topics={}),
        dict(id="rq_imelda_ten_rounds", title="It Was Never a Phase", giver="rq_bout_keeper",
             turn_in="rq_bout_keeper", zone="Gurbashi Arena",
             desc=("Ten rounds, with a count and a timekeeper, in the great broken stone bowl of the Gurbashi Arena, against "
                   "Grukk Ironjaw, who's the size of a door and has broken the jaw of everybody he's beaten. The crowd's the "
                   "loudest Stranglethorn's heard in years. Imelda's mother is in the front row in her shawl, with her hands "
                   "folded in her lap, not looking at the ring until the bell. You're in Imelda's corner. When it's over, "
                   "Bout-Keeper Rhaza will want a word."),
             objectives=[{"type": "dialogue", "topics": ["the_fight", "the_ninth", "her_mother"]}],
             accept=("Stand in her corner, and give her water between da rounds. Dat's all a corner's for, mon, water and "
                     "lies."),
             done=("Her mother stood up in da ninth round and shouted, in her own tongue, and da whole arena went quiet to hear "
                   "it, and den your friend put Grukk down for da count. After, in da tunnel, da little old lady took her daughter's "
                   "hands and wrapped dem for her, slow, too loose, and said something. Your friend told me later what it was. She "
                   "said it was never a phase. Your friend cried harder dan Grukk did, and Grukk cried a lot. Best night dis arena's "
                   "had in a hundred years."),
             line=("Water between rounds, and nothing else. Don't tell me I'm winning. Don't tell me where 'Nay's looking."),
             topics={
                 "the_fight": T(
                     "How did the fight go?",
                     "Grukk had her down in da second and da fourth, and both times she got up before da count of six and laughed at "
                     "him. She's quick, mon, very quick, and every time she hit him, her hands glowed, and some of his cuts closed "
                     "up after, which confused him very badly. By da seventh he couldn't find her. By da eighth he was slowing. "
                     "Da crowd stopped shouting for him in da eighth."),
                 "the_ninth": T(
                     "What happened in the ninth round?",
                     "In da ninth her mother stood up. Da little lady in da shawl, who hadn't looked at da ring once till da fifth, "
                     "stood up out of her seat and shouted, one word, over and over, and da whole arena turned round to look. Your "
                     "friend heard it. I saw her hear it. Three punches after dat, Grukk went down, and he stayed down, and I counted "
                     "him out."),
                 "her_mother": T(
                     "What did her mother say?",
                     "In da tunnel, after, she wrapped her daughter's hands, which she'd never done in her life, slow and too loose, "
                     "da way somebody does it who's only watched. Your friend let her. Den she said something quiet, and your "
                     "friend's face went to pieces. I asked her later what it was. She said, 'Nay said it was never a phase."),
             }),
    ],
)

# =====================================================================================================================
# ILEANA DRAGOMIR (Necromancer 31, the Plague Depths). Goal: to play again, and to find Andrei. A Forsaken luthier who
# made violins when he was alive will make her one if she brings wood, gut and horsehair from places nobody sensible
# goes; she criticises everything and saves your life twice; it's not a good violin, it's the only one. Ending
# (profile): she plays it at an inn in Brill, out of practice and furious; a man in the corner stands up halfway through,
# Andrei, teaching music to Forsaken children who can't sleep; she finishes the piece first, then the conversation, in
# one sentence, and this time she can say it twice. Happy.
# =====================================================================================================================
RECRUITS["ileana_necromancer"] = dict(
    level=31,
    ask=("There's a Forsaken in the Undercity who made violins when he was alive. He says he'll make me one if I bring him "
         "what it needs, from places nobody sensible goes. You're not sensible. I've watched your footwork. Come with me."),
    after=("I said it twice. I'd never been able to say it once, in all those years, and I said it twice, in an inn in "
           "Brill, in front of a room of dead children. The violin's terrible. I'm playing it every night anyway, and "
           "Andrei's teaching the children the second part. Stand up straight, by the way."),
    people=[
        ("rq_luthier_marrow", "Luthier Gideon Marlowe", "Undercity", 96, 112, "forsaken", "male", 4,
         "I made forty violins when I was alive, and I remember every one of them better than I remember my wife. Don't "
         "tell her that, if you ever meet her."),
        ("rq_andrei_dragomir", "Andrei Dragomir", "Brill", 41, 50, "human", "male", 9,
         "I teach the little ones music in the evenings, the Forsaken ones who can't sleep. They're terrible, and they "
         "practise more than any children I ever taught in Cluj."),
    ],
    fights={
        "rq_ileana_orchard": dict(
            zone="Silverpine North", sub="Malden's Orchard", level=33, scales=True,
            waves=[["Orchard Shambler", "Windfall Wasp"],
                   ["Corrupted Treant", "Orchard Shambler"],
                   ["Corrupted Treant", "Windfall Wasp", "Windfall Wasp"]],
            intro=("The luthier said the old maples in Malden's Orchard grew slow and straight for a hundred years before the "
                   "plague came, and that the heartwood's still sound. Ileana picks out the tree she wants in ten seconds, and "
                   "the orchard wakes up."),
            between=["Ileana tells you your footwork is a disgrace, and then freezes the shambler behind you solid before it "
                     "can take your head off.",
                     "A treant pulls itself out of the ground under the maple she wants, and Ileana says, coldly, that it's "
                     "standing on her violin."],
            won=("The orchard's quiet. Ileana cuts a billet of heartwood from the old maple, taps it with her knuckle, listens, "
                 "and says it'll do, which is the most enthusiastic thing she's said all year."),
            where="the old maples of Malden's Orchard"),
        "rq_ileana_farthing": dict(
            zone="Silverpine North", sub="Olsen's Farthing", level=33, scales=True,
            waves=[["Farthing Hound", "Farthing Hound"],
                   ["Risen Farmhand", "Farthing Hound", "Risen Farmhand"],
                   ["Risen Farmhand", "Risen Farmhand", "Farthing Hound"]],
            intro=("Olsen's Farthing kept draft horses once, and the luthier wants white tail hair from them for the bow and "
                   "gut for the strings, and he says the farthing still has what he needs in its old tack room. The dead who "
                   "work the farthing don't want it disturbed."),
            between=["Ileana says the farmhands are holding their forks like amateurs, and then she does something cold and "
                     "precise that takes two of them off your back at once.",
                     "The last of the hounds come out of the barn, and Ileana counts the rhythm of their charge out loud, in "
                     "Romanian, and steps aside on the beat."],
            won=("The farthing's quiet. Ileana comes out of the old tack room with a hank of white horsehair and a coil of gut "
                 "wrapped in cloth, and tells you you've saved her life once today, so she's only one ahead."),
            where="the old tack room at Olsen's Farthing"),
    },
    quests=[
        dict(id="rq_ileana_luthier", title="Forty Violins", giver="rq_luthier_marrow", turn_in="rq_luthier_marrow",
             zone="Undercity",
             desc=("Ileana played second violin in the orchestra at Cluj for eleven years, corrected in public by a man with a "
                   "stick, and she was very good. She was in rehearsal in the middle of a Bartok quartet when the worlds joined, "
                   "and she landed in Tirisfal without her violin. Only the shoulder rest came through, still strapped to her back "
                   "for the walk home, and she's worn it across her back for three years with nothing to put it on. Her husband "
                   "Andrei is somewhere, and their last conversation is unfinished. Now a Forsaken luthier in the Undercity, who "
                   "made violins when he was alive, has offered to make her one."),
             objectives=[{"type": "dialogue", "topics": ["the_violin", "what_he_needs", "about_ileana"]}],
             accept=("The violinist with the cold hands and the empty shoulder rest. Sit down, and don't touch the varnish, it's "
                     "been drying for a year."),
             done=("Maple from Malden's Orchard, and horsehair and gut from the old tack room at Olsen's Farthing, and bring them "
                   "back to me whole. Spruce I have, I've been hoarding it. It won't be a good violin, I'm telling you now, I don't "
                   "have the tools I had. But it'll be a violin, and she's going to be furious about every flaw in it, and she's "
                   "going to play it anyway. I can tell."),
             line=("Ask him what he needs, and don't let him tell you about his wife, he'll go on for an hour. I'll be looking "
                   "at his spruce."),
             topics={
                 "the_violin": T(
                     "Can you really make her a violin?",
                     "I made forty when I was alive, in a workshop in Lordamere, every one of them by hand. My hands remember the "
                     "work better than my head remembers anything. I haven't made one since I came back, because nobody here needs "
                     "a violin. Then she came into my shop and stood looking at an old fiddle on my wall for half an hour without "
                     "breathing."),
                 "what_he_needs": T(
                     "What do you need to make it?",
                     "Spruce for the top I have. Maple for the back and the neck, old and slow grown, and there's none better than "
                     "the old trees in Malden's Orchard, though the orchard's gone bad. Gut for the strings and white horsehair for "
                     "the bow, and Olsen's Farthing kept draft horses and its own tack room. The dead who keep the farthing don't "
                     "let anybody in."),
                 "about_ileana": T(
                     "What do you make of Ileana?",
                     "She told me three things that were wrong with that old fiddle on my wall in the first minute, and every one of "
                     "them was right. She's sharp as a chisel and twice as cold, and she apologised to me afterwards for being rude, "
                     "very properly, which surprised us both. She carries that shoulder rest like other people carry a locket. I've known a few players in my time, and I'd say she's the real thing."),
             }),
        dict(id="rq_ileana_orchard", title="Maple from Malden's Orchard", giver="rq_luthier_marrow",
             turn_in="rq_luthier_marrow", zone="Silverpine North",
             desc=("The luthier needs maple for the back and neck of the violin, old and slow grown, and the best on this side "
                   "of the sea is in Malden's Orchard in Silverpine, where the trees have gone bad and the dead walk between "
                   "them. Ileana will choose the tree herself, because she says nobody else could hear the difference. She'll "
                   "also criticise everything you do on the way there, the whole time. The dead in the orchard won't care which tree she picks. Keep them off her while she cuts the heartwood."),
             objectives=[{"type": "fight", "target": "rq_ileana_orchard", "count": 1,
                          "label": "Get the maple heartwood out of Malden's Orchard"}],
             accept=("The old maples, mind, at the north end. The young ones are no good, they grew too fast."),
             done=("That's sound heartwood, beautiful, I can hear it when I tap it. She says you saved her life in the orchard, "
                   "and that she saved yours, and that she's ahead on the count. Now the gut and the horsehair from the Farthing, "
                   "and I can start. I've already drawn the shape on my bench. My hands are shaking, look, and the dead don't "
                   "shake."),
             line=("You're standing like a sack of potatoes. Feet apart, weight forward, and watch my left. I'll tell you when "
                   "to move."),
             topics={}),
        dict(id="rq_ileana_farthing", title="Gut and Horsehair", giver="rq_luthier_marrow",
             turn_in="rq_luthier_marrow", zone="Silverpine North",
             desc=("Olsen's Farthing kept draft horses before the plague, and the old tack room still holds what the luthier "
                   "needs: white tail hair for the bow and gut for the strings, kept dry in a chest for twenty years. The dead "
                   "who still work the farthing don't want it disturbed. Ileana's in a hurry now, and hiding it badly. She's started humming under her breath when she thinks nobody's listening. Get her into the tack room and back out again."),
             objectives=[{"type": "fight", "target": "rq_ileana_farthing", "count": 1,
                          "label": "Get the horsehair and gut from Olsen's Farthing"}],
             accept=("The tack room's behind the big barn. Don't let her touch the hair with her bare hands, it takes the oil."),
             done=("Six weeks at my bench, and it's finished, and I'll tell you honestly it's not a good violin. "
                   "The scroll's lopsided and the varnish is a disgrace. She took it out of my hands, put it under her chin on her "
                   "old shoulder rest, and played one scale, and then she put it down and walked out of my shop without a word. "
                   "She's at the inn in Brill tonight. She asked me to tell you she'd like an audience."),
             line=("Two left on the count. Mine, I mean. You're doing better. Your footwork's still a disgrace."),
             topics={}),
        dict(id="rq_ileana_brill", title="The Bartok, Sharply", giver="rq_luthier_marrow",
             turn_in="rq_andrei_dragomir", zone="Brill",
             desc=("The violin's finished, lopsided scroll and all, and Ileana has asked the party to the inn at Brill tonight. "
                   "She's going to play for the first time in three years, out of practice, on an instrument she's already listed "
                   "eleven faults in, in front of a room of Forsaken farmers and whoever else wanders in. She's furious about it in advance. She's told everyone she expects nothing. Go to the inn and listen."),
             objectives=[{"type": "explore", "target": "Brill", "near_npc": "mailbox_brill_innkeeper", "radius": 5,
                          "count": 1, "label": "Go to the inn at Brill and listen"}],
             accept=("Go and listen to her. And afterwards, tell me how it sounded. Don't tell her."),
             done=("I heard the Bartok from the back of the room and I knew, before I'd even looked up, that there's only one "
                   "person on this world who'd play it that sharply and that angrily. I stood up in the middle of it. She saw me. "
                   "She didn't stop, she finished the whole piece first, every note, because of course she did. Then she came "
                   "over and said the sentence we never finished, the one she could never say. Then she said it again, to make "
                   "sure I'd heard. I'd heard the first time."),
             line=("Don't look at me while I play. Look at the floor. If I stop in the middle, nobody's to clap."),
             topics={}),
    ],
)

# =====================================================================================================================
# RHYS MORGAN (Ranger 31, Stonetalon West). Goal: to find out if Brecon came through. A Welsh trader's word of a camp of
# people from the Beacons far across the mountains; the long way, Tegan scouting ahead; the camp, empty, abandoned long
# ago. Ending (profile): no list, no names, no answer; a hawk roughly carved on a gatepost and the word Gwen; he decides
# to believe it's his mam, carves a hawk and his own name under it, and makes the Sun Rock boy his apprentice. Still
# unknown.
# =====================================================================================================================
RECRUITS["rhys_ranger"] = dict(
    level=31,
    ask=("Dai the trader says there's a camp of Beacons people, far over the mountains in the Aspen country. Brecon folk, "
         "cariad, maybe. I'd like to go and see, quiet, with Tegan up front. Will you walk it with me?"),
    after=("A hawk on a gatepost, and my mam's name under it, or somebody's mam's. I've decided it's mine. Tegan liked the "
           "post, she sat on it for an hour. Tomos from Sun Rock's flying her this week, my apprentice now, and he's better "
           "at it than I was, duw."),
    people=[
        ("rq_dai_pritchard", "Trader Dai Prosser", "Sun Rock Retreat", 50, 50, "human", "male", 13,
         "Wool from the high country, iron from the low, and a bit of gossip thrown in for nothing. Shwmae, take a look, "
         "nothing's dear today."),
    ],
    fights={
        "rq_rhys_blackneedle": dict(
            zone="The Aspen Wilderness", sub="Blackneedle Rise", level=33, scales=True,
            waves=[["Blackneedle Wolf", "Blackneedle Wolf"],
                   ["Timber Bear", "Goldwood Lynx"],
                   ["Blackneedle Wolf", "Timber Bear", "Blackneedle Wolf"]],
            intro=("Tegan comes back from her scouting low and fast, and lands on Rhys's glove with her feathers up. He goes "
                   "very quiet and says wolves, mind, ahead and left. He's quite right."),
            between=["Tegan circles over the rise calling, and Rhys reads her like a map, telling you where the bear's coming "
                     "from before you can see it.",
                     "The pack comes again from the trees, and Rhys whistles Tegan up out of harm's way before he draws, "
                     "talking to her the whole time in Welsh."],
            won=("The rise is quiet. Tegan drops onto Rhys's glove and he feeds her from his pouch, telling her she's a good "
                 "girl, tidy, very tidy. Then he looks down into the meadow beyond, where there's a ring of old tents."),
            where="Blackneedle Rise, above the meadow"),
    },
    quests=[
        dict(id="rq_rhys_beacons", title="Beacons People", giver="rq_dai_pritchard", turn_in="rq_dai_pritchard",
             zone="Sun Rock Retreat",
             desc=("Rhys flew hawks in the Brecon Beacons all his life, and his mam ran a cafe in the town with Welsh cakes on "
                   "the counter and his hawk on a perch outside. He landed in Stonetalon with Tegan, his Harris's hawk, on his "
                   "glove, the only thing from home he has. He doesn't know if Brecon came through, or his mam. Now Dai "
                   "Prosser, a Welsh trader who works the Sun Rock road, has heard of a camp of people from the Beacons, far "
                   "over the mountains in the Aspen country. Rhys has asked you to hear it from Dai, slowly, while he holds "
                   "Tegan."),
             objectives=[{"type": "dialogue", "topics": ["the_camp", "the_road", "brecon"]}],
             accept=("Rhys Morgan, and that bird of his. Sit down, butt, I know why you've come, and I'll tell you all of it."),
             done=("Go over by Blackneedle, then, and down into Elkhorn Meadow, and you'll see the camp from the rise, if it's "
                   "still there. I'll be honest with you, the fellow who told me heard it a year ago and more. I hope you find "
                   "them, I do. Everybody from home I meet out here makes me homesick for a week. You go careful with that "
                   "hawk."),
             line=("You ask him, cariad. I'll hold Tegan. She doesn't like traders, and she's not wrong about most of them."),
             topics={
                 "the_camp": T(
                     "What did you hear about the camp?",
                     "A drover I met at Freewind said there was a camp of Welsh people in the Aspen country, over the mountains, "
                     "up by Elkhorn Meadow. Beacons people, he said, he could tell by how they talked, all sing song and "
                     "complaining about the rain. A couple of dozen, living rough, with sheep they'd found somewhere. That was a "
                     "year ago, more."),
                 "the_road": T(
                     "How do we get there?",
                     "Over the mountains east of Stonetalon, through the Aspen country and up past Blackneedle Rise, where the "
                     "wolves are, and down into Elkhorn Meadow. It's a long walk, and a cold one, and nobody uses that road except "
                     "the tauren hunters. His bird'll see more than you will. I'd let her go first, if I were you."),
                 "brecon": T(
                     "Did anyone mention Brecon?",
                     "The drover said one of them talked about a cafe in a town with a cathedral, and Welsh cakes, and a mountain "
                     "behind it. That's all he had. Rhys went white when I said cafe, and he hasn't said a word since. I didn't "
                     "know his mam had a cafe till just now. I'd have said it gentler if I'd known."),
             }),
        dict(id="rq_rhys_blackneedle", title="Tegan First", giver="rq_dai_pritchard", turn_in="asp_meadow_scout",
             zone="The Aspen Wilderness",
             desc=("The road to the Beacons camp runs east over the mountains into the Aspen country and up past Blackneedle Rise, "
                   "where the wolves hunt in packs and the bears don't share the trail. Rhys is letting Tegan go first. He reads "
                   "her flight the way other people read a map, and he talks to her the whole way in a soft, steady voice. Keep "
                   "up, keep quiet, and be ready when she comes back low. Scout Owen Tallgrass watches Elkhorn Meadow from the "
                   "rise, and he'll know about the camp."),
             objectives=[{"type": "fight", "target": "rq_rhys_blackneedle", "count": 1,
                          "label": "Get over Blackneedle Rise with Rhys and Tegan"}],
             accept=("Mind the wolves on the rise. And mind that bird, she's worth more than both of us."),
             done=("The camp in the meadow? There was one, a while back, newcomers, singing at night, with a few sheep. I watched "
                   "them from up here for a whole summer, and then one morning they were gone, every one of them, and the sheep too. "
                   "I never saw which way they went. Nobody's camped there since, and I'm sorry for it. Your friend's already walking down "
                   "the slope with his hawk."),
             line=("Quiet, now, in the woods, and let Tegan look. If she comes back low, get behind me. She's never once been "
                   "wrong, mind."),
             topics={}),
        dict(id="rq_rhys_empty_camp", title="A Hawk on the Gatepost", giver="asp_meadow_scout",
             turn_in="asp_meadow_scout", zone="The Aspen Wilderness",
             desc=("The Beacons camp in Elkhorn Meadow has been empty a long time. The tents are rotted, the sheep pens are "
                   "broken, and the fire pits are full of grass. Scout Tallgrass watched the people who lived there for a summer "
                   "and never saw which way they went. Rhys walked down into it without a word, with Tegan on his arm, and he's "
                   "standing in the middle of it. Walk down with him."),
             objectives=[{"type": "explore", "target": "The Aspen Wilderness", "sub": "Elkhorn Meadow", "radius": 6,
                          "count": 1, "label": "Walk through the empty camp with Rhys"}],
             accept=("Go down and stand with him. A man shouldn't stand in a place like that by himself."),
             done=("He stood in the middle of it a long while with the bird on his arm, and then he walked round the edge, slow, "
                   "touching things. At the gate there's a post, and somebody had carved a hawk on it, rough, with a knife, and a "
                   "name under it. Gwen, he said. That's my mam's name, he said, or somebody's mam's. He decided it was hers. Then "
                   "he carved a hawk of his own under it, and his name, and came back up the slope. He says he's going home to "
                   "Stonetalon to teach a boy to fly hawks."),
             line=("I'll walk round on my own a bit, if that's all right. Tegan stays with me. Don't go far, mind."),
             topics={}),
    ],
)

# =====================================================================================================================
# HENRIK DAHL (Mage 32, the Frostward Descent). Goal: to finish the standard, and the calculation. One last set of
# measurements from the very bottom of the Frostward Descent, at the limit he never approaches, with you watching his
# back; on the way up, a Danish trader with a list from a Copenhagen camp, university staff among them. Ending
# (profile): Mette's name among those who didn't survive, the lecture theatre came down; he reads it twice and finishes
# the calculation out loud, to the end, for the first time; the standard, dedicated to her by name. Sad.
# =====================================================================================================================
RECRUITS["henrik_mage"] = dict(
    level=32,
    ask=("I need one last set of figures, from the very bottom of the Frostward Descent, where nobody's been. The arcane's "
         "strongest there, and I'll have to work at the limit I've spent three years staying away from. The objective is "
         "simple. I'd like you watching my back."),
    after=("The standard's published. Forty one pages, every limit measured, and her name on the first page, Mette Dahl, "
           "spelled correctly. She'd have found three errors in it by lunchtime. I wish she could. I've checked it eleven "
           "times, and I'm going to check it again tonight."),
    people=[
        ("rq_lars_kjaer", "Trader Lars Kjaer", "Tarren Mill", 36, 46, "human", "male", 17,
         "Rye bread, salt herring, and lists from every camp between here and the sea. People don't buy much herring. "
         "They buy the lists."),
    ],
    fights={},
    quests=[
        dict(id="rq_henrik_limit", title="The Limit", giver="rq_lars_kjaer", turn_in="rq_lars_kjaer",
             zone="The Frostward Descent",
             desc=("Henrik was a structural engineer in Copenhagen who argued with his wife Mette at breakfast about things that "
                   "didn't matter, for fun. Mette taught at the university. He's worked out, with care, that she'd have been in a "
                   "lecture theatre at ten past nine on the morning the worlds joined, and he stops the calculation precisely "
                   "there, every time. Here he measures the arcane in the Frostward Descent so the next caster doesn't have to "
                   "find the limit with their own body, eleven books of it. For his standard he needs one last set of figures, from "
                   "the very bottom, where something made of the arcane itself lives. Go down with him, watch his back while he "
                   "works at the limit, and come up by Tarren Mill."),
             objectives=[{"type": "kill", "target": "Latticeborn", "count": 1, "zone": "the_frostward_descent",
                          "label": "Hold off the thing at the bottom while Henrik measures"},
                         {"type": "explore", "target": "The Frostward Descent", "sub": "The Lattice Deeps",
                          "radius": 6, "count": 1, "label": "Stand with Henrik at the bottom of the Descent"}],
             accept=("Henrik's going all the way down again? Come up to Tarren Mill after, the both of you, and sit by my fire. "
                     "You'll be frozen to the marrow."),
             done=("You've come up out of the Frostward, both of you, and he's carrying his notebook like a newborn. He asked "
                   "me where I'd come from, and I said Copenhagen, and his face changed. I've a list from a camp of Danes, by the "
                   "sea, people from the city, a good many from the university. He asked if he could read it. He asked very "
                   "politely, the way people do when they're frightened. I've given it to him."),
             line=("I'll work right at the limit. If my hands start to frost, tell me, once, clearly, and I'll stop. I'd "
                   "like to trust you with that."),
             topics={}),
        dict(id="rq_henrik_list", title="Ten Past Nine", giver="rq_lars_kjaer", turn_in="rq_lars_kjaer",
             zone="Tarren Mill",
             desc=("Lars Kjaer trades rye bread and herring and lists from every camp between Hillsbrad and the sea, and he's "
                   "given Henrik a list from a camp of Danes, a good many of them from the university in Copenhagen. Henrik is "
                   "sitting on a crate outside the inn with it open on his knee. He's read it once. He's reading it again, "
                   "slowly, the way he checks a load calculation. Lars has gone quiet, which for a trader is a remarkable thing. "
                   "Talk to Lars."),
             objectives=[{"type": "dialogue", "topics": ["the_list", "mette", "the_calculation"]}],
             accept=("Talk quietly, please. He's on the second reading, and I've watched enough people read my lists to know "
                     "what the second reading means."),
             done=("He read it twice, and then he turned to you and finished a sum out loud, all the way to the end, the one he "
                   "says he's never let himself finish in three years. Ten past nine, the lecture theatre, the roof. He said the "
                   "last number very clearly and then he stopped talking. After a while he asked me for ink. He says his standard "
                   "will be published next month, and that her name's going on the first page, spelled properly. He asked me to "
                   "carry a copy to the Danes' camp."),
             line=("I'm going to read it again, properly, from the beginning. I always read twice. Stay where I can see you, "
                   "please."),
             topics={
                 "the_list": T(
                     "What's on the list?",
                     "Everybody the Danes' camp knows of, from Copenhagen, the living first and then the ones who didn't survive the "
                     "landing. A great many from the university, because the university came through all at once, in the middle of "
                     "a Monday morning. Two pages of living. One page of the other. I don't read them myself any more, not since the "
                     "first year."),
                 "mette": T(
                     "Is Mette Dahl on it?",
                     "On the third page, among those who didn't survive. Mette Dahl, lecturer, engineering faculty. The camp's note "
                     "beside her name says the old lecture theatre came down in the landing, at the start of the first class. "
                     "There's a line under it, in somebody's hand, that says she was teaching when it happened. I'm very sorry. I "
                     "watched him find it."),
                 "the_calculation": T(
                     "What's he doing now?",
                     "He's turned round to face you, and he's talking, very precisely, like a man reading out figures. A start "
                     "time, a lecture theatre, a structure he says was built in the sixties and would have failed in a certain "
                     "order. I think he's finishing something he started a long time ago. I'd stay right there and let him."),
             }),
    ],
)

# =====================================================================================================================
# EINO VIRTANEN (Barbarian 32, Northern Stranglethorn). Goal: to stop the goblins clear-cutting the jungle, and, unsaid,
# to find his brother. He goes to argue with the company's new foreman, the most words anyone's heard him say; the
# foreman is Juha; the trolls hit the camp before they finish shouting and the brothers fight side by side. Ending
# (profile): Juha says he was wrong, Eino says he was too stubborn; selective felling, the way their father did it;
# three silent hours in the jungle sauna and the river. Happy.
# =====================================================================================================================
RECRUITS["eino_barbarian"] = dict(
    level=32,
    ask=("The company's clearing the old jungle past the Green Cut. All of it, every tree, like at home. There's a new "
         "foreman, so I'll go and argue with him. You come too, in case I run out of words. It won't take long."),
    after=("Juha's felling the way our father did, one in five, with the young ones left standing. We sat in the sauna three "
           "hours and said nothing, then jumped in the river. Best talk we've had in nine years. No niin, that's enough "
           "about it."),
    people=[
        ("rq_grixle_spannerjaw", "Overseer Grixle Spannerjaw", "Northern Stranglethorn", "The Green Cut", None,
         "goblin", "male", 4,
         "Timber, timber, timber, and every tree a contract. Mind the saws, pal, they don't stop for anybody."),
        ("rq_juha_virtanen", "Foreman Juha Virtanen", "Northern Stranglethorn", "The Green Cut", None,
         "human", "male", 9,
         "Stand back from the marked ones. When they come down, they come down fast, and they don't care who's under them."),
    ],
    fights={
        "rq_eino_green_cut": dict(
            zone="Northern Stranglethorn", sub="The Green Cut", level=34, scales=True,
            waves=[["Zul'Marosh Stonehand", "Zul'Marosh Stonehand"],
                   ["Zul'Marosh Vinespeaker", "Zul'Marosh Stairwarden"],
                   ["Zul'Marosh Stonehand", "Zul'Marosh Stairwarden", "Zul'Marosh Vinespeaker"]],
            intro=("Eino and Juha are nose to nose by the saw pit, shouting in Finnish, when the drums start in the trees. The "
                   "trolls of Zul'Marosh come out of the jungle at the camp from three sides, and the brothers turn round at "
                   "the same moment, the same way, with the same axe grip."),
            between=["A vinespeaker calls the creepers down over the saw pit. Eino cuts through them without a word, and Juha's "
                     "right behind him, finishing the job.",
                     "The last of the trolls come at the felled timber stacks. The brothers take one side each, back to back, "
                     "and neither of them says anything at all."],
            won=("The camp's quiet except for the goblins counting their saws. Eino and Juha stand in the mud, breathing hard, "
                 "not looking at each other. Then Juha says something in Finnish, very quietly, and Eino nods once."),
            where="The Green Cut, by the saw pit"),
    },
    quests=[
        dict(id="rq_eino_foreman", title="The Most Words", giver="rq_grixle_spannerjaw", turn_in="rq_juha_virtanen",
             zone="Northern Stranglethorn",
             desc=("Eino felled timber in Lapland for twenty six years, in a forest his family had worked for four generations. "
                   "When his father died, his younger brother Juha sold his half to a company that cleared it in one winter, and "
                   "they haven't spoken since. Now Eino cuts jungle for a goblin company in Northern Stranglethorn, and the "
                   "company means to clear every tree past the Green Cut. He's going to argue with the new foreman, which is more "
                   "talking than he's done in three years. Overseer Spannerjaw says the foreman's by the saw pit, and you're "
                   "going with Eino, in case he runs out of words."),
             objectives=[{"type": "dialogue", "topics": ["the_clearing", "the_foreman", "the_brothers"]}],
             accept=("The big quiet one wants to argue with the foreman about trees? Pal, this I've got to hear. He's by the "
                     "saw pit. Don't let them throw anything heavy."),
             done=("It's me, yes, Juha. I've run clear cuts for these goblins for two years and I never once heard he was in "
                   "the same jungle. He's standing there shouting at me in our father's voice about our father's forest, and "
                   "I'm shouting back, and you're watching. That's a fine family reunion. Listen, what are those drums?"),
             line=("I'll do the talking. You stand there, in case. It's a lot of words for me, this."),
             topics={
                 "the_clearing": T(
                     "What's the company planning?",
                     "Everything from the saw pit to the river, cleared, every tree, burned and replanted with fast wood that'll be "
                     "ready in ten years. It's good business. It's what the company at home did with my half of the forest. I "
                     "know how it sounds, coming from me, so don't say it."),
                 "the_foreman": T(
                     "Who are you?",
                     "Juha Virtanen, from Kittila, in Lapland. Yes, that Virtanen. That's my brother, the big one with the orange "
                     "tape on his arm, who's just walked up and called me a fool in Finnish in front of a goblin. He's been "
                     "calling me that for nine years without saying a word, so it's almost a relief to hear it out loud."),
                 "the_brothers": T(
                     "What happened between you?",
                     "Our father left us the forest together. I wanted to sell, because I had debts and a wife who wanted to live "
                     "somewhere with roads. He wouldn't listen, so I sold my half without him, and he watched it come down in one "
                     "winter. He never said a word to me after. Not one, for nine years, until just now."),
             }),
        dict(id="rq_eino_drums", title="Back to Back", giver="rq_juha_virtanen", turn_in="rq_juha_virtanen",
             zone="Northern Stranglethorn",
             desc=("Eino and Juha were nose to nose by the saw pit, shouting at each other in Finnish for the first time in nine "
                   "years, when the drums started in the trees. The trolls of Zul'Marosh hate the logging camp and everybody in "
                   "it, and they're coming out of the jungle at the Green Cut from three sides. The argument will have to wait. The goblins are already diving under the saw benches. Hold the camp with both brothers."),
             objectives=[{"type": "fight", "target": "rq_eino_green_cut", "count": 1,
                          "label": "Hold the Green Cut with Eino and Juha"}],
             accept=("We'll finish this after. The trolls come first. He always fought better than he argued, my brother."),
             done=("We're still here, all three of us. He fought the way our father taught us, keep your feet, let the axe do "
                   "it. So did I. I'd forgotten that. Give me a minute with him, will you? I've got something to say that's nine "
                   "years late, and I'll only manage it once."),
             line=("Juha, left side. Like at home, with the elk. No niin, here they come."),
             topics={}),
        dict(id="rq_eino_one_in_five", title="One in Five", giver="rq_juha_virtanen", turn_in="rq_grixle_spannerjaw",
             zone="Northern Stranglethorn",
             desc=("After the fight Juha walked over to his brother in the mud and said he was wrong, about the forest at home and "
                   "about the jungle here. Eino said he'd been too stubborn to listen. That was all either of them said. Now Juha "
                   "has gone to the overseer with a new plan for the cut, and Eino's gone off somewhere to heat up his sauna, "
                   "which everyone in the camp thinks is insane. Talk to Overseer Spannerjaw about what's changed."),
             objectives=[{"type": "dialogue", "topics": ["the_new_plan", "the_numbers", "the_sauna"]}],
             accept=("Go and tell the goblin he's getting a new plan. I'll be along. I want to get it right this time."),
             done=("Selective felling, one in five, young trees left standing, a crew planting behind the saws. He swears it'll "
                   "pay better in twenty years, and I've decided to believe him, because I've never seen a man so sure. Your big "
                   "friend and his brother went into that steam hut at sundown and they're still in there. Three hours, pal, not "
                   "a word. Then they ran out and jumped in the river like a pair of seals."),
             line=("That's good, and now the sauna. Juha's coming too. Nobody talks in there, that's the rule, and it's the best rule I know."),
             topics={
                 "the_new_plan": T(
                     "What's Juha's new plan?",
                     "One tree in five, the big ones, felled careful so they don't flatten the young ones. Everything else left "
                     "standing. A crew planting behind the saws, all the way. He says it's how his father worked their forest back "
                     "home for forty years, and the forest was still there when the old man died. Half of it, anyway."),
                 "the_numbers": T(
                     "Does it pay?",
                     "Less this season, more every season after, forever, if he's right about how fast this jungle grows back. I "
                     "ran the sums twice and they're not stupid. The company'll grumble. Then they'll take the credit. That's "
                     "how companies work, pal, on every world I've heard of."),
                 "the_sauna": T(
                     "Where's Eino gone?",
                     "In his steam hut, the one he built by the river in the middle of a jungle, which is the craziest thing I've "
                     "ever seen a man do on purpose. His brother just went in after him with two towels. I don't think either "
                     "of them's going to say a word in there. I think that's the point."),
             }),
    ],
)

# =====================================================================================================================
# DRISS ALAOUI (Shaman 32, Freewind Post). Goal: to finish the summer route across the Flats. The last stretch needs
# water that's on no map; a spring under the salt, found by the way the land talks to him; things that have drunk from it
# alone a long time; the first summer caravan, from Tanaris, families waiting two years. Ending (profile): a girl's laugh
# at the back of the caravan; Nour, twelve now, and Khadija; Nour on his shoulders the rest of the way; mint tea for the
# whole caravan. Happy. (No escort: the crossing is told, and you meet them at Freewind.)
# =====================================================================================================================
RECRUITS["driss_shaman"] = dict(
    level=32,
    ask=("Sit, drink first. The summer route across the Flats is nearly done, all but the last stretch, and that stretch has "
         "no water on any map. The land says there's a spring under the salt. Come and help me find it, inshallah."),
    after=("Nour sat on my shoulders the whole last day, and she told me she's far too old for it, the whole way. Khadija says "
           "I've got thin. I made mint tea for ninety people that night, and nobody's ever tasted better. Drink, habibi, there's "
           "always enough now."),
    people=[
        ("rq_nixxa_brightbolt", "Factor Nixxa Quickfuse", "Freewind Post", "The Traders' Edge", None,
         "goblin", "female", 6,
         "Cargo in, cargo out, and everything in between costs extra. Summer rates are murder, sugar, and that's because "
         "nobody crosses."),
        ("rq_khadija_alaoui", "Khadija Alaoui", "Freewind Post", "The Landing", None,
         "human", "female", 14,
         "We waited two years on the other side of the salt, and now we're here. Sit down a moment. It's too hot to stand."),
    ],
    fights={
        "rq_driss_spring": dict(
            zone="The Shimmering Flats", sub="The Deep Pan", level=35, scales=True,
            waves=[["Mound Sentinel", "Hive Spitter"],
                   ["Mirage Basilisk", "Flats Tunneler"],
                   ["Mound Sentinel", "Mirage Basilisk", "Hive Spitter"]],
            intro=("Out in the Deep Pan, where the heat comes up off the salt like a wall, Driss kneels and puts his palm flat on "
                   "the crust. He says a few words in his own language and waits. Then he points, and digs, and there's water "
                   "under the salt, clear and cold. The things that have been drinking from it alone come up out of the mounds."),
            between=["Driss calls the lightning down on the sentinels without raising his voice, the way a man calls his camels "
                     "home in the evening.",
                     "A basilisk slides out of the shimmer where there wasn't anything a moment ago. Driss says the desert will "
                     "teach it, and the desert does."],
            won=("The Deep Pan goes still. Driss fills a waterskin at the spring and gives it to you before he drinks himself. "
                 "Then he marks the place with a cairn of salt blocks, and says thank you, in his own language, to the ground."),
            where="the Deep Pan, at the spring under the salt"),
    },
    quests=[
        dict(id="rq_driss_no_water", title="No Water on Any Map", giver="rq_nixxa_brightbolt",
             turn_in="rq_nixxa_brightbolt", zone="Freewind Post",
             desc=("Driss guided caravans out of Zagora, at the edge of the Sahara, for twenty eight years, the way his father and "
                   "grandfather did before him. He was under a truck fixing an axle when the worlds joined, and he landed on the "
                   "salt with the wrench in his hand. Now he guides cargo across Thousand Needles and the Shimmering Flats, and "
                   "he's building a summer route across the Flats for the months when no caravan can cross. He has all of it but "
                   "the last stretch, which has no water. Factor Quickfuse keeps the maps, and Driss wants you to hear what's "
                   "on them, and what isn't."),
             objectives=[{"type": "dialogue", "topics": ["the_route", "the_water", "the_land"]}],
             accept=("You're with Driss? Course I'll show you the maps. He's the only guide on this mesa who's never lost me a crate, so "
                     "he can have whatever he wants, within reason."),
             done=("Right, then, it's the Deep Pan, the dead middle of the Flats, where the maps say there's nothing but salt and "
                   "mirages. He says there's water under it, because the ground told him so. I've seen him walk a caravan across "
                   "a canyon in the dark because the wind told him so, and every crate arrived. Take plenty to drink, sugar, "
                   "and keep away from the mounds."),
             line=("Have some water first, then ask her. Never sit down to business thirsty, my father said, or you'll "
                   "agree to anything."),
             topics={
                 "the_route": T(
                     "What's the summer route?",
                     "A way across the Flats in high summer, when the salt cooks and nobody crosses. He's walked it piece by piece "
                     "for three years, from the Shore to the far side, with shade marked and wells marked. It's beautiful work. "
                     "There's a whole camp of folks stuck in Tanaris who'd pay anything for it, and they've got nothing to pay with."),
                 "the_water": T(
                     "Where's the water missing?",
                     "Right here, across the Deep Pan, two days of nothing in either direction. No wells, no springs, no shade. In "
                     "summer that's a dead caravan, every time, which is why my maps have a skull drawn on it. He looked at the "
                     "skull and smiled, which I didn't like."),
                 "the_land": T(
                     "Why does Driss think there's a spring?",
                     "He says he asked the land for permission when he first landed out here, in his own language, and something "
                     "answered. He says it tells him where the water is if he listens properly. I'm a goblin, sugar, and I don't "
                     "believe in anything I can't sell. I'll tell you this, though, he's never been wrong."),
             }),
        dict(id="rq_driss_spring", title="The Spring Under the Salt", giver="rq_nixxa_brightbolt",
             turn_in="rq_nixxa_brightbolt", zone="The Shimmering Flats",
             desc=("Driss believes there's a spring under the salt of the Deep Pan, in the middle of the Shimmering Flats, where "
                   "every map has a skull. He'll find it by listening to the land, the way he's found water his whole life. If "
                   "there's water out there, something's been drinking from it alone for a very long time, and it won't want to "
                   "share. Go out with him, keep the things in the mounds off him while he listens, and hope he's right. Bring word back to Factor Quickfuse."),
             objectives=[{"type": "fight", "target": "rq_driss_spring", "count": 1,
                          "label": "Find the spring in the Deep Pan with Driss"}],
             accept=("If he finds water out there, I'll eat my maps, sugar. Bring me back a cup of it and I'll eat them with salt."),
             done=("He found a spring in the Deep Pan. Cold water, he says, and he's marked it with salt blocks you can see from a mile "
                   "off. That's the route open, all the way, in summer, for the first time in the history of the Flats. He's "
                   "already sent word south to the camp in Tanaris. I'll eat the maps tomorrow, I promise."),
             line=("Quiet, now, while I listen. The land's polite, but it doesn't like to be hurried. Yallah, when I say."),
             topics={}),
        dict(id="rq_driss_caravan", title="Mint Tea for Ninety", giver="rq_nixxa_brightbolt",
             turn_in="rq_khadija_alaoui", zone="Freewind Post",
             desc=("The summer route is open, and the first caravan to cross it came up from the south, from Tanaris, ninety people "
                   "who'd been waiting two years for a way across. Driss led them himself. They came in to Freewind Post this "
                   "morning, burnt and thirsty and laughing, and something happened halfway across that Factor Quickfuse says "
                   "you need to hear from the woman at the Landing, not from her. She's been blowing her nose behind the ledger all morning. Go and find Khadija Alaoui."),
             objectives=[{"type": "dialogue", "topics": ["the_camp", "the_laugh", "the_tea"]}],
             accept=("Go to the Landing, sugar. I'd tell it, but I'd cry, and goblins don't cry where anybody can see them."),
             done=("He's over there by the fire with Nour, and she's telling him everything that's happened in three years, all at "
                   "once, and he's listening to every word. He made tea for the whole caravan last night, ninety glasses, and he "
                   "wouldn't let anyone help. Thank you for finding his water. It's how he found us."),
             line=("Go on ahead of me. I'll come in a minute. My legs aren't quite working yet, and I don't want my wife to see."),
             topics={
                 "the_camp": T(
                     "Where were you?",
                     "In a camp of Moroccans and Algerians in Tanaris, on the south side of the Flats, for two years. We could see "
                     "the way across, more or less, and nobody could cross it in summer, and in winter the caravans were too dear. "
                     "Then word came that a guide called Driss had found water in the Deep Pan. I didn't let myself think about "
                     "the name."),
                 "the_laugh": T(
                     "What happened on the way?",
                     "The second night out, Nour was at the back with the other girls, laughing at something foolish, the way she "
                     "does. The guide stopped at the front of the caravan and turned round in the dark and just stood there. Then he "
                     "walked the whole length of it, very slowly, and said her name. She's twelve now. She'd grown so much he "
                     "only knew her by the laugh."),
                 "the_tea": T(
                     "How's he now?",
                     "He carried her on his shoulders the rest of the way across, a day and a half, and she told him the whole time "
                     "that she was far too old for it. She didn't once ask to get down. Last night he made mint tea for everyone, "
                     "ninety glasses, poured from high up the way his father did. He's thinner than I remember. We'll fix that."),
             }),
    ],
)

# =====================================================================================================================
# THIAGO MACEDO (Paladin 33, Grom'gol). Goal: to reach Julio. The last stage south to Booty Bay, where the list was; the
# list's old and Julio's moved on; through bad country to a camp of Brazilians on the coast; Julio, alive, a fisherman.
# Ending (profile): the three streets came through together and landed somewhere bad in the first winter, and Julio's the
# only one who made it; Thiago on the sand, and for once somebody sits with him; "you're not dying today", promised; a
# month teaching the fishermen to carry the injured. Sad.
# =====================================================================================================================
RECRUITS["thiago_paladin"] = dict(
    level=33,
    ask=("Hey, hey, look at me. Eleven months walking south in stages, and Booty Bay's the last one, where Julio's name was "
         "on the list. I'd like you to come with me for it. I don't know why I'm nervous, uai, it's certain."),
    after=("I sat on that sand a long time, and you sat with me, and nobody's done that for me before. I'm grateful, meu "
           "irmao. Every fisherman at that camp can carry a hurt man properly now, which is something. Julio's coming to "
           "Grom'gol at the new moon, and I'm cooking."),
    people=[
        ("rq_rosangela_teixeira", "Dona Rosangela Teixeira", "Southern Stranglethorn", "Jaguero Spit", None,
         "human", "female", 21,
         "Wipe your feet, there's sand enough in here already. You look hungry, and there's always beans on the fire."),
        ("rq_julio_macedo", "Julio Macedo", "Southern Stranglethorn", "Jaguero Spit", None,
         "human", "male", 7,
         "Mind the nets, they bite worse than the crabs. Fish are running well this week, if you're buying."),
        ("rq_gloria_nunes", "Gloria Nunes", "Booty Bay", "The Fish Market", None,
         "human", "female", 8,
         "Grouper, snapper, and a crab that tried to take my thumb this morning. It's all fresh, querido, and I caught "
         "half of it myself."),
    ],
    fights={
        "rq_thiago_cape_road": dict(
            zone="Southern Stranglethorn", sub="The Cape Road", level=38, scales=True,
            waves=[["Capecrest Raptor", "Capecrest Raptor"],
                   ["Kundaraz Vinecutter", "Blackpelt Panther"],
                   ["Bloodsail Swab", "Bloodsail Swab", "Capecrest Raptor"]],
            intro=("The Cape Road runs south along the coast through the worst country in Stranglethorn. Thiago walks in the "
                   "middle of it, the way he always walks in the middle of a party, where he can reach either end. Then the "
                   "raptors come out of the ferns."),
            between=["A troll vinecutter drops out of the canopy onto the road, and Thiago steps in front of you without "
                     "thinking about it, the way he'd catch a patient falling.",
                     "Bloodsail swabs come up from the shallows with their knives out, and Thiago says nossa senhora under "
                     "his breath and lights the road up with the Light."],
            won=("The road's clear. Thiago checks your shoulder, your knee and your posture, one after the other, before he "
                 "lets you walk on. Then he looks south down the coast at the smoke from a camp's cooking fires, and goes very "
                 "quiet."),
            where="the Cape Road, on the way down the coast"),
    },
    quests=[
        dict(id="rq_thiago_list", title="The Last Stage South", giver="gromgol_field_medic",
             turn_in="bb_tf_counting_clerk", zone="Booty Bay",
             desc=("Thiago was a physiotherapist in Belo Horizonte, the middle child of five in a family that lived on the same "
                   "three streets and ate Sunday lunch for thirty. He's never been alone a day in his life until this world. "
                   "Eleven months ago he saw his cousin Julio's name on a list at Booty Bay, and he's been walking south in "
                   "stages ever since, in no hurry, because he's decided it's certain. This is the last stage. Go with him to "
                   "Booty Bay and ask Clerk Tallywhit, who keeps the lists, about Julio Macedo."),
             objectives=[{"type": "dialogue", "topics": ["the_list", "julio", "the_coast"]}],
             accept=("Thiago's going down there? He's sat with every hurt grunt in this camp, and he's taught half my runners to carry a "
                     "stretcher. Go with him. Make sure somebody looks after him for once."),
             done=("There, I've written it down for you, every word, the camp and the road. Mind the Cape Road, it's bad country, "
                   "raptors and trolls and Bloodsail scum in the shallows. Your big friend's standing there smiling at me like "
                   "I've given him a present. I hope I have. Lists go stale fast in this town, that's all."),
             line=("You ask him, and I'll stand here. If I ask, I'll talk for an hour and the man's got a queue."),
             topics={
                 "the_list": T(
                     "Is Julio Macedo on your list?",
                     "Let me look, then. There he is, Julio Macedo, from Belo Horizonte, on the list from the first spring. That "
                     "list's nearly two years old, though, and folk don't stay put in Booty Bay unless they've got money or "
                     "debts. I've got a note in the margin, so give me a moment to read my own writing."),
                 "julio": T(
                     "Where's Julio now?",
                     "My note says he moved south with a lot of Brazilians, down the coast to a camp at Jaguero Spit, past the Cape "
                     "Road. They fish, mostly, and sell to the market here when the road's open. Somebody from that camp was in "
                     "two months back selling grouper, so the camp's still there, at least. That's more than I can say for most of my lists."),
                 "the_coast": T(
                     "How do we get to the camp?",
                     "Out the tunnel and south on the Cape Road, along the coast, through country I wouldn't walk without a "
                     "reason. Raptors in the ferns, trolls in the trees, and Bloodsail swabs in the shallows hoping for a "
                     "purse. The camp's at the end of the spit. Ask for Dona Rosangela, she runs it."),
             }),
        dict(id="rq_thiago_cape_road", title="Bad Country", giver="bb_tf_counting_clerk",
             turn_in="rq_rosangela_teixeira", zone="Southern Stranglethorn",
             desc=("Julio Macedo moved south from Booty Bay with a camp of Brazilians, down the coast past the Cape Road to "
                   "Jaguero Spit, where they fish. The road is the worst country in Stranglethorn, with raptors in the ferns, "
                   "trolls in the trees and Bloodsail pirates in the shallows. Thiago walks it the way he walks everything, "
                   "smiling, certain, in the middle where he can reach everybody. Get him to the camp at the end of the spit. Dona Rosangela runs it, and she'll know Julio."),
             objectives=[{"type": "fight", "target": "rq_thiago_cape_road", "count": 1,
                          "label": "Get down the Cape Road with Thiago"}],
             accept=("Don't let him stop to strap every raptor's knee on the way, if you can help it."),
             done=("Brazilians, both of you? Well, one of you, and the big one's from Minas, I'd know that accent at the bottom "
                   "of the sea. You're after Julio Macedo? He's ours, he's out on the boats and back by sundown. Sit down, eat, you're thin. "
                   "No, I'll let Julio tell you. Some things a person should hear from family."),
             line=("Stay close to me, and nobody's dying today. That I promise, and I don't promise things."),
             topics={}),
        dict(id="rq_thiago_julio", title="Not Dying Today", giver="rq_rosangela_teixeira", turn_in="rq_julio_macedo",
             zone="Southern Stranglethorn",
             desc=("Julio Macedo came in from the boats at sundown, saw his cousin on the sand, dropped his nets and ran. Thiago "
                   "caught him and lifted him clean off the ground, and Julio cried like a boy. Now they're sitting together by "
                   "the water, and Julio's been talking quietly for a long time, and Thiago's stopped smiling. Dona Rosangela "
                   "says you should go and sit with them. Hear what Julio has to tell."),
             objectives=[{"type": "dialogue", "topics": ["three_streets", "the_first_winter", "thiago"]}],
             accept=("Go and sit with them, querido. He's told plenty of people in this camp the same news, and it's never "
                     "once been easy."),
             done=("He sat on the sand a long time, and you sat there with him, and he let you, which I've never seen him let "
                   "anybody do. Then he looked at me and told me I'm not dying today, and that this one he promises. He's "
                   "staying a month, he says, to teach every fisherman here how to carry a hurt man without breaking him. I "
                   "lost all of them, and I've got him back. I'll take that, God help me."),
             line=("Hey, Julio, look at me. It's all right, whatever it is. Tell me, I'm listening."),
             topics={
                 "three_streets": T(
                     "What happened to the family?",
                     "We came through together, all three streets, Tia Neide and the grandparents and his sisters and everybody. "
                     "You'd think that was lucky, and for a week it was. We landed in the hills somewhere north of here, high and "
                     "cold, with nothing, and winter came on fast. I'm telling him slowly, because he's the one who always "
                     "carried everyone."),
                 "the_first_winter": T(
                     "Who made it through?",
                     "It was only me. His father went in the first month, carrying the old people up out of a flood. His mother kept us "
                     "all fed until she couldn't, and the girls stayed with her. The grandparents went quietly, both in one "
                     "night. I walked out in the spring by myself, and I put all their names on a list in Booty Bay so somebody "
                     "would know."),
                 "thiago": T(
                     "How's Thiago taking it?",
                     "He hasn't said anything, which isn't him, he's never been quiet a day in his life. He's just sitting on the "
                     "sand with his big hands in his lap, looking at the water. You stay there with him. He's sat with "
                     "everybody, my cousin, all his life, and I don't think anybody's ever once sat with him."),
             }),
    ],
)

# =====================================================================================================================
# JUN-SEO PARK (Reaper 34, Central Stranglethorn). Goal: to find out about his parents, and to learn to live slowly.
# North toward the far hub where the Busan lists are, as far as the road goes; an ambush where his body moves before he
# does and saves you, which frightens him more than the ambush; the end of the road at the edge of the ice. Ending
# (profile): nobody can cross yet; an hour carving on purpose, slowly; a small lumpy bird for his mother; home to the
# hoist, a little less bad at it. Still unknown. (The ice is told: winter pack ice off Tirisfal's north coast.)
# =====================================================================================================================
RECRUITS["junseo_reaper"] = dict(
    level=34,
    ask=("The Busan lists are at the far hub, in the north, past the ice. I'd like to go north, as far as the road goes, and see. Will you come with me? It won't be easier than the factory, but it'll be different."),
    after=("Here, look at this one. It's a bird, I think, or it's trying to be. I sat on that shore an hour and didn't "
           "hurry once, and that's the first hour like that I've had in my life. Gwaenchana, it's still bad, but it's slower "
           "bad now."),
    people=[
        ("rq_grezzle_ratchetjaw", "Hoistboss Grezzle Ratchetjaw", "Central Stranglethorn", "The Snapjaw Marsh", None,
         "goblin", "male", 3,
         "Crates up, crates down, and don't stand under anything. The hoist's got a mind of its own and it's a mean one."),
        ("rq_edwin_crale", "Lamplighter Edwin Crale", "Eastern Tirisfal", "The North Coast", None,
         "forsaken", "male", 5,
         "Mind the rocks by the water. The lamp's for the boats that don't come any more, but I light it all the same."),
    ],
    fights={
        "rq_junseo_road_north": dict(
            zone="Eastern Tirisfal", sub="Scarlet Watch Post", level=34, scales=True,
            waves=[["Scarlet Zealot", "Scarlet Bowman"],
                   ["Scarlet Preacher", "Scarlet Zealot"],
                   ["Scarlet Zealot", "Scarlet Bowman", "Scarlet Preacher"]],
            intro=("On the north road past the zeppelin landing a Scarlet patrol comes out of the trees, and an arrow's in the "
                   "air at your back before you've seen the bowman. Jun-seo moves before he's thought about it. He's between you and it, and the arrow's in "
                   "two pieces on the road, and you never saw him decide to."),
            between=["Jun-seo fights the way he worked the welding line, the same two motions, fast and exact. He looks down at "
                     "his own hands between blows as though they belong to somebody else.",
                     "The last of the patrol comes on shouting about the Light. Jun-seo says hwaiting, very quietly, to himself, "
                     "and his body does the rest."],
            won=("It's over, and Jun-seo sits down on the road, which he never does first. His hands are shaking. He says he "
                 "didn't choose any of that, not one movement, and it saved you, and that frightens him more than the arrows "
                 "did. After a while he gets up, and you walk on north."),
            where="the north road in Tirisfal, by the Scarlet watch post"),
    },
    quests=[
        dict(id="rq_junseo_north", title="As Far as the Road Goes", giver="rq_grezzle_ratchetjaw",
             turn_in="gromgol_berth_master", zone="Grom'gol",
             desc=("Jun-seo welded ships on a Busan production line for nine years, night shift, the same two motions ten "
                   "thousand times a night, and sent money home to his parents every month. Here his body moves faster than he "
                   "decides, and he runs a goblin cargo hoist, two motions, ten thousand times. The lists for Busan are at a hub "
                   "far in the north, past the ice, and he's never let himself work out what that means. Now he wants to go "
                   "north, as far as the road goes, and he's asked you to come. Ask Berth-Master Zekka at Grom'gol how far that "
                   "is."),
             objectives=[{"type": "dialogue", "topics": ["the_north", "the_ice", "the_road"]}],
             accept=("Taking time off, you? Huh, I didn't know you knew how, pal. Go on, the hoist'll still be mean when you "
                     "get back."),
             done=("So that's the road, then. The zeppelin to the Undercity, the north road through Tirisfal, and the coast at "
                   "the end of it, where the old lamplighter keeps his light. Mind the Scarlets on that road, they shoot first "
                   "and preach after. Your quiet friend asked me how many hours it was, exactly, and then he wrote it down."),
             line=("Ask her, please. I'm not good at asking for things. I'm better at carrying them."),
             topics={
                 "the_north": T(
                     "How far north can you get?",
                     "As far as Tirisfal, on my ships, and then the north road runs up through the forest to the coast. That's "
                     "the edge of everything we've got a map of. Past it there's sea, and in winter there's ice, more ice than "
                     "anybody's ever seen. Folks say the far hubs are on the other side of it."),
                 "the_ice": T(
                     "What's the ice like?",
                     "Every winter since the worlds joined, the sea freezes out from the north coast and it doesn't stop. Pack ice "
                     "to the horizon, grinding and cracking, and white fog over it. A few people have tried to walk out on it, "
                     "and nobody's walked back. I'd not try it, pal, and I'm a goblin, so I'd try nearly anything."),
                 "the_road": T(
                     "What's the road like?",
                     "Ride my zeppelin north to the tower by the Undercity, then walk the road up past the Scarlet watch post to "
                     "the coast. The Scarlets don't like newcomers and they like the dead even less. At the end there's an old "
                     "Forsaken who keeps a lamp lit for boats that don't come. He'll show you the ice."),
             }),
        dict(id="rq_junseo_road_north", title="Before He Decides", giver="gromgol_berth_master",
             turn_in="rq_edwin_crale", zone="Eastern Tirisfal",
             desc=("The road north runs from the zeppelin tower by the Undercity up through the forests of Tirisfal, past the "
                   "Scarlet watch post, to the coast. The Scarlets shoot first and preach after, and they don't care much for "
                   "newcomers. Jun-seo walks it quietly, at his own pace, which he's trying very hard to keep slow. Get him to the "
                   "north coast, where Lamplighter Crale keeps his lamp, and watch out for the Scarlet patrols. They've a watch post right on the road."),
             objectives=[{"type": "fight", "target": "rq_junseo_road_north", "count": 1,
                          "label": "Walk the north road through Tirisfal with Jun-seo"}],
             accept=("Safe road, then, and mind the zealots. I'll have a berth open for you both coming back."),
             done=("You've come up the north road, then, past the zealots, and your friend's walking like a man who's had a "
                   "fright. I've seen that walk on soldiers. He's asked me to show him the ice, so I'll show him. Come down to the "
                   "rocks, both of you, and mind your footing."),
             line=("I'll walk slowly. If I go fast, tell me, please. I'm trying to be slow at something."),
             topics={}),
        dict(id="rq_junseo_ice", title="The Edge of the Ice", giver="rq_edwin_crale", turn_in="rq_edwin_crale",
             zone="Eastern Tirisfal",
             desc=("Past the lamplighter's rocks, the sea off the north coast of Tirisfal freezes every winter, and the pack ice "
                   "runs north into fog farther than anyone has walked and come back. The far hub, and the Busan lists, are "
                   "somewhere on the other side. Nobody can cross it yet. Jun-seo has walked down to the shore by himself and "
                   "he's standing very still. Go down and stand with him."),
             objectives=[{"type": "explore", "target": "Eastern Tirisfal", "sub": "The North Coast", "radius": 6,
                          "count": 1, "label": "Stand at the edge of the ice with Jun-seo"}],
             accept=("Go and stand with him. I've watched a good few people stand on those rocks and look north, and none of "
                     "them liked doing it alone."),
             done=("He stood there a long while looking at the ice, and then he sat down on a rock, took out a knife and a bit of "
                   "wood, and started carving, slow as anything, on purpose, for an hour. I've never seen a living man sit so "
                   "still. It's a bird, he says, a lumpy one, for his mother, for whenever he can get it to her. Then he thanked "
                   "me for the lamp and said he's going home to his hoist. I'll keep it lit."),
             line=("Wait here a little, please. I want to look at it properly, without hurrying, for once."),
             topics={}),
    ],
)

# =====================================================================================================================
# SKYE DONNELLY (Pyromancer 34, the Drowning Floor). Goal: to find what's setting the Drowning Floor alight, and to train a
# brigade that works. Fires in the standing water of the sump, getting worse, with the flood four months out to carry
# burning oil into the canyons; the cause deep in the cave, feeding on the fire and spreading it; a fire she isn't sure
# she can put out. Ending (profile): four volunteers hold the line above as trained; the fire goes where she meant and
# dies when she says; shaking and laughing and swearing on a wet rock; all six turn up for training. Happy.
# (Matched to the cave as built: Yearmaw in the sump, an oil seep in the standing water.)
# =====================================================================================================================
RECRUITS["skye_pyromancer"] = dict(
    level=34,
    ask=("Right, mate, briefing. Something down in the Drowning Floor's lighting up the oil in the sump, and when the flood "
         "comes it'll carry the lot into the canyons. I need you, and I need my volunteers to turn up. She'll be right, "
         "probably."),
    after=("All six of them turned up to training, on time, with their kit, and Hoka brought a cake. Best turnout in "
           "the history of firefighting, mate, and I'm not even joking. I sat on that rock and shook for an hour after the "
           "burn, and I'm not ashamed of it."),
    people=[
        ("rq_hoka_dustrunner", "Volunteer Hoka Dustrunner", "Freewind Post", "The Long Mesa", None,
         "tauren", "male", 11,
         "Skye says to check the wind before anything else, so I've checked it. It's coming from the east, and nothing's "
         "burning yet."),
    ],
    fights={},
    quests=[
        dict(id="rq_skye_briefing", title="One Sentence Briefing", giver="rq_hoka_dustrunner", turn_in="rq_hoka_dustrunner",
             zone="Freewind Post",
             desc=("Skye fought bushfires with a volunteer brigade outside Ballarat for eleven summers, and she talks about fire "
                   "the way other people talk about a cranky dog. Here she found out in her first week that she could start one, "
                   "and that frightened her more than anything she'd ever fought. She keeps a rule about it that she tells nobody. "
                   "Now there's fire in the standing water of the Drowning Floor's sump, getting worse every week, and she's "
                   "building a brigade to deal with it. Hoka Dustrunner is one of her six volunteers, and he's got the details."),
             objectives=[{"type": "dialogue", "topics": ["the_fires", "the_brigade", "the_rule"]}],
             accept=("You're the one Skye's bringing down? Good, she said you'd turn up, and she says that's the hardest part "
                     "of firefighting."),
             done=("That's the plan, then, and Skye says it's the whole briefing. Four of us hold the line at the top of the "
                   "Sump, where she shows us, with wet blankets and sand and the drill she's been making us do every Tuesday. "
                   "You go down with her and deal with whatever's in the water. I'm frightened, if you want the truth. So is she, "
                   "and she says that's how you know you're paying attention."),
             line=("Stand upwind of Hoka and let him tell it. He knows the drill better than I do, and I wrote the bloody "
                   "thing."),
             topics={
                 "the_fires": T(
                     "What's burning down there?",
                     "There's oil seeping up through the floor of the Sump, where the water stands all year, and it's catching "
                     "light. Something down there moves through the burning oil and drags it round the bays, Skye says, like it "
                     "likes it. When the flood comes in four months, all that oil goes out into the canyons on the water, burning. Nobody downstream would know what hit them."),
                 "the_brigade": T(
                     "Who's in the brigade?",
                     "Six of us, two tauren, a goblin, an orc and two newcomers, and usually four turn up, which Skye says is "
                     "going extremely well. She trains us every Tuesday on the Long Mesa. We dig fire lines, we beat out grass "
                     "fires, and we practise carrying each other. She's never once shouted at anybody for being late, only for "
                     "not coming."),
                 "the_rule": T(
                     "Does Skye have a rule?",
                     "She told me once, late, after a burn, and then she told me not to tell anybody, so I'll only tell you. She "
                     "never starts a fire she couldn't put out herself. She's kept it since her first week here. To clean out "
                     "that seep she'd have to burn the whole Sump at once, and she's not sure she can put that out."),
             }),
        dict(id="rq_skye_sump", title="A Fire She Can't Promise", giver="rq_hoka_dustrunner",
             turn_in="rq_hoka_dustrunner", zone="Southern Thousand Needles",
             desc=("Down in the Drowning Floor, in the Sump at the very bottom, there's oil burning on the standing water, and the "
                   "thing that lives in the Sump is dragging it through the bays. Skye means to kill the thing, then burn off the "
                   "whole seep at once, in one fire, so there's nothing left for the flood to carry. It's the first fire she's "
                   "ever started that she isn't sure she can put out. Four of her volunteers will hold the line at the top of the "
                   "Sump while she does it. Go down with her, deal with what's in the water, and stand beside her for the burn."),
             objectives=[{"type": "kill", "target": "Yearmaw", "count": 1, "zone": "the_drowning_floor",
                          "label": "Kill the thing in the Sump"},
                         {"type": "explore", "target": "The Drowning Floor", "sub": "The Sump", "radius": 6,
                          "count": 1, "label": "Stand beside Skye in the Sump for the burn"}],
             accept=("We'll be at the top of the Sump with the blankets and the sand, all four of us, I promise. Tell her we "
                     "turned up."),
             done=("We held the line, all four of us, just like Tuesdays. The fire came up the Sump right where she said it "
                   "would, it ate the oil, and it went out when she said so, all at once, like she'd told it to sit. She's down "
                   "there now on a wet rock, shaking and laughing and swearing all at the same time. Then she called us the best "
                   "brigade in two worlds. I think she meant it."),
             line=("Quiet now, mate. When I say go, you get behind me, and you don't come out till I say so. Okay, here we go."),
             topics={}),
        dict(id="rq_skye_turnout", title="Six for Six", giver="rq_hoka_dustrunner", turn_in="rq_hoka_dustrunner",
             zone="Freewind Post",
             desc=("The seep in the Drowning Floor is burnt out, and when the flood comes it'll carry nothing but water. Skye's "
                   "back on the Long Mesa at Freewind Post for the Tuesday training day, which she's been calling the most "
                   "important day of the week since before anybody turned up to it. Hoka says something's happened at training "
                   "and you need to see it. He's grinning like a fool about it. Go and find out from him what's going on."),
             objectives=[{"type": "dialogue", "topics": ["the_turnout", "the_burn", "the_kettle"]}],
             accept=("Come up to the Long Mesa, it's Tuesday. You'll want to see this."),
             done=("She's still counting us, every ten minutes, like she thinks somebody's going to vanish. Six for six. She's "
                   "made tea for everybody in a kettle she got off a goblin, and she says it's the shed in Ballarat all over "
                   "again, except nothing's burning. That's the whole of what she wanted, I think. Thanks for turning up, mate, "
                   "she says it's the hardest part."),
             line=("Don't say anything, mate, you'll jinx it. I'm just going to count them again."),
             topics={
                 "the_turnout": T(
                     "How many turned up?",
                     "All six of us, for the first time since she started the brigade, every single one, on time and with our kit. "
                     "Skye counted us three times, then sat down on the ground and laughed until she cried. She says it's the best "
                     "turnout in the history of firefighting, and she says she's not joking. She isn't, either."),
                 "the_burn": T(
                     "How's Skye after the burn?",
                     "She shook for an hour on that rock, and then she slept fourteen hours. This morning she told me she broke her "
                     "rule and she's glad she did, because the fire went where she meant and died when she said. She says she's "
                     "more firefighter than fire, after all. She was worried about that, I think, for a long time."),
                 "the_kettle": T(
                     "What's she doing now?",
                     "Making tea, for all six of us, in a dented kettle on a little stove, and telling stories about a shed in "
                     "Ballarat where her old crew sat out the nights when nothing burned. She keeps clicking that dead torch on "
                     "her belt and laughing at herself. It's a good day, a very good one. I'd like more of them."),
             }),
    ],
)

# =====================================================================================================================
# ENZO MARCHETTI (Cultist 34, Scarlet Monastery Grounds). Goal: to beat the best blade on this world, and to find out if
# he could have done it alone. The Scarlet champion accepts a formal duel before witnesses from both sides; you stand
# second; he wins with the voice in his arm, and it isn't close; then one more bout, against the young Scarlet defector
# he's trained, with only his own skill. Ending (profile): the boy beats him, fairly; fourth again, and this time he knows
# why; he tells the boy he'll be better than Enzo ever was, and picks the voice back up, because he has people to protect.
# "It isn't peace. It's knowing." Sad.
# =====================================================================================================================
RECRUITS["enzo_cultist"] = dict(
    level=34,
    ask=("The Scarlets' champion has accepted my challenge, uaglio, a formal bout, witnesses from both sides, the whole "
         "theatre. I'd like you as my second. You watch the feet, and you watch their seconds' hands."),
    after=("Rowan's better than I was at his age, and better than me now, without help. I told him so, and I meant it. "
           "Then I picked the voice back up, because there are people I've got to keep alive. That isn't peace, my friend, "
           "it's knowing, which is a different thing and much less comfortable."),
    people=[
        ("rq_rowan_aldwick", "Rowan Aldwick", "Scarlet Monastery Grounds", "Scarlet Monastery Grounds", None,
         "human", "male", 2,
         "Feet first, then the blade, that's what he says. I left the Crusade a year ago, and he's the only one who'd train "
         "a deserter."),
        ("rq_ida_thornwick", "Deathguard Ida Thornwick", "Scarlet Monastery Grounds", "Scarlet Monastery Grounds", None,
         "forsaken", "female", 4,
         "The Undercity sent me to watch the walls, and I watch them. Stay off the road when the gates open."),
    ],
    fights={
        "rq_enzo_duel": dict(
            zone="Scarlet Monastery Grounds", sub="Scarlet Monastery Grounds", level=38, scales=True,
            waves=[["Scarlet Champion"],
                   ["Scarlet Gallant", "Scarlet Myrmidon"],
                   ["Scarlet Gallant", "Scarlet Soldier", "Scarlet Myrmidon"]],
            intro=("Witnesses stand along the road from both sides, Forsaken by the trees and Scarlets by the gate. The "
                   "champion salutes, and Enzo salutes back, perfectly, the way he was taught in Naples at eight years old. "
                   "Then the voice moves in his arm, and you can see it move."),
            between=["The champion's down in three passes, and it isn't close. His seconds don't wait for the referee. They draw "
                     "and come at Enzo from both sides, and that's your job.",
                     "More of them come off the gate shouting about cheating and the Light. Enzo laughs, says mannaggia, and "
                     "keeps his feet exactly where they should be."],
            won=("The road's quiet. The Scarlet witnesses carry their champion inside without a word, and the Forsaken by the "
                 "trees nod to Enzo, one by one. He wipes his blade and looks at his own arm for a long time. Then he says it "
                 "wasn't close, and he doesn't sound pleased."),
            where="the road outside the Scarlet Monastery gate"),
    },
    quests=[
        dict(id="rq_enzo_second", title="The Second", giver="rq_ida_thornwick", turn_in="rq_ida_thornwick",
             zone="Scarlet Monastery Grounds",
             desc=("Enzo fenced sabre for Naples from the age of eight and came fourth at the Olympic trials twice, which he'll "
                   "tell you is the worst place there is. Here the Scarlets wanted his blade, and he turned them down after he saw "
                   "what they do. Then something in the dark offered him more, and didn't lie about the price. Now the Crusade's "
                   "champion has accepted his challenge to a formal duel outside the gate, with witnesses from both sides, and he "
                   "wants you as his second. Deathguard Thornwick is standing witness for the Forsaken, and the Scarlets will "
                   "be watching from the gate."),
             objectives=[{"type": "fight", "target": "rq_enzo_duel", "count": 1,
                          "label": "Stand second to Enzo at the duel"}],
             accept=("You're his second? Then watch the gate as well as the duel. I've never once seen the Crusade lose a fair "
                     "fight with good grace."),
             done=("I've stood witness at a good many things since I died, and I've never seen a man of theirs go down that "
                   "fast. Three passes, and their seconds broke the rules before he'd hit the ground. Your friend's sitting on "
                   "the wall now, looking at his sword arm as though somebody else lent it to him. He's asked for the defector "
                   "boy. He says there's one more bout to fight."),
             line=("Watch his feet, not his blade, and watch their seconds. If they move before the referee, uaglio, you move "
                   "too."),
             topics={}),
        dict(id="rq_enzo_the_boy", title="Without the Voice", giver="rq_ida_thornwick", turn_in="rq_rowan_aldwick",
             zone="Scarlet Monastery Grounds",
             desc=("Enzo won his duel with the Scarlet champion, with the dark voice in his arm, and it wasn't close. Now he wants "
                   "one more bout, in front of the same witnesses, against Rowan Aldwick, a young Scarlet deserter he's been "
                   "training in secret for a year. This time he's turned the voice away, and he'll fight with only what he "
                   "learned in Naples. He's asked you to watch, and to tell him the truth afterwards. Go and talk to Rowan."),
             objectives=[{"type": "dialogue", "topics": ["the_bout", "the_touch", "enzo"]}],
             accept=("He wants you to watch the next one. He says you'll know what you're looking at, and you won't lie to him "
                     "after."),
             done=("He shook my hand in front of everybody and told me I'll be better than he ever was. Then he walked over to "
                   "the wall on his own, and sat there for a long time. When he came back he looked older, and he told me it was "
                   "fourth place, the same as at home, except this time he knows exactly why. I don't know what he means. I don't "
                   "think I want to."),
             line=("No voice this time, only my feet and my hand and what my old maestro beat into me. Jamme, let's see."),
             topics={
                 "the_bout": T(
                     "How did the bout go?",
                     "Five touches to win, the way he taught me, on the same road, with the same witnesses. He was quick, quicker "
                     "than anybody in the Crusade, and his footwork's the best I've ever seen. He went up four to two. Then he "
                     "started to tire and I didn't, because I'm nineteen, and that's all it was."),
                 "the_touch": T(
                     "Who won the bout?",
                     "I did, five to four, a clean touch on the last pass, a cut to the arm he'd taught me himself. The witnesses "
                     "didn't say anything at all. He stepped back and saluted me properly before I'd even understood. I've "
                     "never been so sorry to win anything in my life."),
                 "enzo": T(
                     "How's Enzo now?",
                     "He's at the wall, with that white glove out of his belt, turning it over in his hands. He told me, before the "
                     "bout, that he needed to know if he could have done any of it alone. Now he knows he couldn't, not quite. "
                     "I'd go and sit with him, if I were you."),
             }),
        dict(id="rq_enzo_knowing", title="Fourth Again", giver="rq_rowan_aldwick", turn_in="rq_ida_thornwick",
             zone="Scarlet Monastery Grounds",
             desc=("Rowan Aldwick beat Enzo five touches to four, fairly, in front of witnesses from both sides, and Enzo saluted him "
                   "before the boy understood he'd won. Then he went and sat on the wall by himself with his old fencing glove in "
                   "his hands. He's been there since. Deathguard Thornwick has watched him from her post all afternoon, and she's "
                   "seen what he did when he stood up. Hear it from her."),
             objectives=[{"type": "dialogue", "topics": ["the_wall", "the_voice", "knowing"]}],
             accept=("Go and ask the Deathguard, she's seen it all from her post. I can't watch him right now."),
             done=("He's gone back to his hut to sharpen his blade, the way he does every night, and the voice went with him. "
                   "He told me the Crusade will come for the boy and for half the people on this road, and that fourth won't keep "
                   "any of them alive. I think he's right. He says he's made his peace with knowing, and I've been dead long "
                   "enough to tell you that isn't peace. It's only knowing, and he'll carry it."),
             line=("Don't look at me like that, my friend. Give me a minute, and then ask her, and I'll tell you if she's "
                   "right."),
             topics={
                 "the_wall": T(
                     "What did Enzo do on the wall?",
                     "Sat there with that white glove in his hands for most of an hour, turning it over and over, never putting it "
                     "on. Then he tucked it back in his belt. He talked to himself in his own tongue, quietly, and I couldn't make "
                     "out a word of it. It sounded like an argument he was losing."),
                 "the_voice": T(
                     "Did he give up the voice?",
                     "No, he took it back, standing up off that wall, and I felt it go into him from twenty yards away. He came over "
                     "and told me why, which he didn't have to do. The Crusade will come for that boy, and for half the people on "
                     "this road, and he says he can't afford to be fourth when they do. I didn't argue with him."),
                 "knowing": T(
                     "What does he say now?",
                     "That he's made his peace with knowing he couldn't have done it alone. That he'd rather know than wonder. That "
                     "the boy will be better than him one day, and that's how it should go. He said it all very calmly, like a man "
                     "reading out the score of a bout he lost."),
             }),
    ],
)

# =====================================================================================================================
# ALONSO VEGA (Pyromancer 35, Central Stranglethorn). Goal: to build his kiln, and to know. A woman from Puebla passes
# through Booty Bay, who was at the same market that morning; the market square came through into deep water and almost
# nobody got out, and she saw Lupe at her stall until the end; a day without speaking; then the kiln. Ending (profile):
# built together stone by stone in the troll ruins; four hours, exactly right; a blue and white plate in the pattern
# Lupe sold best, hung on the kiln wall; a young troll apprentice; he says "market" out loud and doesn't change the
# subject. Sad.
# =====================================================================================================================
RECRUITS["alonso_pyromancer"] = dict(
    level=35,
    ask=("A trader told me there's a woman from Puebla in Booty Bay, mijo, selling tiles. From Puebla, of all the places "
         "in two worlds. I'd like to go and buy something from her, and I'd like you to come with me. Give me a little "
         "room on the way."),
    after=("Lupe ran the stall at the market in Puebla, and she could sell a cracked plate to a bishop and make him thank "
           "her. There, I said it, market, and I'm still standing. Zanji fired her first pot yesterday, and it cracked, and "
           "she cried, and I told her mine all cracked for a year. Orale, she'll be better than me."),
    people=[
        ("rq_esperanza_tlaxcala", "Esperanza Tlaxcala", "Booty Bay", "The Fish Market", None,
         "human", "female", 18,
         "Tiles from home, or as near as I can make them here. The blue's not right yet, but it's getting closer."),
        ("rq_zanji_kilnwatcher", "Zanji", "Central Stranglethorn", "Gurbashi Flats", None,
         "troll", "female", 3,
         "Da old man says step back from da fire, so I step back. Den I watch real close."),
    ],
    fights={
        "rq_alonso_kiln": dict(
            zone="Central Stranglethorn", sub="Gurbashi Flats", level=37, scales=True,
            waves=[["Gurbashi Gatekeeper", "Gurbashi Beast-Drover"],
                   ["Gurbashi Drum-Caller", "Bloodvine Raptor"],
                   ["Gurbashi Gatekeeper", "Gurbashi Drum-Caller", "Gurbashi Beast-Drover"]],
            intro=("The kiln's half built, stone on stone in the old troll fire pit, and Alonso's mixing clay for the mortar "
                   "with his sleeves rolled up, when the Gurbashi come down out of the ruins. They don't like strangers in "
                   "their old pit. Alonso puts down his trowel very carefully and tells you to give him more room than that."),
            between=["Alonso's fire goes exactly where he means it, never an inch wider, and he shouts at you in Spanish for "
                     "standing too close to it.",
                     "A drum-caller starts beating up the rest of the ruins. Alonso says the kiln's going to be finished tonight "
                     "whether the trolls like it or not, and he says it like a promise to somebody."],
            won=("The ruins go quiet. Alonso picks his trowel back up, checks the courses for cracks, and finds none. A thin "
                 "young troll girl comes out from behind a broken idol, where she's plainly been watching for a long time, and "
                 "picks up a stone, and hands it to him. He takes it."),
            where="the old troll fire pit in the Gurbashi Flats"),
    },
    quests=[
        dict(id="rq_alonso_puebla", title="Tiles from Puebla", giver="rq_zanji_kilnwatcher",
             turn_in="rq_esperanza_tlaxcala", zone="Booty Bay",
             desc=("Alonso ran the kiln at his family's Talavera workshop in Puebla for twenty two years, four hours of heat a "
                   "firing, and every year's work turning on getting it right. His wife Lupe sold the pottery on a stall at the "
                   "market, and she was at the market when the worlds joined. He's said the word perhaps twice in three years. "
                   "Now a woman from Puebla is selling tiles in Booty Bay's fish market, and Alonso wants to go and meet her. He "
                   "says it's to buy tiles, and you can see on his face that it isn't."),
             objectives=[{"type": "dialogue", "topics": ["puebla", "that_morning", "lupe"]}],
             accept=("Da old man's going to Booty Bay? He never leaves da fire. You go with him, mon, an' bring him back."),
             done=("He hasn't said a word since I told him. He's just standing there holding one of my tiles, the blue and white "
                   "one, the old pattern. I'm sorry, and I'm glad I could tell him, both at once. Take him home, please, wherever "
                   "home is for him now. Tell him he can keep the tile."),
             line=("You ask her, mijo. My Spanish is fine, my nerve's not."),
             topics={
                 "puebla": T(
                     "You're from Puebla?",
                     "Born and raised, two streets from the cathedral, and I painted tiles for the shops on the square for thirty "
                     "years. I knew the Vega workshop, everybody did. Their kiln smelled of oranges, from the wood they burned. "
                     "I'd never met the man who fired it until today."),
                 "that_morning": T(
                     "Were you at the market that morning?",
                     "I was, early, setting out my tiles, and it was a Saturday and busy. When it happened, the whole square came "
                     "through together, stalls and people and all, into deep water, a lake or a sea. I was at the edge, and a "
                     "fisherman's boat was close, and that's the only reason. Almost nobody else got out."),
                 "lupe": T(
                     "Did you see Lupe Vega?",
                     "Lupe, with the pottery stall by the fountain, who could sell anything to anybody? I saw her. She was standing "
                     "at her stall right up to the end, holding on to it, telling the people near her to grab the boxes and float. "
                     "I'm so sorry. She was laughing at somebody a minute before. That's how I want to remember her."),
             }),
        dict(id="rq_alonso_kiln", title="Stone by Stone", giver="rq_esperanza_tlaxcala", turn_in="rq_zanji_kilnwatcher",
             zone="Central Stranglethorn",
             desc=("Alonso didn't speak for a day after Booty Bay. Then he came to you with his sleeves rolled up and asked you to "
                   "help him build the kiln, the one he's been putting off for two years because building it means he's "
                   "staying and Lupe isn't coming. He's chosen the old troll fire pit in the Gurbashi Flats, the hottest stone "
                   "in Stranglethorn, and the Gurbashi who still prowl the ruins won't be happy about it. Help him build it, "
                   "stone by stone, and keep the trolls off while the mortar sets. He says he'll need about a night."),
             objectives=[{"type": "fight", "target": "rq_alonso_kiln", "count": 1,
                          "label": "Build the kiln with Alonso in the Gurbashi Flats"}],
             accept=("He's going to build his kiln, then. Good, God bless him, it's a sin to have hands like his and nothing to "
                     "fire."),
             done=("Da kiln's built, an' it's beautiful, mon, round like an egg. He let me carry stones da whole night an' he "
                   "never once told me to go away. He's lighting it at sunrise, an' he says it's four hours exactly, no more an' "
                   "no less. I'm going to watch it all. You come too, he say."),
             line=("Pass me the stones, and keep the trolls out of my mortar, and give me room. Andale, before the light goes."),
             topics={}),
        dict(id="rq_alonso_firing", title="Four Hours, Exactly Right", giver="rq_zanji_kilnwatcher",
             turn_in="rq_zanji_kilnwatcher", zone="Central Stranglethorn",
             desc=("Alonso lit his new kiln at sunrise and has fired it for four hours, exactly, the way his grandfather and "
                   "father did in Puebla. The young troll girl Zanji, who's been watching him from the ruins for a year, sat "
                   "by him through every minute of it. Now the kiln's cooling, and he's opened it, and taken out the first "
                   "piece. Nobody's heard a sound from him since. Go and ask Zanji what came out of the fire."),
             objectives=[{"type": "dialogue", "topics": ["the_plate", "the_apprentice", "the_market"]}],
             accept=("He's opening it now, mon. Come quick, an' stand where he says, he's very fussy about da heat."),
             done=("He hung da plate on da kiln wall, where da sun hit it in da morning. Den he sat down an' talked to you about "
                   "his wife for a long time, about da market an' her stall an' her laughing at da customers, an' he never once "
                   "changed da subject. I never heard him talk so much. He cried a little an' he said da smoke did it. I let him "
                   "say dat."),
             line=("Stay right there, both of you, and don't touch anything, it's hotter than it looks. Here she comes."),
             topics={
                 "the_plate": T(
                     "What came out of the kiln?",
                     "A plate, blue an' white, with flowers round da edge an' a little bird in da middle. He say it's da pattern "
                     "his wife sold best at her stall, back home. It came out perfect, not one crack. He held it up to da light "
                     "for a long time without saying anything at all."),
                 "the_apprentice": T(
                     "Are you his apprentice now?",
                     "He say I am, since dis morning. I watched him from da broken idols for a whole year, every night, an' he "
                     "knew da whole time. He just waited for me to come an' carry a stone. Now I got my own goggles an' my own "
                     "clay an' a whole lot of rules about stepping back."),
                 "the_market": T(
                     "How is he?",
                     "He say da word today, market, out loud, three times, an' he didn't stop or change da subject even once. He "
                     "told me about his wife, Lupe, an' how she could sell anything to anybody. I tink dat's da first time he "
                     "said her name to anybody here. It's sad, but he look lighter for it."),
             }),
    ],
)

# =====================================================================================================================
# VUK JOVANOVIC (Knight of Xoroth 35, Rocky Pass). Goal: he won't say; it's Mila. Word goes round the Aspen country of a
# Serbian cook at the pass with the best beans on this world, and he grumbles; a caravan of settlers is attacked in the
# cleft and he holds the line, better than he's ever fought; a girl climbs down from the last wagon and follows the
# smell of beans to his fire. Ending (profile): Mila, twelve, with Jelena behind her; she sits down at his fire without
# asking; the second bowl filled; the double six on the table, and he lets her have it. Happy. (No escort: the caravan is
# attacked at his fire in the cleft, and you hold it there.)
# =====================================================================================================================
RECRUITS["vuk_knight"] = dict(
    level=35,
    ask=("People are talking about my beans all over the Aspen country, bre, which is ridiculous, they're only beans. "
         "There's a settlers' caravan coming over the pass in a few days and they'll want feeding. Ajde, you can peel "
         "onions badly and stand next to me."),
    after=("She took the double six, the little thief, the same as always. Jelena says I've got fat, which is a lie, and "
           "Mila says my beans are worse than they were, which is also a lie. The second bowl's full every night now. Eat, "
           "you're too thin, and that's an order."),
    people=[
        ("rq_branko_rasic", "Passkeeper Branko Rasic", "Rocky Pass", "The Mouth", None,
         "human", "male", 15,
         "Caravans up, caravans down, and the quilboar in the middle. Sit by the big man's fire if you want to live long and "
         "eat well."),
        ("rq_jelena_jovanovic", "Jelena Jovanovic", "Rocky Pass", "The Mouth", None,
         "human", "female", 9,
         "We came a long way on a rumour about beans. Don't laugh at us. It's the best decision I ever made."),
    ],
    fights={
        "rq_vuk_cleft": dict(
            zone="Rocky Pass", sub="The Narrows", level=37, scales=True,
            waves=[["Pass-Climber Quilboar", "Pass-Climber Quilboar"],
                   ["Thornweald Geomancer", "Ridge-Wind Harpy"],
                   ["Pass-Climber Quilboar", "Thornweald Geomancer", "Snowcrest Windcaller"]],
            intro=("The settlers' caravan is pulled up by Vuk's fire in the Narrows, with the beans on and the bowls out, when "
                   "the quilboar come down the cleft from both ends at once. Vuk swears in Serbian, puts the lid on the pot, "
                   "and picks up his axe. He plants himself between the wagons and the quilboar like a door."),
            between=["Vuk swings his axe the way a bad cook swings a ladle, badly, and nothing gets past him "
                     "anyway. He shouts at the settlers to get under the wagons and keep their children down.",
                     "Harpies come off the cliffs at the last wagon. Vuk goes back for it without a word and stands over it, "
                     "and the dark power of his order comes up off him like heat off a stove."],
            won=("The cleft's quiet. Vuk leans on his axe, breathing hard, and says that's the best he's ever fought, and that "
                 "it still wasn't very good. Then a girl climbs down from the last wagon, sniffs the air, and walks straight "
                 "past everybody to his fire."),
            where="the Narrows in Rocky Pass, at Vuk's fire"),
    },
    quests=[
        dict(id="rq_vuk_beans", title="Talk of Beans", giver="rq_branko_rasic", turn_in="rq_branko_rasic",
             zone="Rocky Pass",
             desc=("Vuk ran a kafana in Novi Sad, by the Danube, a kitchen and a card table and forty regulars who came for the "
                   "beans. He shared his daughter Mila with his ex-wife on alternate weeks, and it wasn't his week when the "
                   "worlds joined. He lost two years after that, and came back through a cooking pot. Now everyone in the Aspen "
                   "country is talking about the cook at Rocky Pass, and Vuk's furious about it. Ask Passkeeper Rasic what "
                   "people are saying."),
             objectives=[{"type": "dialogue", "topics": ["the_talk", "the_caravan", "the_second_bowl"]}],
             accept=("You're the one Vuk lets near his pot? You're braver than most. Come and sit, I'll tell you what the whole "
                     "country's saying about him."),
             done=("So that's the talk, and that's the caravan. They're coming up through the Narrows tomorrow, forty people, "
                   "and the quilboar know it as well as we do. Vuk's already soaking enough beans for a regiment and complaining "
                   "about all of it. Stand by him, will you, when they come. He's a better cook than he is a fighter, and he "
                   "knows it, and it makes him brave in a stupid way."),
             line=("Ask him what they're saying, if you have to, bre. I'll be over here, not listening, and stirring."),
             topics={
                 "the_talk": T(
                     "What are people saying about Vuk?",
                     "That there's a Serbian cook at Rocky Pass whose beans are the best on this world, and that's not much of an "
                     "exaggeration. Every caravan that comes over the pass tells the next one. Traders come a day out of their "
                     "way to eat at his fire, and he insults every single one of them. They come back anyway."),
                 "the_caravan": T(
                     "What's this caravan?",
                     "Settlers, newcomers mostly, coming up from a camp in the lowlands to the new farms on the far side of the "
                     "pass. Forty people, eleven wagons, a lot of children. The Narrows are the worst of it, where the quilboar "
                     "come down the cleft from both ends. I've asked Vuk to hold the fire there, and he said yes before I'd "
                     "finished."),
                 "the_second_bowl": T(
                     "Why does Vuk set out two bowls?",
                     "He's done it every meal for as long as I've known him. A second bowl, filled with nothing, by his own, and "
                     "that domino of his on the table beside it. I asked him once, and he looked at me like I'd spat in his pot. "
                     "I never asked again, and I'd not advise you to either."),
             }),
        dict(id="rq_vuk_cleft", title="The Door in the Narrows", giver="rq_branko_rasic", turn_in="rq_jelena_jovanovic",
             zone="Rocky Pass",
             desc=("The settlers' caravan is coming up through the Narrows, forty people and eleven wagons, and the quilboar of the "
                   "pass know it. Vuk has his fire lit and his beans on in the worst stretch of the cleft, where the caravan will "
                   "stop, and he means to hold it there with his axe, which he's much worse with than a ladle. Hold the Narrows "
                   "with him, and keep the quilboar off the wagons. There are a lot of children on that caravan. When it's done, look for whoever needs looking for."),
             objectives=[{"type": "fight", "target": "rq_vuk_cleft", "count": 1,
                          "label": "Hold the Narrows with Vuk"}],
             accept=("Good luck, and keep him alive. I'd starve without him, and so would half the pass."),
             done=("You're the one who stood with him. Thank you, from all of us on that wagon. I'm Jelena, his wife, or I was, "
                   "and it's a long story. Look over there, at the fire. That's our daughter, Mila. She smelled the beans from "
                   "half a mile back and she said, Mama, that's Tata's, and we didn't believe her."),
             line=("Behind me, all of you, and the children under the wagons. Ajde, you ugly pigs, come and taste it."),
             topics={}),
        dict(id="rq_vuk_double_six", title="The Double Six", giver="rq_jelena_jovanovic",
             turn_in="rq_jelena_jovanovic", zone="Rocky Pass",
             desc=("A girl climbed down from the last wagon after the fight, followed the smell of beans to Vuk's fire, and sat "
                   "down at it without asking. It's Mila, twelve now, with her mother Jelena behind her. They've been in a camp "
                   "in the lowlands for three years and came over the pass on a rumour about a Serbian cook. Vuk hasn't said a "
                   "word yet. Jelena's watching them from beside the wagon, and she'll tell you what she's seeing."),
             objectives=[{"type": "dialogue", "topics": ["the_fire", "the_bowl", "the_domino"]}],
             accept=("Come and stand with me and watch. I don't want to go any closer yet. It's theirs, this part."),
             done=("He put it on the table and pushed it across to her with one finger, and she took it, and they both laughed at "
                   "the same moment, the same laugh. Three years, and that's all it took to fix. I'm not going back to that camp, "
                   "and neither's she, so he'll have to feed us. Thank you for keeping him alive in that cleft. You've no idea "
                   "what you've given back."),
             line=("Don't talk to me right now. Talk to her mother, please. I need a minute with my girl."),
             topics={
                 "the_fire": T(
                     "What happened at the fire?",
                     "She walked past everybody, past the wagons and the fighting and the dead quilboar, and sat down at his fire "
                     "the way she used to sit at the card table in the kafana after closing. She didn't ask. He looked up from the "
                     "pot and dropped his spoon. Neither of them's said a word since."),
                 "the_bowl": T(
                     "What's Vuk doing now?",
                     "He's filled the second bowl, the one he's been setting out empty for three years, the passkeeper says. He "
                     "filled it slowly, all the way to the top, and put it in front of her. She's eating it. He's watching her eat "
                     "like it's the most important thing he's ever seen."),
                 "the_domino": T(
                     "What's Mila saying?",
                     "She's just asked him if he's still got the double six, from the kafana set, the one she always wanted when "
                     "they played dominoes after closing. He's taken off his glove, and there it is. I don't think he's ever once "
                     "let her have it without a fight. He's pushing it across the table to her now."),
             }),
    ],
)

# =====================================================================================================================
# GUNNAR SIGURDSSON (Barbarian 35, Hammerfall). Goal: the barley, and a beer worthy of the ancestor feast. Wild barley
# high on the Arathi moor around ruins full of things nobody wants to meet; the field defended through the season from
# raiders and beasts; the first batch, his best ever, and the ancestor feast. Ending (profile): asked to name his dead,
# he names his father and sings the first verse of his father's choir song, badly, and the barbarians join the second
# without the words; the orcs stop pretending; Grettha admits it's better than hers, once, quietly. Happy.
# =====================================================================================================================
RECRUITS["gunnar_barbarian"] = dict(
    level=35,
    ask=("Skal, elskan, sit down and try this, and then tell me it isn't terrible, because it is. The barley in Hammerfall "
         "isn't fit for pigs. There's wild barley growing up on the Ring Road, round the old stones, and I need the seed. "
         "Will you come and fetch it with me?"),
    after=("I sang for my father, in front of everybody, and I sang it terribly, and they all joined in. Seventeen years I "
           "never sang it. Grettha says my stout's better than hers, and she said it once, quietly, and I'm never letting her "
           "forget it. Skal, my friend, drink up."),
    people=[],
    fights={
        "rq_gunnar_ring_road": dict(
            zone="Arathi Central", sub="The Ring Road", level=36, scales=True,
            waves=[["Ring Wisp", "Ring Wisp"],
                   ["Bound Sentinel", "Witherbark Berserker"],
                   ["Bound Sentinel", "Ring Wisp", "Bound Sentinel"]],
            intro=("The wild barley's growing exactly where Gunnar said it would, gold and thin and tough, in the shelter of the "
                   "old standing stones on the Ring Road. He's down on his knees picking seed heads into his hat when the stones "
                   "start to hum, and the things bound to them wake up."),
            between=["Gunnar roars a toast to his ancestors and to yours, and charges a sentinel with his hat still full of "
                     "barley in one hand.",
                     "A troll comes up out of the heather to see what the noise is. Gunnar tells it, very loudly, that it's "
                     "barley, and that it can't have any."],
            won=("The stones go quiet. Gunnar sits down in the heather and counts his seed heads, every one, and then he laughs "
                 "and says there's enough for a field. He tucks his hat inside his shirt like it's a baby."),
            where="the Ring Road, among the old standing stones"),
        "rq_gunnar_field": dict(
            zone="Arathi Central", sub="The Refuge Road", level=36, scales=True,
            waves=[["Highland Elk", "Highland Elk"],
                   ["Boulderfist Mauler", "Witherbark Berserker"],
                   ["Boulderfist Mauler", "Boulderfist Mauler", "Witherbark Berserker"]],
            intro=("The barley's standing tall and gold in Gunnar's field by the Refuge Road, a week from harvest. Everything on "
                   "the moor knows it, and first it's the elk, and then it's the ogres, and then it's the trolls."),
            between=["Gunnar chases an elk out of the barley with a shovel, shouting in Icelandic, and comes back looking very "
                     "pleased with himself.",
                     "The ogres come for the barley in a crowd. Gunnar plants himself in the middle of his field and says "
                     "they'll have to drink it first, and he isn't serving."],
            won=("The field's standing, nearly all of it. Gunnar walks up and down the rows, touching the heads, and says it's "
                 "the best barley he's ever seen, on two worlds. Then he says it's time to brew."),
            where="Gunnar's barley field by the Refuge Road"),
    },
    quests=[
        dict(id="rq_gunnar_seed", title="Barley from the Stones", giver="hammerfall_innkeeper",
             turn_in="hammerfall_innkeeper", zone="Arathi Central",
             desc=("Gunnar brewed beer in Akureyri, in the north of Iceland, from a shed behind his uncle's garage to a brewery "
                   "with a queue out the door on Fridays. Here he swaps recipes with Innkeeper Grettha at Hammerfall and loses "
                   "most of the arguments. The barley in Hammerfall's stores isn't fit for pigs, he says, and he's heard there's "
                   "wild barley growing on the Ring Road, around the old standing stones, where things are bound to the stones "
                   "that nobody wants to meet. He wants the seed. Go with him and help him pick it."),
             objectives=[{"type": "fight", "target": "rq_gunnar_ring_road", "count": 1,
                          "label": "Gather the wild barley on the Ring Road with Gunnar"}],
             accept=("He's after that moor barley again? Fine, go with him, and keep him from getting killed for a hatful of "
                     "weeds. If it turns out any good, I'll eat my own apron."),
             done=("Show me, then. Huh, that's barley, all right, proper barley, tough as an old grunt. I'll not say it's good "
                   "until I've tasted what he makes of it. He wants to plant it by the Refuge Road, and the whole moor will be "
                   "after it the moment it's up. You'll be standing guard, I expect."),
             line=("Keep your eyes on the stones, and keep your hands off my barley. Jaeja, let's go and be heroes about grass."),
             topics={}),
        dict(id="rq_gunnar_field", title="A Field Worth Fighting For", giver="hammerfall_innkeeper",
             turn_in="hammerfall_innkeeper", zone="Arathi Central",
             desc=("Gunnar planted the wild barley from the Ring Road in a field by the Refuge Road, and he's tended it all season "
                   "like a newborn. Now it's a week from harvest, tall and gold, and everything on the Arathi moor wants it, from "
                   "the elk to the Boulderfist ogres to the trolls of Witherbark. He means to stand in the middle of it until it's "
                   "in. He's given the field a name, which he won't tell anybody. Stand there with him and keep the field."),
             objectives=[{"type": "fight", "target": "rq_gunnar_field", "count": 1,
                          "label": "Defend Gunnar's barley field by the Refuge Road"}],
             accept=("A week, he says, and then it's in. Keep the ogres off it, and I might let him use my copper."),
             done=("He's harvested it, every stalk, and it's in my malt house now, and he won't let anybody near it but him. He's "
                   "brewing tonight, and he says it'll be ready for the ancestor feast at the dark of the moon. The barbarians "
                   "are already talking about it. If it's any good, I'll be very annoyed."),
             line=("Nobody touches my barley, not the elk, not the ogres, nobody. Skal, and here they come."),
             topics={}),
        dict(id="rq_gunnar_feast", title="Name Your Dead", giver="hammerfall_innkeeper", turn_in="hammerfall_innkeeper",
             zone="Hammerfall",
             desc=("Gunnar's first batch from the moor barley is ready, and the barbarians and the Hammerfall orcs are holding an "
                   "ancestor feast in the War Hall to taste it. At an ancestor feast the clan sings for its dead, and everyone is "
                   "asked to name theirs. Gunnar's father was a fisherman who sang in the Akureyri men's choir and went down "
                   "with his boat in a winter storm, and Gunnar never cried at the funeral. He's never named him in front of "
                   "anybody. Grettha watched it all, so ask her what happened at the feast."),
             objectives=[{"type": "dialogue", "topics": ["the_naming", "the_song", "the_stout"]}],
             accept=("Come to the feast, and stay to the end. Whatever he does, don't laugh at him, or I'll put you out "
                     "myself."),
             done=("Better than mine, I said, once, quietly, and I'll not say it again as long as I live, and he heard it, the "
                   "big lump. He's been grinning at me all night. The grunts are on their third barrel and they've stopped "
                   "pretending they don't love it. He sat by the fire with that brass stick of his after and told you about his "
                   "father, and he didn't once stop to make a joke of it."),
             line=("Stand by me when they ask, will you? I don't know if I can do this, elskan, but I'm going to try."),
             topics={
                 "the_naming": T(
                     "What happened when they asked Gunnar to name his dead?",
                     "He stood up, the size of a door, with the whole hall quiet, and he said his father's name, Sigurdur, a "
                     "fisherman from Akureyri, lost at sea. Then he stood there a long time without saying anything else. I've "
                     "never seen him without words. Then he started to sing."),
                 "the_song": T(
                     "What did he sing?",
                     "A song his father sang in a choir, back home, in their own language. He sang it badly, I'll be honest, his "
                     "voice was all over the place and he was crying halfway through. On the second verse the barbarians joined "
                     "in, every one of them, and none of them knew a single word. It was the best singing I've heard in this hall."),
                 "the_stout": T(
                     "How's the beer?",
                     "Better than mine, which I'll say this once and never again, so remember it. Dark as a moonless night and "
                     "smooth as you like, with something of the moor in it. The orcs have stopped pretending they don't like his "
                     "beer, the whole lot of them, and they're queueing. He's insufferable about it already."),
             }),
    ],
)

# =====================================================================================================================
# KOUROSH BEHZADI (Mage 36, the Crystalline Underdark). Goal: to finish his work and have somebody read it, and, unsaid,
# to be told the figure was wrong. The lattice is changing, about to become dangerous to everyone near it, and he has to
# prove it; the last measurements at the heart of the lattice, under attack from things the change has woken; it's right,
# and people leave in time. Ending (profile): on a crystal ledge, the figure, thirty one percent; never checked, never
# will; the first volume handed to you, his first reader. Still unknown. (The Lumen stays unexplained: he measures what
# the lattice does, not why.)
# =====================================================================================================================
RECRUITS["kourosh_mage"] = dict(
    level=36,
    ask=("The lattice is changing, jan, and if my numbers are right it'll be dangerous to everybody near it within a month. "
         "Nobody will move on my say so, quite reasonably. I need one last set of measurements from the heart of it. The odds "
         "of an interesting afternoon are about ninety percent."),
    after=("Thirty one percent. That's the chance my mother survived, properly priced, in my second year. I've never checked, "
           "and I never will, because as long as I don't, the thirty one percent is still alive. You're the first person "
           "who's read my notes. Be honest about the third chapter, it's weak."),
    people=[],
    fights={
        "rq_kourosh_lattice": dict(
            zone="The Crystalline Underdark", sub="The Lattice", level=38, scales=True,
            waves=[["Lattice Sentry", "Crystalback Skitterer"],
                   ["Shard Diviner", "Lattice Sentry"],
                   ["Lattice Sentry", "Shard Diviner", "Lattice Sentry"]],
            intro=("At the heart of the lattice the crystal is ringing, a note just below hearing that you feel in your teeth. "
                   "Kourosh sets down his case, clicks his silver pencil twice, and starts writing. The sentries of the lattice "
                   "turn toward him all at once."),
            between=["Kourosh doesn't stop writing. He tells you the sentry on the left has a sixty percent chance of going for "
                     "him first, and it does.",
                     "The crystal flares as the diviners come, and Kourosh reads a figure off it and writes it down, and says "
                     "that's the one he needed, and could you possibly keep them off him for another four minutes."],
            won=("The lattice is quiet except for the ringing. Kourosh closes his notebook, puts the pencil back in his collar, "
                 "and says it's worse than he thought, by about eleven percent. He doesn't look frightened. He looks like a man "
                 "who's been proved right and wishes he hadn't been."),
            where="the heart of the Lattice"),
    },
    quests=[
        dict(id="rq_kourosh_proof", title="Nobody Moves on a Hunch", giver="ud_archive_overseer",
             turn_in="ud_archive_overseer", zone="The Crystalline Underdark",
             desc=("Kourosh priced mortality for a Tehran insurer for twelve years, and he finds arcane magic restful, because for "
                   "once the numbers hold still. Down here he's been characterising what the crystal lattice does to arcane "
                   "magic, longhand, in a case of notebooks nobody's read. Now his figures say the lattice is changing, and "
                   "that within a month it'll be dangerous to everyone near it. Nobody will move on his say so, and he says "
                   "that's quite reasonable. Overseer Greyquill will want to hear what proof would look like."),
             objectives=[{"type": "dialogue", "topics": ["the_change", "the_proof", "the_notebooks"]}],
             accept=("Behzadi's sent you? He's sent me eleven memoranda this week, each more polite than the last. Sit down, "
                     "I'll hear him out through you."),
             done=("Very well, then. One set of measurements from the heart of the Lattice, under load, and if they match his "
                   "curve I'll clear the whole Shardfields, the harvesters and my diggers too. If they don't, he owes me an "
                   "apology and a month of quiet. Watch his back, will you? The sentries don't like being measured."),
             line=("Ask him, please. I'm told I'm persuasive in writing and insufferable in person. It's probably true."),
             topics={
                 "the_change": T(
                     "What's changing in the lattice?",
                     "He says the crystal's resonance has been rising for six weeks, a little every day, and that it's started to "
                     "pull the arcane out of anyone working near it. My harvesters have had headaches, and two have fainted. I'd "
                     "put that down to bad air. He's put it on a graph, and the graph goes somewhere I don't like."),
                 "the_proof": T(
                     "What proof would you accept?",
                     "Readings from the heart of the Lattice, where the resonance is strongest, taken while the sentries are "
                     "active, because that's when it peaks. If they fall on his curve, he's right, and I move everybody. Nobody's "
                     "ever taken readings in there and walked out. He tells me the odds of that are better than they sound."),
                 "the_notebooks": T(
                     "Have you read his notes?",
                     "He offered me the first volume once, months ago, and I changed the subject, and I've been sorry since. He "
                     "told me later he'd written down the date. I think he writes everything down, including who won't read him. "
                     "Nobody else has read a word of it, so far as I know."),
             }),
        dict(id="rq_kourosh_lattice", title="Under Load", giver="ud_archive_overseer", turn_in="ud_archive_overseer",
             zone="The Crystalline Underdark",
             desc=("Overseer Greyquill will clear the Shardfields if Kourosh's readings from the heart of the Lattice fall on his "
                   "curve. The readings have to be taken while the lattice sentries are active, because that's when the "
                   "resonance peaks, and nobody's ever taken readings in there and walked out. Kourosh puts the odds of that "
                   "at better than they sound. Keep the sentries off him while he writes. Bring the figures to Greyquill."),
             objectives=[{"type": "fight", "target": "rq_kourosh_lattice", "count": 1,
                          "label": "Keep the Lattice off Kourosh while he measures"}],
             accept=("Bring me numbers, not stories. If they're the numbers he says they'll be, I'll be moving a lot of people "
                     "in a hurry."),
             done=("They fall on his curve, every one, and eleven percent above it at the top. I've sent the runners already. "
                   "The harvesters are out of the Shardfields by tonight, and my diggers by morning, and nobody's arguing. He was "
                   "right, and I'll write him the apology myself, though he won't want it. He's gone up to sit on a ledge in the "
                   "Hollow Dawn, and he asked if you'd go and sit with him."),
             line=("Stand there, please, exactly there, and keep them off me for about six minutes. I'll tell you the odds "
                   "after."),
             topics={}),
        dict(id="rq_kourosh_ledge", title="Thirty One Percent", giver="ud_archive_overseer", turn_in="ud_dawn_watch",
             zone="The Crystalline Underdark",
             desc=("Kourosh's figures were right, and the Shardfields are clearing, and nobody's been hurt. He's gone up to a "
                   "crystal ledge in the Hollow Dawn, above the camp, and he's sitting there with his case of notebooks on his "
                   "knees. He asked for you by name. He says there's a number he's never told anybody, and something he wants "
                   "you to read. Go and sit with him, and then let Watcher Mornstride know you're both all right."),
             objectives=[{"type": "explore", "target": "The Crystalline Underdark", "sub": "The Hollow Dawn", "radius": 6,
                          "count": 1, "label": "Sit with Kourosh on the crystal ledge"}],
             accept=("Go up and sit with him. He's been up there an hour, and he hasn't written anything, which worries me more "
                     "than the lattice did."),
             done=("He came down with you and stopped by my post, which he's never done, and he told me the camp's clear. He "
                   "looked lighter. You're carrying one of his notebooks, I see, the first volume, the one he never lets anybody "
                   "touch. Read it, will you? He'll be watching to see if you do, and he'll probably write down the date."),
             line=("Sit here with me a little, on the ledge. I'm going to tell you a number, and then I'm going to give you "
                   "something to read."),
             topics={}),
    ],
)

# =====================================================================================================================
# HECTOR SALINAS (Witch Doctor 36, the Gurbashi Arena). Goal: a real lucha show in the arena, and to find his family. The
# goblin promoters agree to a lucha night if he can fill the stands; opponents worth fighting, and posters everywhere with
# El Relampago de Plata on them; on the night, a full arena and the show of his life. Ending (profile): two boys in
# homemade masks and a woman crying and laughing in the front row; Rocio saw a poster in Booty Bay and knew the mask
# because she sewed it; he takes off his mask in the ring for the first time in his life and puts it on Tono's face.
# Happy.
# =====================================================================================================================
RECRUITS["hector_witchdoctor"] = dict(
    level=36,
    ask=("Carnal, listen, El Relampago de Plata is going to put on a real show in this arena, with rules, and a ring, and a "
         "crowd that cheers instead of waiting for blood. The goblins say yes if I can fill the stands. You're going to help "
         "me fill them, and it's going to be legendary."),
    after=("He doesn't need a mask any more, the old man, because he's got his name back. Tono wears it now, and Beto is "
           "furious, so I've promised him the next one, and Rocio's already sewing it. You saw my face before almost anybody "
           "on this world, carnal. That makes you family."),
    people=[
        ("rq_razzle_gimbletooth", "Promoter Razzle Gimbletooth", "Gurbashi Arena", "Gurbashi Arena", None,
         "goblin", "male", 2,
         "Blood sells, pal, blood always sells. But a full house sells better, and I'm a businessman before I'm anything."),
        ("rq_rocio_salinas", "Rocio Salinas", "Gurbashi Arena", "Gurbashi Arena", None,
         "human", "female", 12,
         "I've a needle and thread in every pocket, and I've sewn masks for a living. Sit down, the show's not over yet."),
    ],
    fights={
        "rq_hector_lucha_night": dict(
            zone="Gurbashi Arena", sub="The House Floor", level=38, scales=True,
            waves=[["Gurbashi Gatekeeper", "Gurbashi Drum-Caller"],
                   ["Mosh'Ogg Brute", "Mosh'Ogg Mauler"],
                   ["Gurbashi Gatekeeper", "Mosh'Ogg Brute", "Gurbashi Beast-Drover"]],
            intro=("The arena's full, every seat, goblins and trolls and orcs and newcomers packed shoulder to shoulder, and "
                   "Razzle's never seen anything like it. Hector crosses himself, steps into the ring right foot first, and "
                   "raises both arms. The crowd roars his name. Then the challengers come through the gate, and it's a show."),
            between=["Hector flies off the ropes onto a troll with the spirits trailing behind him like silver flames, and the "
                     "whole arena comes up out of its seats.",
                     "The ogres climb into the ring together, which is against the rules, and Hector tells the crowd so, very "
                     "loudly, and then he makes them pay for it, beautifully."],
            won=("The last challenger's flat on the sand and the crowd's on its feet, roaring, stamping, throwing things. Hector "
                 "stands in the middle of the ring with his arms up, soaking in every second of it. Then he looks down at the "
                 "front row and stops moving completely."),
            where="the ring in the Gurbashi Arena"),
    },
    quests=[
        dict(id="rq_hector_promoter", title="Lucha Night", giver="rq_razzle_gimbletooth",
             turn_in="rq_razzle_gimbletooth", zone="Gurbashi Arena",
             desc=("For fifteen years Hector wrestled at Arena Mexico on Friday nights as El Relampago de Plata, the Silver "
                   "Lightning, in a black mask with silver flames his wife Rocio sewed by hand, and nobody outside his family ever "
                   "saw his face. Here a witch doctor taught him that a mask is a spirit's face, and he said he'd known it his "
                   "whole life. He hasn't found Rocio or his boys, Tono and Beto. Now he wants to put on a real lucha show in the "
                   "Gurbashi Arena, with rules and a ring, and Promoter Gimbletooth says he'll hear the terms. Hear them for "
                   "Hector, because he's too excited to listen."),
             objectives=[{"type": "dialogue", "topics": ["the_terms", "the_stands", "the_poster"]}],
             accept=("The big masked fella sent you? Sit down, sit down, I like a man with a manager. Let's talk numbers."),
             done=("So that's the deal, pal, rules and a ring and his name in lights, and a full house or he pays for the sand. "
                   "Get those posters up in Booty Bay and Grom'gol, where folk with money and time pass through. I've had a "
                   "hundred printed already with his face on, well, his mask on. If this works I'll make a fortune, and if it "
                   "doesn't, I've lost some paper."),
             line=("You talk to the goblin, carnal, you're the manager now. El Relampago de Plata doesn't negotiate, he "
                   "poses."),
             topics={
                 "the_terms": T(
                     "What are the terms?",
                     "One night, a proper ring, rules, a referee, the works. No blood, no deaths, nobody eaten, which my regular "
                     "crowd won't believe until they see it. He picks the challengers, I take the gate, and he gets a third. If the "
                     "stands aren't full, he pays for the sand, and sand's dear."),
                 "the_stands": T(
                     "How do we fill the stands?",
                     "Posters, pal, posters everywhere people pass with money in their pocket and nothing to do on a Friday night. "
                     "Booty Bay's the big one, half the world goes through that harbour. Grom'gol's the other, every grunt and "
                     "newcomer on the zeppelin. Get them up where folk can see them and the rest takes care of itself."),
                 "the_poster": T(
                     "What's on the poster?",
                     "Him, in that mask, black with the silver flames, arms up, the way he stands when he wants applause, which is "
                     "always. El Relampago de Plata, Lucha Night, Gurbashi Arena, in letters as tall as a goblin. I'll admit it's "
                     "the best poster I've ever paid for. He sat for the painter for six hours and never once took the mask off."),
             }),
        dict(id="rq_hector_posters", title="El Relampago de Plata, One Night Only", giver="rq_razzle_gimbletooth",
             turn_in="rq_razzle_gimbletooth", zone="Booty Bay",
             desc=("Razzle Gimbletooth has printed a hundred posters of El Relampago de Plata in his mask, arms up, in letters as "
                   "tall as a goblin. Lucha Night only happens if the stands are full, and the stands only fill if people see the "
                   "posters. Booty Bay's harbour and Grom'gol's zeppelin berths are where the most people with money and time "
                   "pass through. Hector's insisted on putting up every poster himself, posing beside each one. Get them up in "
                   "both places, then go back to the promoter."),
             objectives=[{"type": "explore", "target": "Booty Bay", "near_npc": "bootybay_harbourmaster", "radius": 4,
                          "count": 1, "label": "Put up posters by the Booty Bay harbour"},
                         {"type": "explore", "target": "Grom'gol", "near_npc": "gromgol_berth_master", "radius": 4,
                          "count": 1, "label": "Put up posters by the Grom'gol berths"}],
             accept=("Every board, every post, every wall that'll take a nail. And keep him moving, he'll stop to sign "
                     "autographs for anybody."),
             done=("They're up, every one, and folk are already talking. I've had trolls from Grom'gol asking for seats and pirates "
                   "from Booty Bay asking if they can bet. I've sold out the front row twice, so I'm having a second front row "
                   "built. The night's set for the dark of the moon. Tell him to stretch that knee of his."),
             line=("Wait, wait, carnal, let El Relampago de Plata pose by this one. For the people, you understand."),
             topics={}),
        dict(id="rq_hector_lucha_night", title="The Show of His Life", giver="rq_razzle_gimbletooth",
             turn_in="rq_rocio_salinas", zone="Gurbashi Arena",
             desc=("Lucha Night is here, and the Gurbashi Arena is full for the first time in anyone's memory, every seat, with "
                   "goblins and trolls and orcs and newcomers packed in shoulder to shoulder. Hector has picked his challengers "
                   "from the Gurbashi and the Mosh'Ogg, the best he could find, and he's going to wrestle the show of his life. "
                   "He wants you in his corner, and in the ring when the ogres break the rules, because they will. Give the crowd "
                   "a show. When it's over, look at the front row."),
             objectives=[{"type": "fight", "target": "rq_hector_lucha_night", "count": 1,
                          "label": "Fight Lucha Night with Hector"}],
             accept=("Full house, pal, full house, I could kiss him. Get in that ring and make it worth their money."),
             done=("You're the one in his corner, I know, I watched you. I'm Rocio, his wife. I saw a poster on a wall in Booty "
                   "Bay three weeks ago and I knew the mask from across the street, because I sewed it, every stitch. The boys "
                   "and I walked all the way. Look at him, he's still standing up there like he can't believe it, and neither can "
                   "I."),
             line=("Right foot first, the mask in the left hand, and cross yourself, carnal, for luck. Now we give them a show!"),
             topics={}),
        dict(id="rq_hector_mask", title="His Name Back", giver="rq_rocio_salinas", turn_in="rq_rocio_salinas",
             zone="Gurbashi Arena",
             desc=("In the front row at Lucha Night, wearing homemade masks, were two boys and a woman crying and laughing at the "
                   "same time. Rocio saw a poster in Booty Bay and knew the mask, because she sewed it, and she brought Tono and "
                   "Beto all the way to Stranglethorn on foot. Hector climbed down out of the ring and hasn't let go of any of "
                   "them since. Now he's taking them back into the ring, in front of the whole arena. Rocio will tell you what "
                   "he's doing."),
             objectives=[{"type": "dialogue", "topics": ["the_boys", "the_ring", "the_face"]}],
             accept=("Stay and watch, please. He's about to do something he's never done, and he'll want you to see it."),
             done=("Fifteen years I sewed that mask, and I never once thought I'd see him take it off in front of a crowd. The "
                   "arena went mad, completely mad, the goblins are still shouting. Tono won't take it off to eat, and Beto's "
                   "sulking, so I'll be sewing him one tonight. My husband says he doesn't need a mask any more. I think he's "
                   "right, for once."),
             line=("Rocio, mi amor, let me look at you. And the boys, look at the boys, carnal, look how big they are."),
             topics={
                 "the_boys": T(
                     "Are those his sons?",
                     "Tono and Beto, twelve and ten now, and they've worn those homemade masks every day for three years because "
                     "their father wore one. They practised falling on the road the whole way here, the way he taught them. Beto's "
                     "got his knee bandaged from it. They both say they're going to be luchadores, and I've stopped arguing."),
                 "the_ring": T(
                     "What's Hector doing?",
                     "He's taken the boys up into the ring, one on each side, in front of the whole arena, and the crowd's gone "
                     "quiet. He's standing in the middle with his hand on his mask. He's never once taken it off in public, not in "
                     "fifteen years, not even for a photograph. I think he's going to now."),
                 "the_face": T(
                     "Did he take off his mask?",
                     "He took it off, slowly, in front of everybody, and he looked out at the crowd with his own face for the first "
                     "time in his life. Then he knelt down and put the mask on Tono, very carefully, and tied it the way I showed "
                     "him. The crowd went completely mad. He looked at me and he was crying, the big fool, and so was I."),
             }),
    ],
)

# =====================================================================================================================
# ZIAD HADDAD (Felsworn 38, Southern Stranglethorn). Goal: to get out of the fel. A troll witch doctor knows a way to cut
# it out at a jungle shrine, and it'll hurt; through to the shrine and through with it, a man again; on the way back a
# Bloodsail raid on a village and a dozen wounded. Ending (profile): without the fel he can save four; the fifth dies, one
# he could have saved a week ago; he goes back and asks for the fel; harder to put down a second time; he doesn't argue
# the arithmetic any more, he just works. Sad. (The raid hits the Brazilian camp at Jaguero Spit, Thiago's cousin's camp.)
# =====================================================================================================================
RECRUITS["ziad_felsworn"] = dict(
    level=38,
    ask=("Yalla, listen, there's a witch doctor on the Cape Road who says she can cut the fel out of me, at a shrine in the "
         "ruins. It'll take the power and it'll hurt, she says, a lot. I want out, habibi. Come with me, and don't let me "
         "change my mind on the way."),
    after=("It's back, and it's harder to hold than it was, the way she said. Four I could save without it, and there were "
           "five, and I knew which one before I'd even knelt down. Khalas, no more arguing about it. I just work now."),
    people=[
        ("rq_ulazen_witchdoctor", "Witch Doctor Ula'zen", "Southern Stranglethorn", "The Cape Road", None,
         "troll", "female", 2,
         "Da jungle gives an' da jungle takes, an' it always tells you which first. Sit, mon, an' tell me where it hurts."),
    ],
    fights={
        "rq_ziad_shrine": dict(
            zone="Southern Stranglethorn", sub="Zul'Kundaraz", level=40, scales=True,
            waves=[["Kundaraz Vinecutter", "Kundaraz Terrace-Watch"],
                   ["Kundaraz Stoneshaper", "Stonecourt Gorilla"],
                   ["Kundaraz Vinecutter", "Kundaraz Stoneshaper", "Kundaraz Terrace-Watch"]],
            intro=("The shrine sits at the top of the old terraces of Zul'Kundaraz, and the trolls who still hold the ruins "
                   "don't want anyone climbing them. Ziad goes up fast, the way he does everything, and the fel burns green in "
                   "his hands for what he says will be the last time."),
            between=["Ziad counts the trolls out loud before he moves, the way he used to count the wounded at a crash, and "
                     "then he moves.",
                     "A stoneshaper brings a gorilla down the terraces at you. Ziad laughs and says the fel's going to miss "
                     "this part, and so is he."],
            won=("The terraces are clear, and the shrine's in front of you, a ring of carved stones with a fire in the middle. "
                 "Ziad sits down in it without being told. The witch doctor comes up the steps behind you, and starts to sing."),
            where="the shrine at the top of Zul'Kundaraz"),
        "rq_ziad_raid": dict(
            zone="Southern Stranglethorn", sub="Jaguero Spit", level=40, scales=True,
            waves=[["Bloodsail Swab", "Bloodsail Cutthroat"],
                   ["Bloodsail Cannoneer", "Bloodsail Bosun"],
                   ["Bloodsail Cutthroat", "Bloodsail Reaver", "Bloodsail Swab"]],
            intro=("On the road back from the shrine there's smoke over Jaguero Spit, and screaming. The Bloodsail have come "
                   "ashore at the Brazilian camp, and there are people down on the sand. Ziad's running before you've seen "
                   "it, and there's no green in his hands now, nothing at all."),
            between=["Ziad drags a fisherman out from under a burning net and keeps going. He's counting under his breath, in "
                     "Arabic, very fast.",
                     "More pirates come up off the boats. Ziad doesn't fight them. He's on his knees in the sand with his hands "
                     "on somebody, and he trusts you to keep them off him."],
            won=("The Bloodsail are back on their boats, and the camp's on fire in three places, and there are a dozen people "
                 "down. Ziad stands in the middle of them with nothing in his hands and does the arithmetic, fast and correctly, "
                 "the way he used to."),
            where="the Brazilian camp at Jaguero Spit"),
    },
    quests=[
        dict(id="rq_ziad_way_out", title="A Way Out", giver="rq_ulazen_witchdoctor", turn_in="rq_ulazen_witchdoctor",
             zone="Southern Stranglethorn",
             desc=("Ziad drove a Red Cross ambulance in Beirut for six years, with four spaces in the van and five people dying, "
                   "and every choice he made was correct and every one cost him something. Here the fel came to him in a jungle "
                   "full of wounded with an offer, enough power to save all of them, and he took it, for the same reason. His "
                   "eyes have a green cast now, and he wants out. Witch Doctor Ula'zen on the Cape Road says there's a shrine in "
                   "the ruins where the fel can be cut out of a man. Ask her what it costs, because Ziad's already decided."),
             objectives=[{"type": "dialogue", "topics": ["the_cutting", "the_cost", "the_word"]}],
             accept=("Da fast one wants da green taken out? Sit down, sit. I tell you what it cost, an' you tell him, because he "
                     "don't listen to me."),
             done=("Den you know it all, an' so does he, an' he still want it. Da shrine's at da top of Zul'Kundaraz, an' da "
                   "Kundaraz don't let nobody climb up there friendly. I come behind you when it's clear, an' I sing it out of "
                   "him. Don't let him run off an' save somebody on da way, he always do."),
             line=("Ask her about the price, habibi, I already know it. I just want to hear somebody else say it out loud."),
             topics={
                 "the_cutting": T(
                     "How do you cut out the fel?",
                     "At da old shrine, wit' da fire an' da right song, I pull it out of him da way you pull a thorn, all at once. "
                     "It been in him two years an' it grown roots, so it come out hard. He gonna scream, an' den he gonna sleep. "
                     "When he wake, he just a man again, no more green."),
                 "the_cost": T(
                     "What does it cost him?",
                     "All da power, every bit, all at once. He don't get to keep a little for da bad days. He gonna be what he was "
                     "before, fast an' clever an' no more dan dat. I asked him who gonna die dat he could have saved, an' he "
                     "said he already counted. Dat's why I like him."),
                 "the_word": T(
                     "What do the trolls call Ziad?",
                     "My people got a word for him, an' he ask what it mean, an' everybody tell him different. Dey tell him "
                     "it mean fast, or green, or lucky. It mean da one who come first, before da vultures, so you know somebody "
                     "still alive. I never told him dat, mon, so you don't tell him neither."),
             }),
        dict(id="rq_ziad_shrine", title="Roots", giver="rq_ulazen_witchdoctor", turn_in="rq_ulazen_witchdoctor",
             zone="Southern Stranglethorn",
             desc=("The shrine where the fel can be cut out of Ziad sits at the top of the old terraces of Zul'Kundaraz, and the "
                   "Kundaraz trolls who hold the ruins won't let anyone up them friendly. Witch Doctor Ula'zen will follow once "
                   "the way's clear, and sing it out of him. The fel has had two years to grow roots, and she says it'll come "
                   "out hard. Ziad's going up anyway, fast, before he can talk himself out of it. Get him up the terraces to the shrine, and stay with him while it's done."),
             objectives=[{"type": "fight", "target": "rq_ziad_shrine", "count": 1,
                          "label": "Get Ziad up the terraces to the shrine"}],
             accept=("Clear da steps, an' I come up behind wit' da drum. Hold his hand when I start, mon, he gonna need it."),
             done=("It's out of him, every root. He screamed like a man being born, an' den he slept, an' when he woke up his "
                   "eyes was brown again. He laughed, mon, he laughed till he cried, an' he said he never felt so light in his "
                   "life. Take him back down slow. He don't know yet what he can't do no more."),
             line=("Keep moving, keep moving, that's the rule. If I stop on the way up I'll turn round, so don't let me."),
             topics={}),
        dict(id="rq_ziad_raid", title="Four Spaces", giver="rq_ulazen_witchdoctor", turn_in="rq_rosangela_teixeira",
             zone="Southern Stranglethorn",
             desc=("Ziad came down from the shrine a man again, light and laughing, with brown eyes and no power in his hands at "
                   "all. On the road back there's smoke over Jaguero Spit, where the Brazilian fishing camp is. The Bloodsail have "
                   "come ashore, and there are people down on the sand. Ziad's already running. Drive off the pirates, and then "
                   "find Dona Rosangela, who runs the camp."),
             objectives=[{"type": "fight", "target": "rq_ziad_raid", "count": 1,
                          "label": "Drive the Bloodsail out of the camp at Jaguero Spit"}],
             accept=("Go, go, go after him, mon. He ain't got nothin' in his hands now but his hands."),
             done=("Twelve down, and he went through them all in a minute, fast, like a doctor at a war. He sent four to the "
                   "fire to be warmed and stitched and he worked on them himself, and they'll live. The fifth was my nephew's "
                   "friend Caio, a boy, nineteen. He knelt by Caio till it was over, and then a good while after. Now he's walked "
                   "off up the Cape Road toward the witch doctor, and he didn't say a word to anyone."),
             line=("Four, I can do four, habibi. Don't talk to me, just bring me water and keep them away."),
             topics={}),
        dict(id="rq_ziad_back", title="Harder the Second Time", giver="rq_rosangela_teixeira",
             turn_in="rq_ulazen_witchdoctor", zone="Southern Stranglethorn",
             desc=("Without the fel, Ziad could save four of the wounded at Jaguero Spit, and he chose them fast and correctly, the "
                   "way he used to. The fifth was a boy called Caio, someone he could have saved a week ago, and he knelt by him "
                   "till it was over. Then he walked back up the Cape Road to Witch Doctor Ula'zen without a word. He's sitting by "
                   "her fire now. Go and find out what he's asked her for."),
             objectives=[{"type": "dialogue", "topics": ["the_asking", "the_warning", "the_arithmetic"]}],
             accept=("Go after him, querido. He saved four of mine, and the fifth wasn't his fault, and he'll never believe that."),
             done=("It's done, an' da green's back in his eyes, darker dan before. He thanked me, very polite, an' he went "
                   "straight back down da road to see to da four. He didn't argue nothin' wit' me. I miss dat, mon, da arguing. "
                   "He just work now."),
             line=("Don't, habibi, please. I know what you're going to say, and you're right, and I'm doing it anyway."),
             topics={
                 "the_asking": T(
                     "What did Ziad ask you for?",
                     "He come up da road an' sat down at my fire, an' he say, put it back. Just like dat, no hello. I asked him "
                     "was he sure, an' he say he already counted. He was sure before he got here. I seen men sure like dat "
                     "before, an' you can't talk dem out of nothin'."),
                 "the_warning": T(
                     "Did you give it back?",
                     "I give it back. It's his, an' it was waiting for him, close by, da way dat kind always wait. I told him it gonna "
                     "be harder to put down a second time, maybe never. He said he know. It went back in him like water in sand, "
                     "mon, quick, like it been thirsty."),
                 "the_arithmetic": T(
                     "How is he now?",
                     "Quiet, an' dat ain't him. He used to argue da sums out loud wit' anybody, why da fourth an' not da fifth, why da green an' not da clean hands. He don't do it now. He say he done arguing, it don't change da number. He just gonna "
                     "work, he say, an' he went."),
             }),
    ],
)

# =====================================================================================================================
# RATIH PRANOTO (Ranger 38, the Shimmering Flats). Goal: to be taken on properly by the Freewind guard. The one wrong thing
# that matters: tracks on the salt to a smuggling ring trapping creatures to sell and hiding weapons for raiders; following
# them quietly to the hidden camp and breaking it up; the report signed for the first time, with her full name. Ending
# (profile): no need to ask; the tauren captain reads it and offers her the line, rostered and briefed; three young tauren
# to teach; she'll visit Dewi and Arif, and won't put it off for one more patrol. Happy. (The ring is a Dustwheel crew
# working out of the old raceway.)
# =====================================================================================================================
RECRUITS["ratih_ranger"] = dict(
    level=38,
    ask=("There's a wrong thing on the salt, tracks that go somewhere they shouldn't. I'll follow them tomorrow at dawn. "
         "Come, if you can walk quietly. If you can't, don't come."),
    after=("Rostered, briefed, and three young ones to teach, and they're very loud, and I'm teaching them. The captain says "
           "I'm on the dawn patrol, which is the best one. When I can, I'll go and look for my sister and my nephew. I'm not "
           "putting it off for one more patrol, not this time."),
    people=[],
    fights={
        "rq_ratih_raceway": dict(
            zone="The Shimmering Flats", sub="The Mirage Raceway", level=40, scales=True,
            waves=[["Dustwheel Scrapper", "Dustwheel Scrapper"],
                   ["Dustwheel Boilerman", "Dustwheel Wheelman"],
                   ["Dustwheel Scrapper", "Dustwheel Wheelman", "Dustwheel Boilerman"]],
            intro=("The tracks end at a pit under the old raceway stands, hidden under canvas the colour of salt. There are cages "
                   "in it, full of animals, and crates of rifles stamped for nobody. Ratih goes completely still. Then the "
                   "Dustwheel crew who own it come up out of the pit with their wrenches out."),
            between=["Ratih doesn't say a word. She puts an arrow through a scrapper's hand before he's got his gun up, and "
                     "another through his knee.",
                     "The rest of the crew come off the stands in a stolen racer. Ratih tells you, very quietly, to step left, "
                     "and the racer goes past where you were."],
            won=("The camp's broken. Ratih opens every cage, one by one, and lets the animals go, and watches each of them out "
                 "of sight. Then she counts the rifle crates, writes it all down in a small book, and looks at the page for a "
                 "long time."),
            where="the hidden pit under the old raceway stands"),
    },
    quests=[
        dict(id="rq_ratih_tracks", title="The One Wrong Thing", giver="fw_lookout", turn_in="fw_lookout",
             zone="The Shimmering Flats",
             desc=("Ratih patrolled a national park in Sumatra for fifteen years, looking for poachers and illegal loggers, "
                   "usually alone, and nobody ever thanked her. Here she walks a route she drew herself across the Shimmering "
                   "Flats, reporting every find to Freewind without signing a single report, and she's asked the Freewind guard "
                   "to take her on twice. Now she's found tracks on the salt that go somewhere they shouldn't. She's following "
                   "them at dawn, quietly. Walk them with her, out across the Crust and down into the Brine, and tell Lookout "
                   "Sima what you find."),
             objectives=[{"type": "explore", "target": "The Shimmering Flats", "sub": "The Crust", "radius": 6,
                          "count": 1, "label": "Follow the tracks across the Crust with Ratih"},
                         {"type": "explore", "target": "The Shimmering Flats", "sub": "The Brine", "radius": 6,
                          "count": 1, "label": "Follow the tracks down into the Brine"}],
             accept=("Ratih found something? Then it's real. She leaves her reports under a stone at my post every week, no name "
                     "on them, and she's never once been wrong."),
             done=("Animal tracks and cart tracks together, all the way from the Crust to the Brine, and then turning for the "
                   "old raceway, where no honest cart's got business. Cages, she says, from the drag marks, and something heavy "
                   "in crates. That's a smuggling ring, under our noses, trapping and selling and hiding goods for somebody. "
                   "She wants to go tonight, and I'd not stop her."),
             line=("Walk where I walk, please, and don't talk. Hati-hati, the salt shows every step."),
             topics={}),
        dict(id="rq_ratih_raceway", title="Cages Under the Stands", giver="fw_lookout", turn_in="fw_lookout",
             zone="The Shimmering Flats",
             desc=("The tracks Ratih found on the salt lead to the old Mirage Raceway, where a Dustwheel crew has dug a pit under "
                   "the stands and hidden it under canvas. Lookout Sima thinks they're trapping creatures to sell and hiding "
                   "weapons for raiders. Ratih means to go in quietly, at night, and break it up before anyone moves the goods. "
                   "Go in with her. Bring back whatever she writes down."),
             objectives=[{"type": "fight", "target": "rq_ratih_raceway", "count": 1,
                          "label": "Break up the smuggling camp under the raceway with Ratih"}],
             accept=("Bring back everything she writes down. The captain's going to want to read it, every word."),
             done=("Forty animals let loose and eleven crates of rifles, stamped for nobody, and the Dustwheel crew in no state to "
                   "argue. She wrote it all down in that little book of hers, and then she did something she's never done. She "
                   "signed it, her whole name, Ratih Pranoto, at the bottom. She says she'll take it to the captain herself. "
                   "Go with her, will you?"),
             line=("Be quiet, now, and ayo when I say, not before."),
             topics={}),
        dict(id="rq_ratih_signed", title="Her Full Name", giver="fw_lookout", turn_in="fw_gate_warden",
             zone="Freewind Post",
             desc=("For three years Ratih has left her reports at Lookout Sima's post with no name on them, and asked the Freewind "
                   "guard twice to take her on. This report she signed, Ratih Pranoto, in full, and she's carried it up to Warden "
                   "Hesk Stonefoot at the gate herself. She'd decided what she was going to say if the answer was the same as "
                   "before. Go up to the gate with her. Ask the warden what he's going to do."),
             objectives=[{"type": "dialogue", "topics": ["the_report", "the_line", "the_patrol"]}],
             accept=("Go on up with her, the warden's at the gate. I'd come too, but I'd grin, and she'd hate it."),
             done=("She said yes before I'd finished the offer, and then she looked at the ground and told me not to thank her, "
                   "which I won't. She starts tomorrow on the dawn patrol, with three of our young ones to teach, and may the "
                   "Earth Mother help them. She asked me for leave, when there's a quiet season, to go looking for her sister. I "
                   "gave it to her before she'd finished asking, too."),
             line=("I'll give him the report. You stand there, please. If he says no, I'm going to say something, and I'd "
                   "like a witness."),
             topics={
                 "the_report": T(
                     "What did you make of her report?",
                     "It's the best report I've had on my desk in ten years, every crate, every cage, every track, and the hour she "
                     "found it. And her name at the bottom of it, for the first time. I've been reading her reports for three "
                     "years, unsigned, from under Sima's stone. I knew whose they were."),
                 "the_line": T(
                     "Will you take her on?",
                     "I'm not waiting for her to ask a third time. I'm offering her a place on the guard, rostered, briefed, part of "
                     "the line, with a badge and a patrol and a roster to complain about. The answers I gave her before were wrong, "
                     "and I knew it while I gave them. I was waiting for her to put her name to something."),
                 "the_patrol": T(
                     "What will she do on the guard?",
                     "The dawn patrol, out across the Flats, the best of them, because she'll see what nobody else does. And three "
                     "of our young ones to teach, who walk like kodos and talk like harpies. If anybody can teach them to be quiet, "
                     "she can. I expect she'll scare them half to death, and they'll love her for it."),
             }),
    ],
)

# =====================================================================================================================
# FIONA STRACHAN (Witch Hunter 39, Southern Stranglethorn, out of Booty Bay). Goal: to have her catalogue acted on. She
# finishes it and it points to the cult's hiding place; the last evidence gathered from the jungle; the Booty Bay
# authorities, for the fifth time, finally listen; they act fast and hard. Ending (profile): too fast and too hard; a
# village flagged "pattern consistent, unconfirmed" raided, innocent fishermen dead alongside the cult; she burns her copy
# on the beach and starts again from page one, every "unconfirmed" in red, and goes to every raid herself. Sad. (The cult
# is a Kundaraz tide cult on the Drowned Coast; the raided village, Saltmarrow, exists in words only.)
# =====================================================================================================================
RECRUITS["fiona_witchhunter"] = dict(
    level=39,
    ask=("The catalogue's nearly done, three hundred pages, and it points at one stretch of coast. I need two more pieces of "
         "evidence from the jungle before anybody in Booty Bay will read past the first page. Come with me and check my working, aye? Somebody ought to, for once."),
    after=("Page one again, and every unconfirmed in red ink this time, so nobody can say they didn't see it. I'll be at "
           "every raid from now on, in the front, so nobody acts on my work without me there to stop them. Being right was "
           "never the hard part, you know. It never was."),
    people=[
        ("rq_morag_tullis", "Morag Tullis", "Booty Bay", "The Counting Row", None,
         "human", "female", 16,
         "Copies made, letters written, nothing read that I'm not paid to read. If it's Miss Strachan's, it's a big job."),
    ],
    fights={
        "rq_fiona_drowned_coast": dict(
            zone="Southern Stranglethorn", sub="The Drowned Coast", level=41, scales=True,
            waves=[["Kundaraz Tidecaller", "Kundaraz Terrace-Watch"],
                   ["Saltscale Reaver", "Kundaraz Tidecaller"],
                   ["Kundaraz Terrace-Watch", "Kundaraz Tidecaller", "Saltscale Siren"]],
            intro=("Fiona's catalogue says there should be a cave mouth here, behind the third rock from the point, with cord "
                   "marks on the stone where the taken were tied. There is one, and there are. She's writing it down when the "
                   "tidecallers come up out of the surf."),
            between=["Fiona stands in front, as immovable as a sea wall, and says aye, that's consistent, to nobody in "
                     "particular.",
                     "The cult brings the naga up out of the water with them. Fiona notes it in her head, you can see her do it, "
                     "and then she gets on with the fighting."],
            won=("The cave's empty now except for the cord marks and a tidecaller's altar. Fiona draws all of it, to scale, and "
                 "takes rubbings of the marks. Then she reads back what she's written twice. She says it's confirmed, and she "
                 "doesn't sound happy about it."),
            where="the cave mouth on the Drowned Coast"),
    },
    quests=[
        dict(id="rq_fiona_evidence", title="Confirmed", giver="rq_morag_tullis", turn_in="rq_morag_tullis",
             zone="Southern Stranglethorn",
             desc=("Fiona investigated fraud on North Sea oil rigs for nine years, flying out by helicopter in an orange survival "
                   "suit, and she was very unpopular and usually right. Here people are being taken from the coast villages of "
                   "Southern Stranglethorn, and she's mapped the cult that does it in a catalogue three hundred pages long, which "
                   "she carries on her back. It points to a cave on the Drowned Coast. She needs the last evidence before the "
                   "Booty Bay authorities will read it. Go with her to the cave, and bring her notes back to Morag Tullis, who "
                   "copies everything she writes."),
             objectives=[{"type": "fight", "target": "rq_fiona_drowned_coast", "count": 1,
                          "label": "Confirm the cult's cave on the Drowned Coast with Fiona"}],
             accept=("Another job for Miss Strachan? Bring me her notes when she's done, and mind you don't get sand in them. "
                     "She'll know, and she'll mention it."),
             done=("There it is, then, confirmed, every word, with the rubbings and the drawing to scale. I've copied the lot "
                   "twice, one for her and one for the Baron's office, and I've never seen her hand shake before. She's going up "
                   "to the Baron's aide tomorrow for the fifth time. Go with her, please, and keep her from saying something she "
                   "means."),
             line=("Stand in front of nothing, check everything, and tell me if I've missed something. I'll need that in "
                   "writing, mind."),
             topics={}),
        dict(id="rq_fiona_fifth_time", title="The Fifth Time", giver="rq_morag_tullis", turn_in="bootybay_baron_aide",
             zone="Booty Bay",
             desc=("Fiona has had the same conversation with the Booty Bay authorities four times, and she has minutes of every "
                   "one. Now her catalogue is finished, with the cave on the Drowned Coast confirmed and drawn to scale. She's "
                   "taking it to Aide Fipple, who speaks for Baron Revilgaz, for the fifth time, and she's asked you to stand "
                   "beside her. Hear what the aide says. This time he has to listen."),
             objectives=[{"type": "dialogue", "topics": ["the_catalogue", "the_baron", "the_hurry"]}],
             accept=("The fifth time, she's calling it, and she's written that at the top of her copy. Go on up with her, "
                     "and good luck."),
             done=("Right, then, it's done, the Baron's signed off and the Bruisers sail on the morning tide. Your friend asked "
                   "me twice to read the red notes in the margin before anybody moved. I told her I would. Between you and me, "
                   "we've got a whole list here and a Baron in a hurry, and nobody's got time to read margins."),
             line=("Let me do the talking. You stand there and look like a witness, aye? It helps, apparently."),
             topics={
                 "the_catalogue": T(
                     "Have you read her catalogue?",
                     "Every page, this time, because she wouldn't leave until I had. Three hundred pages of names, places, dates "
                     "and cord marks, and a cave on the Drowned Coast confirmed and drawn to scale. I've never seen anything like "
                     "it. Four times she came up these stairs, and four times we sent her down them, and we were wrong."),
                 "the_baron": T(
                     "What will the Baron do?",
                     "He's read the summary, and he's furious, mostly with himself, and you don't want to be near him when he's "
                     "like that. He wants every place on her list hit before the cult can move, starting tomorrow morning. The "
                     "Bruisers are already loading the boats. He says she's done the hard part."),
                 "the_hurry": T(
                     "Isn't that too fast?",
                     "She said so too, twice, very loudly. She's got notes in red in the margins, places she calls pattern "
                     "consistent, unconfirmed, and she wants them checked before anyone goes in. The Baron says if we wait, more "
                     "people get taken. He's not wrong either, you know, that's the trouble."),
             }),
        dict(id="rq_fiona_red_ink", title="Unconfirmed", giver="bootybay_baron_aide", turn_in="rq_gloria_nunes",
             zone="Booty Bay",
             desc=("The Baron's Bruisers went out on the morning tide with Fiona's catalogue as a list, and hit every place on it "
                   "in a single day. The cave on the Drowned Coast was the cult's, as she'd proved. One of the other places was a "
                   "fishing village called Saltmarrow, marked in her margin in red as unconfirmed. Gloria Nunes at the fish market "
                   "has family who fished out of Saltmarrow. Go and hear it from her."),
             objectives=[{"type": "dialogue", "topics": ["saltmarrow", "the_beach", "page_one"]}],
             accept=("It went wrong at one of them, I hear. I don't want to be the one to tell her, and I'm sorry for it."),
             done=("She stood on the beach last night with her copy of that catalogue and burned it, page by page, every one, "
                   "and she never cried once. This morning she was back at her desk at the Counting Row, starting again from page "
                   "one, slower. Morag says every unconfirmed is written in red now, so big you can't miss it. She says she'll go "
                   "on every raid herself from now on. I believe her."),
             line=("Don't say anything kind to me, please, not yet. I'll need to hear it from her first, all of it."),
             topics={
                 "saltmarrow": T(
                     "What happened at Saltmarrow?",
                     "The Bruisers came in at dawn off the boats, with a list. There were two cultists hiding in Saltmarrow, it's "
                     "true, the trolls say so. There were also eleven fishermen mending nets, and the Bruisers didn't stop to ask "
                     "who was who. My cousin's husband was one of them."),
                 "the_beach": T(
                     "Where's Fiona now?",
                     "On the beach below the town, last night, with her copy of the catalogue, three hundred pages. She read the "
                     "Baron's report, every line, and then she walked down to the water and burned the whole thing, one page at a "
                     "time. She stood there till the last of it went out. She said it was her evidence, used without her care."),
                 "page_one": T(
                     "What's she doing now?",
                     "Starting again, at her desk, from page one, slower than before. Every unconfirmed in red, she says, in letters "
                     "a Baron can read in a hurry. She's going on every raid from now on, in front, so nobody acts on her work "
                     "without her standing there. She said being right was never the hard part."),
             }),
    ],
)

# =====================================================================================================================
# KHALID AL SUWAIDI (Hunter 39, Saltwheel). Goal: a bird. The enormous bird in the hills above the Flats has a single chick,
# and raiders want it to sell in Saltwheel; days of holding them off; the mother killed defending the nest; the chick
# alone; a season raising it the way he raised Hurra. Ending (profile): the first real flight, higher than any falcon, gone
# a long time; it comes back and lands on his arm and chooses him; he names her Hurra, free; the best three years of his
# life, said without apology. Happy. (The nest is on the Needle's Eye in Southern Thousand Needles, above the Flats.)
# =====================================================================================================================
RECRUITS["khalid_hunter"] = dict(
    level=39,
    ask=("The big bird on the Needle's Eye has a chick, one, and the Galak are after it to sell here in Saltwheel. I'd like "
         "to guard that nest, for as many days as it takes. Bring something to read, habibi, boring is the aim."),
    after=("Hurra, she's called, for the other one, because it means free, and we both are. She's far too big for the hood, "
           "so you've got the hood. These have been the best three years of my life, wallah, and I'm not going to apologise "
           "for saying so any more."),
    people=[],
    fights={
        "rq_khalid_nest": dict(
            zone="Southern Thousand Needles", sub="Needle's Eye", level=41, scales=True,
            waves=[["Galak Outrider", "Galak Outrider"],
                   ["Galak Windcatcher", "Dustmane Hyena"],
                   ["Galak Outrider", "Galak Windcatcher", "Galak Wrangler"]],
            intro=("The nest is a ring of sticks the size of a wagon wheel on a ledge of the Needle's Eye, with one grey chick in "
                   "it and an enormous bird standing over it. On the third night the Galak come up the needle with nets and "
                   "ropes. Khalid strings his bow without hurrying and says, very quietly, that they're early."),
            between=["The mother bird comes off the ledge in a stoop that shakes the rock, and a Galak and his net go over the "
                     "edge together.",
                     "The last raiders get a rope over the nest. The mother bird goes for them, and a spear finds her, and Khalid "
                     "says something in Arabic that you don't need translated."],
            won=("The Galak are gone, and the great bird is lying on the ledge beside her nest, dead, with a spear in her. The "
                 "grey chick is screaming. Khalid kneels by the mother a long while with his hand on her feathers, and then he "
                 "takes off his jacket, wraps the chick in it, and holds it against his chest."),
            where="the nest on the Needle's Eye"),
    },
    quests=[
        dict(id="rq_khalid_nest", title="Boring Is the Aim", giver="sw_hive_watcher", turn_in="sw_hive_watcher",
             zone="Southern Thousand Needles",
             desc=("Khalid's family in Al Ain have kept falcons for longer than anybody wrote down, and he flew a saker falcon "
                   "called Hurra for eleven years from a fledgling. She was in the mews at home when the worlds joined, and the "
                   "hood on his belt is sized for her. For two seasons he's been working on the nest of an enormous bird on the "
                   "Needle's Eye, above the Flats, patiently and badly. Now the bird has one chick, and the Galak centaurs are "
                   "after it to sell in Saltwheel. Guard the nest with him, for as many nights as it takes."),
             objectives=[{"type": "fight", "target": "rq_khalid_nest", "count": 1,
                          "label": "Guard the nest on the Needle's Eye with Khalid"}],
             accept=("He's going up there to sit by a nest? That's good, because I've had three goblins ask me what a chick like that's worth, "
                     "and I didn't like any of their faces."),
             done=("The mother's dead, then, and the chick's alive, inside his jacket, and he won't put it down. He's taking it "
                   "to his room above the inn. I asked him what it eats and he said everything, often, and screaming. He looked "
                   "like a man who's been given the thing he wanted and paid the wrong price for it."),
             line=("Sit, be still, and watch the ledge. If you get bored, that's good. It means it's working."),
             topics={}),
        dict(id="rq_khalid_season", title="A Season", giver="sw_hive_watcher", turn_in="sw_hive_watcher",
             zone="Saltwheel",
             desc=("Khalid took in the chick from the Needle's Eye after the Galak killed its mother, and he's raised it all season "
                   "in his room above the inn, the way his grandfather taught him to raise Hurra, patiently, by hand. It's not a "
                   "chick any more. Saltwheel's goblins have stopped laughing at him and started asking him how it's going. Watcher "
                   "Brak Kesh has been watching it all from his post. Ask him how the season's been."),
             objectives=[{"type": "dialogue", "topics": ["the_season", "the_bird", "the_first_flight"]}],
             accept=("Come and see what he's done with that chick. You won't believe it's the same animal."),
             done=("She's ready, he says, or as ready as she'll ever be. He's taking her out onto the Flats at dawn for her first "
                   "real flight, free, no line on her. If she comes back, she's his. If she doesn't, she's free, and he says he'll "
                   "be glad of that too, and I don't believe him. Go out with him, will you?"),
             line=("Ask him, please, if you want to know how she is. I'd only boast, and that's bad luck with a bird."),
             topics={
                 "the_season": T(
                     "How has the season gone?",
                     "He's up at four every morning, feeding her, talking to her, carrying her round the town on his arm on a glove "
                     "he made himself. She's bitten him eleven times that I've counted. He thanks her every time, and he means it. "
                     "The goblins have stopped laughing and started placing bets."),
                 "the_bird": T(
                     "What's the bird like now?",
                     "Big, bigger than any falcon you've ever seen, with a wingspan you could lie down in and a look on her like "
                     "she owns the place. She's grey still, going gold at the edges. She won't let anybody else near her. She lets "
                     "him do anything, and he never asks her for more than she wants to give."),
                 "the_first_flight": T(
                     "When will she fly?",
                     "Tomorrow, at dawn, out on the Flats, where there's nothing to stop her going as high and as far as she likes. "
                     "No line, no jesses, nothing. He says a bird has to choose to come back or it isn't a bird. I've seen him look "
                     "at the sky all week like a man waiting for a letter."),
             }),
        dict(id="rq_khalid_flight", title="She Chooses", giver="sw_hive_watcher", turn_in="sw_hive_watcher",
             zone="The Shimmering Flats",
             desc=("At dawn Khalid takes his bird out onto the Shimmering Flats for her first real flight, with no line and no "
                   "jesses, nothing to bring her back but her own choice. He says a bird has to choose to come back or it isn't a "
                   "bird. He's been looking at the sky all week. Walk out onto the Shore with him and stand there while he puts his "
                   "glove up. Tell Watcher Kesh how it goes."),
             objectives=[{"type": "explore", "target": "The Shimmering Flats", "sub": "The Shore", "radius": 6,
                          "count": 1, "label": "Stand with Khalid on the Flats for the first flight"}],
             accept=("Go on out with him. I'll watch from up here. I've got a feeling about it, and I don't usually."),
             done=("I saw her from up here, gone so high she was a speck, and then gone altogether, and he just stood there with "
                   "his arm up for the longest time. Then she came down out of the sun like a stone and landed on his glove, soft "
                   "as you like, and chose him. He named her Hurra, he says, for the other one. Then he came back up here and "
                   "bought the whole bar a drink, which I've never seen him do."),
             line=("Stand still, please, and don't call her. She has to decide, inshallah, and it has to be hers."),
             topics={}),
    ],
)

# =====================================================================================================================
# DELROY BECKFORD (Witch Doctor 40, Booty Bay). Goal: to find his family. The one maybe: a Jamaican called Beckford
# crewing a ship out of Ratchet; the ship taken by the Bloodsail and its crew pressed; tracked and boarded; Andre in the
# hold. Ending (profile): Andre lifts him off the deck; Shanice and Kezia alive in a Jamaican camp near Ratchet; Kezia, eight,
# looks a long moment, says "Grandy" and runs at him; an oven in Ratchet and Kezia his apprentice, mostly for the eating.
# Happy. (The pressed crew are held in the Raider's Hold; the family are placed in Ratchet.)
# =====================================================================================================================
RECRUITS["delroy_witchdoctor"] = dict(
    level=40,
    ask=("Three years mi ask every ship the same three names, and three years mi get one maybe. A Beckford crewing out of "
         "Ratchet, a sailor said, two years back. Mi want to go and look, properly this time, and mi want yuh with me."),
    after=("Kezia say mi bread is too hard, and mi tell her that's why it called hard dough, and she laugh at me like her "
           "grandmother used to. The oven in Ratchet is lit every night now, and she's up at four with me, eating the profits. "
           "Wah gwaan, drink this, and don't ask what's in it."),
    people=[
        ("rq_andre_beckford", "Andre Beckford", "Ratchet", 60, 50, "human", "male", 19,
         "Two years in a Bloodsail hold and now my feet won't stop moving. Ask me anything, just don't ask me to sit still."),
        ("rq_shanice_beckford", "Shanice Beckford", "Ratchet", 62, 52, "human", "female", 10,
         "Nurse, if you need one, and a good one, and I've a girl here who'll tell you about her grandfather whether you "
         "ask or not."),
        ("rq_errol_lindo", "Pastor Errol Lindo", "Ratchet", 64, 48, "human", "male", 15,
         "Sunday service on the pier, rain or shine, and we sing loud enough to wake the goblins. Come, all are welcome."),
    ],
    fights={},
    quests=[
        dict(id="rq_delroy_one_maybe", title="One Maybe", giver="bootybay_dockmaster", turn_in="rt_tf_az_sailor",
             zone="Ratchet",
             desc=("Delroy baked bread on the night shift on Spanish Town Road in Kingston for thirty one years, in at eleven and "
                   "out at seven, and fed a city its breakfast. He was pulling the first loaves when the worlds joined, which he "
                   "says is the only reason he wasn't asleep. Every ship that ties up at Booty Bay gets asked the same three names, "
                   "Andre, Shanice and Kezia Beckford, and in three years it's produced one maybe. A sailor said a Jamaican called "
                   "Beckford was crewing on a ship out of Ratchet. Bosun Maggie Hart knows every crew in Ratchet harbour, so ask "
                   "her."),
             objectives=[{"type": "dialogue", "topics": ["beckford", "the_ship", "the_bloodsail"]}],
             accept=("The old baker's leaving the gallery? First time in three years. Go on with him, Ratchet's a short sail."),
             done=("So that's where he is, if he's anywhere, in the hold of a Bloodsail raider with half my old mates. They keep "
                   "the pressed crews down in the Raider's Hold, off the Crossing, and they work them till they drop. Your friend "
                   "went grey when I said Bloodsail, and then he went very calm, the way a man does when he's decided. Get them "
                   "out, will you, all of them? I'll pay what I've got."),
             line=("Yuh ask her, please. Mi hands are shaking too much to hold mi hat, and mi don't want her to see."),
             topics={
                 "beckford": T(
                     "Did a Beckford crew out of Ratchet?",
                     "Andre Beckford, aye, a big quiet Jamaican, best rope man I ever sailed with. He signed on to the Calabash "
                     "Queen two years back, running cloth to the Crossing. Always asking about a camp of his own people somewhere "
                     "on the coast, and he found it, I think. Then he went out on the Queen one last time for the money."),
                 "the_ship": T(
                     "What happened to the Calabash Queen?",
                     "She never came back. Six weeks later a goblin trader swore he saw her off the Crossing, with a red sail on her "
                     "and a Bloodsail flag. They took her whole, crew and all. That's what they do with a good crew, they don't "
                     "kill them, they press them, and they work them in chains."),
                 "the_bloodsail": T(
                     "Where would the crew be?",
                     "In the Raider's Hold, off the Crossing, where the Bloodsail keep the men they've pressed till they need them "
                     "on a deck. First Mate Oskar Vane runs it, a cold piece of work who keeps the keys on his belt. Get past him "
                     "and you've got the keys. Then you've got a crew."),
             }),
        dict(id="rq_delroy_hold", title="The Raider's Hold", giver="rt_tf_az_sailor", turn_in="rq_andre_beckford",
             zone="The Crossing",
             desc=("The Calabash Queen was taken by the Bloodsail off the Crossing two years ago, whole, crew and all, and the "
                   "pressed crews are kept in the Raider's Hold. First Mate Oskar Vane runs the hold and keeps the keys on his "
                   "belt. Delroy has gone very calm, the way he does at four in the morning when the oven's right. Get into the "
                   "hold with him, take the keys off Vane, and open every lock. Bring the crew home to Ratchet."),
             objectives=[{"type": "kill", "target": "First Mate Oskar Vane", "count": 1, "zone": "the_raiders_hold",
                          "label": "Take the keys from First Mate Oskar Vane"}],
             accept=("Every lock, mind, not just the one with his boy behind it. Half those men drank in my bar."),
             done=("You got us out, all of us, and you got me back to Ratchet. He came down into that hold with his lamp and said "
                   "my name, Andre, like it was four in the morning and I was late for school. I picked him up off the deck. I "
                   "didn't mean to, I just did. There's something I've got to tell him, and it's good, and I can't get it out."),
             line=("Mi soon come, son, mi soon come. Keep the pirates off me, and mi find the right door."),
             topics={}),
        dict(id="rq_delroy_grandy", title="Grandy", giver="rq_andre_beckford", turn_in="rq_shanice_beckford",
             zone="Ratchet",
             desc=("Delroy got his son Andre out of the Raider's Hold, and Andre lifted him clean off the deck. Then, on the sail "
                   "back, Andre told him the rest: Shanice and her little girl Kezia are alive, in a camp of Jamaicans on the "
                   "coast near Ratchet, and Andre had been trying to get back to them for two years. They've come into Ratchet "
                   "to meet the boat. Kezia was five when Delroy last saw her, and she's eight now. Shanice is waiting on the pier."),
             objectives=[{"type": "dialogue", "topics": ["the_camp", "kezia", "the_oven"]}],
             accept=("Go and stand by her, please. I've done my crying for today, and I need to look at my father a bit longer."),
             done=("Daddy's building an oven here in Ratchet, he says, near the camp, and he's taken Kezia on as his apprentice, "
                   "though she's mostly interested in the eating. He's going to keep his nights and she's going to keep falling "
                   "asleep on the flour sacks. I thought he'd be older, somehow. He's exactly the same, God help us."),
             line=("Mi can't see her yet, the pier's too crowded. Which one, which one is she?"),
             topics={
                 "the_camp": T(
                     "Where have you been all this time?",
                     "In a camp of Jamaicans up the coast from Ratchet, two hundred of us, fishing and mending nets and arguing about "
                     "cricket. Andre found us two years ago and then went back out on the Queen for one more run, for the money, "
                     "and never came home. I thought we'd lost him too. Now I've got both of them back in one morning."),
                 "kezia": T(
                     "How did Kezia take it?",
                     "She looked at him for a long moment, with her thumb in her mouth like she used to, and I thought she didn't "
                     "know him. She was five, after all, and it's been three years. Then she said Grandy, just like that, and ran "
                     "at him so hard he sat down on the pier. She hasn't let go of him since."),
                 "the_oven": T(
                     "What's he going to do now?",
                     "He's building an oven here in Ratchet, near the camp, stone by stone, and he says it'll be lit by Sunday. "
                     "He's taken Kezia as his apprentice, and she's taking it very seriously, mostly the tasting. He says he never "
                     "wants to be more than a sail away from any of us again. I believe him."),
             }),
    ],
)

# =====================================================================================================================
# KARIM HADDAD (Felsworn 40, the Undercrust). Goal: to finish surveying the hubs. He's worked out roughly where the hub that
# took people from Amman came down, in dangerous empty country; almost nobody could have survived it; a small survivors'
# camp nearby with a list; read for completeness. Ending (profile): Sami among the dead; Sami had moved back to Amman the
# year before and Karim never knew, because they'd stopped calling; the plumb bob doesn't swing; "it turns out I did have
# somebody to grieve"; the hub surveyed with great care and marked with his brother's name. Sad. (The Amman hub site is
# past the Bonefields of Northern Tanaris; the camp's on the Caravan Road.)
# =====================================================================================================================
RECRUITS["karim_felsworn"] = dict(
    level=40,
    ask=("I've worked out roughly where the hub that took people from Amman came down. It's past the Bonefields in northern "
         "Tanaris, which is empty, dangerous country, and I need to survey it properly. Come with me. Ask the question about my "
         "eyes on the way, if you like, it'll pass the time."),
    after=("His name was Sami Haddad. It's on the map now, in my best hand, beside the hub, where anybody who reads it will see. It turns "
           "out I did have somebody to grieve, and I'm not going to pretend that was easy. Keep the plumb bob, please. I know "
           "where I stand."),
    people=[
        ("rq_salwa_nimri", "Salwa Nimri", "Northern Tanaris", "The Caravan Road", None,
         "human", "female", 13,
         "There are forty one of us, and I keep the list of all of us, and of the others. Water's in the jar by the door."),
    ],
    fights={
        "rq_karim_bonefields": dict(
            zone="Northern Tanaris", sub="The Bonefields", level=42, scales=True,
            waves=[["Bonefield Hyena", "Bonefield Hyena"],
                   ["Sunbleached Basilisk", "Carrion Vulture of Tanaris"],
                   ["Bonefield Hyena", "Dunecrest Raptor", "Bonefield Hyena"]],
            intro=("Out in the Bonefields Karim stops, lets his plumb bob hang from his fingers, and watches it swing. He says "
                   "something ahead is wrong, quite calmly, and the hyenas come out of the bones a moment later."),
            between=["Karim stands in front, with the green light coming off him, and the hyenas go for him and not for you, "
                     "which seems to be the point.",
                     "A basilisk comes out of the glare. Karim measures its distance by eye, says forty metres, and he's "
                     "right."],
            won=("The Bonefields are quiet again. Karim walks on without a word and stops at the edge of a great glassy scar in "
                 "the sand, a kilometre across, where the ground melted when the worlds joined. He sets up his tripod at the edge "
                 "and starts to measure, very carefully, the way he would anywhere."),
            where="the hub scar beyond the Bonefields"),
    },
    quests=[
        dict(id="rq_karim_map", title="The Map Nobody Competent Drew", giver="sw_tally_clerk", turn_in="sw_tally_clerk",
             zone="Saltwheel",
             desc=("Karim lives in the Undercrust, beneath the Shimmering Flats, with his survey notes, and he comes up to "
                   "Saltwheel to buy coffee and argue with Tally-Clerk Winnow about decimal places. For four years he's been "
                   "making a map of where the transit hubs came down and which places on Earth they took people from, because "
                   "the hubs make no sense and nobody competent has looked. He says it's a job for twenty years. Now he's worked "
                   "out roughly where the Amman hub landed. Winnow has seen the map, which almost nobody has, so ask her."),
             objectives=[{"type": "dialogue", "topics": ["the_map", "the_eyes", "the_brother"]}],
             accept=("You want to know about the green fella's map? Sit down, it's a long one, and he'd want me to get it right."),
             done=("Past the Bonefields, then, in northern Tanaris, where nobody goes for fun. He's packed his tripod and enough "
                   "coffee for a month and not nearly enough water, so take some. He asked me to keep a copy of the map, in case. "
                   "He's never asked me that before, and I didn't like it."),
             line=("Ask her about the map, if you like. Or ask about the eyes, everybody does, and she'll tell it better."),
             topics={
                 "the_map": T(
                     "What's on Karim's map?",
                     "Every hub he can find, where it came down, how big the scar is, and which city it took, as near as anyone can "
                     "tell. Lines between them, measured properly, which nobody's ever bothered to do. He says there's a pattern "
                     "and he doesn't know what it means yet. He's very calm about not knowing, which is more than I'd be."),
                 "the_eyes": T(
                     "What happened to his eyes?",
                     "The fel, he took it on purpose, after thinking it over, because it was the fastest way to be useful in a "
                     "fight. That's what turned them green. He'll tell you all about it if you ask him straight. What he can't stand "
                     "is people looking and not asking."),
                 "the_brother": T(
                     "Does Karim have family?",
                     "A brother, Sami, who went to Canada years before any of this, and they'd stopped calling, slowly, the way it "
                     "goes. He told me that the way he tells you a measurement. He says having nobody to grieve made all this easy. "
                     "I've never been sure he believes it."),
             }),
        dict(id="rq_karim_survey", title="A True Line", giver="sw_tally_clerk", turn_in="rq_salwa_nimri",
             zone="Northern Tanaris",
             desc=("Karim surveyed the empty desert east of Amman for fifteen years, alone and content, with a tripod and a brass "
                   "plumb bob. He took the fel deliberately, after consideration, and he says having nobody to grieve made all of "
                   "this easy. His brother Sami moved to Canada years ago, and they slowly stopped calling. Now he's making a true "
                   "map of where the hubs came down, and he's worked out where the one that took people from Amman landed, past "
                   "the Bonefields in northern Tanaris. Go with him and help him survey it, and find whoever lives nearby."),
             objectives=[{"type": "fight", "target": "rq_karim_bonefields", "count": 1,
                          "label": "Get Karim across the Bonefields to the hub site"}],
             accept=("Karim's off on another survey? Take water, a lot of it. He never takes enough, and he never admits it."),
             done=("You've come from the scar, the two of you, I can see it on your boots. Not many come out that way. There are "
                   "forty one of us here, all from Amman or near it, and we're all that walked away from that place. I keep the "
                   "list, the living and the dead. Your friend asked to read it, for completeness, he said."),
             line=("Walk behind me, please, and say when the plumb bob swings, if I miss it. I won't, but I'd like a second "
                   "opinion."),
             topics={}),
        dict(id="rq_karim_list", title="For Completeness", giver="rq_salwa_nimri", turn_in="rq_salwa_nimri",
             zone="Northern Tanaris",
             desc=("The hub that took people from Amman came down in the scar past the Bonefields, and almost nobody survived the "
                   "landing. Forty one people walked away, and they live in a camp on the Caravan Road, and Salwa Nimri keeps their "
                   "list, the living and the dead. Karim asked to read it, for completeness, he said. He's been standing with it "
                   "for a long time, and he hasn't moved. Ask Salwa what's on it."),
             objectives=[{"type": "dialogue", "topics": ["the_list", "sami", "the_plumb_bob"]}],
             accept=("He's still standing there, look. Come and sit with me, and I'll tell you what he's reading."),
             done=("He gave me back the list very politely and asked if he could copy one line. Then he went out to the scar and "
                   "finished his survey, every measurement, three times over, with great care. He's marked it on his map with his "
                   "brother's name. He told me, very flatly, that it turns out he did have somebody to grieve. Then he didn't say "
                   "anything else, and I didn't ask him to."),
             line=("Give me a minute, please. I'm reading it twice. I always do, for completeness."),
             topics={
                 "the_list": T(
                     "What's on your list?",
                     "Every name we know from that hub, the forty one of us who lived and the ones who didn't, which is most of a city "
                     "neighbourhood. We found papers, bags, phones, anything with a name on it, and we wrote them all down. It's "
                     "eleven pages. It took us a year, and I still add to it."),
                 "sami": T(
                     "Is there a name Karim knows?",
                     "Near the bottom of the eighth page, among the dead, Sami Haddad. We found his papers, and a work badge from an "
                     "engineering firm in Amman. He was home, it seems, back from Canada a year. Your friend said he didn't know. He "
                     "said they'd stopped calling."),
                 "the_plumb_bob": T(
                     "What's Karim doing now?",
                     "Standing in the doorway with the list in one hand and that brass weight of his in the other, on its cord. It's "
                     "not swinging, not at all, it's hanging dead straight. I don't know what that means for him. I think it means "
                     "he knows exactly where he is."),
             }),
    ],
)

# =====================================================================================================================
# OSVALDO BELTRAN (Warlock 40, the Bloodsail Raider). Goal: he won't say; it's Ruben, and the music. In a Booty Bay tavern
# somebody's playing piano the way only one person plays it; the pianist is held there, forced to play for the Bloodsail
# captain who owns the place, the man Osvaldo burned ships for; breaking the man's hold; it's Ruben. Ending (profile):
# "You're late, and you're flat"; Osvaldo laughs; their mother died the first winter in a camp with Ruben holding her
# hand, asking after Osvaldo at the end; a battered goblin trumpet, the old mouthpiece, and they play and nobody talks
# through it. Happy. (The captain is Orlee Vantch; the tavern is a back room on the East Quay he owns through a front.)
# =====================================================================================================================
RECRUITS["osvaldo_warlock"] = dict(
    level=40,
    ask=("There's a piano in a back room on the East Quay, asere. Somebody's playing it, and there's one man alive who plays "
         "the left hand like that. I want to go and listen. Come, and don't talk."),
    after=("Ruben says I'm flat, and he's right, the goblin trumpet's flat and so am I after three years. We play every "
           "night now, and nobody in Booty Bay talks through it, because I look at them. My mother asked after me at the end, "
           "he says. That's enough, it's more than I'd earned."),
    people=[
        ("rq_ruben_beltran", "Ruben Beltran", "Booty Bay", "The East Quay", None,
         "human", "male", 22,
         "I play what I'm paid to play, and I play it better than they deserve. Request something, and I'll pretend I didn't hear."),
        ("rq_tereza_lisboa", "Tereza Lisboa", "Booty Bay", "The Inn Deck", None,
         "human", "female", 9,
         "Fado on Thursdays, if the goblins keep quiet, which they never do. The rest of the week I wash glasses and listen."),
        ("rq_marlon_whyte", "Marlon Whyte", "Booty Bay", "The East Quay", None,
         "human", "male", 18,
         "Rope, line and cable, laid by hand, and it won't part on you in a blow. Ask any captain on this quay."),
    ],
    fights={
        "rq_osvaldo_vantch": dict(
            zone="Southern Stranglethorn", sub="Bloodsail Shallows", level=42, scales=True,
            waves=[["Bloodsail Swab", "Bloodsail Cannoneer"],
                   ["Bloodsail Bosun", "Bloodsail Cutthroat"],
                   ["Captain Orlee Vantch", "Bloodsail Swab"]],
            intro=("Captain Orlee Vantch keeps his ship anchored in the Bloodsail Shallows, and the bond that owns the pianist is "
                   "in his cabin. He knows Osvaldo on sight, his old hired fire, and he laughs and asks if he's come back for "
                   "work. Osvaldo doesn't answer. He just lifts his hand, and the fire comes."),
            between=["Osvaldo burns the deck out from under the swabs without a word, flat faced, the way he used to burn ships "
                     "for the man in front of him.",
                     "The bosun comes at you with a hook. Osvaldo swears, very flatly, and the bosun goes over the side on "
                     "fire."],
            won=("Vantch is down, and his cabin's open, and the bond's on his desk, signed by a man named Ruben Beltran for a debt "
                 "he couldn't pay. Osvaldo reads the name twice, and then he burns the paper in his hand until there's nothing "
                 "left of it but ash on his fingers."),
            where="Captain Vantch's ship in the Bloodsail Shallows"),
    },
    quests=[
        dict(id="rq_osvaldo_piano", title="The Left Hand", giver="bb_tf_inn_bard", turn_in="bb_tf_inn_bard",
             zone="Booty Bay",
             desc=("Osvaldo played trumpet in a Havana hotel band for sixteen years, six nights a week, beside his older brother "
                   "Ruben on piano, who was better and knew it. He landed on a Stranglethorn beach with his mouthpiece in his "
                   "fist, stopped playing, and burned ships for the Bloodsail because nothing mattered. Now somebody in a back room "
                   "on the East Quay is playing piano with a left hand he swears only one man alive has. He went very still when "
                   "he heard it. Shanty Meg sings at the inn and knows every musician in Booty Bay, so ask her."),
             objectives=[{"type": "dialogue", "topics": ["the_pianist", "the_back_room", "the_bond"]}],
             accept=("You're asking about the piano man on the Quay? Pull up a stool, love. It's a sad one, and I've sung sadder."),
             done=("So that's the long and short of it. Vantch holds his bond, and Vantch holds his hands, and as long as that "
                   "paper's in Vantch's cabin the poor man plays for nothing. Your quiet friend asked me only one thing, which was "
                   "where Vantch anchors. I told him the Shallows. Then he walked out without paying for his drink, which I'll "
                   "forgive if you bring that piano man back to me."),
             line=("Ask her, asere. If I ask, I'll say something I mean, and that's bad for business."),
             topics={
                 "the_pianist": T(
                     "Who's playing the piano on the Quay?",
                     "A newcomer, older, grey, with hands like spiders, from an island somewhere warm, he says. He plays all night "
                     "in the back room behind Vantch's chandlery, the one the Bloodsail drink in. I've never heard playing like it, "
                     "not even in Gadgetzan before it fell. He never says his name, and they never ask it."),
                 "the_back_room": T(
                     "Whose back room is it?",
                     "Captain Orlee Vantch owns it, through a goblin front, so the Baron can pretend he doesn't know. It's where the "
                     "Bloodsail come ashore to drink and sell what they've taken. Vantch is the man who hires fire to burn other "
                     "folk's ships. Your friend's face did something when I said his name."),
                 "the_bond": T(
                     "Why doesn't the pianist leave?",
                     "He signed a bond, two years back, for passage off some burning beach and a debt for food he couldn't pay. "
                     "Vantch owns the paper, and he keeps it in his cabin on his ship, and as long as he's got it the man plays for "
                     "nothing. Try to leave, and Vantch's boys break his fingers, and he knows it. So he plays."),
             }),
        dict(id="rq_osvaldo_vantch", title="Hired Fire", giver="bb_tf_inn_bard", turn_in="rq_ruben_beltran",
             zone="Southern Stranglethorn",
             desc=("Captain Orlee Vantch holds the pianist's bond, in his cabin on his ship in the Bloodsail Shallows, and as long "
                   "as he has it the man plays for nothing. Vantch is the man Osvaldo used to burn ships for, before he came "
                   "ashore. Osvaldo hasn't said why he cares, and he isn't going to. Go out to the Shallows with him, break "
                   "Vantch's hold, and burn the bond. Then go and tell the pianist on the East Quay he's free."),
             objectives=[{"type": "fight", "target": "rq_osvaldo_vantch", "count": 1,
                          "label": "Break Captain Vantch's hold with Osvaldo"}],
             accept=("Bring him back to me, love, and I'll sing for nothing for a week, God help us."),
             done=("Free, you say, the paper's ash? Then let me look at the man who did it, properly. You're late, Osvaldo, and "
                   "you're flat, I heard you humming on the jetty. Come here, little brother. No, don't you dare cry in front of "
                   "the pirates, Mama would be furious."),
             line=("Don't talk, stand back, and keep the bosun off me. This one's mine to burn."),
             topics={}),
        dict(id="rq_osvaldo_flat", title="Nobody Talks Through It", giver="rq_ruben_beltran",
             turn_in="bb_tf_inn_bard", zone="Booty Bay",
             desc=("The pianist on the East Quay is Ruben Beltran, Osvaldo's brother, and the first thing he said to Osvaldo was "
                   "that he was late, and flat. Osvaldo laughed, which nobody has ever heard him do. Then the brothers sat down "
                   "on the quay together and talked for a long time, about their mother, Caridad, who was ninety one, and about "
                   "Havana. Tonight Ruben's playing at the inn, for the first time as a free man. Shanty Meg will tell you how it "
                   "went."),
             objectives=[{"type": "dialogue", "topics": ["caridad", "the_trumpet", "the_night"]}],
             accept=("Go up to the inn tonight, will you? He'll want you there, though he'd die before he asked you."),
             done=("Two brothers, a piano and a dented goblin trumpet, and not one soul in my inn said a word for an hour and a "
                   "half. That's never happened in Booty Bay, not once. Then the quiet one put the trumpet down and laughed again, "
                   "twice in one day, and his brother told him not to make a habit of it. I've hired them for every night of the "
                   "week, and I'm paying properly."),
             line=("He says I'm flat. He's right, carajo. Go up and listen, I won't play if you're not in the room."),
             topics={
                 "caridad": T(
                     "What happened to their mother?",
                     "Ruben told me while he tuned up. She came through with him, the two of them landed together, and she died the "
                     "first winter, in a camp on the coast, peaceful, with Ruben holding her hand. She was ninety one, he said, so "
                     "they both knew. She asked after Osvaldo at the very end, by name, more than once."),
                 "the_trumpet": T(
                     "Where did Osvaldo get a trumpet?",
                     "Ruben found it this afternoon in a goblin junk shop on the Quay, battered and dented and green round the "
                     "valves. He paid for it with his first wages as a free man. Osvaldo took that old mouthpiece from round his "
                     "neck and fitted it on, and it fit. He didn't say anything, he just held it for a long time."),
                 "the_night": T(
                     "How was the playing?",
                     "Like nothing I've heard on this world, love, the two of them going back and forth like they'd never stopped. "
                     "The pirates put their mugs down. The goblins stopped counting. Nobody in the whole inn talked through any of "
                     "it, not once, and when they finished there was a quiet before anybody clapped."),
             }),
    ],
)

# =====================================================================================================================
# BASHIR KHALIDI (Witch Hunter 41, the Drowned Shrine). Goal: to search the last places on his list. The last three, the
# hardest, through corrupted country; no sign at each; the last, a camp of engineers building a bridge, whose foreman has
# never heard of her. Ending (profile): no answer; he says the sentence out loud, that he was pleased she chose
# engineering, and proud; a season as a mason on the bridge; a new list, every bridge being built anywhere, because if
# she's alive she's building one; "the list is long, and he's glad". Still unknown.
# =====================================================================================================================
RECRUITS["bashir_witchhunter"] = dict(
    level=41,
    ask=("Three places are left on my list, and they're the hardest, through corrupted country, one after another. I'll "
         "report everything I find, including nothing. Yalla, if you'll come."),
    after=("She'd be good at it, and I've said it now, out loud. The bridge is half built and the stone's good. The new list "
           "has every bridge anyone is building, anywhere, and it's very long, and I'm glad it's long. When I find her, I'll "
           "already have practised the sentence."),
    people=[
        ("rq_aleksander_zielak", "Foreman Aleksander Zielak", "Southern Stranglethorn", "The Cape Road", None,
         "human", "male", 11,
         "Mind the ropes, mind the stone, and mind the river, it's deeper than it looks. We're building a bridge here, for "
         "once, instead of burning one."),
    ],
    fights={
        "rq_bashir_rotvine": dict(
            zone="Northern Stranglethorn", sub="Rotvine Fen", level=43, scales=True,
            waves=[["Fenrot Creeper", "Sourwater Ooze"],
                   ["Bloatspawn Toad", "Zul'Marosh Vinespeaker"],
                   ["Fenrot Creeper", "Sourwater Ooze", "Fenrot Creeper"]],
            intro=("The second place on the list is a hut in the middle of Rotvine Fen, where a trader said a young newcomer woman "
                   "had lived alone for a season, two years ago. Bashir snaps his chalk line across the path before he goes in. "
                   "The fen doesn't want him to."),
            between=["Bashir hunts the rot along the grain, slowly and correctly, the way he'd take apart an old wall, and he "
                     "won't be hurried by any of it.",
                     "A vinespeaker calls the fen up around him. Bashir says this isn't how it's done, quite calmly, and "
                     "undoes it."],
            won=("The hut is empty, and has been for a long time. There's a cot, a cold stove, and nothing with a name on it. "
                 "Bashir searches it twice, correctly, and reports that there's no sign of her. Then he crosses the second place "
                 "off the list."),
            where="the hut in Rotvine Fen"),
    },
    quests=[
        dict(id="rq_bashir_shrine", title="The First of Three", giver="rq_morag_tullis", turn_in="rq_morag_tullis",
             zone="Southern Stranglethorn",
             desc=("Bashir was a stonemason in Nablus for twenty two years, and he raised his daughter Rana alone after her mother "
                   "died. The week before the worlds joined, Rana told him she'd chosen engineering, and he was pleased and proud, "
                   "and he hadn't said so yet. He walked to four hubs on foot looking for her and found nothing, and now he keeps "
                   "a list of the places he hasn't searched. Three are left. The first is the Drowned Shrine, where Tide-Priestess "
                   "Myzrai is said to keep the newcomers her cult takes. Go in with him, and report to Morag Tullis, who files his "
                   "reports alongside Fiona Strachan's."),
             objectives=[{"type": "kill", "target": "Tide-Priestess Myzrai", "count": 1, "zone": "the_drowned_shrine",
                          "label": "Search the Drowned Shrine with Bashir"}],
             accept=("Mister Khalidi's going in himself? He brings me his reports every month, very neat, and every one says the "
                     "same thing. I hope this one's different."),
             done=("His report, then, as neat as ever. The priestess is dead, the cells under the shrine are empty, and there's "
                   "no sign of his daughter. That's the first of three, he says, and he's crossed it off. The next is a hut in "
                   "Rotvine Fen, in the north, and he's already asked me for the road. I didn't have the heart to ask him how "
                   "he was."),
             line=("I'll snap the line here, and then we go in. Report what you see, everything, even nothing."),
             topics={}),
        dict(id="rq_bashir_rotvine", title="The Second of Three", giver="rq_morag_tullis",
             turn_in="rq_aleksander_zielak", zone="Northern Stranglethorn",
             desc=("The second place on Bashir's list is a hut in the middle of Rotvine Fen, in Northern Stranglethorn, where a "
                   "trader said a young newcomer woman had lived alone for a season two years ago. The fen is rotten, and what "
                   "lives in it doesn't want visitors. The third and last place is an engineers' camp on the Cape Road, where a "
                   "crew of newcomers and goblins are building a bridge. Search the hut with him. Then take him south to the bridge, whatever you find."),
             objectives=[{"type": "fight", "target": "rq_bashir_rotvine", "count": 1,
                          "label": "Search the hut in Rotvine Fen with Bashir"}],
             accept=("The hut's in the worst of the fen. I've written down the road twice for him. He read it once and handed "
                     "it back."),
             done=("You're asking after Rana Khalidi? I'm sorry, friend, I've never heard the name, and I'd remember it. We've had engineers through "
                   "here from half of Earth, Polish, Chinese, Brazilian, never a Palestinian girl from Birzeit. Your friend asked "
                   "me twice, very correctly, then he thanked me. Then he went and stood at the end of the bridge, where it stops "
                   "over the water, and he hasn't moved."),
             line=("This is the second. I'll report it whatever it is. Walk behind me, please, the fen doesn't forgive."),
             topics={}),
        dict(id="rq_bashir_bridge", title="The Sentence", giver="rq_aleksander_zielak",
             turn_in="rq_aleksander_zielak", zone="Southern Stranglethorn",
             desc=("The third place on Bashir's list was Foreman Zielak's bridge camp on the Cape Road, and nobody there has ever "
                   "heard of Rana Khalidi. That's the end of the list. Bashir is standing at the end of the unfinished bridge, "
                   "where it stops over the river, with his chalk line in his hand. He's been there for an hour. Go and stand with "
                   "him, and then talk to Zielak."),
             objectives=[{"type": "dialogue", "topics": ["the_end", "the_sentence", "the_mason"]}],
             accept=("Go out to him, please. He looks like a man who's got something to say and nobody to say it to."),
             done=("He's on my crew now, for the season, and I've never seen stone laid like it. Every block cut along the grain, "
                   "every one true, and he won't be hurried. He told me he's starting a new list, every bridge being built "
                   "anywhere on this world, because if she's alive, she's building one. I'll send word of every bridge I hear "
                   "of. I told him so, and he thanked me like I'd given him something."),
             line=("Stand here a minute, please. I want to say something to somebody, and you're here, and you'll do."),
             topics={
                 "the_end": T(
                     "Is this the end of his list?",
                     "The last place, he says, of all the places he's carried in his head for three years. He went through my "
                     "whole crew and my whole camp with me, name by name, and nothing turned up. He told me, very plainly, that there are no places left to search. Then he walked out to the end of the bridge."),
                 "the_sentence": T(
                     "What did Bashir say at the bridge?",
                     "I heard it from the bank. He told you that his daughter chose engineering, a week before all this, and that he "
                     "was pleased, and proud, and that she'd be good at it. He said he never told her. He said it twice, out loud, "
                     "slowly, like he was cutting it into a stone."),
                 "the_mason": T(
                     "What's he going to do now?",
                     "He asked me if we needed a mason. We do, God knows, my stonework's held together by prayer and goblin glue. He "
                     "starts tomorrow, for the season, until the bridge is done. After that he says he's got a new list to start, "
                     "and that it's a long one."),
             }),
    ],
)

# =====================================================================================================================
# PIETER MALAN (Guardian 42, Northern Tanaris). Goal: to have his rules adopted. The Cartel digs a deep new pit fast, no
# shoring, no harnesses, and he warns them; it collapses during a shift with workers inside; through the collapsing
# workings to get them out; nine out, the tenth trapped too deep. Ending (profile): Fizzik, the young goblin who brought
# him tea, dies; Pieter stays till morning; the rules on the desk a fifth time, and the foreman signs; "they listen after
# the tenth"; Fizzik's name at the top, read by every new worker. Sad. (The new pit is in the Gadgetzan Ruins.)
# =====================================================================================================================
RECRUITS["pieter_guardian"] = dict(
    level=42,
    ask=("The Cartel's digging a new pit in the Gadgetzan ruins, deep and fast, no shoring and no harnesses. It's going to "
         "come down, ja, and I'd like you there when I tell them so. Wear something on your head, please."),
    after=("Signed, on the fifth go, with Fizzik's name at the top where they'll all read it first. That's how it goes, ja, "
           "they listen after the tenth. Every new lad who goes into a pit now reads his name before he picks up a shovel. "
           "Check your harness, would you, and humour an old man."),
    people=[
        ("rq_grabwhistle_foreman", "Foreman Kizzle Grabwhistle", "Northern Tanaris", "Gadgetzan Ruins", None,
         "goblin", "male", 5,
         "Time's money, money's time, and you're standing on both of them. Move along, pal, unless you're here to dig."),
    ],
    fights={
        "rq_pieter_collapse": dict(
            zone="Northern Tanaris", sub="Gadgetzan Ruins", level=44, scales=True,
            waves=[["Gadgetzan Scrapjaw", "Gadgetzan Scrapjaw"],
                   ["Thornback Scorpid", "Gadgetzan Scrapjaw"],
                   ["Gadgetzan Scrapjaw", "Thornback Scorpid", "Gadgetzan Scrapjaw"]],
            intro=("The pit comes down in the middle of the afternoon shift, with a sound like a ship's hull going, and a cloud "
                   "of dust over the whole ruin. There are men and goblins under it. Pieter's down the ladder before the dust has "
                   "settled, counting, and the scavengers that live in the old ruins come for the noise."),
            between=["Pieter digs with one hand and holds a beam up with his shield, shouting at you to keep two points of contact "
                     "and keep the scrapjaws off the wounded.",
                     "The collapse shifts again. Pieter gets three goblins out from under it in one go and counts them out loud, "
                     "seven, eight, nine."],
            won=("Nine out, alive, lying in the sand at the top of the pit. Pieter counts them twice. Then he goes back to the "
                 "edge and calls down into the dark for a long time, for one more name, and nobody answers."),
            where="the collapsed pit in the Gadgetzan ruins"),
    },
    quests=[
        dict(id="rq_pieter_warning", title="Four Seasons Ignored", giver="rq_grabwhistle_foreman",
             turn_in="rq_grabwhistle_foreman", zone="Northern Tanaris",
             desc=("Pieter was a port safety officer in Rotterdam for twenty eight years, the most tedious man on the dock, and "
                   "proud of it. Here he works the goblin dig sites in Northern Tanaris, where nobody wears a harness and the "
                   "Cartel says they chose the job, and he's pulled nine men out in three years. He's written a set of rules for "
                   "the dig sites and submitted them every season for four seasons, and Foreman Grabwhistle has ignored every one. "
                   "Now the Cartel is digging a deep new pit in the Gadgetzan ruins, fast, with no shoring. Hear the foreman out, "
                   "because Pieter has stopped being polite about it."),
             objectives=[{"type": "dialogue", "topics": ["the_pit", "the_rules", "fizzik"]}],
             accept=("The safety man again, with a friend? Fine, five minutes, and then I've got a pit to dig."),
             done=("Look, pal, I hear him, I do, and I've heard him four seasons running. Shoring costs, harnesses cost, and the "
                   "Cartel wants that pit down to the old vaults by the full moon. If it comes down, it comes down, and I'll "
                   "be very sorry. Now if you'll excuse me, I've got a shift going in."),
             line=("Ask him about the shoring. I've asked him four times, and I'd like a witness for the fifth."),
             topics={
                 "the_pit": T(
                     "What's this new pit?",
                     "The Cartel thinks there's an old Gadgetzan vault under the ruins, full of whatever the old boss hid when the "
                     "town went. So we're going straight down after it, fast, before anybody else gets the idea. No time for "
                     "timber, the timber's six weeks away by caravan. Thirty men and goblins on a shift, in and out."),
                 "the_rules": T(
                     "Have you read Pieter's rules?",
                     "I've got four copies in my desk, pal, one a season. Shoring every two metres, a harness on every man below "
                     "four, a watch at the top, nobody alone. They're good rules, I'll give him that. They'd also cost me the full "
                     "moon, and the Cartel doesn't pay for good rules."),
                 "fizzik": T(
                     "Who's this Fizzik?",
                     "My nephew, a young one, on his first season. He brings the safety man tea every morning, which is a joke round "
                     "here, the big tedious newcomer and the little goblin with the teapot. The big man's teaching him knots. "
                     "Fizzik's on the afternoon shift today, in the deep end."),
             }),
        dict(id="rq_pieter_collapse", title="Two Points of Contact", giver="rq_grabwhistle_foreman",
             turn_in="rq_grabwhistle_foreman", zone="Northern Tanaris",
             desc=("The new pit in the Gadgetzan ruins came down in the middle of the afternoon shift, exactly as Pieter said it "
                   "would, with men and goblins inside. Pieter's already down the ladder, digging, counting, holding up beams with "
                   "his shield, and the scavengers of the old ruins are coming for the noise. Get down there with him and keep them "
                   "off the wounded. Get as many out as you can. Pieter will be counting."),
             objectives=[{"type": "fight", "target": "rq_pieter_collapse", "count": 1,
                          "label": "Get the trapped workers out of the collapse with Pieter"}],
             accept=("Go, go, get them out, pal, I'll pay whatever. Please, my nephew's down there."),
             done=("Nine out, alive, and I'll never forget it as long as I live. Fizzik was right at the bottom, in the deep end, "
                   "and he was gone before anybody could get to him. The safety man's still sitting at the edge of the pit. He's "
                   "been there all night with a lamp, and he won't come away, and I can't look at him."),
             line=("Two points of contact, and nobody goes below without me, ja. Count with me, out loud."),
             topics={}),
        dict(id="rq_pieter_fifth", title="After the Tenth", giver="rq_grabwhistle_foreman",
             turn_in="rq_grabwhistle_foreman", zone="Northern Tanaris",
             desc=("Pieter got nine workers out of the collapse. The tenth, a young goblin called Fizzik who used to bring him tea "
                   "every morning, was trapped too deep, and died before anyone could reach him. Pieter sat at the edge of the pit "
                   "with a lamp until morning. Then he walked into the Cartel office and put his rules on the foreman's desk, for "
                   "the fifth time. Ask Grabwhistle what he did."),
             objectives=[{"type": "dialogue", "topics": ["the_desk", "the_signing", "the_name"]}],
             accept=("Come in, pal, and close the door. I've got something to say, and I'd rather say it once."),
             done=("Signed, sealed, and sent to the Cartel with my name on it. Every pit, every shift, every man, the safety man's "
                   "rules, from today. He said that's always how it goes, they listen after the tenth. I didn't argue with him. "
                   "I put the boy's name at the top myself, in ink."),
             line=("I'm going in to see him now. Stand behind me, please, and don't let me shout, ja. Shouting doesn't help."),
             topics={
                 "the_desk": T(
                     "What did Pieter do?",
                     "He walked in this morning covered in dust, with the boy's teapot in one hand and his rules in the other, and "
                     "he put the rules on my desk without a word. Fifth copy, same as the other four, same handwriting. Then he "
                     "just stood there and waited. He didn't shout, and that was worse."),
                 "the_signing": T(
                     "Did you sign them?",
                     "I signed them, every page, and I sent them to the Cartel with my own name on the front. Shoring every two "
                     "metres, harnesses, a watch at the top, nobody alone. If the Cartel doesn't like the cost, they can come out "
                     "here and dig. I should have signed the first copy, four seasons ago."),
                 "the_name": T(
                     "What's at the top of the rules now?",
                     "Fizzik's name, in my writing, in ink, above everything else. The safety man asked for that, and it's the only "
                     "thing he asked for. Every new worker on every Cartel pit reads it now, before they pick up a shovel. He says "
                     "it's so they'll know what the rules cost."),
             }),
    ],
)

# =====================================================================================================================
# GIANLUCA FERRI (Guardian 42, Steamwheedle Port). Goal: a real bar, and real coffee. A goblin trader swears there's a bean
# in the far jungle that'll make a ten out of ten; Gianluca doesn't believe him and goes anyway; the plants guarded; enough
# to grow; a bar at Steamwheedle with a door and a goblin machine, and the first roast. Ending (profile): it's an eight, and
# he's thrilled; first customer at six, a woman who's heard of an Italian who scores everything out of ten: Ornella, two
# years running a camp kitchen in Tanaris; she says it's a six; they argue an hour and she goes into the kitchen unasked;
# the boys still on the Milan list he reads twice. Happy. (The bean grows wild in the Veilfall Basin, Stranglethorn.)
# =====================================================================================================================
RECRUITS["gianluca_guardian"] = dict(
    level=42,
    ask=("Allora, a goblin swears he's found a bean in the Stranglethorn jungle that'll make me a ten out of ten. A ten, "
         "from a goblin, I don't believe a word of it. We're going anyway, obviously, dai, I'll talk the whole way so you "
         "don't get bored."),
    after=("An eight, the coffee, a real eight, and Ornella says six, and she's wrong, and we've been arguing about it for "
           "a week and I've never been happier. She runs the kitchen, and the money, and most of me again. The boys are still "
           "on the Milan list. I read it twice, every time."),
    people=[
        ("rq_nix_sprocketvane", "Trader Nix Sprocketvane", "Steamwheedle Port", "The Quay", None,
         "goblin", "male", 7,
         "Beans, seeds, roots and rumours, and every one guaranteed, more or less. Mostly less, pal, but you'll like this one."),
        ("rq_ornella_ferri", "Ornella Ferri", "Steamwheedle Port", "The Upper Yard", None,
         "human", "female", 20,
         "The kitchen's open, the coffee's a six, and my husband's wrong about both. Sit down, you look hungry."),
    ],
    fights={
        "rq_gianluca_bean": dict(
            zone="Central Stranglethorn", sub="Veilfall Basin", level=44, scales=True,
            waves=[["Drumhide Gorilla", "Drumhide Gorilla"],
                   ["Greenwater Adder", "Nightpelt Panther"],
                   ["Drumhide Gorilla", "Drumhide Gorilla", "Nightpelt Panther"]],
            intro=("The bean bushes grow wild under the waterfall in the Veilfall Basin, heavy with red cherries, exactly where "
                   "the goblin's map said, which surprises everybody. The gorillas who eat the cherries are less pleased to see "
                   "you. Gianluca rates the bushes eight out of ten on sight, raises his shield, and keeps talking."),
            between=["Gianluca tells a gorilla, in great detail, about the bar he's going to build, and the gorilla seems as "
                     "baffled by it as everyone else always is.",
                     "A panther comes out of the ferns. Gianluca stands in front of you, still talking, and rates its "
                     "technique a four."],
            won=("The basin's quiet but for the waterfall. Gianluca fills both his packs with cherries, then his hat, then your "
                 "hat, and then he sits down in the ferns and chews one raw and says nothing at all for a full minute, which "
                 "nobody has ever seen."),
            where="the wild bean bushes under the waterfall in the Veilfall Basin"),
    },
    quests=[
        dict(id="rq_gianluca_bean", title="Ten Out of Ten, Allegedly", giver="rq_nix_sprocketvane",
             turn_in="rq_nix_sprocketvane", zone="Central Stranglethorn",
             desc=("Gianluca ran his parents' bar near the university in Bologna for thirty years, opening at six for the people "
                   "going to work, with an espresso machine he rebuilt twice and a wife, Ornella, who ran the kitchen and the money "
                   "and most of him. Here he's built a bar without a room, a spot by a fire at Steamwheedle Port where people come "
                   "to him. He rates every local coffee substitute out of ten, unkindly. Now Trader Sprocketvane swears there's a bean "
                   "growing wild in the Veilfall Basin in Stranglethorn that'll make a ten. Go and fetch it with him, because he "
                   "doesn't believe a word of it."),
             objectives=[{"type": "fight", "target": "rq_gianluca_bean", "count": 1,
                          "label": "Gather the wild beans in the Veilfall Basin with Gianluca"}],
             accept=("Under the big waterfall in the Veilfall Basin, red cherries, you can't miss them. Mind the gorillas, they "
                     "like them too. Bring me a handful for my trouble."),
             done=("Told you, pal, didn't I tell you? He's been sitting on my crates chewing a raw cherry with his eyes shut for ten "
                   "minutes, not saying a word, and I've never seen him quiet. He wants to plant them up on the terraces behind the "
                   "Upper Yard, and build a bar, he says, a real one, with a door. I'm selling him the door."),
             line=("Allora, red cherries, a waterfall, and angry monkeys. It's a two out of ten as a day out so far, dai."),
             topics={}),
        dict(id="rq_gianluca_bar", title="A Door and a Machine", giver="rq_nix_sprocketvane",
             turn_in="rq_nix_sprocketvane", zone="Steamwheedle Port",
             desc=("Gianluca planted the wild beans on the terraces behind the Upper Yard, and while they grew he finally did the "
                   "thing he'd only talked about for three years. He built a bar, a real one, with a room and a door and a "
                   "goblin-made espresso machine that Nix Sprocketvane sold him at a ruinous price. It's been his dream all this "
                   "time, and he's been afraid that building it means his family isn't coming. Tonight he roasted the first batch. "
                   "Ask Nix how it went."),
             objectives=[{"type": "dialogue", "topics": ["the_bar", "the_machine", "the_roast"]}],
             accept=("Come and see the place, pal. I built the machine, and I'm very proud of it, and it's terrible."),
             done=("He's opening tomorrow at six, he says, because that's when a bar opens, and he's been sweeping the floor since "
                   "midnight. He's put a little card by the door that says the coffee's an eight. He made me promise to be first in "
                   "line. I'll be second, I think, and you can be third."),
             line=("Ask him about the machine. Actually don't, he'll tell you it's wonderful, and it hisses like a cat."),
             topics={
                 "the_bar": T(
                     "What's the bar like?",
                     "Small, pal, a room with a counter and six stools and a window onto the Quay, and a proper door that I sold "
                     "him. He's hung his old brass tamper over the counter where everybody can see it. He keeps walking in and out of "
                     "the door just to hear it shut. I think he's been waiting a long time to have a door."),
                 "the_machine": T(
                     "How's the coffee machine?",
                     "I built it from a boiler and three pressure valves out of a wrecked racer, and it hisses and bangs and once "
                     "took a goblin's eyebrows off. He calls it Ornella. He says it's because it's temperamental and runs the place, "
                     "and then he goes quiet for a minute. He's rebuilt it twice already, and he's happy as a pig."),
                 "the_roast": T(
                     "How was the first roast?",
                     "He roasted the first batch in a pan over the fire, slow, stirring, the whole Quay smelling of it, and then he "
                     "made one cup and tasted it. He rated it an eight, out loud, and then he cried. Then he laughed, and rated it an eight again. I've never heard him give anything over a five before."),
             }),
        dict(id="rq_gianluca_six", title="It's a Six", giver="rq_nix_sprocketvane", turn_in="rq_ornella_ferri",
             zone="Steamwheedle Port",
             desc=("Gianluca opened his bar at six in the morning, the way a bar opens, with his coffee rated an eight on a card by "
                   "the door. The first customer through the door was a woman who'd heard about an Italian at Steamwheedle who "
                   "rates everything out of ten. Nix says they've been arguing at the counter ever since, and that she's gone into "
                   "the kitchen without being asked. Her name is Ornella. Go and meet her."),
             objectives=[{"type": "dialogue", "topics": ["the_camp", "the_six", "the_boys"]}],
             accept=("Get up there, pal, quick, you're missing the best argument on the Quay."),
             done=("He's still behind the counter telling every customer it's an eight, and I'm still in the kitchen telling them "
                   "it's a six, and they're all ordering two to find out. Two years I ran a kitchen in a camp in Tanaris, waiting, "
                   "not knowing. Now I'm in his kitchen, and it's a mess, and I'm going to fix it. Thank you for getting him to "
                   "build the thing at last."),
             line=("Ornella, Ornella, amore, it's an eight, tell them, it's an eight, you're wrong, sit down, I'm so happy."),
             topics={
                 "the_camp": T(
                     "Where have you been?",
                     "Running a kitchen in an Italian camp in Tanaris, two years, for three hundred people who complained about "
                     "everything. Last week a caravan guard told me there was a mad Italian at Steamwheedle who rated every coffee "
                     "out of ten, and talked without stopping. I knew it was him on the second sentence. I walked here in four days."),
                 "the_six": T(
                     "What do you think of his coffee?",
                     "It's a six, maybe a six and a half on a good day, and he knows it. The bean's good, I'll give him the bean. "
                     "The machine's a disaster and he grinds it too fine, which he's done for thirty years. We argued about it for "
                     "an hour, and I won, and then I went into the kitchen because somebody has to."),
                 "the_boys": T(
                     "What about your sons?",
                     "Luca and Davide, in Milan when it happened, both of them. They're not on any list we've seen, and I've read "
                     "every one in Tanaris. He still reads the Milan list twice, every time it comes. So do I now, and we read it "
                     "together, and then we open the bar."),
             }),
    ],
)

# =====================================================================================================================
# CAMILA ORTEGA (Venomancer 43, Northern Tanaris). Goal: an antivenom for every sting in Tanaris. A new giant scorpid up
# out of the deep sand whose sting kills in an hour, no antivenom, people in the camps dying; one hunted and brought back
# alive, far harder than killing it; milked and made into antivenom in a night, carried to the worst-hit camp. Ending
# (profile): a young woman nursing the stung, shouting and organising everyone: Daniela, two years a nurse in the camps,
# looking for her on every list; "Of course it's you"; everyone saved; two hours about a goblin she's seeing. Happy. (The
# worst-hit camp is Salwa Nimri's Amman camp on the Caravan Road; the scorpid is the Sandscour.)
# =====================================================================================================================
RECRUITS["camila_venomancer"] = dict(
    level=43,
    ask=("There's a new scorpid up out of the deep sand, a big one, and its sting kills in an hour. There's no antivenom, "
         "because nobody's milked one. I need one alive. Stand still when I tell you, and we'll be fine, neta."),
    after=("She talked for two hours about a goblin called Pizzik, and I listened to every word, and I'd do it again tomorrow. "
           "Antivenom number seven's in the box with the others, in order. Ni modo, I'll need a bigger box."),
    people=[
        ("rq_daniela_ortega", "Daniela Ortega", "Northern Tanaris", "The Caravan Road", None,
         "human", "female", 3,
         "Sit down, don't touch that, and drink this. I'm the nurse, so I'm in charge, and nobody here argues with me twice."),
    ],
    fights={
        "rq_camila_sandscour": dict(
            zone="Northern Tanaris", sub="Steamwheedle Approach", level=45, scales=True,
            waves=[["Thornback Scorpid", "Thornback Scorpid"],
                   ["Sunbleached Basilisk", "Thornback Scorpid"],
                   ["Sandscour Scorpid", "Thornback Scorpid"]],
            intro=("Camila sits on a rock above the dunes for two hours without moving, with a scorpid on her shoulder, watching "
                   "the sand. Then the sand moves. She stands up slowly, pushes her glasses up into her hair, and tells you to "
                   "stand still, and not to kill the big one, whatever happens."),
            between=["Camila takes the small scorpids off the field one by one, quick and precise, and never once steps on one "
                     "she doesn't have to.",
                     "A basilisk comes into it from the glare. Camila says orale, very quietly, and waits for exactly the right "
                     "moment, and it's the right moment."],
            won=("The Sandscour is down, alive, wrapped tight in Camila's netting and very angry about it. She kneels by its tail "
                 "with a jar and a pair of long tweezers and milks it, calmly, the way she did ten thousand times in Durango. Then "
                 "she holds the jar up to the light and says she's got enough for a camp."),
            where="the dunes on the Steamwheedle Approach"),
    },
    quests=[
        dict(id="rq_camila_sting", title="An Hour", giver="stw_doctor", turn_in="stw_doctor", zone="Steamwheedle Port",
             desc=("Camila milked scorpions for venom at an antivenom lab in Durango for seven years, and the antivenom saved "
                   "children all over Mexico. Here she's a venomancer, which she says is her old job with more power, and she's "
                   "already made six antivenoms for the stings of Tanaris. Now a new giant scorpid has come up out of the deep sand, "
                   "and its sting kills in an hour. People in the camps are dying of it, and there's no antivenom, because nobody's "
                   "ever milked one. Surgeon Ambrose has the cases, so hear them first."),
             objectives=[{"type": "dialogue", "topics": ["the_sting", "the_camps", "alive"]}],
             accept=("The scorpion woman's going after a Sandscour? Thank God for that. Sit, I'll tell you what I've seen."),
             done=("Alive, then, which is madness, but she says an antivenom needs venom, and a dead scorpid doesn't make it. She "
                   "asked me four questions, the dose, the timing, the symptoms and the antidote, in that order. I didn't have an "
                   "answer for the last one. She says she will by tomorrow."),
             line=("Ask him about the cases, please. I need the symptoms in order, and he writes faster than I listen."),
             topics={
                 "the_sting": T(
                     "What does the Sandscour's sting do?",
                     "A burn first, then fever, then the muscles lock, starting with the hands and working in. An hour from the "
                     "sting to the end, near enough, every time I've seen it. Nothing I've got slows it down. I've lost eleven "
                     "since the new moon."),
                 "the_camps": T(
                     "Where are people being stung?",
                     "The camps along the Caravan Road, worst of all, because they're closest to the deep sand. The Amman camp's had "
                     "nine stung this week. There's a nurse out there working round the clock, a newcomer girl, very loud, keeping "
                     "them alive longer than I can. She's sent me three angry letters asking where the antivenom is."),
                 "alive": T(
                     "Why does it have to be alive?",
                     "Antivenom's made from the venom, fresh, as much as you can get. A dead Sandscour gives you a few drops at best, "
                     "and they spoil within the hour. A live one, held still, you can milk properly. Your friend says she's done it "
                     "ten thousand times, and I believe her, God help me."),
             }),
        dict(id="rq_camila_sandscour", title="Stand Still", giver="stw_doctor", turn_in="stw_doctor",
             zone="Northern Tanaris",
             desc=("The Sandscour hunts the dunes along the Steamwheedle Approach, where the deep sand comes close to the surface. "
                   "Camila needs one alive, held still long enough to milk, which is far harder than killing it. Its smaller kin "
                   "travel with it, and the basilisks hunt the same sand. She's going to sit on a rock and wait for it to move, "
                   "and she's asked you to stand still until she says. Bring the venom back to Surgeon Ambrose."),
             objectives=[{"type": "fight", "target": "rq_camila_sandscour", "count": 1,
                          "label": "Take a Sandscour alive with Camila"}],
             accept=("Bring me venom, as much as she can get, and keep it out of the sun. And come back with all your fingers."),
             done=("She made it in a night, at my bench, with me holding the lamp and not daring to breathe. Antivenom, enough for "
                   "a camp, the first in the world for that sting. She's put a number seven on the jar in very neat writing. She's "
                   "already packing it for the Amman camp. Go with her, please, they need it today."),
             line=("Stand still, please, and whatever happens, don't kill the big one. It's the only one we've got."),
             topics={}),
        dict(id="rq_camila_daniela", title="Of Course It's You", giver="stw_doctor", turn_in="rq_daniela_ortega",
             zone="Northern Tanaris",
             desc=("Camila made the first antivenom for the Sandscour's sting in a night, and the camp that needs it most is the "
                   "Amman camp on the Caravan Road, with nine stung this week. A nurse there has been keeping them alive longer "
                   "than anyone thought possible, and sending angry letters to Steamwheedle asking where the antivenom is. Every hour matters, because the sting kills in one. Carry it out with Camila, as fast as you can. Find the nurse, and give her the jar."),
             objectives=[{"type": "dialogue", "topics": ["the_nurse", "the_camp", "the_goblin"]}],
             accept=("Go, go, run it out there. And give my compliments to that nurse, and my apologies for taking so long."),
             done=("Everybody's going to live, all nine of them, and the fever's breaking already. I looked up from a cot and there "
                   "was my sister in the doorway with a jar, with her glasses in her hair like always, and I said of course it's you, "
                   "because who else would it be? Two years I've looked for her on every list. Now sit down, both of you, because I "
                   "want to tell her about Pizzik."),
             line=("Daniela, Dani, is that you? Of course it's you, you're shouting at everybody."),
             topics={
                 "the_nurse": T(
                     "Who are you?",
                     "Daniela Ortega, from Durango, nurse, and that's my big sister with the scorpid on her shoulder. She used to "
                     "make the antivenom at home, the one that saved kids all over Mexico. I've been nursing in these camps for two "
                     "years, and I've looked for her on every single list. I should have known she'd turn up with a jar."),
                 "the_camp": T(
                     "How are the stung?",
                     "All nine are going to live, and I'm still not sure I believe it. The antivenom went into them an hour ago and the "
                     "fevers are breaking already, every one. Salwa's crying, and so am I, and so is the goblin who brings the water. "
                     "Camila's just sitting there very still, like she does, smiling with her mouth shut."),
                 "the_goblin": T(
                     "Is there a goblin you're seeing?",
                     "Pizzik, he drives the water cart, and he's very short and very sweet and has terrible taste in hats. Camila "
                     "always listened to me complain about boys, every night, on the phone at home. I've saved up two years of "
                     "complaining. She's going to hear all of it tonight, and she's going to listen to every word."),
             }),
    ],
)

# =====================================================================================================================
# ELIAS PERALTA (Sun Cleric 44, the Drownbell, Northern Tanaris). Goal: to build the shelter, and to get to it. The drawing
# shown and the question asked: it's for Yamila, in case she ever comes along that coast in a storm; stone and timber
# gathered and the shelter built; a storm the night it's done, and travellers in out of it; a Dominican woman with a boy.
# Ending (profile): Yamila, married to a Dominican fisherman, the boy theirs; she thought him dead and stopped looking
# after a year; he's glad and means it and it breaks his heart; the ring as a gift for the boy; then he sits in the shelter
# and gets to it, three years of it, and you sit with him. Sad. (The shelter stands in words on the Drownbell Shore.)
# =====================================================================================================================
RECRUITS["elias_suncleric"] = dict(
    level=44,
    ask=("Hermano, I drew something. A shelter, four walls, a roof and a stove, on the Drownbell Shore where the storms catch "
         "people. I'd like to build it, and I'd like help. You're going to ask who it's for, and that's fine, tranquilo."),
    after=("She's happy, and the boy's beautiful, and I'm glad, and I mean every word, and it still hurts. I sat in the "
           "shelter all morning and finally got to it, three years of it, and you sat there with me. That's the best thing "
           "anybody's done for me on this world, mi pana."),
    people=[
        ("rq_yamila_almonte", "Yamila Almonte", "Northern Tanaris", "The Drownbell Shore", None,
         "human", "female", 17,
         "Out of the wind, please, there's room by the stove. My husband says storms on this coast come from nowhere."),
    ],
    fights={
        "rq_elias_shore": dict(
            zone="Northern Tanaris", sub="The Drownbell Shore", level=46, scales=True,
            waves=[["Drownbell Deckhand", "Drownbell Deckhand"],
                   ["Drownbell Powdermonkey", "Sunstone Elemental"],
                   ["Drownbell Deckhand", "Drownbell Powdermonkey", "Drownbell Deckhand"]],
            intro=("The stone for the shelter comes off the old sea wall on the Drownbell Shore, and the timber's driftwood from "
                   "the wrecks. Elias is loading the first cart, humming bachata, when the drowned crew of the Drownbell come up "
                   "the beach to see who's taking their wall."),
            between=["Elias stands in front of the cart and the people loading it, with an air of mild apology, as if he's sorry "
                     "to be in the way, and nothing gets past him.",
                     "The powdermonkeys light their fuses. Elias checks on you in the little mirror in his gauntlet without turning "
                     "round, and then raises the Light like a wall."],
            won=("The beach is quiet. Elias loads the last of the stone and the best of the timber, checks the cart's axle out of "
                 "habit, and says there's enough for four walls, a roof and a stove. Then he looks at the sky over the sea, and "
                 "says the weather's turning."),
            where="the old sea wall on the Drownbell Shore"),
    },
    quests=[
        dict(id="rq_elias_drawing", title="Who It's For", giver="stw_harbourmaster", turn_in="stw_harbourmaster",
             zone="Steamwheedle Port",
             desc=("Elias fixed motorbikes in a tin-roofed workshop in Santo Domingo for twelve years, and he'd been seeing Yamila, "
                   "a hairdresser, for two of them. He hadn't told his mother about her, and there was a ring in the workshop drawer. "
                   "Here the Light came to him while he was fixing a cart, and he's never treated it as a sign. He's drawn a shelter "
                   "for the Drownbell Shore, where storms catch travellers out, and he's shown it to nobody, because he knows what "
                   "the first question will be. Show it to Harbourmaster Coil, who knows every storm on that coast."),
             objectives=[{"type": "dialogue", "topics": ["the_drawing", "the_storms", "who_its_for"]}],
             accept=("Elias has drawn something? Let me see. Sit down, both of you, I've got coffee, sort of."),
             done=("It's a good drawing, and a good place for it, and it'll save lives, mark my words. I asked him who it was for. "
                   "He went quiet a long time and then he told me, very simply, it's for Yamila, in case she ever comes along that "
                   "coast in a storm. Then he went red to the ears. Go and help him build it."),
             line=("Show her, please. I'll go and look at the boats, I don't want to watch her face."),
             topics={
                 "the_drawing": T(
                     "What's in Elias's drawing?",
                     "Four walls of good stone, a roof of driftwood timber pitched to shed the rain, a stove in the corner and a "
                     "door that faces away from the sea. It's drawn like an engine, every joint, every measurement. He's even "
                     "drawn the hinges. I'd build it exactly as it is."),
                 "the_storms": T(
                     "Why does the shore need a shelter?",
                     "The storms come off the sea with no warning on the Drownbell Shore, wind and sand and rain all at once. "
                     "Caravans and walkers get caught out on that beach with nothing to hide behind. I've lost count of the folk "
                     "we've found after. A shelter on the old sea wall would save a good many of them."),
                 "who_its_for": T(
                     "Who's the shelter for?",
                     "I asked him that, and he took so long to answer I thought he wouldn't. Then he said Yamila, a woman he was "
                     "going to marry back home, so that if she ever comes along that coast in a storm, there'll be somewhere to go. "
                     "He's never said her name to me before. I don't think he's said it to anybody."),
             }),
        dict(id="rq_elias_shore", title="Four Walls and a Stove", giver="stw_harbourmaster", turn_in="stw_harbourmaster",
             zone="Northern Tanaris",
             desc=("Elias's shelter needs good stone and good timber, and the best of both is on the Drownbell Shore: stone from "
                   "the old sea wall, and driftwood timber from the wrecks. The drowned crew of the Drownbell don't take kindly "
                   "to anybody on their beach. He's going to load the carts himself, humming, and he's asked you to keep the "
                   "beach clear while he does. He's already drawn where every stone goes. Bring the carts back to Harbourmaster Coil when they're full."),
             objectives=[{"type": "fight", "target": "rq_elias_shore", "count": 1,
                          "label": "Gather stone and timber on the Drownbell Shore with Elias"}],
             accept=("Bring the carts back full and I'll lend you a crew for the walls. He'll want to do the roof himself."),
             done=("Four walls, a roof and a stove, built in three days, every joint exactly where he drew it. He finished it at "
                   "sundown yesterday, and the storm came in off the sea an hour later, the worst this season. Travellers came in "
                   "out of it all night. He sent word for you to come out there this morning, and he didn't say why."),
             line=("Tranquilo, I've got this side. Keep the drowned ones off the carts, hermano, and I'll keep them off you."),
             topics={}),
        dict(id="rq_elias_storm", title="Somewhere to Go", giver="stw_harbourmaster", turn_in="rq_yamila_almonte",
             zone="Northern Tanaris",
             desc=("Elias finished his shelter on the Drownbell Shore at sundown, and an hour later the worst storm of the season "
                   "came in off the sea. Travellers came in out of it all night, caravan guards and goblins and a family of "
                   "newcomers. Among them, in the small hours, was a Dominican woman with a little boy. Elias sent word for you to "
                   "come out to the shelter. Go and see who's there."),
             objectives=[{"type": "dialogue", "topics": ["yamila", "the_boy", "the_ring"]}],
             accept=("Go out to him, the storm's broken. Something's happened out there, and the runner wouldn't say what."),
             done=("He gave me the ring this morning, after the storm, for the boy, he said, a gift. I cried and he held my hands "
                   "and told me he was glad, and he meant it, I know him. Now we're going on to Steamwheedle with my husband, and "
                   "he's staying here. Please sit with him a while, will you? He always looks after everybody, and nobody ever "
                   "looks after him."),
             line=("Hermano, come in, out of the wind, there's somebody here I want you to meet. Tranquilo, it's all right."),
             topics={
                 "yamila": T(
                     "Who are you?",
                     "Yamila Almonte, from Santo Domingo, a hairdresser, once. I was going to marry that man, or he was going to ask, "
                     "I knew about the ring in the drawer. I looked for him on every list for a year after we came through. Then I "
                     "stopped, because I thought he was dead, and I'm so sorry."),
                 "the_boy": T(
                     "Is the boy yours?",
                     "Mine and my husband's, Rafael, a fisherman, a good man from Puerto Plata. The boy's called Rafaelito, two years "
                     "old, and he's asleep by the stove. I told Elias I'm happy, because I am. He said he was glad, and I could see "
                     "it broke his heart to mean it."),
                 "the_ring": T(
                     "What's Elias doing now?",
                     "He gave me the ring this morning, the one from the drawer, he'd carried it three years in his gauntlet. For "
                     "the boy, he said, a gift, for when he's grown. Now he's sitting on his own in the corner of his shelter with "
                     "his face in his hands. I think he's finally letting himself feel all of it."),
             }),
    ],
)

# =====================================================================================================================
# KIET SOMSAK (Rogue 46, the Abyssal Sands). Goal: a patron worth working for. He overhears one of the three would-be
# patrons planning to rob and burn a caravan of refugees crossing the Sands; he could sell it, and instead asks you to stop
# it; racing the raiders by his routes; the caravan reached first and got to safety. Ending (profile): the caravan's leader,
# an old Thai woman with a cart of sweets, thanks him by name and he can't speak; she's from Khlong Toei and knew his
# grandmother; Yai Boonsri died in her sleep the night before, in her own bed, and never had to manage the stairs; the
# caravan becomes his patron; he starts to like the quiet a little, by her fire. Happy. (The raiders are Southsea hires.)
# =====================================================================================================================
RECRUITS["kiet_rogue"] = dict(
    level=46,
    ask=("Keep your voice down, please. I heard something in a back room in Fourth Peg I shouldn't have, about a caravan of "
         "refugees and some men with torches. I could sell it. I'd rather stop it, and I'd like you to come, quickly."),
    after=("She said my name, out loud, in front of everybody, and I couldn't say a word back. Yai Malee pays me for routes "
           "now, and she always says please. My grandmother died in her own bed, the night before, and she never had to do "
           "the stairs again. Mai pen rai, I'm all right, I'm better than all right."),
    people=[
        ("rq_malee_srisuk", "Yai Malee Srisuk", "Fourth Peg", 40, 40, "human", "female", 23,
         "Sweets from the cart, a baht apiece, or whatever you've got. Sit, child, you look like you haven't eaten since "
         "Bangkok."),
    ],
    fights={
        "rq_kiet_first_hole": dict(
            zone="The Abyssal Sands", sub="The First Hole", level=48, scales=True,
            waves=[["Southsea Swabbie", "Southsea Swabbie"],
                   ["Southsea Netcaster", "Southsea Rigger"],
                   ["Southsea Swabbie", "Southsea Netcaster", "Southsea Rigger"]],
            intro=("Kiet's routes get you to the First Hole an hour ahead of the raiders, and the refugee caravan's camped at the "
                   "edge of it, cooking, with no idea. There's no time to move it. The raiders come over the rise with their "
                   "torches lit, and Kiet steps out of the shadow of a wagon where nobody saw him standing."),
            between=["Kiet is never where the raiders look. A torch goes out, and then another, and nobody saw what did it.",
                     "The netcasters try for the wagons with the children in them. Kiet hums something under his breath to fill "
                     "the quiet, and gets there first."],
            won=("The raiders are gone back over the rise, those who can still walk. The caravan's safe, every wagon. An old woman "
                 "with a cart of sweets comes out from behind it, looks straight at Kiet, and says his name."),
            where="the edge of the First Hole"),
    },
    quests=[
        dict(id="rq_kiet_overheard", title="Nobody Watches the Courier", giver="ab_teamster", turn_in="ab_teamster",
             zone="Fourth Peg",
             desc=("Kiet rode a motorcycle through Bangkok traffic as a courier for eleven years, into offices and kitchens and "
                   "back rooms, and nobody ever looked at him twice. He kept what he overheard. He carried his grandmother, Yai "
                   "Boonsri, up the stairs to their flat every day, because she couldn't manage them. Now he carries things across "
                   "the Abyssal Sands, and three would-be patrons want to buy what he hears. Last night he heard one of them plan "
                   "to rob and burn a caravan of refugees crossing the Sands, and Teamster Varrow knows the caravan's road."),
             objectives=[{"type": "dialogue", "topics": ["the_caravan", "the_patron", "the_routes"]}],
             accept=("The quiet courier's asking about the refugee caravan? Then sit down quick, because he doesn't ask about "
                     "anything for nothing."),
             done=("Right, they'll be camped at the First Hole by tonight, and the raiders will go round by the Long Collapse to "
                   "come at them from the rise. If your friend knows a faster road, and he always does, you can beat them there. "
                   "I'll keep my mouth shut about where I heard it. He's never once told anybody what he hears from me."),
             line=("Ask him quietly, please. Everybody talks near the courier, and that's the trouble with this town."),
             topics={
                 "the_caravan": T(
                     "What caravan is crossing the Sands?",
                     "Refugees, eighty of them, newcomers from a camp in the south that flooded out, mostly old folk and children. "
                     "They're crossing to Fourth Peg with everything they own on twelve wagons. Their leader's an old woman with a "
                     "sweet cart. They paid me for the road with sweets, because they had nothing else."),
                 "the_patron": T(
                     "Who's planning to rob them?",
                     "A goblin who calls himself a merchant, and keeps an office upstairs at the inn, and has been trying to buy "
                     "your friend's ears for a year. He's hired Southsea men off the coast, cheap and nasty. Rob the wagons, burn "
                     "them, and blame the sinkholes. Your friend heard every word, standing in the doorway with a parcel."),
                 "the_routes": T(
                     "Can we beat the raiders there?",
                     "The raiders will go round by the Long Collapse, the long way, because they don't know the Sands. Your friend "
                     "knows every route in this desert by how long it takes at every hour. He says there's a way through Cartfall "
                     "that'll save an hour. I've never once known him wrong about a road."),
             }),
        dict(id="rq_kiet_race", title="An Hour Faster", giver="ab_teamster", turn_in="ab_teamster",
             zone="The Abyssal Sands",
             desc=("The raiders are going round to the First Hole by the Long Collapse, the long way, to come at the refugee "
                   "caravan from the rise tonight. Kiet knows a way through Cartfall that'll save an hour, if you don't stop. Run "
                   "it with him, through Cartfall and along the edge of the Long Collapse, and get to the caravan first. The raiders have torches, and the wagons are full of children. Then come back and tell Varrow what happened."),
             objectives=[{"type": "explore", "target": "The Abyssal Sands", "sub": "Cartfall", "radius": 6,
                          "count": 1, "label": "Run Kiet's route through Cartfall"},
                         {"type": "fight", "target": "rq_kiet_first_hole", "count": 1,
                          "label": "Hold the caravan at the First Hole with Kiet"}],
             accept=("Run, then, and don't stop to look at anything. He won't wait for you, and he won't need to."),
             done=("Every wagon in, every child, and not a scratch on any of them, and the raiders ran off back to the coast. The "
                   "goblin's gone too, cleared out of his office this morning, and nobody knows where. The old woman's been asking "
                   "after your friend by name. He's hiding behind the depot, I think. You'd better go and get him."),
             line=("This way, and keep up, please. Don't stop, don't talk, and don't fall in anything."),
             topics={}),
        dict(id="rq_kiet_seen", title="Seen", giver="ab_teamster", turn_in="rq_malee_srisuk", zone="Fourth Peg",
             desc=("The refugee caravan got to Fourth Peg safe, every wagon, because Kiet beat the raiders to it by his own routes. "
                   "The caravan's leader is an old Thai woman with a cart of sweets, and she thanked him by name, out loud, in front "
                   "of everybody, and he was so startled at being seen that he couldn't speak. She's from Khlong Toei, the same "
                   "neighbourhood as Kiet, by Bangkok's port. She knew his grandmother. Go and talk to her."),
             objectives=[{"type": "dialogue", "topics": ["khlong_toei", "yai_boonsri", "the_patron"]}],
             accept=("She's set up her cart by the gate, giving sweets away to anybody. Go on, she's asked for you as well."),
             done=("He's sitting by my fire now, eating sweets like a little boy, and he hasn't flinched once at the quiet. My "
                   "caravan's going to pay him for routes and for what he hears, properly, and we'll say please, every time. He's "
                   "a good boy, Boonsri's boy. She'd be so proud of him she'd never stop talking about it, and she never did."),
             line=("She said my name. Nobody says my name. Please, you ask her, I can't make my mouth work."),
             topics={
                 "khlong_toei": T(
                     "You knew Kiet in Bangkok?",
                     "You ask if I knew him? I sold sweets from my cart three doors down from his grandmother's for thirty years. I watched him "
                     "grow up, a skinny thing on a big motorbike, and I watched him carry her up those stairs every single day. "
                     "Nobody noticed him, he says. I noticed him, child, the whole street did."),
                 "yai_boonsri": T(
                     "What happened to his grandmother?",
                     "Boonsri died in her sleep the night before the worlds joined, in her own bed, peaceful, with a smile on her. "
                     "I sat with her the next morning before any of this happened. She never had to manage the stairs again, or "
                     "any of what came after. I told him so, and he cried, and he said it was the best news he's ever had."),
                 "the_patron": T(
                     "Will you take him on?",
                     "My caravan's going to keep moving, wherever there are people who need a road, and we need a courier who knows "
                     "every road there is. We'll pay him fairly for routes and for what he hears, and we'll say please and thank "
                     "you. He says that's all he ever wanted from anybody. It's not much to want."),
             }),
    ],
)

# =====================================================================================================================
# RUI ALMEIDA (Cultist 46, the Lashings, Northern Tanaris). Goal: to get out. A Darkspear sea-witch knows an old rite: give
# the thing that lives in you to the sea, alone, at night, in a storm, in a boat you built yourself; the boat built the
# old Peniche way; he rows out into the storm; the boat comes back without him. Ending (profile): at dawn he walks out of
# the surf down the beach, half-drowned, shaking, laughing; the sea took it and gave him back; weaker, and he doesn't care;
# he sleeps away from the fire for the first time in three years and in the morning tells you what it was. Happy. (What
# it was stays unsaid here: he tells you, and nobody repeats it.)
# =====================================================================================================================
RECRUITS["rui_cultist"] = dict(
    level=46,
    ask=("Desculpa, I'm sorry to ask. There's a sea-witch on the Drownbell Shore who says the sea will take what's in me, "
         "if I go out to it properly. I'd like to try. I'd like you there, please, if it's not a trouble."),
    after=("I slept in the dark last night, away from the fire, and nothing spoke to me, nothing at all. I can't heal the way "
           "I could, and I don't care, obrigado. I told you what it was, and now it's gone, and I'll never say it again. "
           "Thank you for standing on the beach."),
    people=[
        ("rq_mojenga_seawitch", "Sea-Witch Mojenga", "Northern Tanaris", "The Drownbell Shore", None,
         "troll", "female", 4,
         "Da sea gives an' da sea keeps, an' sometimes it gives back. Stand where da foam stops, mon, it's rising."),
    ],
    fights={
        "rq_rui_wreck_timber": dict(
            zone="Northern Tanaris", sub="The Drownbell Shore", level=48, scales=True,
            waves=[["Southsea Swabbie", "Hulk Rat"],
                   ["Southsea Rigger", "Southsea Netcaster"],
                   ["Southsea Swabbie", "Southsea Rigger", "Southsea Powdermonkey"]],
            intro=("The best ship's timber on the coast is in the wrecks below the Lashings, oak and pine from a dozen hulls, and "
                   "the Southsea crew who strip the wrecks think it's theirs. Rui apologises to them before anything starts. They "
                   "don't accept."),
            between=["Rui heals you from behind, very effectively, and looks miserable about every bit of it, and says sorry "
                     "each time.",
                     "The powdermonkeys try for the timber with a lit keg. Rui throws himself on it and pinches the fuse out with "
                     "his fingers, and then apologises to you for the smell."],
            won=("The beach is clear. Rui picks through the wreck timber for an hour, knocking on every plank and listening, the "
                 "way his father taught him, and chooses eleven. Then he sits down by them and runs his net needle along the grain "
                 "of the best one, and for once he doesn't say sorry."),
            where="the wrecks below the Lashings"),
    },
    quests=[
        dict(id="rq_rui_rite", title="Given to the Sea", giver="rq_mojenga_seawitch", turn_in="rq_mojenga_seawitch",
             zone="Northern Tanaris",
             desc=("Rui fished sardines out of Peniche on the Portuguese coast from the age of sixteen, after his father drowned, "
                   "and sent every coin home to his mother and sisters. He landed on the Tanaris coast alone, with his leg broken on "
                   "the rocks, and something in the dark offered to mend it. He said yes, and it's lived in him ever since, and it "
                   "frightens him every day. Sea-Witch Mojenga on the Drownbell Shore says there's an old rite that can take it out "
                   "of him. Hear it from her, because Rui can't say what the thing is."),
             objectives=[{"type": "dialogue", "topics": ["the_rite", "the_boat", "the_price"]}],
             accept=("Da sorry one, he finally come to me. Sit by da water, mon, an' I tell you da old way."),
             done=("So he gonna build a boat, da old way, from wreck timber, an' den he gonna wait for a storm. Da wrecks under da "
                   "Lashings got da best wood on dis coast, oak an' pine, but da Southsea strip dem an' don't share. Go wit' him, "
                   "an' keep him from apologising to da pirates, because he gonna try."),
             line=("Ask her, please, desculpa. I can't say the words about it, and I'm sorry for that too."),
             topics={
                 "the_rite": T(
                     "What's the old rite?",
                     "If something take up living in you, you can give it to da sea, an' da sea can take it, if it want. You go out "
                     "alone, at night, in a storm, in a boat you build wit' your own hands. Da sea know who built it. Dat's da only "
                     "way it listen."),
                 "the_boat": T(
                     "What kind of boat?",
                     "Small, one man, built from wreck timber, every plank chose by him an' fit by him. He say his father built boats "
                     "back home, in a town by da sea, an' he know how, more or less. It got to be his boat, mon, all his. Nobody "
                     "else can drive a nail in it."),
                 "the_price": T(
                     "What will it cost him?",
                     "Everyt'ing da thing give him, da healing, all of it, gone wit' it. An' maybe him too, if da sea want to keep him "
                     "instead. I told him dat plain. He say sorry to me for making me say it, an' den he say yes anyway."),
             }),
        dict(id="rq_rui_wreck_timber", title="Eleven Planks", giver="rq_mojenga_seawitch", turn_in="rq_mojenga_seawitch",
             zone="Northern Tanaris",
             desc=("The rite needs a boat Rui builds with his own hands, and the best ship's timber on the coast is in the wrecks "
                   "below the Lashings, which the Southsea pirates strip and guard. Rui means to choose every plank himself, by "
                   "knocking and listening, the way his father taught him in Peniche. He'll apologise to the pirates first, and they "
                   "won't care. He says the wood tells you which planks will hold. Keep them off him while he chooses."),
             objectives=[{"type": "fight", "target": "rq_rui_wreck_timber", "count": 1,
                          "label": "Gather wreck timber below the Lashings with Rui"}],
             accept=("Get him his timber, an' keep da pirates off him while he listen to da wood. He hear t'ings in wood, dat one."),
             done=("Eleven planks, he chose, an' he built da boat in four days, right here on my beach, an' he never let nobody "
                   "touch it. It's small an' ugly an' it don't leak a drop. He sat in it on da sand last night an' talked to it in "
                   "his own tongue. Now we wait for da storm, an' it's coming, mon, I can smell it."),
             line=("Sorry, sorry, I'll be quick. Knock on the planks with me, please, and listen for the ones that ring."),
             topics={}),
        dict(id="rq_rui_storm", title="What the Sea Gives Back", giver="rq_mojenga_seawitch",
             turn_in="rq_mojenga_seawitch", zone="Northern Tanaris",
             desc=("The storm came in at midnight, and Rui rowed out into it alone, in his small ugly boat, the way the rite says. "
                   "He was out there a long time. At dawn the boat came back in on the surf, empty. Sea-Witch Mojenga says to wait "
                   "where the foam stops and watch the beach. Stand there, and keep watching."),
             objectives=[{"type": "explore", "target": "Northern Tanaris", "sub": "The Drownbell Shore", "radius": 6,
                          "count": 1, "label": "Wait on the shore at dawn"}],
             accept=("Stand where da foam stop, an' watch da beach, all of it, both ways. Don't look at da boat, mon, look at da water."),
             done=("He walked up out of da surf a mile down da beach, half drowned an' shaking an' laughing like a crazy man. Da sea "
                   "took it, an' gave him back, an' it don't do dat for everybody. He can't heal like he could, an' he don't care at "
                   "all. Tonight he sleep away from da fire, he say, in da dark, an' tomorrow he tell you what it was."),
             line=("If I don't come back, please don't be sorry. That's my job, being sorry. Obrigado, for everything."),
             topics={}),
    ],
)

# =====================================================================================================================
# STELIOS DUKAS (Necromancer 48, Glittervein). Goal: to get the register posted at every hub, and to know about Despina.
# A camp in the Sands lost dozens to a sickness, and the dead are rising and wandering, nobody knowing who they were; the
# risen calmed and each identified by what they carry; the register carried in person to the biggest hub he can reach.
# Ending (profile): they post it; families come to Glittervein and he meets each of them gently; one woman thanks him for
# her brother's name and he steps outside a while; Despina never comes, on no list; a blank page with her name at the
# top, to be stamped with a date if he ever learns one, and he hopes he never has to. Still unknown. (The biggest hub he
# can reach is Quince's desk of lists in the Undercity.)
# =====================================================================================================================
RECRUITS["stelios_necromancer"] = dict(
    level=48,
    ask=("A camp out in the Sands lost forty people to a fever, and now some of them are walking, and nobody knows who they "
         "were. That won't do. I'd like to lay them to rest properly, with their names, and I'd like your help. Ela, bring "
         "a strong stomach."),
    after=("Families come to Glittervein every week now, to find their dead, and I meet each one at the door, the way I did "
           "for nineteen years. The page at the back of the register has Despina's name at the top and nothing under it. I'll "
           "stamp it with a date if I ever learn one. I hope I never have to."),
    people=[],
    fights={
        "rq_stelios_risen": dict(
            zone="The Abyssal Sands", sub="The Long Collapse", level=50, scales=True,
            waves=[["Sunken Drover", "Sunken Drover"],
                   ["Saltbone Revenant", "Sunken Drover"],
                   ["Saltbone Revenant", "Sunken Drover", "Saltbone Revenant"]],
            intro=("The fever camp stands empty on the edge of the Long Collapse, and its dead are wandering the sand around it "
                   "in the heat, slowly, in the clothes they died in. Stelios adjusts his half-moon glasses, opens his register, "
                   "and says good afternoon to them. They don't answer."),
            between=["Stelios lays each one down as it falls, straightens its clothes, and checks its pockets, very gently, "
                     "reading out what he finds: a ring, a letter, a ticket to Lyon.",
                     "More of the risen come up out of the Collapse. Stelios tells them, courteously, that he'll be with them "
                     "shortly, and he is."],
            won=("The sand's quiet. Thirty eight of the camp's dead lie in a row, straightened, their hands folded. Stelios goes "
                 "down the row with his register and his wife's brass date stamp, and names every one he can, and says kalo "
                 "taxidi to each of them, in Greek."),
            where="the fever camp on the edge of the Long Collapse"),
    },
    quests=[
        dict(id="rq_stelios_fever", title="That Will Not Do", giver="gv_tally_clerk", turn_in="gv_tally_clerk",
             zone="The Abyssal Sands",
             desc=("Stelios ran his father's funeral home in Thessaloniki for nineteen years, and told four thousand people the "
                   "worst thing they'd hear that year, gently, every time. Here he keeps a register of the newcomers who die in "
                   "the Sands with nobody who knows their language, one hundred and forty names, each stamped with the date in his "
                   "wife's brass date stamp. Now a camp on the edge of the Long Collapse has lost dozens to a fever, and the dead "
                   "are rising and wandering, unnamed. He means to lay every one of them to rest, with a name. Go out with him, and "
                   "bring the register back to Tally-Clerk Pinch."),
             objectives=[{"type": "fight", "target": "rq_stelios_risen", "count": 1,
                          "label": "Lay the camp's dead to rest with Stelios"}],
             accept=("The undertaker's going out to the fever camp? Course he is. Bring his book back safe, he'll want it "
                     "copied before anything else."),
             done=("Thirty eight names, out of forty, from what they carried, a letter here, a ring there, a work badge. He knows "
                   "where every one of them came from, near enough. He sat at my desk and wrote them all out fair, and his hand "
                   "never shook. Now he wants the whole register posted somewhere big, where people actually look."),
             line=("Courtesy first, please, even now. They were somebody, every one, and I intend to find out who."),
             topics={}),
        dict(id="rq_stelios_hub", title="Posted Where People Look", giver="gv_tally_clerk", turn_in="rq_lists_quince",
             zone="Undercity",
             desc=("Stelios has written to every hub he can reach asking them to post his register of the dead, and three have "
                   "replied. Now, with thirty eight new names from the fever camp, he's decided to take it in person to the biggest "
                   "desk of lists he knows: Clerk of Lists Bartholomew Quince, in the Undercity, through whose hands every camp's "
                   "list passes. He's put on his good coat, and polished his glasses twice. He's carrying the register under his arm like something alive. Go with him, and hear what Quince says."),
             objectives=[{"type": "dialogue", "topics": ["the_register", "the_posting", "despina"]}],
             accept=("The Undercity, in his good coat, with the register under his arm like a bishop. Mind he doesn't miss "
                     "the boat."),
             done=("Posted, as of this morning, every name, on the great board outside my office and copied to every camp I write "
                   "to. He thanked me very correctly. Then he asked to look through every list I hold for one name, and he looked "
                   "for two hours, and he didn't find it. He thanked me again, just as correctly, and asked me to keep a page."),
             line=("Let me speak to him, please. I've spent my life speaking to clerks, and we understand each other."),
             topics={
                 "the_register": T(
                     "What do you make of his register?",
                     "It's the finest record of the dead I've seen on this world, and I've seen most of them. Names, where they came "
                     "from, what they carried, where they lie, and the date of the rite, stamped in brass. One hundred and seventy "
                     "eight names now. I'd be proud to have kept it myself."),
                 "the_posting": T(
                     "Will you post it?",
                     "Today, every name, on the great board outside, and copied to every camp I write to, which is all of them. People "
                     "come here from half the world to read those boards, and the families of these dead will find them now. I've "
                     "told him to expect visitors in Glittervein. He said he's used to receiving families."),
                 "despina": T(
                     "Did he look for anyone himself?",
                     "Despina Dukas, a librarian, from Thessaloniki. He went through every list I hold, two hours, very carefully, "
                     "living and dead. She isn't on any of them. He told me he doesn't know whether to be glad of that."),
             }),
        dict(id="rq_stelios_blank_page", title="A Blank Page", giver="gv_tally_clerk", turn_in="gv_tally_clerk",
             zone="Glittervein",
             desc=("Within a month of the register going up on Quince's board, families started coming to Glittervein to find their "
                   "dead, and Stelios has met every one of them at the door, gently, the way he did for nineteen years. Tally-Clerk "
                   "Pinch has watched them come and go. Despina has never come, and she's on no list he's seen. He hasn't said a word about it. Ask Pinch how it's been."),
             objectives=[{"type": "dialogue", "topics": ["the_families", "the_brother", "the_page"]}],
             accept=("Come and sit a while, he's at the desk in the back. I think he'd like a living face, among all the others."),
             done=("He's at his desk now with the register open at the back, at that page. He's said he'll stamp it if he ever "
                   "learns a date, and that he hopes he never has to. He sounds like he means both, and I think he does. Sit with "
                   "him a bit, would you? He's been the steadiest man in every room for a month, and that wears a man out."),
             line=("Ask her, please. I've done enough talking for one month, and I find, to my surprise, that I'm tired."),
             topics={
                 "the_families": T(
                     "Have families come for their dead?",
                     "Every week, two or three, sometimes more, from all over. He meets each of them at the door himself, sits them "
                     "down, gives them the page, and tells them where their person lies and what they carried. I've never seen "
                     "anybody do it so kindly. They all leave a little lighter than they came."),
                 "the_brother": T(
                     "Did anything happen with the families?",
                     "A woman came last week for her brother, from the fever camp, one of the thirty eight. She thanked Stelios for "
                     "giving her brother a name instead of leaving him a stranger in the sand. He said he was glad to. Then he went "
                     "outside and stood in the street for a long while, and I didn't follow."),
                 "the_page": T(
                     "What about his wife?",
                     "She's never come, and she's on no list anyone's seen, living or dead. He's kept a page blank at the very back "
                     "of the register, with Despina Dukas written at the top in his best hand. Nothing under it, not even a date. "
                     "He reads it every night before he closes the book."),
             }),
    ],
)

# =====================================================================================================================
# NIZAR HADDAD (Chronomancer 48, the Crossing). Goal: to find Hala. A Jordanian traveller mentions a young Syrian doctor in
# the camps near where the Amman hub came down, who kept a notebook of lists and hubs exactly like his; to the camp through
# hard country; the camp's healer gives him a notebook, and it's Hala's. Ending (profile): Hala survived the landing, two
# years the camp's doctor, every spare day searching for him the way he taught her; a fever last winter, treating others;
# his name on every page; the same method, and they kept missing; he lets the watch run down and stop; teaches his four
# children the next morning. Sad. (The camp is Salwa Nimri's Amman camp on the Caravan Road; its nurse is Daniela Ortega.)
# =====================================================================================================================
RECRUITS["nizar_chronomancer"] = dict(
    level=48,
    ask=("A traveller on the boat mentioned a young Syrian doctor in a camp in Tanaris, near where the Amman hub came down. "
         "She kept a notebook of lists and hubs, with dates, he said. If you would permit me, I should like to go and see, "
         "and I should like you to come."),
    after=("The watch has stopped, and I've let it. Time can go forward again, I think, for everyone except her. My four "
           "students had their lesson the next morning, because Hala would have taught them, and because I've got a method. "
           "Thank you for walking that road with me."),
    people=[
        ("rq_faisal_odeh", "Faisal Odeh", "Booty Bay", "The Harbour Ring", None,
         "human", "male", 21,
         "Off the boat this morning, on it again tomorrow, and nothing to declare but a bad back. Sit, if you like, I talk "
         "to everybody."),
    ],
    fights={
        "rq_nizar_caravan_road": dict(
            zone="Northern Tanaris", sub="The Caravan Road", level=50, scales=True,
            waves=[["Dunecrest Raptor", "Dunecrest Raptor"],
                   ["Bonefield Hyena", "Thornback Scorpid"],
                   ["Dunecrest Raptor", "Bonefield Hyena", "Dunecrest Raptor"]],
            intro=("The Caravan Road runs north through hard country, raptors and hyenas and the sun, and Nizar walks it very "
                   "straight, with his father's watch running backwards in his waistcoat. He explains the order of the fight to "
                   "you before it starts, like a proof. Then the raptors come."),
            between=["Nizar slows the world around the raptors, precisely, and tells you that you now have three seconds more "
                     "than they do.",
                     "The hyenas come from two sides. Nizar says that isn't rigorous of them, and holds the order of things "
                     "together from the back."],
            won=("The road's clear. Nizar takes out his watch, looks at it running backwards, winds it, and puts it away. Then he "
                 "walks on toward the camp on the hill without a word, a little faster than before."),
            where="the Caravan Road, below the Amman camp"),
    },
    quests=[
        dict(id="rq_nizar_traveller", title="The Same Method", giver="rq_faisal_odeh", turn_in="rq_faisal_odeh",
             zone="Booty Bay",
             desc=("Nizar taught mathematics in Homs, then Beirut, then Hamburg, and he's rebuilt his life three times without "
                   "complaint, and this is the fourth. His wife died in Hamburg, and he raised their daughter Hala the rest of the "
                   "way himself, until she went to Amman to study medicine. They spoke every day, and he can tell you the time of "
                   "the last call, 21:14, the night before. He keeps a notebook of hubs and lists and dates, searching for her. "
                   "Faisal Odeh, a Jordanian traveller off the boat, has mentioned a young Syrian doctor in Tanaris. Ask him what he heard."),
             objectives=[{"type": "dialogue", "topics": ["the_doctor", "the_notebook", "the_camp"]}],
             accept=("The professor from the boat? He looked at me like I'd hit him when I said doctor. Sit down, I'll tell you "
                     "all of it."),
             done=("The camp's on the Caravan Road in northern Tanaris, above the scar where the Amman hub came down. Hard country, "
                   "raptors and hyenas, and further than it looks. Your friend asked me eleven questions, very politely, in order, "
                   "and wrote every answer in a notebook. I hope I've done right, telling him. He went very pale at the last one."),
             line=("You ask, please. I'll listen and write it down. I find I'm not entirely steady, which is unusual."),
             topics={
                 "the_doctor": T(
                     "What did you hear about the doctor?",
                     "A young Syrian woman, a doctor, or near enough, studying in Amman when it happened. She worked in the camp above "
                     "the Amman scar for two years, the only doctor for a hundred miles. Everybody in the camps along the Caravan "
                     "Road knew her. I heard about her from a man she'd stitched up."),
                 "the_notebook": T(
                     "What about her notebook?",
                     "She kept a notebook, the man said, of every hub and every list, with dates, searching for her father. She'd "
                     "walk to a camp on her days off and read their lists and write it all down. Your friend took out his own "
                     "notebook while I was talking, and opened it, and closed it again. He has the same one."),
                 "the_camp": T(
                     "Where's the camp?",
                     "On the Caravan Road in northern Tanaris, above the scar where the Amman hub came down. The people there are from "
                     "Amman, mostly, forty or so who walked away from it, and a nurse from Mexico who runs the sick tent. I haven't "
                     "been there in a year. I heard there was a fever last winter."),
             }),
        dict(id="rq_nizar_caravan_road", title="Through Hard Country", giver="rq_faisal_odeh",
             turn_in="rq_daniela_ortega", zone="Northern Tanaris",
             desc=("The camp where the young Syrian doctor worked is on the Caravan Road in northern Tanaris, above the scar where "
                   "the Amman hub came down. The road runs through hard country, raptors and hyenas and the sun. Nizar walks it very "
                   "straight, with his father's pocket watch running backwards in his waistcoat, winding it every morning. Get him "
                   "to the camp. Daniela Ortega runs the sick tent there."),
             objectives=[{"type": "fight", "target": "rq_nizar_caravan_road", "count": 1,
                          "label": "Get Nizar up the Caravan Road to the camp"}],
             accept=("Safe road, both of you. If you find her, tell her a man on the boat sends his regards."),
             done=("You're asking for the doctor? Then you'd better sit down, both of you, please. Her name was Hala, Hala Haddad, "
                   "and she was the best doctor I've ever worked beside, and my friend. She died last winter, of the fever, treating "
                   "the people who had it. I've got something of hers I've kept for whoever came looking."),
             line=("If you would permit me, I'll walk at the back and keep the order of things. The front is yours."),
             topics={}),
        dict(id="rq_nizar_notebook", title="Twenty One Fourteen", giver="rq_daniela_ortega",
             turn_in="rq_daniela_ortega", zone="Northern Tanaris",
             desc=("The young doctor at the Amman camp was Hala Haddad, Nizar's daughter. She died of a fever last winter, treating "
                   "others, and Daniela Ortega, the nurse who worked beside her, kept her notebook for whoever came looking. Nizar "
                   "is sitting outside the sick tent with it, reading every page. He hasn't spoken. Ask Daniela about Hala."),
             objectives=[{"type": "dialogue", "topics": ["hala", "the_notebook", "the_watch"]}],
             accept=("Come and sit with me. I'll tell you about her, and you can tell him whatever of it he wants to hear, later."),
             done=("He finished the last page an hour ago and didn't say anything, and then he took out that old watch of his, the "
                   "one that runs backwards, and he didn't wind it. We all sat and watched it run down. It stopped just after sunset. "
                   "He said he's going back to Booty Bay in the morning, to teach his four children, because Hala would have. I "
                   "wish I'd met him while she was alive. She talked about him every day."),
             line=("I should like to read it all, please, every page, in order. Don't let anybody hurry me."),
             topics={
                 "hala": T(
                     "What was Hala like?",
                     "Clever, stubborn, funny, always explaining things in order, like a proof, which drove the patients mad and made "
                     "them laugh. She ran this camp's sick tent for two years with nothing, and saved more people than I can count. "
                     "She caught the fever last winter, nursing the people who had it. She wouldn't stop working until she fell."),
                 "the_notebook": T(
                     "What's in her notebook?",
                     "Every hub she could reach and every list she could read, with dates, for two years, on her days off. Every page "
                     "has his name at the top, Nizar Haddad, mathematics teacher, Hamburg. She was looking for him exactly the way he "
                     "was looking for her. They kept missing each other, sometimes by a week."),
                 "the_watch": T(
                     "What's Nizar doing now?",
                     "Reading, very slowly, page by page, in order, with his finger under every line. He's got his father's watch out "
                     "on the bench beside him, the one that runs backwards. Every morning since he came he's wound it. This morning "
                     "he didn't."),
             }),
    ],
)

# =====================================================================================================================
# YUSUF AL-RAWI (Venomancer 48, the Bloodsail Anchorage). Goal: to find his family, and to open his dispensary. A pressed
# Iraqi boy at the Anchorage whispers that he crewed a ship that carried a family from Basra to a camp on the far coast,
# a mother, three tall sons and a girl who counted everything; the Bloodsail won't let him go; the boy got out and the
# ship's log found; the log followed to the camp. Ending (profile): all of them; Zainab, seventeen, running the camp's
# medicine tent with labels in her own hand, exactly like his; he checks her doses and every one is right; "I told
# everyone I was certain", "you always do, and it's insufferable"; the dispensary opened at the camp. Happy. (The log is
# Quartermaster Renn's; the camp is in Cedar Hollow on the Forgotten Coast.)
# =====================================================================================================================
RECRUITS["yusuf_venomancer"] = dict(
    level=48,
    ask=("Sit, sit, please. A boy in the pressed crews here, from Basra, whispered something to me while I was dosing him, about a "
         "ship and a family. The Bloodsail won't let him go, and his quartermaster keeps the logs. I'd like him out, and I'd "
         "like that log. You'll help, inshallah."),
    after=("Every dose right, every label in her own hand, and she made me check them all twice to be sure I was proud. I "
           "told everybody I was certain, and Suhad says I always do, and it's insufferable, and she's right. The dispensary "
           "opens at sunrise, and Zainab runs it when I'm out. Sit, habibi, have some tea."),
    people=[
        ("rq_haidar_jabbar", "Haidar Jabbar", "Ratchet", 58, 46, "human", "male", 1,
         "I can't stop looking at the sea, sorry. Three years on their ships, and now it's only water again."),
        ("rq_zainab_alrawi", "Zainab Al-Rawi", "The Forgotten Coast", "Cedar Hollow", None,
         "human", "female", 2,
         "Medicine tent, labels on the left, doses on the right, and don't touch anything I haven't labelled. Sit down there."),
    ],
    fights={},
    quests=[
        dict(id="rq_yusuf_log", title="The Quartermaster's Log", giver="rq_andre_beckford", turn_in="rq_haidar_jabbar",
             zone="The Crossing",
             desc=("Yusuf ran his own pharmacy in Basra for nineteen years, with a wall of drawers and a queue that was a social "
                   "occasion, and his daughter Zainab did her homework behind the counter counting pills on his brass tray. Here he "
                   "doses the pressed crews and the prisoners at the Bloodsail Anchorage, because nobody else will. He talks about "
                   "his wife and children in the present tense, and he's certain he'll see them again. Now a pressed boy from Basra "
                   "has whispered to him about a ship that carried a family to a camp on the far coast. Quartermaster Ilsa Renn "
                   "keeps the boy's papers and the ship's logs, so get the boy out and the log with him, and take him to Ratchet."),
             objectives=[{"type": "kill", "target": "Quartermaster Ilsa Renn", "count": 1, "zone": "the_bloodsail_anchorage",
                          "label": "Take the logs from Quartermaster Ilsa Renn"}],
             accept=("You're going into the Anchorage? I was in their hold two years, at the Raider, and I'd know that quartermaster's voice anywhere. "
                     "Get the boy out, and bring him to me in Ratchet. We look after the pressed ones here, now."),
             done=("I'm out, I'm out, and I'm in Ratchet, and I keep looking at the sea. Thank you, and thank the doctor, he dosed me "
                   "every day for a year without being asked. You've got the log, I can see it under his arm. He's been reading the "
                   "same page for ten minutes. Ask me about the ship, please, I'll tell you everything."),
             line=("Quietly, please, and quickly. I'll keep anyone hurt on their feet, and you keep the quartermaster busy."),
             topics={}),
        dict(id="rq_yusuf_whisper", title="A Girl Who Counted Everything", giver="rq_haidar_jabbar",
             turn_in="rq_haidar_jabbar", zone="Ratchet",
             desc=("Haidar Jabbar is out of the Anchorage and in Ratchet, after a year pressed on Bloodsail ships, and Yusuf has "
                   "the quartermaster's log under his arm. Two years ago Haidar crewed a ship that carried a family from Basra down "
                   "to a camp on the far coast. He whispered about them at the Anchorage. Yusuf has read the same page of the log "
                   "for ten minutes now. Hear it from Haidar."),
             objectives=[{"type": "dialogue", "topics": ["the_family", "the_girl", "the_log"]}],
             accept=("Sit down, I'll tell you all of it. I've been waiting a year to tell somebody who'd listen."),
             done=("The Forgotten Coast, Cedar Hollow, where the Feralas forest comes down to the sea. That's where we put them "
                   "ashore, all five, and the log says so too, in the quartermaster's own hand. He's already gone to find a boat, "
                   "with his tray on his back. He told me he was certain. I've never heard anybody sound so certain of anything."),
             line=("Tell him slowly, please. I'm certain, but I'd like to hear it slowly anyway."),
             topics={
                 "the_family": T(
                     "Who did your ship carry?",
                     "A family from Basra, two summers ago, before the Bloodsail took me. A mother, a schoolteacher, very strict with "
                     "us sailors about our manners. Three sons, tall, taller than me, always eating. And a girl, the youngest, who "
                     "counted everything on the ship, the ropes, the barrels, us."),
                 "the_girl": T(
                     "Tell me about the girl.",
                     "Zainab, her name was, and she was always counting, on her fingers, on the deck, on a little tray she'd made out "
                     "of a tin lid. She told me her father was a pharmacist and she was going to be one too. She labelled our "
                     "medicine box for the captain, in her own writing. He kept the labels."),
                 "the_log": T(
                     "What does the log say?",
                     "Passengers, five, a family, Al-Rawi, put ashore at Cedar Hollow on the Forgotten Coast, fare paid in full. "
                     "That's the quartermaster's hand, she wrote everything down. Your friend touched the name with his finger. He "
                     "said, I told you, very quietly, to nobody."),
             }),
        dict(id="rq_yusuf_zainab", title="Every Dose Right", giver="rq_haidar_jabbar", turn_in="rq_zainab_alrawi",
             zone="The Forgotten Coast",
             desc=("The quartermaster's log says the Al-Rawi family was put ashore at Cedar Hollow on the Forgotten Coast two years "
                   "ago, all five of them, fare paid in full. Yusuf found a boat in an afternoon. He's been certain the whole time, "
                   "and he says so calmly, and people believe him while he's in the room. There's a camp in Cedar Hollow now, with "
                   "a medicine tent. Go with him and find out who runs it."),
             objectives=[{"type": "dialogue", "topics": ["the_tent", "the_labels", "the_family"]}],
             accept=("Go on, go and find them, he's already on the boat. Send me word, please. I want to know."),
             done=("He checked every label, every dose, every drawer in my tent, all morning, very slowly, while Mama shouted at "
                   "him to sit down. Every one's right. He told me so twice, and then he sat down on a crate and laughed until he "
                   "cried. He's opening his dispensary here, and I'm to run it when he's out. I've been waiting two years for him "
                   "to come and check my doses."),
             line=("Sit, sit, all of you, I'm only going to look at the labels. I'm certain, I'm certain, and I'd like to look."),
             topics={
                 "the_tent": T(
                     "Who runs this medicine tent?",
                     "I do, Zainab Al-Rawi, seventeen, and I've run it for two years, ever since we landed here and nobody else knew "
                     "how. Every label's in my own hand, every dose counted on a tray I made from a tin lid. My father taught me "
                     "everything behind his counter in Basra. I just kept doing it."),
                 "the_labels": T(
                     "Your labels look like his.",
                     "They're his, near enough, I copied his hand from the labels in his shop since I was six. He saw the first drawer "
                     "and went completely still. Then he started checking them, one by one, out loud, the dose and the date. I held "
                     "my breath for every single one."),
                 "the_family": T(
                     "Is the rest of your family here?",
                     "All of us, all five. Mama teaches the camp's children and terrifies them. Ali, Hassan and Mustafa fish and eat "
                     "everything, and they're taller and thinner than he remembers. Mama says Baba always says he's certain, and "
                     "it's insufferable, and she's been crying since he walked in."),
             }),
    ],
)

# =====================================================================================================================
# REKA FARKAS (Necromancer 51, the Black Strand). Goal: to make something move that's never moved before: a film. A moving
# picture for the children of the Black Strand, who've never seen one; no camera, so a zoetrope, a spinning drum of
# drawings; glass lenses, a gear and black lacquer from dangerous places; the frames: a wooden puppet who wants to be a
# real bird. Ending (profile): shown on the Black Strand by lantern; the puppet flies; the children scream with delight;
# the first thing she's made move here without anything dying first, and she cries; forty showings; a longer one begun,
# and the mannequin's wire given back. Happy. (Lenses from the Glasswall, the gear from the Castout Diggings, the lacquer
# from the hive's resinspitters.)
# =====================================================================================================================
RECRUITS["reka_necromancer"] = dict(
    level=51,
    ask=("Na, I'll tell you my secret, since you're still here. I want to make the children down here a moving picture, "
         "a real one, with nothing dead in it. I need glass, a gear and some very black lacquer from very unpleasant places. "
         "Come and carry things."),
    after=("Forty times they made me show it, forty, and they screamed every time the puppet flew. It's the first thing I've "
           "made move on this world without anything dying first, and yes, I cried, jo, shut up. I've started a longer one. "
           "It has a cat in it."),
    people=[],
    fights={
        "rq_reka_glasswall": dict(
            zone="The Abyssal Sands", sub="The Glasswall", level=52, scales=True,
            waves=[["Glasswall Elemental", "Glasswall Elemental"],
                   ["Hollowing Ooze", "Glasswall Elemental"],
                   ["Glasswall Elemental", "Limestone Crawler", "Glasswall Elemental"]],
            intro=("The Glasswall is a cliff of sand turned to glass, clear in places as a window, and the elementals that live in "
                   "it don't like being chipped. Reka picks out the two clearest pieces with a jeweller's eye, and the wall "
                   "wakes up."),
            between=["Reka's crow flutters round the elementals' heads, a beat behind the music she's humming, and she corrects "
                     "its timing out loud.",
                     "An ooze slides out of the base of the cliff. Reka says its follow-through is terrible, and her dead go "
                     "for it anyway."],
            won=("Reka chips two lenses out of the wall, round and clear, and wraps them in her scarf like eggs. She holds one up "
                 "to the light and looks at you through it, upside down, and laughs."),
            where="the Glasswall in the Abyssal Sands"),
        "rq_reka_diggings": dict(
            zone="The Black Strand", sub="The Castout Diggings", level=53, scales=True,
            waves=[["Castout Digger", "Castout Digger"],
                   ["Castout Slagcaller", "Castout Cutthroat"],
                   ["Hive Resinspitter", "Hive Resinspitter", "Castout Digger"]],
            intro=("The Castout dwarves in the Diggings have a winch with exactly the right gear in it, small and toothed and "
                   "beautifully cut, and they won't sell it. Past their diggings the hive's resinspitters leave pools of black "
                   "lacquer on the rocks. Reka wants both, and she's brought a pot."),
            between=["Reka takes the gear out of the winch while the diggers are still arguing about it, and says, na, that'll "
                     "do nicely.",
                     "The resinspitters come out of the dark. Reka holds her pot out and catches the black spray, cheerfully, "
                     "and her dead do the rest."],
            won=("A gear in Reka's pocket, a pot of black lacquer in her hands, still warm, and a very cross dwarf somewhere "
                 "behind you. She says that's everything, and she's already drawing the first frame in her head."),
            where="the Castout Diggings"),
    },
    quests=[
        dict(id="rq_reka_secret", title="Something That's Never Moved", giver="bs_lookout", turn_in="bs_lookout",
             zone="The Black Strand",
             desc=("Reka made stop-motion films in a studio above a bakery in Budapest for twelve years, one millimetre at a time, "
                   "and her short film about a puppet who wanted to be a real bird won a prize. Her father was a puppeteer, and she "
                   "grew up backstage. Here the patience made her a necromancer, and the first time she raised something, she knew "
                   "exactly where she'd gone wrong with the elbow. Now she wants to make the children of the Black Strand a moving "
                   "picture, a zoetrope, with nothing dead in it. Lookout Longstair knows the children and the Strand, so ask him."),
             objectives=[{"type": "dialogue", "topics": ["the_children", "the_zoetrope", "the_materials"]}],
             accept=("The crow lady's making something for the young ones? Sit down here, and I'll tell you whatever helps."),
             done=("So that's the list, glass from the Glasswall up in the Sands, and a gear from the Castouts' winch, and black "
                   "lacquer from the hive. Three of the worst places on two layers of the world, and she wants all of them for a "
                   "toy. She says it's not a toy, it's a film. I didn't argue, she had a look on her."),
             line=("Ask him, please. I'll only say it's a zoetrope, and he'll think I've raised something called that."),
             topics={
                 "the_children": T(
                     "Are there children on the Black Strand?",
                     "Eleven, from the families who came down to dig and the castouts who've settled. They've never seen the sky most "
                     "of them, let alone a picture show. They follow the crow lady about at a distance, because her dead birds "
                     "fascinate them. Their mothers don't like it, but they don't stop them."),
                 "the_zoetrope": T(
                     "What's a zoetrope?",
                     "She drew it for me in the sand, a drum that spins on a spindle, with slits round the top and drawings inside. "
                     "You look through the slits while it spins, and the drawings move, she says, like they're alive. Nothing "
                     "dead in it, she says, which she seemed to think was the important part. She drew it very carefully."),
                 "the_materials": T(
                     "What does she need to build it?",
                     "Glass lenses, two, clear, to look through, and the clearest glass anywhere is the Glasswall in the Sands. A "
                     "small toothed gear to make the drum turn smooth, and the Castout dwarves have one in their winch. Black "
                     "lacquer for the inside of the drum, and the hive's resinspitters leave pools of it on the rocks. She wants every one of them by the end of the week."),
             }),
        dict(id="rq_reka_glasswall", title="Two Clear Lenses", giver="bs_lookout", turn_in="bs_lookout",
             zone="The Abyssal Sands",
             desc=("Reka's zoetrope needs two lenses of clear glass to look through, and the clearest glass anywhere is the "
                   "Glasswall in the Abyssal Sands, a cliff of sand turned to glass. The elementals that live in the wall don't like "
                   "being chipped. Reka will choose the pieces herself, with a jeweller's eye. Keep the wall off her while she does. "
                   "Bring the lenses back to Lookout Longstair."),
             objectives=[{"type": "fight", "target": "rq_reka_glasswall", "count": 1,
                          "label": "Chip lenses from the Glasswall with Reka"}],
             accept=("Up to the Sands for glass, then. Mind those walls, they've a temper."),
             done=("Two lenses, clear as water, and she's polishing them in her lap with a rag and humming. Now she says she needs "
                   "the gear and the lacquer, both from the far end of the Strand, and both from folk who'll object. I'd take a "
                   "strong arm and a big pot."),
             line=("Hold still, please, no, you, not the wall. The wall can do what it likes."),
             topics={}),
        dict(id="rq_reka_diggings", title="A Gear and a Pot of Black", giver="bs_lookout", turn_in="bs_lookout",
             zone="The Black Strand",
             desc=("The last things Reka needs are a small toothed gear and a pot of black lacquer. The Castout dwarves in the "
                   "Diggings have the gear in their winch, and they won't sell it. Past the Diggings, the hive's resinspitters leave "
                   "pools of black lacquer on the rocks, and spit more of it at anybody nearby. Reka has brought a pot, and a plan "
                   "she says is very simple. Get both and bring her back."),
             objectives=[{"type": "fight", "target": "rq_reka_diggings", "count": 1,
                          "label": "Take the gear and the lacquer with Reka"}],
             accept=("A gear off the Castouts and a pot of bug spit. You've had worse days, I expect. I'm not sure I have."),
             done=("She's built it, there on the Bottom Step, a drum on a spindle, black inside, lenses on the side, and she's "
                   "been drawing frames for three nights straight by lantern. A little wooden puppet who wants to be a real bird, "
                   "she says. She's showing it tonight, to the children. You'll want to be there."),
             line=("The gear first, then the lacquer, then we run. Jo, very simple, nobody panic."),
             topics={}),
        dict(id="rq_reka_showing", title="The Puppet Who Flew", giver="bs_lookout", turn_in="bs_lookout",
             zone="The Black Strand",
             desc=("Reka built her zoetrope on the Bottom Step and drew the frames for three nights by lantern: a little wooden "
                   "puppet who wants to become a real bird. Tonight she's showing it to the children of the Black Strand, in the "
                   "dark, by lantern, the first moving picture any of them have ever seen. Every child on the Strand has come, and "
                   "most of the mothers. She's been sick with nerves since noon. Watch with them, then ask Lookout Longstair how it went."),
             objectives=[{"type": "dialogue", "topics": ["the_showing", "the_bird", "reka"]}],
             accept=("Come and stand at the back with me. I don't want to miss it, and I don't want the children to see me "
                     "looking."),
             done=("They made her show it forty times, and they screamed every time, and so did I, I'll admit it. She says she's "
                   "drawing a longer one, with a cat in it. I've never seen her look like she did tonight. Thank you for carrying "
                   "her things. She'd never ask anybody twice."),
             line=("Lantern up, drum steady, and everybody look through the slits. Na, here goes nothing, szia, little bird."),
             topics={
                 "the_showing": T(
                     "How did the showing go?",
                     "She spun the drum, and the children looked through the slits, one after another, and the first one screamed so "
                     "loud I went for my axe. It was delight, only delight. Then they all screamed. They made her show it forty "
                     "times, I counted."),
                 "the_bird": T(
                     "What did the picture show?",
                     "A little wooden puppet on strings, flapping its arms on a hill, trying to fly, falling over, trying again. "
                     "Then on the last frames it lifts off the hill and flies away, a real bird. The children cheered it every time "
                     "it flew. So did the mothers, and so did I."),
                 "reka": T(
                     "How's Reka doing?",
                     "She cried, the first time the children screamed, and then she laughed at herself for crying, and then she "
                     "cried again. She told me it's the first thing she's made move on this world without anything dying first. "
                     "Then she took that little wooden doll of hers and put a wire back in its arm. She said it can have its job back now."),
             }),
    ],
)

# =====================================================================================================================
# RAMIRO QUISPE (Primalist 51, Onyxhollow). Goal: to find out what happened to Potosi. Deep below Onyxhollow the Dark Iron
# break into old tunnels that aren't theirs, timbered the way his father timbered, with a Bolivian miners' shrine at a
# junction: part of the Cerro Rico came through underground; down into tunnels slowly collapsing, listening the whole way;
# his shift. Ending (profile): they didn't make it out; the tunnels came through sealed and his shift died in the first
# weeks waiting for a rescue; he brings them up one by one with the Dark Iron and buries them in good stone under
# Onyxhollow with an offering to El Tio; his family were in the city above and he still doesn't know where it landed; the
# names carved over the tunnel mouth. Sad. (The old tunnels open off the Last Water, at the bottom of the Black Strand.)
# =====================================================================================================================
RECRUITS["ramiro_primalist"] = dict(
    level=51,
    ask=("The Dark Iron broke into old tunnels below the Last Water, compadre, timbered like my father timbered, with a "
         "shrine to El Tio at the junction. That's the Cerro Rico. My shift was down there with me. I'm going in, and the rock "
         "is talking. Listen with me."),
    after=("They're out of the dark now, all fourteen, in good stone under Onyxhollow, with coca and a cigarette for El Tio, "
           "the way it's done. Their names are over the tunnel mouth, carved deep. I still don't know where the city landed, or "
           "Rosario, or my girls. Ya, I'll keep listening."),
    people=[],
    fights={
        "rq_ramiro_tunnels": dict(
            zone="The Black Strand", sub="The Last Water", level=53, scales=True,
            waves=[["Blindwater Lurker", "Gloomcap Trampler"],
                   ["Hive Resinspitter", "Blindwater Lurker"],
                   ["Gloomcap Trampler", "Blindwater Lurker", "Hive Resinspitter"]],
            intro=("The old tunnels open off the Last Water, and the timbering is exactly his father's, the same joints, the same "
                   "wedges. Ramiro puts his hand flat on the rock and listens for a long time. Then he says the mountain's "
                   "unhappy, and things have been living in his tunnels."),
            between=["Ramiro lifts the rock itself between you and the lurkers, politely, and the tunnel groans. He swears "
                     "quietly in Spanish and holds the roof up with his other hand.",
                     "Further in, the props are rotten and the ceiling's coming down by inches. Ramiro walks under every one "
                     "first, listening, and tells you exactly where to step."],
            won=("The tunnel's quiet, and the shrine at the junction is just as he remembered, the old clay figure with its horns, "
                 "and the offerings still there, dried. Beyond it lies the drift where his shift was working. Ramiro walks into it "
                 "with his dead lamp held up, out of habit."),
            where="the old Cerro Rico drift below the Last Water"),
    },
    quests=[
        dict(id="rq_ramiro_shrine", title="A Shrine at the Junction", giver="oh_geomancer", turn_in="oh_geomancer",
             zone="Onyxhollow",
             desc=("Ramiro mined silver in the Cerro Rico above Potosi for twenty years, like his father and grandfather, in a "
                   "cooperative that never paid on time, saving so his daughter Maribel could study the mountain instead of dying "
                   "in it. He came through underground with his whole shift down there with him, and he found his way out alone. "
                   "Here the rock answers him, and the Dark Iron of Onyxhollow respect him for it. Now Geomancer Stonesong's diggers "
                   "have broken into old tunnels below the Last Water that aren't theirs. Ask her what they found."),
             objectives=[{"type": "dialogue", "topics": ["the_tunnels", "the_shrine", "the_rock"]}],
             accept=("The listener wants to hear about the old drift? Sit down with me. My diggers came up white, and Dark Iron don't go "
                     "white easy."),
             done=("Go down with him, then, and take my best lamp, his is empty. The props down there are rotten and the ceiling's "
                   "coming in by the inch, and I'll not send diggers in after you. If anybody can hear that rock in time, he can. "
                   "If you find what he thinks you'll find, send for us. We'll help him carry."),
             line=("Ask her, compadre. I already know what the timbering looks like. I want to hear about the shrine."),
             topics={
                 "the_tunnels": T(
                     "What did your diggers find?",
                     "We cut a new drift down past the Last Water and broke straight into somebody else's tunnel. Old timbering, not "
                     "dwarf work, every prop cut and wedged by hand, very neat, very old fashioned. It runs a long way back into the "
                     "rock, further than our lamps reached. The air in it's bad."),
                 "the_shrine": T(
                     "What's at the junction?",
                     "A little shrine, cut into the rock where two tunnels meet, with a clay figure in it, horned, grinning, sitting on "
                     "a stone. There were offerings in front of it, dried leaves and the end of a cigarette. Your friend went very "
                     "still when I said horns. He said its name, El Tio, the uncle."),
                 "the_rock": T(
                     "Is it safe down there?",
                     "No, and I'll not pretend it is. The props have rotted for three years in the damp and the ceiling's coming down "
                     "by inches, and things from the Last Water have moved in. My diggers wouldn't go past the shrine. Your friend "
                     "says the rock will tell him before it moves, and I believe him."),
             }),
        dict(id="rq_ramiro_tunnels", title="Listening to the Rock", giver="oh_geomancer", turn_in="oh_shrine_keeper",
             zone="The Black Strand",
             desc=("The tunnels below the Last Water are part of the Cerro Rico, come through underground, timbered exactly as "
                   "Ramiro's father timbered, with a shrine to El Tio at the junction. The props have rotted and the ceiling's "
                   "coming down by inches, and things from the Last Water have moved in. Ramiro's going in anyway, with his hand on "
                   "the rock, listening. Go in with him, and step only where he tells you. When it's done, Ashkeeper Torvald will "
                   "want to know."),
             objectives=[{"type": "fight", "target": "rq_ramiro_tunnels", "count": 1,
                          "label": "Go down the old drift with Ramiro"}],
             accept=("Bring them up if they're there, listener. We'll help you carry. Every one of them."),
             done=("Fourteen of them, in the drift past the shrine, sitting together against the far wall where the air lasted "
                   "longest. The tunnels came through sealed, and they waited for a rescue that couldn't come. He found his way out "
                   "only because he was in another drift that day. My diggers and I carried them up with him, one by one, all night. "
                   "He wants them buried in good stone, with an offering, and I've said yes."),
             line=("Quiet, please, and step where I step. Ya, the mountain's talking, and it isn't happy."),
             topics={}),
        dict(id="rq_ramiro_names", title="Names Over the Tunnel Mouth", giver="oh_shrine_keeper",
             turn_in="oh_shrine_keeper", zone="Onyxhollow",
             desc=("Ramiro's shift died in the old tunnels in the first weeks, fourteen men he worked beside for twenty years, "
                   "waiting for a rescue that couldn't come. He and the Dark Iron carried them up one by one, and they lie now in good "
                   "stone under Onyxhollow, with an offering to El Tio the way the miners of Potosi do it. His wife and daughters "
                   "weren't underground. They were in the city above, and nobody knows where it landed. Ask Ashkeeper Torvald about "
                   "the burial."),
             objectives=[{"type": "dialogue", "topics": ["the_burial", "the_names", "the_city"]}],
             accept=("Come down to the ash hall. He's finished the carving, and he's sitting there. Sit with him."),
             done=("Our people stood for his, every one of them, and our forgemaster struck the bell fourteen times. He thanked us "
                   "in his own tongue, and then in ours, which he's never spoken. He told me he'll keep listening to the rock for "
                   "his city and his girls. If the stone ever tells me anything of them, I'll send for him first."),
             line=("Tupananchiskama, compadres, until we meet again. I'll stay here a while, if that's all right."),
             topics={
                 "the_burial": T(
                     "How were they buried?",
                     "In good stone, deep under Onyxhollow, in a hall we cut for them ourselves, fourteen niches in a row. He laid each "
                     "one in with his own hands and said a word over him. At the end he put coca leaves and a cigarette in front of a "
                     "clay figure he made himself, for El Tio. We stood with him, all of us."),
                 "the_names": T(
                     "Did he mark the tunnel?",
                     "He carved their names over the tunnel mouth below the Last Water, all fourteen, deep and straight, in the old way, "
                     "and his own name under them, smaller, with a line beside it. It took him two days. Our rune carvers asked to help "
                     "and he let them cut the border. Any digger going down that way reads them now."),
                 "the_city": T(
                     "What about his family?",
                     "His wife and daughters were in the city above the mountain, not in it, he says, and that's the only good thing "
                     "he's found down there. Where the city landed, nobody knows yet. He's going to keep listening. The rock talks to "
                     "him, and he says one day it'll tell him."),
             }),
    ],
)

# =====================================================================================================================
# ELIE KHOURY (Bloodmage 53, Khaz Varun, the Black Hollow). Goal: to train healers, and to see the sea. The Ashclaim ask
# him to teach a class of six; first he needs to see the sea, three years gone; taken to the coast through dangerous
# country, healing everyone on the road; he stands in the surf at sunset. Ending (profile): not the Mediterranean, and
# enough; he stands until dark; it sounds like the Corniche, almost; he asks at every hub on the way back and finds nothing;
# he teaches his six and cooks for them on Sundays, a table of twenty if he can find twenty. Still unknown.
# =====================================================================================================================
RECRUITS["elie_bloodmage"] = dict(
    level=53,
    ask=("The Ashclaim want me to teach six of their healers my way, and I've said yes, habibi. First I need to see the sea. "
         "It's been three years and I'm starting to forget what it sounds like. Take me to the shallows, please, and I'll "
         "heal anybody we meet on the road."),
    after=("It isn't the Mediterranean, and it's enough, and it sounds like the Corniche, almost. My six are learning fast, and "
           "on Sundays I cook for them the way my mother did, and the table's getting longer. Give me your arm a minute, it's "
           "the least frightening thing you'll see down here."),
    people=[
        ("rq_brynja_ashvein", "Healer Brynja Ashvein", "Tempest Shallows", "Ashclaim Landing", None,
         "dwarf", "female", 4,
         "Burns, cuts, crushed fingers and worse, and all of them come up out of the Hollow at once. Sit, and don't bleed on "
         "the clean side."),
    ],
    fights={
        "rq_elie_gate": dict(
            zone="Tempest Shallows", sub="Khaz Varun's Gate", level=55, scales=True,
            waves=[["Gate-Squatter Brawler", "Gate-Squatter Brawler"],
                   ["Gate-Squatter Ashpreacher", "Rubble Basilisk"],
                   ["Gate-Squatter Brawler", "Gate-Squatter Ashpreacher", "Gate-Squatter Brawler"]],
            intro=("The road from the upper halls to the sea runs out through Khaz Varun's Gate, where the squatters camp in the "
                   "rubble and don't let anybody by for free. Elie stops to heal a squatter's child's cut knee before anything "
                   "starts, and the child's father attacks anyway."),
            between=["Elie keeps everyone standing with the blood moving under his hands, calm, talking you through it the way he "
                     "talked nervous patients through a blood draw.",
                     "The ashpreacher brings a basilisk out of the rubble. Elie says, ca va, yalla, gently, and nobody on your "
                     "side falls."],
            won=("The gate's clear. Elie goes back and finishes the squatter child's knee, properly, with a small joke the child "
                 "doesn't understand and laughs at anyway. Then he turns toward the smell of salt on the wind, and walks faster."),
            where="Khaz Varun's Gate, on the road to the sea"),
    },
    quests=[
        dict(id="rq_elie_class", title="Six Healers", giver="rq_brynja_ashvein", turn_in="rq_brynja_ashvein",
             zone="Tempest Shallows",
             desc=("Elie drew blood at a clinic in Achrafieh, in Beirut, for ten years, the one the nervous patients asked for, and "
                   "he saved for medical school in Montpellier for six of them and never quite had enough. He grew up beside the "
                   "sea and rode his motorbike along the Corniche every evening. Here he heals with blood in the upper halls of Khaz "
                   "Varun, and the Ashclaim's healers keep asking him to train them. Now Healer Ashvein has asked him to teach a "
                   "class of six his way. He's said yes, on one condition. Ask her what it is."),
             objectives=[{"type": "dialogue", "topics": ["the_class", "the_condition", "elie"]}],
             accept=("The blood healer sent you about my class? Good, sit, I'll not have him wriggling out of it."),
             done=("So that's the bargain, then. The sea first, and then my six, and he's promised. The road out runs through the "
                   "Gate, where the squatters camp, and then down to the shallows, and none of it's friendly. Get him there and back. "
                   "My six are already arguing about who sits nearest him."),
             line=("Ask her, please. I'll only say yes to everything she wants, and then I'll have twelve students."),
             topics={
                 "the_class": T(
                     "What's the class?",
                     "Six of our healers, young ones, the best I've got, to learn his way of it. He heals with blood and doesn't hurt "
                     "anybody doing it, which every other bloodmage says is a waste. I've watched him close up a man the Hollow had "
                     "opened, in a minute, talking him through it like a barber. I want six more of him."),
                 "the_condition": T(
                     "What's his condition?",
                     "He wants to see the sea first, before he starts, and he says it plain, like it's a medicine. He hasn't seen it "
                     "in three years, he says, and he's starting to forget what it sounds like. He grew up beside it. I'm a dwarf and I "
                     "don't understand it, but I said yes."),
                 "elie": T(
                     "What's Elie like with patients?",
                     "Gentle, calm, never in a hurry, and always a little joke right when it hurts most, so you're laughing when it's "
                     "done. He asks for your arm first, every time, even down here. The frightened ones ask for him by name. I'd "
                     "ask for him myself, if I ever got hurt, which I won't."),
             }),
        dict(id="rq_elie_gate", title="The Road to the Shallows", giver="rq_brynja_ashvein",
             turn_in="rq_brynja_ashvein", zone="Tempest Shallows",
             desc=("The road from Khaz Varun's upper halls to the sea runs out through the Gate, where the squatters camp in the "
                   "rubble and don't let anybody through for free. Elie will stop and heal anybody hurt on the way, including the "
                   "squatters, and he won't be talked out of it. Get him through the Gate. Then the shallows are only a walk away. "
                   "Healer Ashvein will want to know he got there."),
             objectives=[{"type": "fight", "target": "rq_elie_gate", "count": 1,
                          "label": "Get Elie through Khaz Varun's Gate"},
                         {"type": "explore", "target": "Tempest Shallows", "sub": "The Tempest Shallows", "radius": 6,
                          "count": 1, "label": "Stand in the surf with Elie at sunset"}],
             accept=("Mind the Gate, and mind him, he'll stop to bandage the people trying to rob you."),
             done=("He came back up after dark with salt in his hair and sand to the knees, and he didn't say a word for an hour. "
                   "Then he told me it isn't his sea, and it was enough, and it sounded like the Corniche, almost. He's asked me "
                   "for the lists at every hub on the coast road. He starts my six on Monday."),
             line=("A little cut, habibi, that's all, I'll be quick. Yalla, then the road, I promise."),
             topics={}),
        dict(id="rq_elie_sunday", title="A Table of Twenty", giver="rq_brynja_ashvein",
             turn_in="rq_brynja_ashvein", zone="Tempest Shallows",
             desc=("Elie saw the sea, and stood in the surf until dark, and came back and started teaching Healer Ashvein's class "
                   "of six. On the way back he asked at every hub on the coast road for his mother and his sisters, and found "
                   "nothing. He doesn't know if Beirut came through, or the sea with it. It's Sunday now, and something's going on "
                   "in the healers' hall. Ask Ashvein what he's up to."),
             objectives=[{"type": "dialogue", "topics": ["the_six", "the_lists", "sunday"]}],
             accept=("Come up to the healers' hall, it's Sunday, and there's a smell coming out of it I've never smelled."),
             done=("Twenty of us at the table, in the end, my six and their families and two squatters from the Gate and me. He "
                   "cooked all day, food from his home I can't pronounce, and he kept apologising that it wasn't his mother's. He "
                   "says he'll do it every Sunday, if he can find twenty. He'll find them."),
             line=("Sit, sit, everybody, there's more than enough. My mother would say it isn't, but there is."),
             topics={
                 "the_six": T(
                     "How are your six healers doing?",
                     "Better than I dared hope, all six of them, after a week. They're learning to feel the blood move under their "
                     "hands, the way he does, and not to rush it. One of them closed up a digger's arm yesterday without a scar, and "
                     "cried. Elie made a joke and she laughed while she cried."),
                 "the_lists": T(
                     "Did Elie find his family?",
                     "He read every list at every hub on the coast road, on the way back from the sea, and his mother and sisters "
                     "weren't on any of them. He doesn't know if his city came through, he says, or the sea with it. He said it very "
                     "calmly. Then he asked me where he could buy lemons and parsley."),
                 "sunday": T(
                     "What's happening in the hall?",
                     "He's cooking, for my six and anybody else he can find, the way his mother did every Sunday, a table of twenty. "
                     "He's been at it since dawn and the whole Landing can smell it. He says he can't find half of what he needs, so "
                     "he's making it up. Come and eat before the diggers find out."),
             }),
    ],
)

# =====================================================================================================================
# BRUNO TEIXEIRA (Templar 53, the Bulwark, Order of the Pale Flame). Goal: to grow the Order, and bring people out of the
# Crusade. A Scarlet unit preparing to purge a transplant settlement, led by Kleber, a young Brazilian Bruno trained to box
# in the Crusade's camp; Bruno faces him first and asks him to walk away, the way Bruno did; Kleber won't. Ending
# (profile): they fight the way Bruno taught him; Bruno wins and Kleber dies; the settlement saved; Bruno sits with him a
# long time, then tells you about the night of the camp without waiting for Rory; "I should have gone back for him"; forty
# defectors that winter; he still smiles, but less. Sad. (The settlement is near Andorhal; Kleber dies in the words.)
# =====================================================================================================================
RECRUITS["bruno_templar"] = dict(
    level=53,
    ask=("Bora, meu irmao, there's a Scarlet unit getting ready to purge a settlement of newcomers by Andorhal. A kid I taught to box in the Crusade's camp is leading it, Kleber. I want to talk to him first. I want him to walk "
         "away, like I did."),
    after=("Forty of them came over this winter, forty, because they heard what happened by Andorhal. I'm training every "
           "one, and they're terrible, and I love them. I still smile, you know. Less, maybe, but I still smile. Somebody in "
           "the Order has to."),
    people=[],
    fights={
        "rq_bruno_andorhal": dict(
            zone="Western Plaguelands South", sub="Andorhal", level=55, scales=True,
            waves=[["Scarlet Outrider", "Scarlet Outrider"],
                   ["Scarlet Field Chaplain", "Scarlet Outrider"],
                   ["Scarlet Outrider", "Scarlet Field Chaplain", "Scarlet Outrider"]],
            intro=("The Scarlet unit is drawn up on the road outside the settlement, torches lit, and at its head is a young man "
                   "with a boxer's shoulders. Bruno walks out alone, hands open, and asks Kleber to walk away with him, the way "
                   "Bruno did. Kleber says no. Then his men come."),
            between=["Bruno fights like the bell's about to go, all in, and grins at the outriders, and the grin doesn't reach his "
                     "eyes this time.",
                     "The chaplain calls the Light down against him. Bruno takes it full in the chest, shakes his head like a man "
                     "taking a good punch, and keeps walking."],
            won=("The unit's broken and the settlement's standing. Kleber stays, the last one, and squares up to Bruno the way Bruno taught him, chin down, hands high. They fight, and Bruno wins, and Kleber doesn't get up, and Bruno kneels on the "
                 "road beside him and stays there."),
            where="the road outside the settlement by Andorhal"),
    },
    quests=[
        dict(id="rq_bruno_kleber", title="A Kid I Taught to Box", giver="wpl_pf_scout", turn_in="wpl_pf_scout",
             zone="The Bulwark",
             desc=("Bruno fought twenty three heavyweight bouts in small loud halls in Curitiba, and his mother came to every one and "
                   "covered her eyes. Here he joined the Scarlet Crusade in the first months, because they were winning and they took "
                   "in big men, and he walked out beside Rory Callahan the night they burned a transplant camp. He's never talked about "
                   "that night unless Rory does first. Now Scout Wrobel has word that a Scarlet unit is getting ready to purge a "
                   "settlement of newcomers near Andorhal, led by a young man Bruno trained himself. Hear it from the scout."),
             objectives=[{"type": "dialogue", "topics": ["the_purge", "kleber", "bruno"]}],
             accept=("You're going with the big man? Good, somebody should. Sit, I'll tell you what I saw."),
             done=("They march at dawn the day after tomorrow, forty of them, with Kleber at the front. Bruno wants to walk out and "
                   "talk to him before it starts, alone, with his hands open. I told him it's stupid. He said that's what Rory did "
                   "for him once. Go with him, and stand where he can see you."),
             line=("Ask her about Kleber, please. If I ask, I'll start smiling, and she'll think I'm not taking it seriously."),
             topics={
                 "the_purge": T(
                     "What's the Crusade planning?",
                     "A purge of the newcomer settlement on the old farms past Andorhal, a hundred and twenty people, farmers mostly. "
                     "The Crusade calls them tainted because they trade with the Forsaken for medicine. Forty Scarlets, torches, the "
                     "usual. I've seen what's left after the usual."),
                 "kleber": T(
                     "Who's leading the Scarlets?",
                     "A young Brazilian called Kleber, twenty two, big, fast, very proud of his hands. Bruno taught him to box in the "
                     "Crusade's camp, the first winter, before he walked out. He was a scared kid then, Bruno says. Now he's leading "
                     "forty men to burn a farm."),
                 "bruno": T(
                     "What does Bruno want to do?",
                     "Talk to him, before anything starts, alone, hands open, and ask him to walk away, the way Bruno and Rory walked "
                     "away. He says Kleber's a good kid underneath, and that the Crusade taught him everything that isn't. I hope "
                     "he's right. I don't think he is."),
             }),
        dict(id="rq_bruno_andorhal", title="The Way I Taught Him", giver="wpl_pf_scout", turn_in="wpl_pf_flamekeeper",
             zone="Western Plaguelands South",
             desc=("The Scarlet unit marches on the newcomer settlement past Andorhal at dawn, forty men with torches, and Kleber is "
                   "at the front. Bruno means to walk out alone first, with his hands open, and ask Kleber to walk away the way Bruno "
                   "did. If Kleber won't, the settlement has to be held. Stand where Bruno can see you. Afterwards, Flamekeeper "
                   "Callahan will want to hear it from you."),
             objectives=[{"type": "fight", "target": "rq_bruno_andorhal", "count": 1,
                          "label": "Hold the settlement past Andorhal with Bruno"}],
             accept=("Watch his back, and watch the boy's hands. The Crusade taught him the rest."),
             done=("He came back to the Bulwark carrying the boy, and he laid him in our chapel himself. Then he sat down with me in "
                   "the dark and told me about the night of the camp, all of it, before I'd said a word. He's never done that. He "
                   "said he taught Kleber to fight and the Crusade taught him everything else, and that he should have gone back for "
                   "him. I told him he couldn't have. He said he should have anyway."),
             line=("Stay back, please. I'm going to talk to him first, hands open. If he hits me, then you can come."),
             topics={}),
        dict(id="rq_bruno_forty", title="Less, Maybe", giver="wpl_pf_scout", turn_in="wpl_pf_flamekeeper",
             zone="The Bulwark",
             desc=("Bruno saved the settlement past Andorhal, and Kleber died on the road, in a fight Bruno taught him how to have. "
                   "Bruno carried him back to the Bulwark himself. Then he told Rory about the night of the camp, all of it, without "
                   "waiting. Word went round the Crusade's camps of what happened by Andorhal. Rory has something to tell you about "
                   "this winter."),
             objectives=[{"type": "dialogue", "topics": ["the_night", "the_forty", "the_smile"]}],
             accept=("Go and see Rory. He's had a winter like he's never had, and he wants to tell somebody."),
             done=("Forty of them, and every one asked for Bruno by name at the gate. He's training them in the yard every morning, "
                   "with his hands, the way he trains everybody, and he's delighted with every one, however bad. He still smiles. "
                   "Less, maybe, and I think he's earned the right to. Thank you for standing where he could see you."),
             line=("Rory'll tell it better than me, meu irmao. I'll be in the yard with the new ones."),
             topics={
                 "the_night": T(
                     "What happened the night you both left the Crusade?",
                     "Bruno's told it now, so I can. The Crusade burned a camp of newcomers outside Hearthglen, families, because "
                     "somebody said one of them was a cultist. We were both there, in the line, with torches. We put them down and "
                     "walked out the gate, the two of us, and we didn't look back, and we've never been sure it was enough."),
                 "the_forty": T(
                     "What happened this winter?",
                     "Forty Scarlet soldiers walked out of their camps this winter and came to our gate, one or two at a time, in the "
                     "snow. Every one of them had heard what Bruno did by Andorhal, how he asked the boy first, hands open. That's "
                     "the most we've ever had in a year. The Order's bigger than it's ever been."),
                 "the_smile": T(
                     "How's Bruno now?",
                     "Training the forty, every morning, in the yard, with his hands, telling them they're wonderful when they're "
                     "awful. He still smiles, he always will, somebody in the Order has to. It's a bit less than it was, and a bit "
                     "more real. He sits with the boy's grave on Sundays."),
             }),
    ],
)

# =====================================================================================================================
# JOAQUIN DUARTE (Sun Cleric 54, the Bulwark, Order of the Pale Flame). Goal: to find the people he questioned, and to say
# sorry. The last name on his list, Nahuel, seventeen, a transplant the Crusade thought was a spy, questioned for two days;
# into Scarlet country for the records and out with them; Nahuel died in the cells a week after, and his mother is alive
# near the Bulwark. Ending (profile): he tells her everything; she doesn't hit him and doesn't forgive him; she asks what
# Nahuel said in those two days, every word, and he tells her, for hours; she asks him never to come back, and he doesn't;
# he crosses the name off and feels no lighter, and says that's right. Sad. (The records are kept at Northridge.)
# =====================================================================================================================
RECRUITS["joaquin_suncleric"] = dict(
    level=54,
    ask=("There's one name left on my list, che, a boy called Nahuel. I questioned him for two days and I don't know what "
         "happened after. The Crusade keeps its cell records at Northridge. I'd like to go and get them, and I'd like you "
         "with me when I read them."),
    after=("She asked me never to come back, and I won't. I've crossed his name off, and I don't feel any lighter, and that's "
           "right, it shouldn't. Drink some mate with me, dale, it's the one thing from before I'm not ashamed of."),
    people=[
        ("rq_mirta_cayupan", "Mirta Cayupan", "The Bulwark", 74, 72, "human", "female", 13,
         "I mend, I wash, I keep my head down. If you've news of a boy called Nahuel, sit. If you haven't, please go."),
    ],
    fights={
        "rq_joaquin_northridge": dict(
            zone="Western Plaguelands North", sub="Northridge Lumber Camp", level=56, scales=True,
            waves=[["Scarlet Lumberjack", "Scarlet Sawyer"],
                   ["Scarlet Woodsman Archer", "Scarlet Lumberjack"],
                   ["Scarlet Sawyer", "Scarlet Woodsman Archer", "Scarlet Lumberjack"]],
            intro=("The Crusade keeps its cell records in a locked shed at the back of the Northridge camp, away from Hearthglen's "
                   "fires. Joaquin walks in through the gate the way a teacher walks into a classroom, quietly, and asks the "
                   "first Scarlet he sees where the records are kept. The man reaches for an axe."),
            between=["Joaquin fights with his hands and heals with them too, steadily, and he never raises his voice once.",
                     "The archers come down off the stacks. Joaquin takes an arrow meant for you, pulls it out, closes the wound, "
                     "and asks you, gently, to keep going."],
            won=("The shed's open. Joaquin goes through the ledgers by lamplight, one by one, with his finger under every line, "
                 "until he finds the page. He reads it twice. Then he closes the ledger, and puts it under his arm, and says he "
                 "knows where the boy's mother is."),
            where="the records shed at the Northridge camp"),
    },
    quests=[
        dict(id="rq_joaquin_last_name", title="The Last Name", giver="wpl_pf_chaplain", turn_in="wpl_pf_chaplain",
             zone="The Bulwark",
             desc=("Joaquin taught history to fifteen year olds in Rosario for fourteen years, and he was good with the difficult "
                   "ones because he listened. In the Crusade they made him an interrogator for the same reason, and he was good at "
                   "it, and he'll be sorry until he dies. He's writing down the name of everyone he questioned, to find the ones who "
                   "lived and say sorry to their faces. Four found, two who hit him. Chaplain Marchand knows the last name on his "
                   "list, so ask her about it."),
             objectives=[{"type": "dialogue", "topics": ["nahuel", "the_list", "joaquin"]}],
             accept=("He's ready to go after the last one, then. Sit with me. I'll tell you what he told me in confession, the "
                     "parts he asked me to."),
             done=("The records are at Northridge, in a shed at the back of the lumber camp, if they're anywhere. He knows the way, "
                   "God help him, he walked it in red. Go with him, and when he reads that page, stay close. He'll want to read it "
                   "alone, and he shouldn't."),
             line=("Ask her about the boy, please. I'd tell it in a way that makes me sound sorry, and that isn't the point."),
             topics={
                 "nahuel": T(
                     "Who was Nahuel?",
                     "A boy, seventeen, a newcomer from Argentina like Joaquin, who the Crusade decided was a spy for the dead because "
                     "he'd been seen talking to a Forsaken trader. Joaquin questioned him for two days in the cells at Hearthglen. "
                     "Then Joaquin was moved to other work. He's never known what happened to the boy after."),
                 "the_list": T(
                     "What's Joaquin's list?",
                     "Every person he questioned for the Crusade, by name, as best he remembers them, in a notebook he keeps in his "
                     "coat. He's found four who lived and gone to each of them and said sorry, face to face. Two of them hit him. He "
                     "says they were right to."),
                 "joaquin": T(
                     "Has he ever asked to be forgiven?",
                     "Never, not once, not by me and not by God, and I've offered both. He says forgiveness isn't his to ask for, it's "
                     "theirs to give or keep. He wants to say sorry to the right people, that's all. I think it's the most honest "
                     "thing I've ever heard a man say in my chapel."),
             }),
        dict(id="rq_joaquin_northridge", title="The Records Shed", giver="wpl_pf_chaplain", turn_in="wpl_pf_chaplain",
             zone="Western Plaguelands North",
             desc=("The Crusade keeps its cell records in a locked shed at the back of the Northridge lumber camp, away from the "
                   "fires at Hearthglen. Somewhere in them is a page about a boy called Nahuel, the last name on Joaquin's list. "
                   "Joaquin knows the camp, because he walked it in red. Get into the shed with him, and get out with the ledger. "
                   "Stay close when he reads the page."),
             objectives=[{"type": "fight", "target": "rq_joaquin_northridge", "count": 1,
                          "label": "Take the cell records from Northridge with Joaquin"}],
             accept=("Bring him back, and bring back the book. I'll keep the candle lit in the chapel till you do."),
             done=("He brought me the ledger and showed me the page, and he didn't say anything. The boy died in the cells a week "
                   "after Joaquin was moved on, of what they did to him. His mother's alive, in the camp outside our own gate, "
                   "washing and mending, and she's been here a year, and none of us knew. He's going to her today. He asked me not "
                   "to come."),
             line=("I'll read it myself, please, all of it. Stay close, though. I'd like somebody close."),
             topics={}),
        dict(id="rq_joaquin_mirta", title="Every Word", giver="wpl_pf_chaplain", turn_in="rq_mirta_cayupan",
             zone="The Bulwark",
             desc=("Nahuel died in the Crusade's cells a week after Joaquin finished with him, and his mother, Mirta Cayupan, is "
                   "alive in the camp outside the Bulwark's gate, washing and mending. Joaquin went to her today and told her "
                   "everything, who he was and what he did, and that her son died because of the Crusade and because of him. He was "
                   "with her for hours. Now he's gone, and she's sitting alone by her wash tub. Go and see if she'll speak to you."),
             objectives=[{"type": "dialogue", "topics": ["the_telling", "every_word", "never"]}],
             accept=("Go gently, if you go. She didn't throw him out, and she didn't take his hand either."),
             done=("Tell your friend he did what he came to do, and that I meant what I said. He's not to come back, and he won't, I "
                   "could see it. He told me every word my son said in those two days. Nobody else alive could have. I'll keep them, "
                   "and I'll keep the rest of it too, and that's mine, not his."),
             line=("I'll go to her alone, please, so wait here. If I don't come back for a while, that's right too."),
             topics={
                 "the_telling": T(
                     "What did Joaquin tell you?",
                     "Everything, from the beginning, without stopping and without making it smaller than it was. Who he was in the "
                     "Crusade, what he did to my son in those two days, what he was told my son was. He said my son died because of "
                     "the Crusade and because of him, both. He didn't ask me for anything."),
                 "every_word": T(
                     "What did you ask him?",
                     "I asked him to tell me what Nahuel said, those two days, every word, because nobody else alive heard my son's "
                     "last words but him. He told me, for hours, all of it, the brave things and the frightened things and the joke "
                     "my boy made about the soup. I'd have died not knowing that joke. Now I'll know it till I die."),
                 "never": T(
                     "Did you forgive him?",
                     "No, I didn't, and I didn't hit him either, though I thought about it. I asked him never to come back here, and "
                     "he said he wouldn't, and he meant it. He thanked me for listening, which was strange, because he was the one "
                     "who talked. I'll never see him again, and that's how it should be."),
             }),
    ],
)

# =====================================================================================================================
# ASTRID NYSTROM (Starcaller 54, North Felwood). Goal: to see something in this sky nobody's seen. Her map shows one night
# this winter when the stars over Felwood line up, and she thinks something will happen; the night's dangerous, the fel
# creatures out in force; guarding her on a high ridge; at midnight green and violet curtains, an aurora, the first anyone's
# seen. Ending (profile): she cries, which she never does; draws it as fast as she can; a Swedish trader at Talonbranch says
# his cousin Erik talks about a sister who chased the northern lights; a letter; "Are you still alive?"; "barely"; every
# Sunday after. Happy. (The ridge is the rim of Felbrand Crater.)
# =====================================================================================================================
RECRUITS["astrid_starcaller"] = dict(
    level=54,
    ask=("My map says the stars over Felwood line up on one night this winter, ja, and I think something's going to happen. "
         "It's the worst night to be out, because the fel comes up in force. I'd like to watch from the crater rim. Will you "
         "keep things off me while I look?"),
    after=("He wrote back, are you still alive, and I wrote barely, and now we write every Sunday, the way he used to call. "
           "I saw an aurora over Felwood, the first one anybody's seen here, and I didn't need a camera. That's lagom, I think. "
           "That's just enough."),
    people=[
        ("rq_olle_bergqvist", "Trader Olle Bergqvist", "North Felwood", "Talonbranch Glade", None,
         "human", "male", 8,
         "Wool, salt fish and lingonberry jam, if you can believe it, from a Swedish camp up north. The jam's the expensive "
         "one."),
    ],
    fights={
        "rq_astrid_crater": dict(
            zone="North Felwood", sub="Felbrand Crater", level=56, scales=True,
            waves=[["Crater Imp", "Felbrand Hellhound"],
                   ["Felbrand Felguard", "Crater Imp"],
                   ["Felbrand Infernal", "Felbrand Hellhound", "Crater Imp"]],
            intro=("The night the stars line up, Astrid lies on her back on the crater rim in the snow, the way she lay in the snow "
                   "outside Kiruna for twelve winters, with her notebook open on her chest. The fel comes up out of the crater in "
                   "force, just as she said it would."),
            between=["Astrid doesn't move from her back. She looses arrows from the ground without looking away from the sky, and "
                     "every one finds something.",
                     "An infernal comes down out of the dark like a falling star, the wrong kind. Astrid swears in Swedish at the "
                     "light it makes, and tells you to hurry, it's ruining the exposure."],
            won=("At midnight the crater's quiet, and the sky over Felwood lights up in great slow curtains of green and violet, "
                 "moving like cloth in wind. Astrid sits up. She's crying, which she never does, and drawing as fast as she can, "
                 "and laughing, all at once."),
            where="the rim of Felbrand Crater, under the aurora"),
    },
    quests=[
        dict(id="rq_astrid_map", title="The Night the Stars Line Up", giver="fn_talonbranch_captain",
             turn_in="fn_talonbranch_captain", zone="North Felwood",
             desc=("Astrid photographed the northern lights above Kiruna for twelve winters, lying in the snow waiting for the sky to "
                   "do something, and her camera died within a week of landing here, which she found harder than anything. Now she "
                   "maps the new sky by hand, in a notebook the size of a brick. Her brother Erik used to ring every Sunday to ask if "
                   "she was still alive, and every Sunday evening she still stops for the call that doesn't come. Her map says the "
                   "stars over Felwood line up on one night this winter. Captain Swiftbrook knows what that night's like."),
             objectives=[{"type": "dialogue", "topics": ["the_night", "the_rim", "astrid"]}],
             accept=("Astrid's going out on the dark night? Then hear me first, because she won't listen to me about it."),
             done=("She's going whatever I say, then, and I'd rather she went with you than alone. The crater rim's high and open, and "
                   "she'll see the whole sky from there, and everything in the crater will see her. Keep it off her, all night. If "
                   "something does happen up there, I'd like to hear about it."),
             line=("Ask her about the night, please. She'll tell you it's dangerous, and that's fine, I know."),
             topics={
                 "the_night": T(
                     "What's special about this night?",
                     "It's the longest night of the Felwood winter, no moon, the darkest night of the year. The fel creatures come up "
                     "out of the crater and the rot in force on nights like that, and we bar the gate. Astrid says the stars line up "
                     "tonight into something she's never seen. She says she's waited three years for it."),
                 "the_rim": T(
                     "Where will Astrid watch from?",
                     "The rim of Felbrand Crater, the highest open ground in the north of the forest, with the whole sky over it. It's "
                     "also the rim of the crater, where the worst of the fel comes from. She'll be lying on her back in the snow up "
                     "there, looking up, all night. Someone needs to be looking down."),
                 "astrid": T(
                     "What's Astrid like?",
                     "Quiet, patient, deadly with a bow, the best I've seen among the newcomers, because she can wait. She'd rather "
                     "be alone than in company, mostly. Every Sunday evening she stops whatever she's doing for a few minutes and "
                     "looks at nothing. I've never asked why."),
             }),
        dict(id="rq_astrid_crater", title="Green and Violet", giver="fn_talonbranch_captain",
             turn_in="fn_talonbranch_captain", zone="North Felwood",
             desc=("On the darkest night of the Felwood winter, Astrid means to lie on her back on the rim of Felbrand Crater and "
                   "watch the stars line up. The fel creatures will come up out of the crater in force, the way they do on nights "
                   "without a moon. She won't stop looking at the sky for any of them. Keep them off her until midnight. Then see what she sees."),
             objectives=[{"type": "fight", "target": "rq_astrid_crater", "count": 1,
                          "label": "Guard Astrid on the crater rim until midnight"}],
             accept=("Bring her back by dawn. And if the sky does something, remember it for me, I'll be behind the gate."),
             done=("We saw it from the gate, all of us, curtains of green and violet over the whole north of the forest. The druids "
                   "are arguing about what it means, and the scouts are just standing about with their mouths open. Astrid came down "
                   "at dawn with her notebook full and her face wet. There's a trader by the fire this morning who was listening to "
                   "her describe it, and he's gone very pale."),
             line=("Don't talk, please, and don't make any light. If you have to fight, fight in the dark."),
             topics={}),
        dict(id="rq_astrid_barely", title="Barely", giver="fn_talonbranch_captain", turn_in="rq_olle_bergqvist",
             zone="North Felwood",
             desc=("Astrid saw an aurora over Felwood, the first anyone's seen on this world, and she came down from the crater rim "
                   "at dawn and described it at the Talonbranch fire. Trader Olle Bergqvist, a Swede passing through with wool and "
                   "jam from a camp in the north, was listening. He went very pale. Then he asked her what her brother's name was. "
                   "Go and hear it from him."),
             objectives=[{"type": "dialogue", "topics": ["the_cousin", "the_letter", "the_answer"]}],
             accept=("Go and talk to the trader, he's been shaking since breakfast. Something about a cousin."),
             done=("The letter went north with my cart this morning, and the answer came back on the next one, just this. Are you "
                   "still alive? She laughed so hard she had to sit down, and then she wrote back one word, barely, and gave it to "
                   "me. I'll carry every one of them, every Sunday, for nothing. My cousin's been waiting three years for that word."),
             line=("He's from home, I can hear it. Ask him, please, I'm too nervous to understand Swedish right now."),
             topics={
                 "the_cousin": T(
                     "Why did you go pale?",
                     "My cousin Erik lives in the Swedish camp up north, where I buy my jam. Every Sunday evening he stops whatever "
                     "he's doing and talks about his little sister, who chased the northern lights above Kiruna. He used to ring her "
                     "every Sunday, he says, to ask if she was still alive. She's sitting right there."),
                 "the_letter": T(
                     "What did Astrid do?",
                     "She went very quiet and then she wrote a letter, right there at the fire, three lines, and gave it to me to "
                     "carry north. I don't know what it said. I've never seen anybody's hands shake like that writing three lines. I "
                     "rode north the same day."),
                 "the_answer": T(
                     "Did Erik answer?",
                     "He answered on my very next cart, a single line in his own hand, and I knew it was him before I read it. Are you "
                     "still alive, it said, that's all. She laughed till she cried and wrote back one word. Barely, she wrote, and "
                     "she said he'd understand."),
             }),
    ],
)

# =====================================================================================================================
# LUKA PERIC (Stormbringer 54, the Tempest Shallows). Goal: a boat, and to find his family. The Ashclaim offer a small boat
# for a supply run through a storm that's pinned their ships for weeks; you crew; he calls the storm around the boat and
# steers through the middle of it; on the far side a merchant ship battered and sinking, and he takes the crew aboard.
# Ending (profile): the youngest sailor, tall and clumsy, swims like a terrible water polo player: Marko, two years crewing
# merchant ships looking for his father on every coast, because his mother said if Luka was alive he'd be near the sea;
# Ivana runs a konoba in a Croatian camp on the coast, keeping a table by the window; Luka gets his boat and sails it
# there. Happy.
# =====================================================================================================================
RECRUITS["luka_stormbringer"] = dict(
    level=54,
    ask=("The Ashclaim's ships have been pinned in harbour by a storm for three weeks, and they'll give me a boat of my own "
         "if I take a supply run through it. Polako, I know the storm. I'd like a crew of one, and I'd like it to be you."),
    after=("Ivana kept a table by the window for me for two years, in a konoba on the coast, and she made me pay for my wine "
           "the first night, to make a point. Marko still swims like a terrible water polo player. I don't blow the whistle "
           "any more, because I'm home."),
    people=[
        ("rq_dagna_saltbeard", "Harbourmaster Dagna Saltbeard", "Tempest Shallows", "Ashclaim Landing", None,
         "dwarf", "female", 6,
         "Three weeks pinned in harbour by that blow, and the stores are getting thin. If you can sail, I want to talk to you."),
        ("rq_marko_peric", "Marko Peric", "Tempest Shallows", "Ashclaim Landing", None,
         "human", "male", 12,
         "I'm still dripping, sorry. Two years at sea and I still can't swim properly, my father would laugh at me."),
    ],
    fights={
        "rq_luka_storm_run": dict(
            zone="Tempest Shallows", sub="The Tempest Shallows", level=56, scales=True,
            waves=[["Shallows Snapper", "Bargebreaker Crab"],
                   ["Wreckpicker Murloc", "Wreckpicker Murloc"],
                   ["Bargebreaker Crab", "Shallows Snapper", "Wreckpicker Murloc"]],
            intro=("Luka takes the little supply boat out of the harbour into the teeth of the storm, and then he does something "
                   "nobody's seen: he calls the storm down around the boat, close, and steers straight through the middle of it, "
                   "where it's calm. On the far side a merchant ship's going down by the head, and the shallows are full of things "
                   "come for the wreck."),
            between=["Luka holds the tiller with one hand and the storm with the other, swearing at the weather in Croatian, and "
                     "brings the boat alongside the sinking ship as neat as a ferry at a quay.",
                     "The wreckpickers come up the side of the boat for the sailors in the water. Luka tells you to keep them off "
                     "the crew and he'll keep the sea off everybody."],
            won=("Every sailor off the sinking ship is aboard, soaked and shaking, and the last one up the side is a tall, clumsy "
                 "young man who swims like a terrible water polo player. Luka looks at him for a long moment, and lets go of the "
                 "storm, and the tiller, and both of them sit down in the bottom of the boat."),
            where="the storm over the Tempest Shallows"),
    },
    quests=[
        dict(id="rq_luka_offer", title="A Boat of His Own", giver="rq_dagna_saltbeard", turn_in="rq_dagna_saltbeard",
             zone="Tempest Shallows",
             desc=("Luka captained a car ferry, the Marjan, between Split and the islands for fifteen years, in every weather, and "
                   "never let the passengers see him worried. His wife Ivana ran a little tavern on the island of Brac, and their son "
                   "Marko played water polo, badly, and Luka never missed a match. He woke on a beach with the ferry's brass whistle "
                   "in his hand and no ferry. Here the storm found him, and he calls it carefully. Harbourmaster Saltbeard's ships "
                   "have been pinned by a blow for three weeks, and she's made him an offer, so hear it."),
             objectives=[{"type": "dialogue", "topics": ["the_storm", "the_offer", "luka"]}],
             accept=("The weather man sent you? Good, sit down. I'll put it to you plain, the way I put it to him."),
             done=("He's said yes before I finished, and he's already down on the jetty checking the little boat's lines. Crew for "
                   "him, will you? He says one good hand is plenty, and he wants you. If he gets those stores through, the boat's his, "
                   "my word on it."),
             line=("Ask her about the boat, please. I'll only ask about the lines, and she'll think I'm being rude about her boat."),
             topics={
                 "the_storm": T(
                     "What's this storm?",
                     "A blow that's sat across the mouth of the shallows for three weeks and won't move, wind and rain and seas like "
                     "houses. Three of our ships tried and two came back with their masts gone. The stores are getting thin. The "
                     "diggers are on half rations already."),
                 "the_offer": T(
                     "What's the offer?",
                     "The little supply boat on the end of the jetty, sound and dry, his to keep, if he takes a run of stores through "
                     "that storm to the camps up the coast and back. I'd not ask anybody else. He's the only one I know who calls the weather instead of waiting for it. I'd give him two boats if I had them."),
                 "luka": T(
                     "What do you make of Luka?",
                     "Steady, the steadiest man on this coast, and he knows exactly how much of it's practice. He's taught my crews to "
                     "read a sky before it reads them. Every evening he blows an old brass whistle, once, at the same time. I asked him "
                     "why, and he said it's for the last ferry."),
             }),
        dict(id="rq_luka_storm_run", title="Through the Middle of It", giver="rq_dagna_saltbeard",
             turn_in="rq_marko_peric", zone="Tempest Shallows",
             desc=("Luka is taking the little supply boat out through the storm that's pinned the Ashclaim's ships for three weeks. "
                   "He means to call the storm down around the boat and steer through the middle of it, where it's calm, the way "
                   "nobody else could. You're his crew. Keep anything that comes over the side off the boat, and do what he says, "
                   "when he says it. Bring back whoever you find out there."),
             objectives=[{"type": "fight", "target": "rq_luka_storm_run", "count": 1,
                          "label": "Crew for Luka through the storm"}],
             accept=("Good luck, and bring my boat back. Well, his boat, if you bring it back."),
             done=("He knew me before I'd got my breath. I'm Marko, his son, and I've crewed merchant ships for two years, on every "
                   "coast, because Mama said if Papa was alive he'd be near the sea. Then our ship went down in that storm, and the "
                   "boat that came for us was his. Give us a minute, please. I've got a lot to tell him, and I can't stop crying."),
             line=("Hold on, and stay low. Ajme, here's the bura. Polako, polako, we go through the middle."),
             topics={}),
        dict(id="rq_luka_konoba", title="A Table by the Window", giver="rq_marko_peric", turn_in="rq_marko_peric",
             zone="Tempest Shallows",
             desc=("The youngest sailor off the sinking merchant ship was Marko, Luka's son, who's been crewing ships on every coast "
                   "for two years looking for his father. Luka sat down in the bottom of the boat with him and didn't let go. Now "
                   "they're both on the jetty at Ashclaim Landing, with Luka's new boat tied up beside them. Marko has news of his mother, and he's bursting with it. Ask him what he knows."),
             objectives=[{"type": "dialogue", "topics": ["ivana", "the_table", "the_boat"]}],
             accept=("Come and sit with us on the jetty. Papa's checking the lines again, and he's not even pretending he isn't "
                     "crying."),
             done=("We sail tomorrow, the three of us if you want to come, me and Papa and his boat. He hasn't blown the whistle "
                   "tonight, the first evening he's missed in three years. He says he doesn't need to call the last ferry home any "
                   "more. Mama's going to make him pay for his wine, I know her."),
             line=("Marko, sit, sit down with me, you're dripping on my new boat. Ajme, look at you."),
             topics={
                 "ivana": T(
                     "Where's your mother?",
                     "In a Croatian camp on the coast, three days north, running a little konoba, a tavern, the way she did on Brac. "
                     "She told me two years ago that if Papa was alive he'd be near the sea, so I went to sea to find him. She said "
                     "she'd keep the konoba going till we both came back. She always keeps her word."),
                 "the_table": T(
                     "What's this table by the window?",
                     "In her konoba, there's a table by the window that nobody's allowed to sit at, not even the camp boss. She's kept "
                     "it for Papa for two years, with a glass on it, turned upside down. She says it's the captain's table. She told "
                     "anybody who asked that he'd be along, eventually, and they all laughed."),
                 "the_boat": T(
                     "What's Luka going to do now?",
                     "Sail his new boat north to the camp, the Ashclaim gave it to him like they promised. Three days up the coast, and "
                     "he's already planned the course and read the sky for all of them. He's going to walk into that konoba and sit "
                     "at the table by the window. I've never seen him so frightened of anything."),
             }),
    ],
)

# =====================================================================================================================
# ZOFIA NOWAK (Cultist 55, Western Plaguelands North). Goal: to burn the Cult house where she and her grandmother were
# taken in. She finally says where: a farmhouse in the north of the Plaguelands, still in use, where the Cult takes in
# starving transplants; fought into it, past the dead they've raised to work; one is an old woman with Babcia Halina's
# face, mindless, shuffling cards. Ending (profile): her grandmother didn't die in the Cult's care, she was raised and kept
# working; Zofia lays her to rest with her own hands and the Cult's power, and the old woman goes still holding the cards;
# the farmhouse burned; she keeps the deck; five aces, her grandmother cheated at the last hand; she laughs, and then she
# doesn't. Sad. (The farmhouse is in Gahrron's Withering.)
# =====================================================================================================================
RECRUITS["zofia_cultist"] = dict(
    level=55,
    ask=("No, I'll tell you the place now. A farmhouse in Gahrron's Withering, still taking in starving newcomers, still "
         "using them. That's where they took me and Babcia, the first winter. I'm going to burn it down, and I'd like you "
         "there so nobody talks down to me while I do it."),
    after=("Five aces in that deck, can you believe it, five. She cheated at the last hand, the old witch, even then. I keep "
           "the cards in my coat. The farmhouse is ash, and I'm going to finish my accounting course, and I'm not joking about "
           "either."),
    people=[],
    fights={
        "rq_zofia_farmhouse": dict(
            zone="Western Plaguelands North", sub="Gahrron's Withering", level=57, scales=True,
            waves=[["Withering Cultist", "Withering Ghoul"],
                   ["Cauldron Sludge", "Withering Cultist"],
                   ["Withering Ghoul", "Withering Cultist", "Withering Ghoul"]],
            intro=("The farmhouse in Gahrron's Withering looks like any farmhouse, with smoke from the chimney and a pot on the "
                   "fire, and a sign on the gate promising food and medicine to anybody hungry. Zofia tears the sign off the gate "
                   "without slowing down. The Cult's people come out of the barn, and their dead come with them."),
            between=["Zofia uses what the Cult taught her with grim efficiency, against the people who taught it, and swears in "
                     "Polish the whole time.",
                     "The dead workers come out of the fields, shuffling, with their tools. Zofia looks at every face as it comes, "
                     "quickly, the way you check a crowd for somebody."],
            won=("The Cult's people are dead and the barn's open. Inside, sitting at a table, is an old woman in a grey dress, "
                 "dead and raised, shuffling a deck of cards over and over without knowing why. Zofia stops in the doorway. She "
                 "says one word, babcia, very quietly, and the old woman doesn't look up."),
            where="the Cult's farmhouse in Gahrron's Withering"),
    },
    quests=[
        dict(id="rq_zofia_where", title="She Says Where", giver="wpln_pf_sister", turn_in="wpln_pf_sister",
             zone="Western Plaguelands North",
             desc=("Zofia answered insurance calls in Lodz for eight years, people shouting at her about things she couldn't fix, "
                   "while she studied accounting at night, two exams from finishing. She came through in the first winter with her "
                   "grandmother, Babcia Halina, who'd raised her and cheated at cards every game. They were starving, and the Cult of "
                   "the Damned offered Zofia power and her grandmother food and medicine. Zofia said yes for both of them. Sister "
                   "Crane at the Pale Watch has heard the rest from Zofia, the parts she'll say, so ask her."),
             objectives=[{"type": "dialogue", "topics": ["the_bargain", "the_farmhouse", "zofia"]}],
             accept=("She's finally told you where it is, then. Sit with me, and I'll tell you what she told me. Not the first "
                     "year, she won't have that told."),
             done=("Gahrron's Withering, the farmhouse with the sign on the gate, still taking them in. Our scouts have watched it a "
                   "season and never seen anybody come out who went in hungry. Go with her, and stand where she can see you. She'll "
                   "want to do the burning herself."),
             line=("Ask her, please. I'll stand over here and not listen, and if she says anything about the first year, she's lying."),
             topics={
                 "the_bargain": T(
                     "What happened in the first winter?",
                     "She and her grandmother were starving in the snow, and the old woman was sick. The Cult found them and offered "
                     "Zofia power, so she'd never be powerless again, and her grandmother food and medicine. She said yes, for both of "
                     "them. She's never once pretended it was anything but a choice."),
                 "the_farmhouse": T(
                     "Where's the Cult house?",
                     "A farmhouse in Gahrron's Withering, in the north, with a sign on the gate offering food and medicine to anybody "
                     "hungry. It's where the Cult took Zofia and her grandmother in. It's still doing it, she says, taking in starving "
                     "newcomers, putting them to work, alive or not. Our scouts have counted the smoke from its chimney every day for a season."),
                 "zofia": T(
                     "What happened to her grandmother?",
                     "She left Andorhal alone, at night, a year after, with three of their books. They'd told her the winter before "
                     "that her grandmother died in their care, of the sickness. She believes it. She's never let herself look any "
                     "harder at it than that."),
             }),
        dict(id="rq_zofia_farmhouse", title="Shuffling", giver="wpln_pf_sister", turn_in="wpln_pf_sister",
             zone="Western Plaguelands North",
             desc=("The Cult house where Zofia and her grandmother were taken in is a farmhouse in Gahrron's Withering, with a sign "
                   "on the gate offering food and medicine to anybody hungry. It's still taking them in, and putting them to work, "
                   "alive or not. Zofia means to burn it to the ground. The Cult's people and their raised dead will be waiting. Go "
                   "in with her, and stand where she can see you."),
             objectives=[{"type": "fight", "target": "rq_zofia_farmhouse", "count": 1,
                          "label": "Burn the Cult's farmhouse with Zofia"}],
             accept=("Stand where she can see you, all the way in. And whatever's in there, let her decide what to do with it."),
             done=("She brought the old woman out of the barn herself, and laid her down in the field, and put her to rest with her "
                   "own hands and what the Cult taught her. The old woman went still holding the cards. Then Zofia burned the "
                   "farmhouse, and the barn, and the sign, and stood there till it was all ash. Her grandmother didn't die in their "
                   "care. They raised her and kept her working, three years."),
             line=("Don't talk to me in there. Kurwa, I mean it, not one word, whatever happens."),
             topics={}),
        dict(id="rq_zofia_aces", title="Five Aces", giver="wpln_pf_sister", turn_in="wpln_pf_sister",
             zone="Western Plaguelands North",
             desc=("Babcia Halina didn't die in the Cult's care. They raised her and kept her working at the farmhouse in Gahrron's "
                   "Withering for three years, shuffling cards at a table without knowing why. Zofia laid her to rest herself, and "
                   "burned the farmhouse to ash. She came back to the Pale Watch with the deck of cards in her coat. Sister Crane has "
                   "been sitting with her. Ask her how Zofia is."),
             objectives=[{"type": "dialogue", "topics": ["the_rest", "the_deck", "the_laugh"]}],
             accept=("Come in, quietly. She's at my table with the cards. She asked for you."),
             done=("She's asleep at last, in the chair, with the deck in her lap. She told me she's going to finish her accounting "
                   "course, and burn every Cult house in the north, in that order or the other. I believe her about both. Thank you "
                   "for standing where she could see you. She'd never say it herself."),
             line=("Sit down, no, sit, please. I want to show you something about these cards."),
             topics={
                 "the_rest": T(
                     "How did she lay her grandmother to rest?",
                     "With her own hands, in the field outside the barn, and with the power the Cult gave her, the same power, turned "
                     "the other way. She talked to the old woman in Polish the whole time, quietly, like she was tucking her in. The "
                     "old woman went still holding the cards. Zofia didn't take them out of her hands."),
                 "the_deck": T(
                     "What about the cards?",
                     "She took them after, the deck, and she's been shuffling it at my table ever since. An hour ago she counted it, "
                     "out of habit, she says, and found five aces in it, five of them. Her grandmother cheated at cards her whole life, every game, and she taught Zofia to cheat back. Zofia counted it twice more to be sure."),
                 "the_laugh": T(
                     "How's Zofia now?",
                     "She laughed when she found the fifth ace, really laughed, for the first time since I've known her. She said the "
                     "old witch cheated at the last hand, even then. And then she stopped laughing, all at once. I held her hand till "
                     "she let go of mine."),
             }),
    ],
)

# =====================================================================================================================
# SHERIF GAMAL (Venomancer 55, the Royal Hive). Goal: to find Mariam. A sickness from the hive's stings spreading through
# the nearby camps, untreatable; his catalogue has the answer if he can get a sample from the deepest chamber; deep into
# the hive; the sample out, the antidote made, and a party of healers from the south to collect it. Ending (profile): the
# woman leading them, with a pharmacist's bag, tells him exactly which part of his antidote is wrong, and she's right:
# Mariam, two years in the camps, sending notes asking after a pest controller who'd be near things that sting; they fix
# it together; "is the spring wedding still on?"; "it's always spring somewhere". Happy. (The sample is from Hive-Mother
# Ahn'thera; the camps are the Black Strand's.)
# =====================================================================================================================
RECRUITS["omar_venomancer"] = dict(
    level=55,
    ask=("There's a sickness going round the Strand camps from the hive's stings, ya basha, and nobody can treat it. My "
         "catalogue says the answer's in the venom of the Hive-Mother, right at the bottom. Don't swat at anything on the way "
         "down, it only annoys them."),
    after=("She told me my antidote was wrong, in front of everybody, and she was right, and I nearly died laughing. We fixed it "
           "together in an afternoon. I asked her if the spring wedding's still on, and she said it's always spring somewhere. "
           "Maalesh, I'm the happiest man under the ground."),
    people=[
        ("rq_mariam_fawzy", "Mariam Fawzy", "The Black Strand", "The Bottom Step", None,
         "human", "female", 15,
         "Pharmacist, and in charge, and that's not up for discussion. Give me your arm and tell me what bit you."),
    ],
    fights={},
    quests=[
        dict(id="rq_sherif_sickness", title="Half an Antidote", giver="bs_geologist", turn_in="bs_geologist",
             zone="The Black Strand",
             desc=("Sherif fumigated apartment blocks and restaurants in Cairo for fifteen years in his father's pest control "
                   "business, and once a storeroom of the Egyptian Museum, where the beetles were eating a crate marked don't open. "
                   "He was engaged to Mariam, a pharmacist he met fumigating her shop, and the wedding was set for the spring. Here "
                   "venom listens to him, and he says it's the same job. Now a sickness from the hive's stings is spreading through "
                   "the camps on the Black Strand. Noor Haddad has been tracking the cases, so ask her."),
             objectives=[{"type": "dialogue", "topics": ["the_sickness", "the_catalogue", "the_hive_mother"]}],
             accept=("The bug man wants the numbers? Sit down, I've got them all, and none of them are good."),
             done=("Right, then, it's the Hive-Mother, at the bottom of the hive, past everything else. Nobody's been down that far "
                   "and come back. He says the venom will tell him the cure, if he can get it fresh. He's packed three glass jars and "
                   "a sandwich, and he's smiling. I don't understand him at all."),
             line=("Ask her for the cases, please. I want to hear the numbers before I hear the stories."),
             topics={
                 "the_sickness": T(
                     "What's the sickness?",
                     "A sting from the hive's wasps goes bad after a day, fever, swelling, then the blood starts to thicken. Twelve "
                     "cases on the Strand this month, and three dead, two of them children. Nothing we've got touches it. The healers "
                     "from the south have been sent for."),
                 "the_catalogue": T(
                     "What does Sherif's catalogue say?",
                     "He's catalogued every creature in the first chambers of the hive, every sting, every venom, like a survey. He "
                     "says all the wasps' venom comes from the same source, the queen at the bottom, the Hive-Mother. A poison you "
                     "understand is half an antidote, he keeps saying. I've started saying it too."),
                 "the_hive_mother": T(
                     "What's at the bottom of the hive?",
                     "The Hive-Mother, Ahn'thera, at the very bottom, past the warden and the brood nurse and the tunnel king. Nobody's "
                     "reached her and come back up. He needs her venom fresh, from the source. He says it's just a very big wasp."),
             }),
        dict(id="rq_sherif_deepest", title="Just a Very Big Wasp", giver="bs_geologist", turn_in="bs_geologist",
             zone="The Black Strand",
             desc=("Sherif's catalogue says the cure for the hive sickness is in the venom of Hive-Mother Ahn'thera, at the very "
                   "bottom of the Royal Hive, past everything else that lives there. Nobody has been down that far and come back "
                   "up. He's packed three glass jars and a sandwich. He wants the venom fresh, from the source. Go down with him, and "
                   "bring the jars back to Noor Haddad full."),
             objectives=[{"type": "kill", "target": "Hive-Mother Ahn'thera", "count": 1, "zone": "the_royal_hive",
                          "label": "Take venom from Hive-Mother Ahn'thera with Sherif"}],
             accept=("Three jars, full, and the both of you, please. In that order, he says, and I'm not sure he's joking."),
             done=("Three jars full and the both of you back, and I didn't think I'd see either. He made the antidote at my bench in a "
                   "night and it works, the first two cases are already better. The healers from the south arrived at the Bottom Step "
                   "this morning to collect it for the camps. Their leader's looking at his work right now, and he's gone a very "
                   "strange colour."),
             line=("Don't swat, don't panic, don't breathe too loud. It's the same job, ya basha, the bugs are just bigger."),
             topics={}),
        dict(id="rq_sherif_spring", title="It's Always Spring Somewhere", giver="bs_geologist", turn_in="rq_mariam_fawzy",
             zone="The Black Strand",
             desc=("Sherif made the antidote for the hive sickness in a night, from the Hive-Mother's venom, and it works. A party of "
                   "healers came up from the south to collect it for the camps, and they're at the Bottom Step. Their leader is a "
                   "woman with a pharmacist's bag. She's just told Sherif, in front of everybody, which part of his antidote is "
                   "wrong. Go and meet her."),
             objectives=[{"type": "dialogue", "topics": ["the_antidote", "the_notes", "the_wedding"]}],
             accept=("Go on down to the Bottom Step. You'll want to see his face, I promise you."),
             done=("We fixed it together in an afternoon, the way I told him to fix the chemicals in my shop the day we met. He's been "
                   "laughing on and off ever since, and it's very unprofessional, and I don't care. Two years I sent notes to every hub "
                   "asking for a pest controller who'd be near things that sting. Of course he was in a wasp's nest."),
             line=("Mariam, Mariam, ya habibti, it's you, of course it's you, you're telling me I'm wrong."),
             topics={
                 "the_antidote": T(
                     "What was wrong with his antidote?",
                     "Too much of the venom and not enough of the binder, so it works, but it'll make half of them sick for a week. "
                     "I told him so, in front of everybody, the way I told him not to put his chemicals near my stock in Cairo. He "
                     "looked at me and started laughing. He couldn't stop."),
                 "the_notes": T(
                     "How did you end up here?",
                     "Two years in the camps in the south, as their pharmacist, and every month I sent a note to every hub. Looking for "
                     "Sherif Gamal, pest controller, Cairo, probably somewhere near things that sting. When they asked for healers for "
                     "a hive sickness, I volunteered before they'd finished asking. I didn't even pack properly."),
                 "the_wedding": T(
                     "Is the wedding still on?",
                     "He asked me that ten minutes ago, with venom on his hands, in front of the whole camp. The spring wedding, he "
                     "said, is it still on. I told him it's always spring somewhere. He took that as yes, which it was."),
             }),
    ],
)

# =====================================================================================================================
# SANTIAGO RIOS (Runemaster 56, the Ashen Reach). Goal: to design a new rune, and to find his brother. Close to a rune of
# finding that could point the way to someone lost; a rare stone from the Reach's worst ground to cut it into; one perfect
# line after another for a whole night; it glows and points, and he tries it for Julian. Ending (profile): it points far
# away, off the edge of every map, and fades; Julian is out there, nowhere anybody can reach; he decides that means alive;
# the rune cut into his own forearm, a line he can't take back, to glow if he ever gets close; the design given to the
# Ashclaim's smiths so others can look for their lost. Still unknown. (The stone is scoria from the Cinder Flats.)
# =====================================================================================================================
RECRUITS["santiago_runemaster"] = dict(
    level=56,
    ask=("Parce, I'm close to a new rune, a rune of finding, one that points at somebody you've lost. I need a stone good "
         "enough to cut it into, and only one kind will hold it, out on the Cinder Flats, in the worst of it. Come and "
         "help me get it, and then watch me work."),
    after=("It's on my arm now, the rune of finding, the newest line I've got, and it'll glow if I ever get close to him. The "
           "smiths have the design, and three people have already used it, and one of them found her husband. Julian's out "
           "there somewhere, and I've decided that means alive, pues."),
    people=[],
    fights={
        "rq_santiago_cinder_flats": dict(
            zone="The Ashen Reach", sub="The Cinder Flats", level=58, scales=True,
            waves=[["Scoria Fire Elemental", "Sulphur Raptor"],
                   ["Ashplain Basilisk", "Scoria Fire Elemental"],
                   ["Scoria Fire Elemental", "Sulphur Raptor", "Scoria Fire Elemental"]],
            intro=("Out on the Cinder Flats the scoria stone runs in veins through the ash, black and glassy, and the elementals "
                   "grow out of the same veins. Santiago kneels by the best of it with a chisel, tracing lines on it with his "
                   "finger before he cuts. The runes on his arms start to burn as the ground wakes up."),
            between=["Santiago fights with burning runed blades, flashy and precise, every cut a clean line, and he grins while "
                     "he does it.",
                     "A basilisk comes out of the ash haze. Santiago talks you through the burn it leaves, gently, the way he'd "
                     "talk a first timer through a needle."],
            won=("The Flats are quiet. Santiago prises out a slab of scoria the size of a book, black as night with a grain like "
                 "silk, and holds it up to the light. He says it's perfect, pues, perfect, and he kisses it."),
            where="the scoria veins on the Cinder Flats"),
    },
    quests=[
        dict(id="rq_santiago_design", title="A Rune Nobody's Cut", giver="ar_works_assayer", turn_in="ar_works_assayer",
             zone="The Ashen Reach",
             desc=("Santiago tattooed people in a shop in Laureles, in Medellin, for nine years, with a waiting list that ran for "
                   "months, and he put his little brother Julian through a good school in Bogota on it. Here runes started showing up "
                   "in his work within a month, and his arms are proof he worked out how. He's filled three notebooks trying to design "
                   "a rune nobody's cut before, and now he's close: a rune of finding, to point the way to someone you've lost. "
                   "Assayer Halfweight knows every stone on the Reach. Ask her which one will hold it."),
             objectives=[{"type": "dialogue", "topics": ["the_rune", "the_stone", "santiago"]}],
             accept=("The tattooed lad's after stone again? Sit down here, and I'll tell you what I told him, and he won't like it."),
             done=("Scoria, then, from the Cinder Flats, the black glassy stuff with the silk grain, in the worst of the Flats where "
                   "the elementals breed. Nothing else on the Reach will take a line that fine and hold it. Bring me a slab and I'll "
                   "dress it for him. He says he'll cut it in one night, and I don't doubt him."),
             line=("Ask her about the stone, parce. I'll only start drawing on her table, and she hates that."),
             topics={
                 "the_rune": T(
                     "What's a rune of finding?",
                     "He's drawn it for me forty times, a spiral of lines that closes on itself, very fine work. He says if you cut it "
                     "right and hold the name of somebody you've lost in your head, it'll glow and point the way to them. Nobody's ever "
                     "cut one, he says. I'd say nobody's ever been mad enough to try."),
                 "the_stone": T(
                     "Which stone will hold it?",
                     "Scoria, from the Cinder Flats, black and glassy with a grain like silk, the only stone on the Reach that'll take "
                     "a line that fine without cracking. It grows in veins in the worst ground out there, where the fire elementals "
                     "come out of the same veins. You'll need a good slab, the size of a book. I'll dress it myself when you bring it."),
                 "santiago": T(
                     "Who's he hoping to find?",
                     "His little brother, Julian, he says, at a school in Bogota when the worlds joined, a long way from their mother. "
                     "He paid for that school with nine years of tattoos and never once complained, his cousin told him, and he "
                     "told me. He doesn't talk about the brother much. He draws, mostly."),
             }),
        dict(id="rq_santiago_cinder_flats", title="Scoria", giver="ar_works_assayer", turn_in="ar_works_assayer",
             zone="The Ashen Reach",
             desc=("The only stone on the Ashen Reach that'll hold a rune of finding is scoria, black and glassy with a grain like "
                   "silk, and it grows in veins in the worst of the Cinder Flats, where the fire elementals breed out of the same "
                   "rock. Santiago needs a slab the size of a book. He'll choose it himself, tracing lines on it before he cuts. "
                   "Keep the Flats off him while he does. Bring the slab back to Assayer Halfweight."),
             objectives=[{"type": "fight", "target": "rq_santiago_cinder_flats", "count": 1,
                          "label": "Cut scoria from the Cinder Flats with Santiago"}],
             accept=("A slab the size of a book, no cracks, and don't drop it. I'll know if you've dropped it."),
             done=("A beautiful slab, and I dressed it for him, and he cut it last night, all night, one line after another, without "
                   "a single mistake I could see. At dawn it started to glow. He held it in his hands and said his brother's name, and "
                   "it pointed. Then he sat down very suddenly. Go and see him, please."),
             line=("Every line's a line you can't take back, parce, so don't rush me. Bacano, here they come."),
             topics={}),
        dict(id="rq_santiago_finding", title="A Line He Can't Take Back", giver="ar_works_assayer",
             turn_in="ar_works_assayer", zone="The Ashen Reach",
             desc=("Santiago cut the rune of finding into the scoria in a single night, one perfect line after another, and at dawn "
                   "it glowed. He held it and said his brother's name, and it pointed. Then he sat down very suddenly, and he hasn't "
                   "said much since. Assayer Halfweight was with him when it happened. Ask her where it pointed."),
             objectives=[{"type": "dialogue", "topics": ["where_it_pointed", "the_forearm", "the_design"]}],
             accept=("Come to the works, he's still there. He's not sure if it's good news, and neither am I."),
             done=("He's given me the design, all three notebooks of it, for the smiths, so anybody who's lost somebody can cut one "
                   "and look. Three people have asked already. He says it's the best thing he's ever drawn, and that it isn't his any "
                   "more, and that he likes that. I've never seen a man give something away so happily and look so sad."),
             line=("It pointed, parce, it pointed. Ask her where, please, I can't say it right yet."),
             topics={
                 "where_it_pointed": T(
                     "Where did the rune point?",
                     "Far away, off the edge of every map anybody has, out past the sea and the ice and whatever's beyond them. It "
                     "glowed bright for a breath, pointing out over the water, and then it faded, slowly, like a coal going out. "
                     "That's not nothing, he says. It means he's somewhere."),
                 "the_forearm": T(
                     "What did Santiago do then?",
                     "He took his needle and cut the rune of finding into his own forearm, right there at my bench, a new line among all "
                     "the others. He says it'll glow if he ever gets close to his brother, wherever that is. It took him four hours and "
                     "he never flinched once. He talked to me the whole time, about his brother."),
                 "the_design": T(
                     "What's he doing with the design?",
                     "Giving it away, to the Ashclaim's smiths, so anybody can cut a rune of finding for the people they've lost. He "
                     "says nobody should have to cut it alone in the dark the way he did. The first woman who used one found her "
                     "husband, three camps away. Santiago cried harder about that than about his own."),
             }),
    ],
)

# =====================================================================================================================
# EMILIANO VARGAS (Pyromancer 56, Cinderwharf). Goal: a real show, in a real tent. A goblin circus comes through
# Cinderwharf, and the ringmaster will give him the main slot if he brings something nobody's seen: a fire act with real
# dragonfire; somewhere dangerous to study a dragonkin's flame closely enough to learn it; on the night, the tent full.
# Ending (profile): he breathes dragonfire in the shape of a dragon and the tent screams; in the front row a woman and four
# young women cheering louder than anyone; a sister saw a poster in a camp down the coast; "you should've been careful",
# "I was"; he joins the circus with his family in the wagon behind. Happy. (The drakes are on the Emberdeep Approach.)
# =====================================================================================================================
RECRUITS["emiliano_pyromancer"] = dict(
    level=56,
    ask=("Orale, carnal, there's a goblin circus in Cinderwharf with a real tent, and the ringmistress says the main slot's "
         "mine if I can show her dragonfire, real dragonfire, the gold kind. So I need to go and look at a drake breathing, very closely. "
         "You'll come, it'll be a show."),
    after=("Mama said I should've been careful, and I showed her my hands, and she cried anyway. The girls are learning to "
           "juggle, badly, and the wagon's a disaster. I'm in a real tent, carnal, every night, and they pay to get in. Clap, "
           "would you? I like it when you clap."),
    people=[
        ("rq_zazzi_bellweather", "Ringmistress Zazzi Bellweather", "Cinderwharf", 40, 40, "goblin", "female", 8,
         "Roll up, roll up, the greatest show under any sky! Tickets are a silver, sugar, and that's a bargain."),
        ("rq_elvira_vargas", "Dona Elvira Vargas", "Cinderwharf", 44, 40, "human", "female", 19,
         "Tamales, if anybody's hungry, and I've got four daughters to sell them, so don't argue. Sit and eat."),
    ],
    fights={
        "rq_emiliano_drakes": dict(
            zone="The Ashen Reach", sub="The Emberdeep Approach", level=58, scales=True,
            waves=[["Calderaborn Drake", "Ventborn Flame Spirit"],
                   ["Calderaborn Drake", "Crag Earth Elemental"],
                   ["Calderaborn Drake", "Calderaborn Drake", "Ventborn Flame Spirit"]],
            intro=("The drakes of the Emberdeep Approach breathe fire gold and scarlet, and Emiliano wants to see it from close "
                   "enough to learn it, which is very close indeed. He walks straight up to the first one with his arms out, "
                   "like he's stepping into a ring. The drake obliges."),
            between=["Emiliano stands in the drake's breath a heartbeat longer than anybody sane would, watching how it shapes the "
                     "flame, and comes out grinning with his hands unburned.",
                     "A second drake comes down off the crags. Emiliano tells it, out loud, that its timing's terrible and its "
                     "colour's beautiful, and he learns from both."],
            won=("The Approach goes quiet. Emiliano breathes out, slowly, and the fire that comes out of him is gold and scarlet, in "
                 "the shape of a little dragon that turns once in the air and goes out. He laughs so hard he has to sit down."),
            where="the drakes of the Emberdeep Approach"),
    },
    quests=[
        dict(id="rq_emiliano_circus", title="The Main Slot", giver="rq_zazzi_bellweather", turn_in="rq_zazzi_bellweather",
             zone="Cinderwharf",
             desc=("Emiliano breathed fire at the traffic lights by the zocalo in Oaxaca for eleven years, two minutes a red light, "
                   "for coins from car windows, and helped his mother raise his four sisters on it. Every year he auditioned for the "
                   "travelling circus, and every year they said next year. Here the fire took to him at once, dragon coloured, and "
                   "he's never once burned himself. Now a goblin circus with a real tent has come to Cinderwharf. Ringmistress "
                   "Bellweather has an offer, so hear it."),
             objectives=[{"type": "dialogue", "topics": ["the_offer", "dragonfire", "emiliano"]}],
             accept=("The fire boy's manager, are you? Sit, sit down, sugar, let's talk about the main slot."),
             done=("So that's the deal, dragonfire or nothing. There are drakes on the Emberdeep Approach that breathe it gold and "
                   "scarlet, and if he can get close enough to learn it without getting cooked, the main slot's his. I've already had "
                   "the posters painted with his name on, because I'm an optimist. They're going up and down the coast."),
             line=("Let her talk, carnal, I'll do my hands thing if she needs convincing. Watch, no burns."),
             topics={
                 "the_offer": T(
                     "What's the offer?",
                     "The main slot, sugar, the big finish, under the big top, every night we're in town and every town after. "
                     "Full billing, his name on the posters, a share of the gate. All he has to do is bring me something nobody's "
                     "seen, ever. I've seen a lot."),
                 "dragonfire": T(
                     "What does dragonfire mean?",
                     "A fire act with real dragonfire in it, the gold and scarlet kind, shaped, the way a drake breathes it. Not lamp "
                     "oil, not a trick. He says he can learn it if he watches a drake breathe close enough. I told him that's how most "
                     "people die."),
                 "emiliano": T(
                     "What do you make of Emiliano?",
                     "Cocky, fast, a born talker, and he lit my forge from across the yard on a bet. He's got the best patter I've "
                     "heard on a human. He sends money home on every ship that leaves this port, every week, and he doesn't know "
                     "where home is. I like him."),
             }),
        dict(id="rq_emiliano_drakes", title="Gold and Scarlet", giver="rq_zazzi_bellweather",
             turn_in="rq_zazzi_bellweather", zone="The Ashen Reach",
             desc=("The drakes on the Emberdeep Approach breathe fire gold and scarlet, and Emiliano needs to see it closely enough "
                   "to learn it for Zazzi Bellweather's main slot. Closely enough, in his words, means very close indeed. He's going to "
                   "walk straight up to them with his arms out. Keep the rest of the Approach off him while he studies. Then bring "
                   "him back to the circus in one piece."),
             objectives=[{"type": "fight", "target": "rq_emiliano_drakes", "count": 1,
                          "label": "Study the drakes' fire on the Emberdeep Approach with Emiliano"}],
             accept=("Bring him back with his eyebrows, sugar. The posters show eyebrows."),
             done=("He walked into my tent this morning and breathed a little dragon, gold and scarlet, turning in the air, and my whole "
                   "crew screamed. The main slot's his, tomorrow night, and we've sold every seat. The posters went all the way down "
                   "the coast, to every camp. Get a seat in the front, you've earned it."),
             line=("Watch this, carnal, and don't try it at home. I'm going to stand in it and look."),
             topics={}),
        dict(id="rq_emiliano_front_row", title="The Front Row", giver="rq_zazzi_bellweather", turn_in="rq_elvira_vargas",
             zone="Cinderwharf",
             desc=("Emiliano's show was last night, the main slot, under a full tent. He walked out into the ring and breathed a "
                   "dragon's fire in the shape of a dragon, and the tent screamed. In the front row, cheering louder than anyone, "
                   "were a woman and four young women. Zazzi Bellweather says you should meet them. Find Dona Elvira Vargas."),
             objectives=[{"type": "dialogue", "topics": ["the_poster", "the_show", "careful"]}],
             accept=("Go and say hello to the front row, sugar. They've been crying since the interval."),
             done=("We're going with the circus, all of us, the girls and me, in a wagon behind his. Somebody's got to keep him fed. "
                   "He sent money home every week for three years, he says, on every ship, to nobody. I'll take it all now, every coin, "
                   "and he can start again. Thank you for bringing my boy back from those dragons with his eyebrows."),
             line=("Mama, Mama, and the girls, all of them, ay, carnal, I can't see, there's smoke in my eyes."),
             topics={
                 "the_poster": T(
                     "How did you find him?",
                     "My second girl, Lupita, saw a circus poster on a wall in our camp down the coast, with a fire breather on it and a "
                     "name in big letters. She screamed so loud the whole camp came running. She dragged all of us here, four days on "
                     "the road. I didn't believe it till he walked into the ring."),
                 "the_show": T(
                     "How was the show?",
                     "He breathed a dragon, gold and red, in the shape of a dragon, flying round the tent, and everybody screamed, and I "
                     "screamed loudest. Eleven years he did tricks at a traffic light for coins. Last night three hundred people paid to "
                     "see him. My boy, in a real tent."),
                 "careful": T(
                     "What did you say to him?",
                     "I told him he should have been careful, the way I've told him every day since he was fourteen. He showed me his "
                     "hands, both of them, and said he was. Not a mark on them, eleven years and dragons. I cried anyway, mothers do."),
             }),
    ],
)

# =====================================================================================================================
# MOHAMMED SALEH (Chronomancer 56, Talrendis Landing). Goal: to walk the Drowned Promenade awake. The dream changes: the
# same white street, but now a group of travellers walks it and doesn't come back, and he's sure it'll happen; to the
# Promenade awake for the first time; exactly as in the dream; the travellers found trapped and got out because he knew
# where to look. Ending (profile): a family of Jordanian divers who stayed at his guesthouse four years ago and remember his
# tea; Layla puts them up and he makes breakfast; that night the white street is empty and quiet, and he sleeps through
# for the first time in two years; the dreams are just dreams now, mostly, and he'll help Layla with the laundry. Happy.
# =====================================================================================================================
RECRUITS["mohammed_chronomancer"] = dict(
    level=56,
    ask=("Tfaddal, sit, you look tired. The dream's changed, habibi. Same white street into the sea, but now there are "
         "travellers walking it, and they don't come back. I'm sure it's going to happen, and soon. I'd like to go to the "
         "Promenade awake, for the first time, and find them."),
    after=("I slept all night, can you believe it, right through to the call to prayer. The white street was empty in the dream, "
           "and quiet, and nobody walked it. Rania still takes her tea with two sugars, four years on. I'm helping Layla with the "
           "laundry now, God help me, it's a promise."),
    people=[
        ("rq_rania_qasem", "Rania Qasem", "Talrendis Landing", 40, 40, "human", "female", 16,
         "Four years ago we stayed at a guesthouse in Aqaba where a man made the best tea on the Red Sea. You won't believe "
         "who's pouring it now."),
    ],
    fights={
        "rq_mohammed_promenade": dict(
            zone="East Azshara", sub="The Drowned Promenade", level=58, scales=True,
            waves=[["Promenade Noble", "Drowned Hound"],
                   ["Promenade Handmaiden", "Promenade Noble"],
                   ["Drowned Hound", "Promenade Noble", "Promenade Handmaiden"]],
            intro=("The Drowned Promenade is exactly as he's dreamed it, white stone running down into the sea, and the queen's "
                   "court walking it, drowned and courteous and terrible. Mohammed stops at the top and goes very pale. Then he says "
                   "the travellers are in the third arcade on the left, behind the fountain, and walks straight down toward it."),
            between=["Mohammed sees the court move a breath before it moves, and tells you so, calmly, the way he'd warn a guest "
                     "about a loose stair.",
                     "A drowned noble bows to him, exactly as one does in the dream. Mohammed bows back, out of habit, and then "
                     "says ayb, very firmly, and doesn't let it touch you."],
            won=("Behind the fountain, in the third arcade on the left, a family of travellers is huddled against the wall, soaked "
                 "and frightened, exactly where he said. The mother looks up at Mohammed and says his name, and then she asks him, "
                 "shakily, if he's still making the tea."),
            where="the third arcade of the Drowned Promenade"),
    },
    quests=[
        dict(id="rq_mohammed_dream", title="The White Street", giver="tl_farseer", turn_in="tl_farseer",
             zone="Talrendis Landing",
             desc=("Mohammed ran a twelve room guesthouse for divers in Aqaba with his sister Layla for fifteen years, with a rooftop "
                   "where the guests ate breakfast looking across the Red Sea at Sinai. He remembered every guest's name and how they "
                   "took their tea. He and Layla came through together, and here she keeps the inn at Talrendis Landing. Every night "
                   "he dreams of a white street running into the sea, with the queen's court walking it, and Farseer Windcaller told "
                   "him the dreams are true. Now the dream has changed, and he's frightened, so ask the farseer about it."),
             objectives=[{"type": "dialogue", "topics": ["the_dream", "the_travellers", "the_promenade"]}],
             accept=("The innkeeper's brother has dreamed again. Sit by my fire, and I'll tell you what he told me at dawn."),
             done=("Then go with him to the Promenade, awake, the way he's always wanted and always feared. If the dream's true, and "
                   "his always are, there are travellers on that white street who won't come back without him. He knows where they'll "
                   "be. Trust him on it."),
             line=("Ask him, please. I'll only tell it like a story over breakfast, and he'll want it plainer."),
             topics={
                 "the_dream": T(
                     "What has Mohammed dreamed?",
                     "The same dream as always, the white street running down into the sea at the Drowned Promenade, with the dead "
                     "court of the queen walking it. Only now, he says, there are travellers on it, living ones, walking down toward "
                     "the water. They don't come back. He woke shouting, and Layla came running."),
                 "the_travellers": T(
                     "Who are the travellers?",
                     "A family, he says, a mother and father and two grown children, newcomers, lost on the coast road and gone down "
                     "the wrong stairs. He saw them clearly, their faces and their clothes. He's sure it's going to happen, soon, if it "
                     "hasn't already. His dreams have been right four times out of four."),
                 "the_promenade": T(
                     "What's the Drowned Promenade?",
                     "The old processional way of the drowned city, white stone, running down from the risen district into the sea on "
                     "the east coast. The queen's court still walks it, dead and courteous, and anybody they catch walks with them. "
                     "Mohammed's dreamed it every night for two years. He's never been there awake."),
             }),
        dict(id="rq_mohammed_promenade", title="The Third Arcade", giver="tl_farseer", turn_in="tl_innkeeper",
             zone="East Azshara",
             desc=("The Drowned Promenade runs down into the sea on the east coast of Azshara, white stone, with the queen's dead court "
                   "still walking it. Mohammed has dreamed it every night for two years, and now he's dreamed a family of travellers "
                   "trapped there. He's never been there awake, and he knows exactly where they'll be. Go down with him and get them "
                   "out. Bring everybody back to Layla's inn at Talrendis Landing."),
             objectives=[{"type": "fight", "target": "rq_mohammed_promenade", "count": 1,
                          "label": "Find the travellers on the Drowned Promenade with Mohammed"}],
             accept=("Bring my brother back, please, and anybody he finds. I'll make up the beds. I always make up the beds."),
             done=("You brought them, all four, and my brother, and he's in my kitchen making tea for everyone as if it's the old "
                   "roof in Aqaba. They stayed with us there, four years ago, can you believe it, the Qasems, divers from Amman. Rania "
                   "remembered his tea before she remembered his name. Go and sit with them, I'll bring breakfast."),
             line=("The third arcade on the left, behind the fountain. I know it, I've walked it a thousand times asleep."),
             topics={}),
        dict(id="rq_mohammed_breakfast", title="Two Sugars", giver="tl_innkeeper", turn_in="rq_rania_qasem",
             zone="Talrendis Landing",
             desc=("The travellers Mohammed found on the Drowned Promenade were the Qasems, a family of divers from Amman who stayed "
                   "at his guesthouse in Aqaba four years ago. Layla has put them up at the inn, and Mohammed has been making them "
                   "breakfast all morning on the roof, the way he used to. Rania Qasem remembered his tea before she remembered his "
                   "name. Go and sit with her. She's saved you a glass of tea."),
             objectives=[{"type": "dialogue", "topics": ["aqaba", "the_tea", "the_dream_after"]}],
             accept=("Go up to the roof, they're all up there. I've never seen him so happy, or so tired."),
             done=("He slept last night, Layla says, right through, for the first time in two years. He told us at breakfast the white "
                   "street was empty in his dream, quiet, nobody on it at all. Then he got up and helped Layla with the laundry, without "
                   "being asked, and she nearly dropped the basket. Thank you, for going down there with him."),
             line=("Ahlan wa sahlan, the Qasems, at my table again. Two sugars, Rania, I haven't forgotten."),
             topics={
                 "aqaba": T(
                     "You stayed at his guesthouse?",
                     "Four years ago, two weeks, diving the reef, all four of us. Breakfast every morning on his roof looking over the "
                     "water at Sinai, and he knew our names on the first day and never forgot them. We wrote in his guest book. He says "
                     "he still remembers what we wrote."),
                 "the_tea": T(
                     "What about the tea?",
                     "Sweet, with sage, the best on the Red Sea, two sugars for me, and he remembered after four years and everything that's "
                     "happened. I cried into it. He brought me a second glass without asking, the way he always did. Nobody leaves without "
                     "a second glass."),
                 "the_dream_after": T(
                     "How's Mohammed now?",
                     "He slept through the night, his sister says, for the first time in two years. He told us at breakfast that the white "
                     "street in his dream was empty now, and quiet. He says the dreams are just dreams, mostly. He looked ten years younger "
                     "saying it."),
             }),
    ],
)

# =====================================================================================================================
# TOBIAS KELLER (Paladin 56, Light's Hope Chapel). Goal: to find his crew, and to make Light's Hope's walls hold. Scourge
# massing to attack, and the eastern wall won't hold; the right stone from a quarry deep in Scourge country, fought for and
# hauled back; the wall rebuilt in three days without sleep; the attack; the wall holds. Ending (profile): among the
# Scourge that broke against it, things that had been men, one in a stonemason's apron with the Cologne works crest, and
# three more; his crew came through together into the Plaguelands and the Scourge took them; laid to rest in the chapel yard;
# twelve little faces carved into the cornerstone; "that wall will stand a thousand years, and now he knows why". Sad.
# =====================================================================================================================
RECRUITS["tobias_paladin"] = dict(
    level=56,
    ask=("The Scourge are massing to the east, and the eastern wall won't hold, na ja, I've checked it twice. I can make it "
         "hold, with the right stone. The stone's in the old quarry at the Pestilent Scar. Will you come and help me haul it?"),
    after=("Twelve faces on the cornerstone now, and room for a thirteenth, mine, when it's time. The wall will stand a thousand "
           "years, and I know why now. My choir has eleven in it since the battle. We sing on the wall on Sundays, for them."),
    people=[],
    fights={
        "rq_tobias_quarry": dict(
            zone="Eastern Plaguelands East", sub="The Pestilent Scar", level=58, scales=True,
            waves=[["Scar Bone Construct", "Plague-Rotted Bear"],
                   ["Scar Bone Construct", "Scar Bone Construct"],
                   ["Plague-Rotted Bear", "Scar Bone Construct", "Plague-Rotted Bear"]],
            intro=("The old quarry at the Pestilent Scar still has good grey stone in its face, the best in the east, and the "
                   "Scourge have been building things out of the bones of the dead who worked it. Tobias chooses the blocks by "
                   "knocking on them with his mallet and listening, humming low, and the constructs come for the noise."),
            between=["Tobias stands in front of the cart like a wall, and nothing gets past him to the stone. He says genau, very "
                     "quietly, each time one breaks against him.",
                     "More constructs come up out of the scar. Tobias puts down a block he's carrying, very carefully, so as not to "
                     "chip it, and then he picks up his hammer."],
            won=("The cart's loaded, eleven grey blocks, every one chosen and knocked and listened to. Tobias runs his hand over the "
                 "top block, nods, and says that'll hold. Then he starts pulling the cart himself, toward the chapel, without waiting."),
            where="the old quarry at the Pestilent Scar"),
        "rq_tobias_wall": dict(
            zone="Eastern Plaguelands East", sub="Light's Hope Gate", level=58, scales=True,
            waves=[["Darrowshire Ghoul", "Darrowshire Ghoul"],
                   ["Terrordale Ghoul", "Scar Bone Construct"],
                   ["Darrowshire Ghoul", "Terrordale Ghoul", "Darrowshire Ghoul"]],
            intro=("Three days and nights Tobias rebuilt the eastern wall without sleeping, stone by stone, and on the fourth night "
                   "the Scourge come. They come at the new wall in a tide, and Tobias stands on top of it with his hammer and the "
                   "Light, singing bass under his breath."),
            between=["The ghouls throw themselves at the new stone, and it doesn't move. Tobias says, very quietly, that's good "
                     "mortar.",
                     "A construct batters at the wall's corner. Tobias drops down in front of it and holds it there, a wall in front "
                     "of a wall, until it breaks."],
            won=("The tide breaks and goes back east. The wall's holding, every stone. Tobias climbs down, walks along the foot of it "
                 "among the fallen, checking the mortar out of habit. Then he stops beside one of them, a dead thing in a mason's "
                 "apron, and kneels, and doesn't get up."),
            where="the eastern wall at Light's Hope"),
    },
    quests=[
        dict(id="rq_tobias_wall_check", title="The Eastern Wall", giver="epl_lh_sapper", turn_in="epl_lh_sapper",
             zone="Eastern Plaguelands East",
             desc=("Tobias worked on the crew repairing Cologne Cathedral for sixteen years, twelve men who ate lunch together on the "
                   "roof, replacing stones carved by men who died in the middle ages. He carved a little hidden face into every stone "
                   "he set, and his crew knew and never told. He came through alone into the Plaguelands, and the Argent Dawn took him "
                   "in because he could fix a wall. Now the Scourge are massing to the east, and he says the chapel's eastern wall "
                   "won't hold. Ruth Calloway, the chapel's sapper, agrees with him."),
             objectives=[{"type": "dialogue", "topics": ["the_wall", "the_stone", "tobias"]}],
             accept=("The mason's sent you about the east wall? That's good, so sit down here, and let me show you the cracks."),
             done=("So that's it, grey stone from the old quarry at the Pestilent Scar, eleven blocks, and three days to set them. The "
                   "Scourge will be at the wall in four. He says he won't need to sleep. I believe he means it. Go and haul with him."),
             line=("Ask her about the cracks, please. I'll only tap the wall and look sad, and that won't help."),
             topics={
                 "the_wall": T(
                     "What's wrong with the eastern wall?",
                     "It was thrown up in a hurry in the first year, rubble and bad mortar, and it's been cracking ever since. One good "
                     "push from a crowd of ghouls and it comes down. The Scourge are massing in the east right now. We've got four days, "
                     "maybe five."),
                 "the_stone": T(
                     "What stone does Tobias need?",
                     "Good grey stone, dense, from the old quarry at the Pestilent Scar, the only stone in the east fit to build a wall "
                     "that'll take a siege. Eleven blocks, he says, chosen by him. The Scourge have been using the quarry's dead to make "
                     "their bone things. You'll be hauling under their noses."),
                 "tobias": T(
                     "What's Tobias like?",
                     "Quiet, careful, says very little and all of it true. He'll take an hour over one stone and it'll still be there in "
                     "a hundred years. He's started a choir here with three people in it, and sings bass on the scaffold. I've seen him "
                     "carve something on the back of a stone, once, and he made me promise not to look."),
             }),
        dict(id="rq_tobias_quarry", title="Eleven Grey Blocks", giver="epl_lh_sapper", turn_in="epl_lh_sapper",
             zone="Eastern Plaguelands East",
             desc=("The stone Tobias needs for the eastern wall is in the old quarry at the Pestilent Scar, deep in Scourge country, "
                   "where the Scourge make constructs from the bones of the dead who worked it. He needs eleven blocks of good grey "
                   "stone, and he'll choose every one by knocking on it and listening. Keep the constructs off him and the cart. He says a wall's only as good as what it's made of. Haul it back to Light's Hope."),
             objectives=[{"type": "fight", "target": "rq_tobias_quarry", "count": 1,
                          "label": "Haul stone from the Pestilent Scar with Tobias"}],
             accept=("Eleven blocks, and don't chip them. He'll know, and he'll be very quiet at you about it."),
             done=("Eleven blocks, not a chip on them, and he's already laying the first course. He hasn't sat down since you got back "
                   "and I don't think he will till it's done. The Scourge are three days out. Be here when they come, he'll want you on "
                   "the wall."),
             line=("I'll choose them. You keep the bone things off the cart, please. Genau, that one, listen to it ring."),
             topics={}),
        dict(id="rq_tobias_wall", title="The Wall Holds", giver="epl_lh_sapper", turn_in="epl_lh_brother",
             zone="Eastern Plaguelands East",
             desc=("Tobias rebuilt the eastern wall at Light's Hope in three days and nights without sleeping, eleven grey blocks from "
                   "the Pestilent Scar, every joint exact. On the fourth night the Scourge come for it, in a tide. He'll be on top of "
                   "the wall with his hammer and the Light. Stand on it with him and hold. When it's over, Brother Hart will see to the "
                   "fallen."),
             objectives=[{"type": "fight", "target": "rq_tobias_wall", "count": 1,
                          "label": "Hold the eastern wall at Light's Hope with Tobias"}],
             accept=("Up on the wall with him, and don't come down till it's over. He says it'll hold, and I believe him."),
             done=("The wall held, every stone, and the Scourge broke on it and went back east. Among the dead at its foot were things "
                   "that had been men. One wore a stonemason's apron, with a crest on it I didn't know, and Tobias knew it. He's found "
                   "three more since, the same apron. He's asked me for a corner of the chapel yard."),
             line=("Up you come, and stand where I put you. It'll hold, I promise you, I built it."),
             topics={}),
        dict(id="rq_tobias_faces", title="Twelve Faces", giver="epl_lh_brother", turn_in="epl_lh_brother",
             zone="Eastern Plaguelands East",
             desc=("Among the Scourge that broke against Tobias's wall were four things that had been men, in stonemasons' aprons with "
                   "the crest of the Cologne Cathedral works. His crew came through together, into the Plaguelands, and the Scourge "
                   "took them. He laid them to rest in the chapel yard himself. Brother Hart was with him. Ask him what Tobias did "
                   "next."),
             objectives=[{"type": "dialogue", "topics": ["the_crew", "the_cornerstone", "the_choir"]}],
             accept=("Come to the yard, quietly. He's finished the carving, and he's sitting by it."),
             done=("He says the wall will stand a thousand years, and now he knows why. I believe him. He asked me to keep a space on "
                   "the cornerstone, beside the twelve, for a thirteenth face, his, when it's time, and I said I would. Thank you for "
                   "standing on the wall. He'll never say it, so I'm saying it."),
             line=("Sit with me a while, please. I'm not finished, and I'd like company while I work."),
             topics={
                 "the_crew": T(
                     "Who were the men in the aprons?",
                     "His crew, from the cathedral in Cologne, four of the twelve. They came through together into the Plaguelands, he "
                     "thinks, all twelve, and the Scourge took them in the first winter. He knew the crest on the aprons from across the "
                     "field. He buried the four in the yard, and said the names of all twelve."),
                 "the_cornerstone": T(
                     "What did he carve?",
                     "Twelve little faces, one for each of his crew, on the cornerstone of the eastern wall, the one they couldn't break. "
                     "He carved them all night by lamplight, small and hidden, the way he carved a face into every stone he ever set. "
                     "Each one's different. He told me which was which."),
                 "the_choir": T(
                     "How's Tobias now?",
                     "Quiet, quieter than ever, and steady. His choir's grown since the battle, eleven of us now, and we sing on the wall "
                     "on Sundays, deep and low, for the twelve. He sings bass. He's the best singer we have and he'll never admit it."),
             }),
    ],
)

# =====================================================================================================================
# ISLA FRASER (Witch Hunter 57, Light's Hope Chapel, Order of the Pale Flame). Goal: to find her dad. A Highland voice in a
# camp of Scottish transplants far to the east of the Plaguelands, an old gamekeeper who tells terrible jokes; the road past
# Stratholme cleared shot by shot; the camp, and he's there. Ending (profile): alive, old, very ill, holding on; he laughs
# the big laugh and says he knew she'd come because she never misses; nine days of terrible jokes; he dies on the tenth
# morning with her holding his hand; buried on a hill above the camp that looks a bit like the glen; back on the eastern road,
# laughing at one of his jokes out loud, by herself. Sad. (The camp is at the old Crown Guard Tower; nobody is placed for
# Alasdair, who's told of.)
# =====================================================================================================================
RECRUITS["isla_witchhunter"] = dict(
    level=57,
    ask=("Somebody heard a Highland voice in a camp of Scots out east, past Stratholme, aye. An old gamekeeper who tells "
         "terrible jokes. I'm going tonight, and the road's bad. Breathe slow, stay behind me, and don't waste a shot."),
    after=("He told me a joke about a ferret and a minister on the ninth night, and it was the worst one yet, and I laughed till "
           "I cried. I still laugh at it, out on the road, when nobody's about. He knew I'd come, he said, because I never miss. "
           "Dinnae fash about me, I'm all right."),
    people=[
        ("rq_morven_lindsay", "Morven Lindsay", "Eastern Plaguelands East", "Crown Guard Tower", None,
         "human", "female", 7,
         "Camp healer, for what that's worth out here, and nurse, and cook when the cook's drunk. Sit, you look like you've "
         "walked past Stratholme."),
    ],
    fights={
        "rq_isla_stratholme": dict(
            zone="Eastern Plaguelands West", sub="Stratholme Gates", level=59, scales=True,
            waves=[["Gate Gargoyle", "Gate Gargoyle"],
                   ["Gate Death Knight", "Gate Gargoyle"],
                   ["Gate Death Knight", "Gate Gargoyle", "Gate Death Knight"]],
            intro=("The road east runs right under the walls of Stratholme, where the dead keep the gates, and there's no other way "
                   "round. Isla stops at the edge of it, breathes out slowly, and says aye, here we go. The gargoyles come off the "
                   "walls."),
            between=["Isla doesn't hurry. One breath, one bolt, one gargoyle, and then the next breath. She doesn't waste a single "
                     "one.",
                     "A death knight rides out of the gate. Isla goes very still, the way she'd go still on the hill with a stag below "
                     "her, and the bolt's in its visor before it's halfway."],
            won=("The road's clear past the walls. Isla collects every bolt she can find, wipes each one, and puts it back in the "
                 "quiver. Then she looks east along the road toward the old tower, and you can see her not letting herself hope."),
            where="the road under the walls of Stratholme"),
    },
    quests=[
        dict(id="rq_isla_voice", title="A Highland Voice", giver="epl_lh_ranger", turn_in="epl_lh_ranger",
             zone="Eastern Plaguelands East",
             desc=("Isla stalked deer on a Highland estate above Glen Affric and shot biathlon for Scotland, and the month before the "
                   "worlds joined she qualified for the World Cup. Her dad, Alasdair, the estate's old gamekeeper, who raised her alone "
                   "and taught her to shoot, booked the time off to come and watch. He'd never been abroad. She's the stillest person "
                   "you'll ever meet with a weapon, and she keeps watch on Light's Hope's eastern road. Ranger Dawnreach has heard "
                   "something from a trader, so ask her."),
             objectives=[{"type": "dialogue", "topics": ["the_voice", "the_road", "isla"]}],
             accept=("Isla's asked you to come? Then it's true, what I told her. Sit, and I'll tell you too."),
             done=("She's packing already, and she never packs for anything. The camp's at the old Crown Guard Tower, east past the "
                   "walls of Stratholme, and there's no road round them. If anybody can shoot her way past those gates, it's her. "
                   "Keep up with her, and keep quiet, she'll want to hear it if he laughs."),
             line=("Ask her, aye. I'll only ask the same question twice, and she's already told me once."),
             topics={
                 "the_voice": T(
                     "What did the trader hear?",
                     "A camp of Scots out east, at the old Crown Guard Tower, maybe forty of them, farming the ground nobody else will. "
                     "There's an old man there, the trader said, a gamekeeper from the Highlands, with a laugh you can hear across a "
                     "valley. He tells terrible jokes to anybody who'll stand still. Isla went white when I said gamekeeper."),
                 "the_road": T(
                     "How do we get to the camp?",
                     "East, along the road under the walls of Stratholme, where the dead hold the gates. There's no other way through, "
                     "the hills either side are worse. Gargoyles off the walls and death knights out of the gate. Few go that way, "
                     "and fewer come back."),
                 "isla": T(
                     "What's Isla like?",
                     "Still, the stillest hunter I've ever stood beside, elf or human, and she doesn't miss, not ever. Kind after a fight, "
                     "never during. She's never talked about her family, not once in two years. Tonight she asked me what the old man's "
                     "jokes were like."),
             }),
        dict(id="rq_isla_stratholme", title="Shot by Shot", giver="epl_lh_ranger", turn_in="rq_morven_lindsay",
             zone="Eastern Plaguelands West",
             desc=("The Scottish camp is at the old Crown Guard Tower, east past Stratholme, and the only road runs under the city's "
                   "walls, where the dead hold the gates. Gargoyles come off the walls and death knights ride out of the gate. Isla means "
                   "to clear it shot by shot, one breath at a time. Stay behind her, and keep up. At the camp, ask for the healer."),
             objectives=[{"type": "fight", "target": "rq_isla_stratholme", "count": 1,
                          "label": "Clear the road past Stratholme with Isla"}],
             accept=("Breathe slow, she says, and stay behind her. That's all the advice I've got, and it's good advice."),
             done=("He's here, aye, Alasdair Fraser, the gamekeeper, and he's been asking after a daughter for three years. I've "
                   "got to tell you before she goes in, because she'll not hear it from me. He's old, and he's very ill, and he's been "
                   "holding on, I think, for this. He saw her coming up the road from his window and laughed so loud the whole camp "
                   "heard."),
             line=("Behind me, and quiet. One breath, one shot. Och, here they come, aye."),
             topics={}),
        dict(id="rq_isla_nine_days", title="Nine Days of Terrible Jokes", giver="rq_morven_lindsay",
             turn_in="rq_morven_lindsay", zone="Eastern Plaguelands East",
             desc=("Alasdair Fraser was alive at the Scottish camp, old and very ill, and he'd been holding on. He saw his daughter "
                   "coming up the road and laughed the big laugh she'd wanted to hear for three years, and said he knew she'd come, "
                   "because she never misses. Isla stayed with him. Morven Lindsay, the camp's healer, nursed him the whole time. Ask "
                   "her about it."),
             objectives=[{"type": "dialogue", "topics": ["nine_days", "the_tenth_morning", "the_hill"]}],
             accept=("Come and sit by the fire, it's over now. I'll tell you about it, she's asked me to."),
             done=("She's gone back to Light's Hope, to the eastern road, and she said she'd come back every spring to sit on that hill. "
                   "I heard her laugh this morning as she left, out loud, on her own, at nothing. I think it was one of his. He'd have "
                   "liked that more than anything."),
             line=("Da, it's me. Aye, I know, I never miss. Tell me one of your terrible jokes."),
             topics={
                 "nine_days": T(
                     "How were the nine days?",
                     "She sat with him every hour of them, and he told her terrible jokes the whole time, one after another, the worse the "
                     "better. She laughed at every single one. He hadn't laughed like that since he came, not once. I think he was "
                     "saving it up for her."),
                 "the_tenth_morning": T(
                     "What happened on the tenth morning?",
                     "He went peacefully, just after dawn, with her holding his hand and the window open so he could hear the birds. "
                     "The last thing he said was a joke, and it wasn't finished. She finished it for him, quietly. Then she sat there a long while, holding on."),
                 "the_hill": T(
                     "Where is he buried?",
                     "On the hill above the camp, the high one with the heather and the view east, because she said it looked a bit like "
                     "the glen. She dug it herself and wouldn't let anybody help. She put a stone on it, and his old gamekeeper's knife "
                     "underneath. The whole camp came and stood with her."),
             }),
    ],
)

# =====================================================================================================================
# TARAS KOVALENKO (Witch Hunter 57, Ariden's Watch, with Kashtan). Goal: to stand under the wheel and understand why it's
# here. Through the worst ground in Deadwind to the foot of the wheel, Kashtan leading; he stands under it exactly where he
# stood at the end of every tour for nine years. Ending (profile): nothing happens; no answer, no sign; the one question every
# tourist asked was why, and he never had an answer then either; a photograph in his head, and back out counting heads; he
# stays at the gate, because somebody who knows the wheel by heart should keep people away from it. Still unknown. (Nothing
# here explains the wheel.)
# =====================================================================================================================
RECRUITS["taras_witchhunter"] = dict(
    level=57,
    ask=("I'd like to go and stand under the wheel, once, and see if I understand why it's here. The way to it crosses the worst ground in Deadwind. Kashtan leads, and we step where he steps, bud laska. Don't touch anything that glows."),
    after=("Nothing, no answer, no reason, just the wheel, rusting the way it always did. Every tourist I ever had asked me why, "
           "and I never knew then either. I'll stay on at the gate. Somebody who knows that wheel by heart should be the one keeping "
           "people away from it, dobre."),
    people=[
        ("rq_bohdan_melnyk", "Gate Warden Bohdan Melnyk", "Ariden's Watch", 40, 40, "human", "male", 10,
         "Through the troughs, both feet, both hands, and your boots twice. I don't care who you are, nobody skips the wash."),
    ],
    fights={
        "rq_taras_rupture": dict(
            zone="Deadwind East", sub="The Rupture", level=59, scales=True,
            waves=[["Bloated Walker", "Gorge Slagcrawler"],
                   ["Fused Mass", "Bloated Walker"],
                   ["Many-Armed Thing", "Bloated Walker", "Gorge Slagcrawler"]],
            intro=("The way to the wheel runs through the Rupture, where the ground's gone worst, and Kashtan goes first with his "
                   "nose down, picking a path nobody else could see. Taras follows exactly in his tracks, counting heads out loud. "
                   "Then the things that live in the Rupture come up out of it."),
            between=["Kashtan stops dead and won't go on, and Taras stops with him, and a moment later the ground where you'd have "
                     "stepped bubbles and splits.",
                     "Something with too many arms comes out of the seep. Taras swears in Ukrainian and tells you, very calmly, not to "
                     "let it touch you, whatever you do."],
            won=("The Rupture's quiet. Taras checks the dosimeter on his collar, gives Kashtan a piece of sausage from his pocket, and "
                 "counts heads again. Ahead, over the broken ground, the yellow wheel stands against the sky, rusting, not turning."),
            where="the Rupture, on the way to the wheel"),
    },
    quests=[
        dict(id="rq_taras_tour", title="Stay on the Path", giver="rq_bohdan_melnyk", turn_in="rq_bohdan_melnyk",
             zone="Ariden's Watch",
             desc=("Taras guided tourists through the Chernobyl Exclusion Zone for nine years, from a minibus that smelled of instant "
                   "coffee, and ended every tour under the yellow Ferris wheel in Pripyat that never once turned. His father was a "
                   "liquidator who died of the cleanup. Kashtan, a brown stray he fed at the checkpoint gate, came through with him. "
                   "When the same yellow wheel turned up in Deadwind, he was the first to volunteer for the liquidators' camp. Gate "
                   "Warden Melnyk knows why he's asked for a day off, so ask him."),
             objectives=[{"type": "dialogue", "topics": ["the_wheel", "the_way", "taras"]}],
             accept=("Taras wants to walk to the wheel? Sit, and listen, and then decide if you're mad enough to go with him."),
             done=("Through the Rupture, then, Kashtan in front, and you step where the dog steps, not where you think is safe. He's "
                   "never once asked for a day off in two years, and he's asked for this one. Wash at the troughs on the way back, both "
                   "of you. And the dog."),
             line=("Ask him, please. I'll only give you the tour patter, and you've heard it already, I think."),
             topics={
                 "the_wheel": T(
                     "What's the wheel?",
                     "The yellow wheel, out past the Rupture, the same one that stood in his Zone back on Earth, he says, bolt for bolt. "
                     "It's the only thing from his world anybody's found standing in ours. He told himself it was a coincidence for "
                     "about a day. Then he stopped telling himself that."),
                 "the_way": T(
                     "How do we get there?",
                     "Through the Rupture, the worst ground in Deadwind, where the seep's thickest and the things that live in it are the "
                     "worst we've got. No path, no markers, nothing you can trust. Except the dog, Kashtan, who won't set a paw where the "
                     "ground's gone bad. Taras follows him, and so should you."),
                 "taras": T(
                     "Why does Taras want to go?",
                     "To stand under it, once, where he stood at the end of every tour for nine years, and see if he understands why it "
                     "came here when nothing else did. He's dry about it, the way he's dry about everything. I don't think he expects an "
                     "answer. I think he needs to ask."),
             }),
        dict(id="rq_taras_rupture", title="Step Where the Dog Steps", giver="rq_bohdan_melnyk",
             turn_in="rq_bohdan_melnyk", zone="Deadwind East",
             desc=("The way to the yellow wheel runs through the Rupture, the worst ground in Deadwind, where the seep is thickest and "
                   "the things that live in it are worse than anything else in the pass. Kashtan leads, nose down, and won't set a paw "
                   "where the ground's gone bad. Taras follows exactly in his tracks, counting heads out loud. Step where the dog steps. "
                   "Get through to the wheel."),
             objectives=[{"type": "fight", "target": "rq_taras_rupture", "count": 1,
                          "label": "Cross the Rupture with Taras and Kashtan"},
                         {"type": "explore", "target": "Deadwind East", "target_x": 152, "target_y": 93, "radius": 5,
                          "count": 1, "label": "Stand under the wheel with Taras"}],
             accept=("Step where the dog steps, and count heads with him. Come back the same number you went."),
             done=("Back, the same number, and the dog, and I've watched you all through the troughs twice. He stood under it a long "
                   "time, you say, and nothing happened. Nothing at all. He hasn't said a word since he came through the gate."),
             line=("Stay on the path, everybody, stay together, and don't touch anything. Kashtan, dobre, show us the way."),
             topics={}),
        dict(id="rq_taras_why", title="The Question Every Tourist Asked", giver="rq_bohdan_melnyk",
             turn_in="rq_bohdan_melnyk", zone="Ariden's Watch",
             desc=("Taras stood under the yellow wheel, exactly where he stood at the end of every tour in Pripyat for nine years, and "
                   "nothing happened. No answer, no sign, no reason, just the wheel, rusting, not turning. He walked back out through "
                   "the Rupture counting heads and hasn't said a word since. He's at the troughs now with Kashtan. Ask Melnyk how he "
                   "seems."),
             objectives=[{"type": "dialogue", "topics": ["nothing", "the_question", "the_gate"]}],
             accept=("Come and sit by the troughs. He's talking again, a little, mostly to the dog."),
             done=("He's put his name down for the gate, permanently, the wash troughs and the count, in and out. He says somebody who "
                   "knows that wheel by heart should be the one keeping people away from it. I've never heard a better reason for "
                   "anything. Kashtan's asleep on his feet."),
             line=("It's all right, I'm all right. Bozhe, it looked exactly the same. Let me feed the dog first."),
             topics={
                 "nothing": T(
                     "What happened under the wheel?",
                     "Nothing, he says, nothing at all. He stood exactly where he used to stand at the end of every tour, and looked up, "
                     "and it was just the wheel, rusting, the same as it always was. No sign, no answer. He took a photograph in his head, "
                     "he said, the way he used to for the tourists."),
                 "the_question": T(
                     "What did Taras say about it?",
                     "He said that in nine years of tours, every single tourist asked him the same question at the foot of that wheel, "
                     "why, why here, why this, why did it happen. He never had an answer for any of them, and he hasn't got one now. He says that's almost a comfort. Then he went and fed the dog."),
                 "the_gate": T(
                     "What's he going to do now?",
                     "Stay, at the gate, at the troughs, counting heads in and out, for good. He says somebody who knows the wheel by "
                     "heart should keep people away from it. He's very calm about it. I think it's the calmest I've ever seen him."),
             }),
    ],
)
