"""
World chain: THE LENT COPPER (46-50, thirteen quests). Kyle, 23 Dec 2026: "massive multi-zone and multi-continant quests
too! Like 10+ quest chains for one quest." The two long ones before it (tools/world_chains_long.py) are for level 60, so this
one is for the road up.

Feathermoon Stronghold -> Camp Mojache -> Fourth Peg -> Steamwheedle Port -> Booty Bay -> Thorium Point -> Kargath ->
Hammerfall -> the North Shelf -> Southshore. A copper turns up in a moonwell and won't lie still, and you walk it back the way
it came, one owner at a time. Everybody who's had it gave it away to somebody who needed it more, and nobody can say why they
did. It was lent, a long time ago, by a girl of nine to her big brother on the day he left to guard the camps, and he lent it
through the bars to an orc who'd stopped eating. He never got to bring it back. Funny on the way, and then it isn't.
Added to CHAINS by tools/world_chains_content.py.
"""
from tools.build_underforge_loot import hot, pct, proc
from tools.world_chains_long import ask, carry, fight, slay


def _q(id, title, giver, turn_in, zone, level, desc, objectives, accept, done, **kw):
    return dict(id=id, title=title, giver=giver, turn_in=turn_in, zone=zone, level=level, desc=desc, objectives=objectives,
                accept=accept, done=done, **kw)


def add_copper(CHAINS, T):
    CHAINS["the_lent_copper"] = dict(
        title=("{name}, Who Brought It Back", "Earned carrying one copper home, through every hand that ever held it."),
        items={
            "wc_co_copper": (
                "A Copper With a Notch in It",
                "It's an old Lordaeron copper, worn nearly smooth. Somebody cut a small, careful notch in the edge of it "
                "with a kitchen knife, a long time ago, so that they'd know it again."),
            "wc_co_eye": (
                "Silas's Other Eye",
                "A glass eye, very blue, wrapped in a bit of sailcloth. It's no use to anybody else, and he's told you "
                "eleven different stories about how he lost it."),
        },
        creatures={
            "The Shark That Got Bigger": dict(template="beast_large", level=(47, 47), kit="reef_predator",
                                              sprite="coral_reef_shark", zones=["Southern Stranglethorn"],
                                              subs=["The Drowned Coast"], chance=0.4, boss=True, mult=1.8),
        },
        fights={
            "wc_co_angor": dict(
                zone="Badlands South", sub="Angor Fortress", level=49, scales=False,
                waves=[["Shadowforge Warrior", "Shadowforge Ambusher"],
                       ["Shadowforge Flame Keeper", "Shadowforge Warrior", "Shadowforge Ambusher"],
                       ["Angor Warden", "Shadowforge Flame Keeper"]],
                intro=("The cells are under the fortress, just where Grokk said they'd be, and there are people in them. "
                       "It's a caravan, mostly, and a boy with a mule. The door's a single slab of iron and the key's on "
                       "a hook across the room, where everybody inside can see it. Grokk remembered that hook. Boots "
                       "are coming down the stair."),
                between=["The first two are down. An old woman in the end cell reaches her arm through the bars, "
                         "points up the stair without a word, and holds up three fingers.",
                         "The warden's come himself, with a ring of irons over his shoulder. He's counted the prisoners "
                         "every night for years, and he can see that he's going to be short."],
                won=("You take the key off its hook and the door opens. They go by you one after another, and the boy "
                     "stops to get the mule. The old woman's the last out. She puts her hand in her apron and finds that "
                     "there's nothing there to give you, so she pats your arm, and then she goes up into the light."),
                where="the cells under Angor Fortress"),
            "wc_co_shelf": dict(
                zone="Arathi Central", sub="The North Shelf", level=50, scales=False,
                waves=[["Boulderfist Mauler", "Boulderfist Mauler"],
                       ["Boulderfist Shaman", "Boulderfist Mauler", "Boulderfist Mauler"],
                       ["Boulderfist Shaman", "Boulderfist Mauler", "Boulderfist Shaman"]],
                intro=("There's a cairn up on the North Shelf, facing south. It's been looked after. Somebody's pulled the "
                       "grass from round it and put a flat stone at the foot, and on the stone there's half a loaf, "
                       "still fresh. Three ogres are standing over it with a sledge. They want the big stones for a wall, "
                       "and one of them has started on the loaf."),
                between=["Two of them go over the edge of the shelf, and they take the sledge with them. The noise has "
                         "brought up some more, and one of those has feathers on.",
                         "The shaman shouts something down the hill, and somebody shouts it back. You put your back "
                         "against the cairn. It's warm from the sun."],
                won=("It's quiet on the shelf, and only the top two stones have moved. You put them back. There are words "
                     "on the flat one, cut in Orcish by somebody who wasn't a mason, and they're worn, and they've been cut "
                     "again, and then again. They say THE BOY WITH THE BREAD. Somebody never knew what else to put."),
                where="the cairn on the North Shelf"),
        },
        quests=[
            _q("wc_co_well", "The Well Won't Keep It", "fms_tf_well_priestess", "fms_tf_well_priestess", "Feathermoon Stronghold", 46,
               desc=("Acolyte Shalara clears the moonwell at Feathermoon each dawn and each dusk. She takes out leaves, mostly, "
                     "and sometimes a frog. On Tuesday there was a copper in it. She fished it out and put it in the poor "
                     "box, and in the evening it was back in the water. That's happened five times. It isn't doing any "
                     "harm, but the well's meant to show the sky, and while the copper's in it, it shows something else. "
                     "She'd like somebody to look at it who isn't a priestess."),
               objectives=[ask("Ask Acolyte Shalara about the copper in the moonwell", "the_copper", "the_water", "what_it_wants")],
               topics={
                   "the_copper": T("What sort of copper is it?",
                                   "It's a very ordinary one. It's from Lordaeron, so it's older than most of the people "
                                   "who come here, and it's been spent so often that the king's got no face left. The odd "
                                   "thing is on the edge. There's a notch, and it isn't wear, because somebody did it "
                                   "with a knife. You'd do that to a coin if you wanted to be able to pick it out again."),
                   "the_water": T("What does the well show?",
                                  "It shows a wall by the sea, with a girl sitting on it. She's about nine and she's got her knees up, and "
                                  "she's looking down a road. It's always the same. I watched for an hour last night, and "
                                  "she didn't move, except that once she put her hand up to keep the sun off. I've asked "
                                  "the other priestesses. They say that it isn't one of ours."),
                   "what_it_wants": T("What do you think it wants?",
                                      "I think that it's trying to get home, and the well's as far as it's got. I've no idea "
                                      "whose it is. But a copper doesn't walk, so somebody dropped it in, and before that "
                                      "somebody gave it to them. If you went back along all of those people, one at a time, "
                                      "you'd have to come to that wall in the end. I'd go myself, only there are the leaves."),
               },
               accept=("Look into the water first, and give it a moment. People always talk over the top of it."),
               done=("You saw her too? I'm so glad. I'd begun to think that I needed more sleep. Take it, then, and carry it "
                     "back the way that it came. It was in my hand all the time we were talking, did you notice? It "
                     "didn't once try to get away.")),
            _q("wc_co_boatman", "Somebody Made a Wish", "fms_tf_well_priestess", "fms_tf_harbour_troll", "Feathermoon Stronghold", 46,
               grant=["wc_co_copper"],
               desc=("Shalara has asked round the stronghold, and it didn't take her long. Boatman Zenji was up at the well on Monday "
                     "night, and nobody's ever seen him there before. He runs the boat to Shadowprey, he isn't one for "
                     "praying, and he went off again without a word. He won't be hard to find. The Hatecrest have been stopping boats "
                     "along the shore, though, and he says that he isn't talking to anybody until somebody's thinned them out."),
               objectives=[slay("Hatecrest Raider", 8, "The Forgotten Coast", "Clear the Hatecrest raiders off Zenji's crossing"),
                           carry("wc_co_copper", "Show the copper to Boatman Zenji")],
               accept=("Be kind to him about it. People don't come to a well at midnight when things are going nicely."),
               done=("So she fished it out, did she? My boat was leaking and I had one copper to my name, and I thought, well, "
                     "that won't mend a boat, so it might as well be a wish. I wished for a dry boat. And on Tuesday some fool "
                     "in the harbour gave me a bucket of tar he didn't need. I got the copper at Mojache, in my change.")),
            _q("wc_co_change", "She Counts Everything Twice", "fms_tf_harbour_troll", "mj_tf_trader_haggler", "Feathermoon Stronghold", 46,
               grant=["wc_co_copper"],
               desc=("Zenji sold a load of rope at Camp Mojache last month, to a goblin who keeps the basket stall there. Her name's Fixxa "
                     "Coinlick. He says that she's the closest goblin he's ever met, and he's met a lot of them. She counts a "
                     "thing, and then she counts it again, and then she asks you to turn out your pockets. But when he'd got as "
                     "far as the gate she came running after him and put a copper in his hand. She looked as "
                     "surprised about it as he was."),
               objectives=[carry("wc_co_copper", "Take the copper to Fixxa Coinlick at Camp Mojache")],
               accept=("Keep hold of it while you're talking to her. I like her, but I wouldn't put it down on the table."),
               done=("Give it here! No, wait, don't let me touch it. I gave a troll a copper for nothing, me, and I had to go and lie "
                     "down. He'd a hole in his boot. I've seen ten thousand holes in ten thousand boots, and I've sold "
                     "people the string. I don't know what came over me, and I don't want it coming over me again.")),
            _q("wc_co_drifter", "One Copper, No Reason", "mj_tf_trader_haggler", "fp_tf_orc_drifter", "Camp Mojache", 47,
               grant=["wc_co_copper"],
               desc=("Fixxa has it written down, because she has everything written down. The copper came in with a load of survey stakes "
                     "from Fourth Peg, out on the Abyssal Sands. There was an orc carrying them, by the name of Thog. He'd heard "
                     "her tell somebody that she was one copper short on her licence, and he put it on the counter and left. She's "
                     "never been able to work out what he was after. There are scavengers all over the cart road at Cartfall, and "
                     "you'll need to go through them to ask him."),
               objectives=[slay("Cartfall Scavenger", 8, "The Abyssal Sands", "Fight through the scavengers at Cartfall"),
                           carry("wc_co_copper", "Ask Thog at Fourth Peg about the copper")],
               accept=("If he says that he wants it back, there's a handling charge. No, there isn't. What's the matter with me?"),
               done=("I remember that one. She was short, and I wasn't. That's the whole of it. I had a bad temper when I came out of the "
                     "sand, and I'd lost it by then, and I think it was that copper that did it. You'd better sit down, "
                     "because it isn't a long story but I tell it slowly.")),
            _q("wc_co_waterskin", "What a Skin of Water Costs", "fp_tf_orc_drifter", "fp_tf_orc_drifter", "Fourth Peg", 47,
               desc=("Thog walked into Fourth Peg out of the deep desert with an empty waterskin and nothing else at all. He's a "
                     "big orc, and he was half mad with thirst, and he'd made up his mind to break something. Then he had "
                     "a copper in his hand. He's never told anybody at the Peg how that happened, because he's a bit "
                     "ashamed of what he'd been about to do. He's willing to tell you, if you'll hold the other end of this "
                     "stake while he does it."),
               objectives=[ask("Hear how Thog came by the copper", "the_gate", "the_boy", "where_he_got_it")],
               topics={
                   "the_gate": T("What happened at the gate?",
                                 "There's a goblin sells water there. It's a copper for a skin, and I hadn't got a copper. I'd had "
                                 "nine days on the sand. I looked at his barrel, and I looked at him, and I looked at how "
                                 "thick his neck was. I don't like to think about it. I'd got as far as putting my hand out."),
                   "the_boy": T("Who gave you the copper?",
                                "It was the kid who holds the gate. He's this high. He walked in between me and that barrel as if I "
                                "was somebody's uncle, and he put a copper in my hand, and he told me that I should get the "
                                "big skin because it's the same price. So I bought my water. I sat down against the wall "
                                "and I drank it, and then I'm afraid that I cried for a bit, and he sat with me."),
                   "where_he_got_it": T("Where did a gate kid get it?",
                                        "He's got a cousin down at Steamwheedle, on the quay, a lad called Spanner. Spanner gave it "
                                        "him for his birthday. The kid said that it was the only present he got, and he'd "
                                        "been saving it for something good. That's what he told me. He'd been saving it "
                                        "for something good, and he spent it on me."),
               },
               accept=("Hold it straight. The surveyor lady checks these with a string, and she's got a way of sighing."),
               done=("That's all of it. I went to the foreman the next morning, and I asked him for a shovel. I've paid the kid back, "
                     "about a hundred times over, but he always says that it isn't the same one. Go and see his cousin.")),
            _q("wc_co_spanner", "Everybody Owes Spanner", "fp_tf_orc_drifter", "swp_tf_quay_kid", "Fourth Peg", 47,
               grant=["wc_co_copper"],
               desc=("Every captain who ties up at Steamwheedle Port owes Spanner a copper. He counts the sails and he knows who's in, and he "
                     "sells it to the harbour, and most of them pay him to go away. So he's had a great many coppers "
                     "through his hands, and he'll say that he can't remember one. Thog doesn't believe it. He says that the boy "
                     "remembers everything, and that he'll want something for it first. The drowned crew of the "
                     "Drownbell have been walking up the beach lately, and it's bad for business."),
               objectives=[slay("Drownbell Deckhand", 8, "Northern Tanaris", "Put the Drownbell's deckhands back in the sea"),
                           carry("wc_co_copper", "Ask Spanner at Steamwheedle Port about the copper")],
               accept=("Tell him that his cousin's well, and he's grown. He won't ask you, but he'll want to know it."),
               done=("That's four hundred and six sails I've got to count by myself today, so make it quick. All right, I know it. It's got the "
                     "notch. I gave it to Tack. It's not that I'm soft! It was the only one I had that I hadn't charged "
                     "somebody for. An old fish gutter off the Booty Bay boat gave it to me, for nothing, and it'd been "
                     "bothering me.")),
            _q("wc_co_gutter", "What Turns Up Inside a Shark", "swp_tf_quay_kid", "bb_tf_fish_gutter", "Steamwheedle Port", 47,
               grant=["wc_co_copper"],
               desc=("The boat from Booty Bay had a goblin called Gutter Nim aboard, delivering ice. She'd seen Spanner standing "
                     "on the quay in the rain with his slate, and she gave him a copper and told him to buy something hot. Nobody "
                     "had ever done that. He didn't buy anything hot, he put it in his shoe. She works on the fish dock across the "
                     "sea, up to her elbows in sharks. He'd like you to tell her that he's doing very well, and that he owns "
                     "a hat now."),
               objectives=[carry("wc_co_copper", "Take the copper over the sea to Gutter Nim at Booty Bay")],
               accept=("Don't say that I sent you to say thanks. Just say it as if you thought of it."),
               done=("He's got a hat? That's good, because he was wet through. Oh, I know this one, I should say that I do. I cut it out of a "
                     "shark! It was a big old brute, and there was a boot in there, and a lantern, and half a hat with a "
                     "copper sewn in the band. I kept the copper. I've still got the hat, if anybody wants it.")),
            _q("wc_co_shark", "It Gets Bigger Every Time", "bb_tf_fish_gutter", "bb_tf_tunnel_beggar", "Booty Bay", 48,
               grant=["wc_co_copper"],
               desc=("There's only one man in Booty Bay who's been telling everybody for years that a shark had his hat. One-Eyed Silas sits by "
                     "the tunnel, and for a copper he'll tell you about it, and the shark's a yard longer each time. Nim thinks "
                     "that he'll be tickled to hear it was all true. There's just one thing that troubles her. The shark she "
                     "gutted had both its eyes, and Silas has always sworn that he got one of them back. So there's another. "
                     "The divers won't go near the Drowned Coast."),
               objectives=[{"type": "kill_boss", "target": "The Shark That Got Bigger", "count": 1, "zone": "Southern Stranglethorn",
                            "label": "Hunt the Shark That Got Bigger off the Drowned Coast"},
                           carry("wc_co_copper", "Take the copper to One-Eyed Silas")],
               accept=("If there's a ring in it, that's mine. If there's a foot in it, you can have that."),
               done=("It'd only got the one eye? I've been telling that story for twenty years, and I'd got to where I didn't "
                     "believe it myself. And you've got my copper. Oh, look at that. There's the notch. I thought that I'd "
                     "never see it again, and I never told anybody it was in there.")),
            _q("wc_co_silas", "The Short Version", "bb_tf_tunnel_beggar", "bb_tf_tunnel_beggar", "Booty Bay", 48,
               desc=("Silas tells his story for a copper, and he's told it to half the world, and there's a bit that he always "
                     "leaves out. He leaves it out because there's no shark in it. He's never sold that part to anybody, and he "
                     "doesn't want paying for it now. He's moved over to make room on his crate. He'd only like you to stand so "
                     "that the crowd from the boat can't hear, because he has got a reputation to think of."),
               objectives=[ask("Hear the part that Silas leaves out", "the_hat", "the_dwarf", "why_keep_it")],
               topics={
                   "the_hat": T("Why was it sewn in your hat?",
                                "It was so I wouldn't spend it. I've drunk every other copper I ever had, friend, and that's the "
                                "truth. I'd have drunk that one too. But I'd been given it by somebody who'd got less than I had, and "
                                "you can't put a thing like that over a bar. So I sewed it in, where I'd have to ask "
                                "somebody for scissors."),
                   "the_dwarf": T("Who gave it to you?",
                                  "She was a dwarf, a very old one, with burns all up her arms. I'd gone up to Thorium Point to sign on for the "
                                  "ore boats, and they'd sent me off, because I had the shakes. She was sitting outside the "
                                  "forge with the ugliest teapot that you ever saw. She gave me a cup, and she gave me a "
                                  "copper, and she told me that it was the first money she ever had."),
                   "why_keep_it": T("Did it help?",
                                    "I got a berth the next day, and I didn't drink on that whole voyage. I had eight good months. Then there "
                                    "was the storm, and there was a shark, or there were two of them, and I lost the "
                                    "ship and the eye and the hat all in the one night. Of the three, I'll tell you which I "
                                    "went back and looked for."),
               },
               accept=("It's not a long one. I'll do the voices if you like, but there's only her in it, and me, and a teapot."),
               done=("That's the first time that I've told it, and nobody got eaten. You take that copper back up to her. "
                     "I'd come along, but it's a long way to the Gorge, and people do like to find me here.")),
            _q("wc_co_tharga", "The First Money She Ever Had", "bb_tf_tunnel_beggar", "tp_tf_dwarf_old_smith", "Booty Bay", 48,
               grant=["wc_co_copper", "wc_co_eye"],
               desc=("The dwarf with the teapot will be Old Mother Tharga at Thorium Point, up on the rim of the Searing Gorge. She was two "
                     "hundred years at the Firelord's anvils before the Brotherhood walked out, and nobody paid her for a day of "
                     "it. Silas has sent her a present along with the copper. The Dark Irons still hold the Slag Pits below the "
                     "Point, and they've still got people in there. If you're going by, he says, then you might as well make a "
                     "nuisance of yourself."),
               objectives=[slay("Dark Iron Taskmaster", 6, "The Gorge Rim", "Bring down the taskmasters in the Slag Pits"),
                           slay("Dark Iron Slaver", 6, "The Gorge Rim", "Bring down the slavers in the Slag Pits"),
                           carry("wc_co_copper", "Take the copper to Old Mother Tharga at Thorium Point")],
               accept=("Give her my good eye, will you? The glass one. She said that it was a lovely colour, and I only ever wear "
                       "the patch."),
               done=("Is that boy still alive? He was shaking so hard that he slopped my tea. Give me the eye, it can go on the shelf by the "
                     "pot. And there's my copper. Do you know, I had that for eleven years before I'd so much as let "
                     "anybody look at it? You don't understand. I'd been owned. And there I was, and I owned something.")),
            _q("wc_co_grokk", "The Next Cell Along", "tp_tf_dwarf_old_smith", "kg_tf_orc_veteran", "Thorium Point", 49,
               grant=["wc_co_copper"],
               desc=("It was an orc who gave Tharga the copper. He'd been taken in the canyon wars, and they'd put him in the cells at Angor "
                     "Fortress, and she was sent in to rivet his irons. She was a slave herself, and she put the rivets in "
                     "crooked. They looked at each other, and neither of them said a word. When he went out of there in the "
                     "night, he stopped at her door and gave her the only thing that he had. The cells are still in use. "
                     "Tharga would like them empty before you go and see him."),
               objectives=[fight("wc_co_angor", "Empty the cells under Angor Fortress"),
                           carry("wc_co_copper", "Find Old Grokk at Kargath")],
               accept=("He was missing the top of one ear, and he was humming. I've never known what the tune was. You might ask him."),
               done=("She put them in crooked! I'd have been there yet. I pulled, and out they came, one and then the other, and I "
                     "nearly laughed out loud. I went back for that dwarf with a whole war band, a month after. They'd moved her. I "
                     "never did find out if she lived. Two hundred years old? And she's got a teapot?")),
            _q("wc_co_karsh", "She Never Haggled for That One", "kg_tf_orc_veteran", "hmf_tf_market_haggler", "Kargath", 49,
               grant=["wc_co_copper"],
               desc=("Grokk was a young fool when he rode out to the canyon war, and there was a woman at Hammerfall who thought "
                     "so, and said so. She'd been in the camps, and she had a tongue like an axe. She argued with the smith over the "
                     "price of Grokk's boots until the smith gave her the boots. Then she put a copper in Grokk's hand and told him "
                     "that it was lucky, and it was only lent, and he was to bring it back. He's meant to for years. He's been "
                     "putting it off, because he hasn't got the copper, and she'd ask. Her name's Karsh."),
               objectives=[carry("wc_co_copper", "Take the copper to Old Mother Karsh at Hammerfall"),
                           ask("Ask Karsh who lent it to her", "the_camp", "the_boy", "the_night")],
               topics={
                   "the_camp": T("You were in the camps?",
                                 "I was in this one. That's my old pen, where the fish stall is. You'll have heard that we were too tired to "
                                 "fight, and that's so, but nobody tells you what it's like. You stop minding. I'd lain down by "
                                 "the fence with my face to it, and I'd been there for four days, and I wasn't sad. I only "
                                 "couldn't think of a reason to turn over."),
                   "the_boy": T("Who was he?",
                                "He was a guard. He was seventeen, with ears like jug handles, and he was frightened to death of us. He pushed "
                                "half a loaf through the bars, and I didn't move. He did it the next day, and the next. Then he pushed a "
                                "copper through. He said that it was his sister's and she'd only lent it to him, so now he was only "
                                "lending it to me, and I'd have to stay alive to give it back. I was that annoyed that I sat up."),
                   "the_night": T("What happened to him?",
                                  "Our people came over the hill to break the walls, and there was fire, and everybody was shouting. "
                                  "He ran along the pens and unlocked every one of them. He could have gone out by the postern. I saw him at the "
                                  "last gate with the key in his hand, and then he'd an arrow in him, and I couldn't tell you whose it "
                                  "was. I've thought about it for twenty years, and I still couldn't. I carried him up the hill myself."),
               },
               accept=("Don't tell her about the dice. There was a game of dice, the first week, and I very nearly lost it."),
               done=("That's the one. I've argued over every copper that I've ever spent, because he taught me that they're worth "
                     "something. I never argued about that one. He's up on the North Shelf, looking south. I take him his bread. "
                     "I don't know his name, you see. I never asked him, and it's the only thing I'd pay full price for.")),
            _q("wc_co_shelf", "The Boy With the Bread", "hmf_tf_market_haggler", "hmf_tf_market_haggler", "Hammerfall", 50,
               desc=("Karsh goes up to the North Shelf every week with half a loaf. This week she couldn't get near it, because the "
                     "Boulderfist are up there taking the old stones for their wall, and she isn't as quick as she was. "
                     "She's asked the overlord for some soldiers, and he told her that he can't send a patrol out for one dead human. "
                     "She has told him what she thinks of that, and they heard her at the forge. There isn't much on the stone. "
                     "If there's anything there at all that would tell you where he came from, she'd like to know it."),
               objectives=[fight("wc_co_shelf", "Keep the ogres off the cairn on the North Shelf")],
               accept=("He'll be facing the right way. He told me that his sister sat on a wall every evening and watched the road, so I "
                       "put him where he could see it."),
               done=("They only moved two of them? That's all right, then. A wall by the sea, and a girl on it. You've seen that? In a "
                     "well? There's only the one town south of here that's got a sea wall, and I've been looking down at its "
                     "smoke for twenty years. It didn't cross my mind that she might still be there.")),
            _q("wc_co_home", "It Was Only Lent", "hmf_tf_market_haggler", "ss_tf_cottage_weaver", "Hammerfall", 50,
               grant=["wc_co_copper"],
               desc=("You can see Southshore's chimneys from the North Shelf on a clear day. Karsh can't go there. They'd shoot "
                     "her at the gate, and she wouldn't altogether blame them. She's washed the copper, and she's wrapped it in "
                     "a bit of clean cloth. She doesn't know what to tell you to say. There's a weaver in Southshore, by the name of Edith "
                     "Marsh, whose loom stands at the window by the watchtower. Every morning, when the guards come off, she waves to "
                     "them. The whole coast knows about it, and nobody knows why she does it."),
               objectives=[carry("wc_co_copper", "Take the copper home to Edith Marsh in Southshore")],
               accept=("Tell her that he got the last gate open. Tell her there were forty of us in that pen. And would you ask "
                       "her what he was called?"),
               done=("He was called Tam. I cut that notch with the bread knife, and I got a smack for it. I told him that it was "
                     "only lent, so that he'd have to come home. He's been very late, hasn't he? But he did send it. It took "
                     "all of those people, and every one of them passed it on. Would you tell her Tam, with one M? And tell her "
                     "that I'd like to come up and see him, if somebody'll walk with me. I'm going to keep this until "
                     "Sunday, and I'm going to hold it all day. Then I'm going down to the quay, and I'll find somebody who looks "
                     "as though they need it, and I'll lend it to them."),
               rewards=[
                   dict(row=("The Other Half of the Loaf", "trinket", "accessory", "any_heal",
                             "It's as hard as a brick, and it's been left on a stone every week for twenty years. Nobody's ever gone hungry near it.",
                             hot("on_heal_cast", 15, 5, "wc_co_only_lent", "Only Lent", 4, 1.5,
                                 "Your heals have a 15% chance to lend a little more: the ally is healed again over 4 turns, more with your healing power. Can't happen again for 5 turns.")), hue=0.1, start="cvc_meal_yesterdays_loaf"),
                   dict(row=("Silas's Good Eye", "trinket", "accessory", "any_ap",
                             "It's very blue, and it was lovely on the shelf next to the teapot. Tharga says that it follows you round the room.",
                             pct("on_crit", 16, 6, "wc_co_good_eye", "The Good Eye", 4, {"crit": 50, "damage_dealt_pct": 5},
                                 "Your critical strikes have a 16% chance to open the Good Eye: 50 Critical Strike Rating and 5% more damage for 4 turns. Can't happen again for 6 turns.")), hue=0.58, start="eldritch_eye"),
                   dict(row=("Edith's Watchtower Shawl", "back", "cloth", "c_bighaste",
                             "She wove it at the window, one row every morning, after she'd finished waving.", None), hue=0.6, start="gear_epic_crafted_windwool_cloak"),
                   dict(row=("Karsh's Last Word", "main_hand", "dagger", "a_pen",
                             "She keeps it for cutting bread. It's never been drawn in an argument, because it's never been needed.", None), hue=0.05, start="gear_inv_weapon_shortblade_05"),
                   dict(row=("The Lid of the Last Pen", "off_hand", "shield", "t_health",
                             "It's the plate off the lock of a prison gate. There's a key still stuck in it, and it's turned all the way round.",
                             proc("on_block", 15, 5, "When you block, a 15% chance to hold the gate: a ward absorbs 7% of your maximum health for 3 turns. Can't happen again for 5 turns.",
                                  apply_effect={"effect_id": "wc_co_hold_gate", "name": "Hold the Gate", "effect_type": "buff", "duration": 3,
                                                "stat_mods": {}, "absorb_pct_max_health": 0.07, "on_target": False})), hue=0.08),
               ]),
        ],
    )
