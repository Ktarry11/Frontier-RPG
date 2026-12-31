"""Threads: quests that send you to somebody else's country, and bring you back (tools/build_threads.py builds and checks them).

Kyle, 31 Dec 2026: "I'd like a little bit more zone to zone quest links. Like right now a lot of sub 40 zones feel very isolated. This world should be more connected", "Like wow had the ashenvale quests where you had to gather shipments from other towns..or badlands
made you get blue pearls from.STV.... more of these. I fucking loved these quests in classic..it forced you to see the world. Or just drop them and ignore them lmao".

THE RULES. The thing wanted comes from a long way off, for a reason that belongs to the person asking. They say where it is, in words, since nobody should have to guess. What's written tells you something true about both places. Some start twenty levels before you can finish them, on
purpose, and none of them hold up a zone's own story. Everybody here was already in the world: nobody's been invented to hand out an errand.

Q(id, title, giver, zone, level, text, goals, accept, done, to=who it's handed to, after=the quest before it)
  get(item, count, name, what it is, *creatures)    carry(item, name, what it is)
"""
QUESTS = []


def get(item, count, name, about, *creatures):
    return {"type": "fetch", "target": "th_" + item, "count": count, "_name": name, "_about": about, "_from": creatures}


def carry(item, name, about):
    return {"type": "deliver", "target": "th_" + item, "count": 1, "label": name, "_name": name, "_about": about}


def Q(qid, title, giver, zone, level, text, goals, accept, done, to=None, after=None):
    QUESTS.append(dict(id="th_" + qid, title=title, giver=giver, zone=zone, level=level, text=" ".join(text.split()), goals=goals if isinstance(goals, list) else [goals], accept=accept, done=done, to=to, after=("th_" + after) if after else None))


# ------------------------------------------------------------------ missing shipments
Q("missing_shipments", "Three Missing Shipments", "razorhill_beltelf_scribe", "razor_hill", 12,
  """The ledgers say that Razor Hill was sent three shipments this month, and the storeroom says that it got none of them. The arrows were robbed on the Gold Road in the Northern Barrens, and the bandits are still using them. The bandages went by sea, and the Southsea crews on the Merchant
  Coast don't look as if they've been bandaging anybody. As for the fish oil, that boat's on the rocks at the Echo Isles, with scavengers all over it. Get me one crate of each, and the books will balance for the first time since the spring. The orcs will tell you that it doesn't matter. They'll
  be the ones without any arrows.""",
  [get("razor_arrows", 1, "Crate of Razor Hill Arrows", "It's stenciled for Razor Hill, and it's half empty. The other half's in the caravans.", "Road Bandit"), get("razor_bandages", 1, "Crate of Razor Hill Bandages", "There's a Southsea boot print on the lid.", "Southsea Brigand"),
   get("razor_oil", 1, "Cask of Fish Oil", "It's been under the sea and back, and it still smells of fish.", "Wreck Scavenger")],
  "Get a signature if you can. I know that you can't, but I'd like it said.",
  "One, two and three. Do you know how good that looks in a column? Somebody'll shoot all of this off into a hillside by Friday, and I'll write that down too. Thank you, and mind the wet ink.")
Q("splintertree_supplies", "What Splintertree Was Sent", "sp_tf_tent_aide", "splintertree_post", 22,
  """The overseer wants to know why nothing's come. It has come, is what I keep telling him, it's only that it's stopped somewhere on the way. There were axe heads from Orgrimmar, and the Kolkar have got them, out in the Northern Barrens. There was a sack of lamp wick for the night watch, and the
  Dark Strand took it off a boat on the north shore of Darkshore. The saw blades got the furthest, and that's the worst of it. They got as far as the Stonetalon mountains, and there the Venture Company's haulers put them on their own wagons. Would you fetch them back? He shouts less when he's got
  something to unpack.""",
  [get("axe_heads", 5, "Orgrimmar Axe Head", "There's a Warsong mark on it, and a hoof print on the mark.", "Kolkar Raider"), get("lamp_wick", 5, "Coil of Lamp Wick", "It's damp, and it smells of incense now.", "Dark Strand Cultist"),
   get("saw_blades", 5, "Splintertree Saw Blade", "Somebody's painted a cog over the wolf's head. The paint's still tacky.", "Venture Co. Hauler")],
  "It's three countries, I know. Take your time, since we've been waiting since the summer.",
  "You went all that way for wick! He's got a whole speech ready about how slow the wagons are, and now he'll have nobody to give it to. Leave them there by the tent. I'm going to stand and look at them for a minute before I tell him.")
Q("cargo_slips", "Where the Crates Go", "cr_bridge_warden", "the_coffer_ring", 20,
  """Every cart that crosses my bridge has a number, and every number's supposed to come back empty, and it doesn't. For two years I've been counting them out of the Coffer Ring, and there's a hundred and six that I've never seen again. A driver told me that they go to the Stormbelt, out in the
  weather, and that the press-gangs there meet them. Those gangs keep the slips, since they're paid by the crate. Bring me eight slips, and I can tell you what the Ascendancy's building without ever leaving this bridge. Only wait until you're a match for the storm, because it's a bad place to be
  curious.""",
  get("cargo_slip", 8, "Ascendancy Cargo Slip", "It's got a cart number, a weight and a thumbprint on it. There's nothing under 'contents'.", "Press-Ganger"),
  "Copy the numbers down if the slips won't keep. They'll be soaked.",
  "Copper, copper, rope, copper and one marked 'boots'. All of them are number for number off my own list. I'd hoped that I'd made a mistake somewhere. I'm going to write this out twice, and one of the copies is going to live in your pack.")

# ------------------------------------------------------------------ the post
Q("one_sack_out", "One Sack Out", "sgl_post", "the_glass_vale", 7,
  """Nine sacks I've got, and there isn't a gate that a sack will go through. But you got in, didn't you? So you can get out, and that means that one of them can. There's a postman called Eustace Limb, over in the Wandering Wood, past the east of Tirisfal. I used to hear him ringing his bell when
  the wind was right. You'll have to catch up with him, because the whole wood walks, and the town with it. Give him the sack, and tell him that it's from Ivy at the Glass Vale, and that the stamps are all good.""",
  carry("glass_sack", "Sack of Glass Vale Post", "It's a full sack, and it's much lighter than it ought to be. Something in it jingles."),
  "Hold it by the neck, my love, and don't shake it. Some of that's fudge.",
  "Is that from Ivy? I've been past that window every winter for eleven years, and I never knew that anybody was waving! I'll sort these as I go. There's a good few in here that I can do today, and there's a bundle at the bottom that I don't like the look of at all.", to="wwd_post")
Q("not_at_this_address", "Not at This Address", "wwd_post", "the_wandering_wood", 12,
  """It's this bundle that was in with Ivy's. Every one of them has got a proper address on it, and none of the addresses are there any more, because I've been round and looked. One's a street that's a lake now. You take a letter like that and you send it on to the Undelivered, off the east road out of Hillsbrad, and it's a
  long way for a man who can't leave his town in case it walks off without him. Ask for Postie Nan Quickly at the gate. She'll know what's to be done. It isn't a burning matter, you understand, because we don't burn them. We never burn them.""",
  carry("dead_letters", "Bundle With No Address", "There are fourteen letters, tied up with green string. Somebody's written 'try again' on the top one."),
  "Keep them dry for me. I've never lost one, and I'm not starting with these.",
  "Fourteen, and they've been tied by somebody who knows his knots. That's Eustace, isn't it? I'll put them on the wall with the others, and I'll read out the names of a night, as we do. One of them always turns out to be somebody's. You'd be surprised how often.", to="un_gate_e", after="one_sack_out")
Q("pen_friends", "Pen Friends", "lr_gate_cadet", "lumen_reach", 5,
  """You're going down there, aren't you? All the Earthborn do in the end. I've got a pen friend on the ground, and I've never told the captain. He's a tauren, he's called Little Rundu, and he lives at Camp Taurajo in the Barrens with his grandmother. We've only had the one letter each. It came up on a
  skiff inside a sack of onions. He asked me what the bottom of a cloud looks like, and I've drawn it for him. Would you take it? There's no hurry, and he's only six, so he'll still be there.""",
  carry("cloud_drawing", "Drawing of the Bottom of a Cloud", "It's mostly gray, and she's shaded it very carefully. There's an arrow, and the arrow says 'me'."),
  "Don't fold it, if you can help it. It took me three watches.",
  "It's from Nell! Grandmother, look, it's from Nell, it's what's underneath! It looks like a kodo. It looks like a kodo that's asleep. I'm going to put it over my bed so that I'm under it. She has to have something back. Wait there, and don't go away.", to="taurajo_young_calf")
Q("something_from_the_ground", "Something From the Ground", "taurajo_young_calf", "camp_taurajo", 12,
  """Nell hasn't got any ground. She's only got the top of a rock, and she says that it's very clean. So I want to send her some proper things. I want a feather off a greater plainstrider, a long one with no bites in it, and I want a zhevra's tail hair to tie it up with. They're both in the Central
  Barrens, but I'm not allowed past the fence until I'm taller. Then you've got to take it all the way up to Lumen Reach and give it to her yourself, because of the onions. Will you say that I picked it out? I did pick it out, because I'm telling you which one.""",
  [get("best_feather", 1, "The Best Feather", "It's nearly as long as your arm, and there isn't a bite in it.", "Greater Plainstrider"), get("zhevra_hair", 3, "Zhevra Tail Hair", "It's one black, one white and one that couldn't decide.", "Zhevra Courser")],
  "It's got to be the best one. She'll know if it's the second best one.",
  "He sent this? It's as tall as he is, isn't it! It smells of dust and grass and something burning. I'm going to wear it in my hat on parade, and if the captain asks me, then I'll tell him that it's regulation where it comes from.", to="lr_gate_cadet", after="pen_friends")
Q("do_orcs_eat_people", "Do Orcs Eat People", "hbw_ss_child_pip", "southshore", 20,
  """My mum says that you do, and Brother Venn says that you don't, and nobody's ever asked one. So it's all written down. It's nine questions. There's eating people, and there's whether you have birthdays, and there's what happens if you get a tusk ache. It wants to go to somebody my age, or they'll just
  say what grown-ups say. The man with the wagon told me about a boy at the Crossroads in the Barrens who counts things. He sounds as if he'd do it properly. Can you ask him? I've left spaces for the answers.""",
  carry("nine_questions", "Nine Questions About Orcs", "It's in very round handwriting. Question six is just a drawing of a wolf with a question mark."),
  "Mum's not to know. You can tell her after, when it's come back.",
  "Nobody ever wants to know about teeth! I'm going to do them all in order. Number one is no. Number two is yes, and mine was last week, and I got a drum. Number three is that you howl. Has she got any tusks at all? What does she do when she's cross?", to="crossroads_child")
Q("answers_for_pip", "Nine Answers", "crossroads_child", "crossroads", 20,
  """They're all done now! It took me two days, because Ma had to help me with number seven, and then she laughed so much that she had to sit down. You've got to take it back to her now, all the way to Southshore. There's nine questions of my own on the back, so that it's fair. What I want to know is if humans really
  sleep in the day, and why they've got so many forks. There's something in with it, too. It's a baby tooth of mine, a tusk one. She can keep it, since I've got another.""",
  carry("nine_answers", "Nine Answers About Orcs", "There's a very small tusk stuck to it with tree gum. Number one says 'NO' and it's been gone over four times."),
  "Tell her that I counted sixty caravans since she wrote it. She'll want to know.",
  "It's a real one! It's a real tusk, look how small it is. He says no. He says that they had goat. I knew it, I told Mum that you didn't look hungry. Wait, he's written on the back. What does he mean, forks?", to="hbw_ss_child_pip", after="do_orcs_eat_people")
Q("name_for_the_list", "A Name for the List", "dh_dawnrest_newcomer", "dawnrest", 8,
  """There was a woman on the boat who told me that somebody keeps a list. It's all the people who came from home, and where they've got to. It's a Chilean lady, Isidora Contreras, and she's in the north of Stranglethorn, of all the places. That's right across the sea and down to the bottom, and
  I'm carrying water on an island for elves. Put me on it, would you? I've written it out clearly. It's Andres Calderon, from Seville, driver, and it says who I'm looking for underneath. You're going to end up everywhere sooner or later, by the look of you, so there's no rush.""",
  carry("andres_name", "Andres's Page", "It's his name, his town and his trade, and there are three more names underneath. He's pressed hard on the last one."),
  "If the paper gets wet, then it's Calderon with a C.",
  "You're from Seville? Come here to the light, so that I can read it. Calderon, driver, and he's looking for a Marta and two little ones. I've got four Martas. Tell him that nobody's crossed off, not on my list. I'll go through all four of them tonight, and I'll start with the ones who said that they had children.", to="rq_isidora_contreras")
Q("letter_to_southshore", "A Letter to Southshore", "razorhill_human_defector", "razor_hill", 10,
  """I walked away from a good many things, and I don't regret the walking. There's one that I ought to have said goodbye to. My aunt took the veil at the chapel in Southshore, on the Hillsbrad coast, and she's Sister Agatha Lowe now. She'll have been told that I'm dead, or she'll have been told what I did,
  and I don't know which one she'd have found easier. This says that I'm well, and that they feed me. Nobody from here can walk up to that gate without a fight. They might let somebody in who's only carrying the post.""",
  carry("corlan_letter", "Corlan's Letter", "It's a short one. The ink's run in one place, and he's written over the top of it."),
  "You needn't wait for an answer. I wouldn't know what to do with one.",
  "Give me a moment, please. They read his name out in this chapel, you know. I lit the candle. Do you know, I've never been so glad to have wasted a candle. He says that the orcs feed him. He was always too thin. You sit down there, because I'm going to find you some soup.", to="ss_tf_chapel_sister")
Q("the_flat_bell", "The Flat Bell", "ss_tf_chapel_sister", "southshore", 20,
  """You've been kind to me once, so I'm going to be a nuisance. Our bell rings flat. It took a cannonball in the war, and the smith says that he could fill the crack, but ordinary bronze won't take the note. Brother Venn has read about a silver that the old elves cast their bells in. There was a town of them on the
  south coast of Darkshore, Ameth'Aran, and the people there are still walking about, poor souls, still wearing it. It's in the buttons and the buckles. They won't miss it, and I think that they might like to know that it was ringing for somebody. Six pieces would do.""",
  get("bell_silver", 6, "Highborne Bell Silver", "It's a buckle, and it hums for a long time if you tap it.", "Highborne Shade", "Servant Who Stayed On"),
  "Say something over them, if you know anything to say. It needn't be ours.",
  "Oh, listen to that. Tap it again! That's a true note, that is. The fishermen won't know what's hit them. When it's hung, I'm going to ring it once for my nephew and once for whoever wore these, and then I'm going to ring it for dinner.", after="letter_to_southshore")
Q("same_name", "No Relation", "kw_stoker", "kindlewatch", 32,
  """There's a goblin came through here selling matches, and he looks at my name over the door and says that there's another one. He says that there's a Kowalczyk driving a rocket car down at the Saltwheel, out on the Shimmering Flats. That's my name. That's my dad's name! There's a million of us, I know that, I'm from
  Gary, I went to school with five. I had a cousin in Ohio, though, that we lost touch with, and he was nuts about cars. It's probably nothing. Take him this, would you, and see what he does with his face?""",
  carry("joe_letter", "Joe's Letter", "It's written on the back of a coal docket. It starts with 'You don't know me' and that's been crossed out."),
  "If it's not him, then buy him a beer anyway. I'll owe you for it.",
  "From Gary, Indiana? No, man, I'm Toledo, we're all from Toledo. I never had a cousin Joe. Hang on, though, what's he say here about his grandmother's poppy seed roll? Lard in the dough. Everybody says butter. She said lard. I'm going to have to sit down on this tire for a second.", to="swl_tf_earth_driver")
Q("good_coal", "Good Coal", "swl_tf_earth_driver", "saltwheel", 35,
  """Here's what we'll do. I don't know if he's family, and he doesn't either, and there's nobody left that we can ask. So we're going to say that we are. I've written him four pages, and I've put in a spark plug out of the number nine car, because you can't get those up there. It's the one that blew. It's lucky, I
  walked away from it. You're going back up to Kindlewatch, right? Tell him that I'm coming for a visit as soon as somebody invents brakes. And tell him that it's lard, I asked around, and I was right.""",
  carry("spark_plug", "The Number Nine Spark Plug", "It's split right down the middle, and he's polished it."),
  "It's a long haul up there. He'd better have a fire going.",
  "Would you look at that! That's going over the furnace door. That's going right up there next to the clock. Four pages, and he can't spell either, so that settles it. Everybody, listen, this is off my cousin. He drives a rocket.", to="kw_stoker", after="same_name")
Q("somebody_from_home", "Somebody From Home", "bw_trainer", "bracewell", 24,
  """A carter told me something last week, and I haven't slept since. He says that there's a woman at the Headwaters, up behind Hillsbrad, measuring a river with a stick. He says that she told him that his cart was a disgrace, and that she said it in Pidgin. I was a fireman in Lagos for twelve years. Do you know how
  long it's been since somebody insulted me properly? Give her this. It isn't anything much, it only says who I am, and who won the cup the year that I left, in case she doesn't know. She'll have an opinion about it.""",
  carry("dele_note", "Dele's Note", "It's one page. The part about the football's underlined."),
  "Shout it up to her if she's in the water. She sounds like somebody who'd shout back.",
  "He's from Lagos? Of course he is, look at the size of that signature. And he's wrong about the cup! He's completely wrong, it was offside, everybody in Port Harcourt saw that it was offside. Oh, this is wonderful. Tell him to stay where he is. I've got a river to fix, and then I'm coming to argue with him.", to="bkw_scout")
Q("high_desert", "Somebody From the High Desert", "sc_mender", "low_hoist", 13,
  """I've been told about a place where the salt goes on for a day in every direction, and where you can see the sky in it. That made me laugh, because I've seen it. My wife and I drove across it when we were first married, and the truck broke down, and some men from the salt cooperative pulled us out and wouldn't take a
  peso. If the Salt Mirror's here, then they might be too. There's supposed to be a man called Eusebio Choque. It's a hard road, up past the frozen country, so go when you're ready for it. Ask him if anybody remembers a yellow truck.""",
  carry("rodrigo_photo", "Rodrigo's Photograph", "It's a yellow truck, up to its axles in white. A woman's sitting on the hood and laughing at whoever's holding the camera."),
  "It's the only one I've got, so I'd like it back in the end.",
  "The yellow truck! My father pulled that truck out. He told that story every Christmas, because the young man tried to push it, and he went in up to his waist. So that's him. He's a mender now? Tell him that we still don't want his peso. And here, take the picture back to him when you can. I've looked at it for long enough to remember it.", to="oll_salter")

# ------------------------------------------------------------------ things to eat and drink
Q("anything_but_fish", "Anything but Fish", "ub_cook", "the_underbed", 11,
  """You can fry it, you can boil it, and you can put it in a pie with its own head sticking out. We've run out of things that you can do to a fish. There's sixty people living on the bottom of this river, and on Sunday one of them cried. So what I want's some meat that's never been wet. There's boar in the Wandering Wood that eat nothing but
  acorns, and a leg of that would do me. There's ram in the west of Hillsbrad. And if you're ever in the Central Barrens, get me the drumsticks off a plainstrider, because I'm told that they're as big as a chair leg. Leave the rest to me. There's going to be gravy.""",
  [get("acorn_ham", 2, "Acorn-Fed Ham", "It smells of woods and butter.", "Acorn-Fed Boar"), get("ram_shank", 2, "Hillsbrad Ram Shank", "It'll want about four hours.", "Highland Ram"), get("strider_leg", 2, "Plainstrider Drumstick", "You could knock somebody out with it.", "Greater Plainstrider")],
  "Wrap it up well. If the river gets into it, then it's fish again.",
  "I'm not crying, it's the onions. Can you smell that? That's a thing that walked about. I'm doing the ham tonight, and I'm going to stand at the hatch and watch their faces go by. You're having the first plate, and I won't hear a word about it.")
Q("salt_in_the_soup", "Salt in the Soup", "wwd_cook", "the_wandering_wood", 11,
  """The trouble with cooking for a wood that walks is that you're never near the same shop twice. We had a good salt man in the summer, and then the trees turned left. Now, you'll have heard of the Quiet Kingdom, down through Silverpine. The king's been dead a long time over there, and they've never got over it. They cry so
  much that the tears get up and wander about. I'm told that it's the best cooking salt that there is. It's very fine, and it's a bit sad. Fetch me eight pinches, will you? And don't say what it's for.""",
  get("tear_salt", 8, "Pinch of Tear Salt", "It's very fine and very white, and you feel a bit better for having thrown some over your shoulder.", "Salt-Tear Wisp"),
  "Mind your step on the way down the root. It's just about to lift.",
  "Now then, lean with me, here she goes. A pinch of that, and give it a stir. Oh, that's lovely. That's the best that it's been since the summer. I feel as though I ought to write to my mother.")
Q("honey_for_the_cake", "Honey for the Cake", "wsh_cook", "the_sunken_queen", 20,
  """It's for the lady who's a hundred. She wished for one like her mum's, and I've been making it for three days, and it's a cake, but it isn't the one. It wants a better honey. There's wasps in the Crownlands, up in the sky, that guard a honey for the great houses, and they don't share it. It wants a proper big egg as well. The rocs
  nest on the Coffer Ring, next door to there, and one of those would do the whole cake. I'd go myself, but I'm the only one who knows when to take it out. She's a hundred and one on Thursday, so I'd like it to be right.""",
  [get("guarded_honey", 4, "Comb of Guarded Honey", "It's nearly black, and it tastes of about nine flowers.", "Honeyguard Wasp"), get("roc_egg", 1, "Roc's Egg", "It's warm, it's speckled, and you need both arms for it.", "Wrack Roc")],
  "Don't run with the egg. I had a boy who ran with an egg.",
  "That's the honey. I can tell from here, that's just what she said, that it was dark and it caught in your throat. Hold the bowl for me, my arms are going. She'll have one bite, and she'll be six years old. That's all that any of them want, you know.")
Q("taste_of_the_sun", "A Taste of the Sun", "lh_innkeeper", "lanternhang", 26,
  """There's children in Lanternhang who are seven years old, and they've never been warm on one side. You can tell them about the sun, and they'll listen very nicely, and then they'll ask what it's fastened to. So I had a notion. There's a place on the ground called the Long Shadow, off the Barrens, where half of it's in the dark and the
  other half's always at noon. The lizards on the bright side have cooked right through by the time you catch them, or so I hear. I'd like to put that in a soup. If they can't have it on their faces, then they can have it in a bowl.""",
  get("noon_lizard", 6, "Noon-Baked Lizard", "It's still hot, and it stays that way, even in your pack.", "Glare Lizard"),
  "Keep them near your chest on the way down the ladder. You'll be glad of it.",
  "It's still warm! It's come all that way, and it's warm in the middle. Go round and tell them that supper's early. Oh, and stay for it, would you? Somebody's bound to ask what it's fastened to, and I never know what to say.")
Q("sixty_dinners", "Sixty Dinners", "wav_cook", "under_the_wave", 34,
  """My mother did sixty dinners a day, and she did it with a shop at the end of the road. I've got a wave over my head and a pot. It's the same crab every night, and lately I've caught one tapping its foot. So here's a list. There's snapper, the ones with the teeth, out of the southern Wetlands. There's shore crab from down by
  Shadowprey in Desolace, because they're quiet ones there. And I want a boar out of the Long Furrows, on the Tilting Fields, since they've been at the good wheat and you can taste it. It's a big list. It's sixty dinners.""",
  [get("snapper_steak", 6, "Snapper Steak", "It's a good firm cut. It had a good firm grip, too.", "Alligator Snapper"), get("quiet_crab", 6, "Quiet Crab", "It isn't doing anything at all.", "Shadowprey Shore Crab"), get("wheat_boar", 4, "Wheat-Fed Boar Joint", "It smells like a bakery.", "Furrow Boar")],
  "I'll have the water on. I've always got the water on.",
  "Look at that, a crab that knows how to behave. Right, get your coat off and pass me that knife. It'll be on the table at six, and it'll be the first time in three years that nobody's asked me what it is. My mother would've said that you were too thin.")
Q("more_than_a_pinch", "More Than a Pinch", "oll_salter", "the_salt_mirror", 33,
  """A trader came by with a story about a cook in the Arathi hills, at the Horde's camp up at the top. She's one of the Forsaken. She feeds the whole garrison, she can't taste a thing, and nobody has the heart to tell her that there isn't any salt in it. I've got a mountain of salt. I've got nothing else! So I cut her a block from the good
  place in the middle, where my grandfather used to cut. My wife's drawn some lines on it, one for soup, two for meat, three for potatoes. She can go by the lines. A cook shouldn't have to guess.""",
  carry("salt_block", "Eusebio's Salt Block", "It's as white as a tooth, and there are pictures scratched on it of a bowl, a cow and a potato."),
  "It's heavy, so put it at the bottom. If you lick it, then I'll know.",
  "Is it as bad as that? Nobody ever said! They always tell me that it's lovely, the great soft lumps. One for soup, two for meat. Well, that's the kindest thing that I've ever been insulted with. You watch their faces tonight. I can't taste it, but I can see it.", to="rfp_tf_forsaken_cook")
Q("weak_ale", "The Ale at the Last Rampart", "wr_innkeeper", "wardenrise", 38,
  """The beds are hard, the ale's weak, and I've made my peace with the beds. These lads go up on that wall every night, and what they come down to is water that's been shown a barrel. There's a drink that they used to make in Theramore. My uncle had one once, and he named a dog after it. The city's gone now, there's just a hole with eight
  corners, but the cellars are still down there under it, and there's rats in them the size of barrels that have been rolling the barrels about. Get me five casks, and get them back up here without drinking them.""",
  get("theramore_cask", 5, "Cask of Theramore Red", "There's a lighthouse burned into the lid, and there are teeth marks round the lighthouse.", "Cask Rat"),
  "It's a long way down and a longer way back. I've heard all the excuses.",
  "That's a color, isn't it? You can't see through that! I'm going to stand it on the bar, and I'm not going to say anything, and we'll see who notices. The first one's to the city. The second one's yours, and there isn't going to be a third one, because I've met you.")
Q("flour_for_a_baker", "Paid in Full", "tm_tf_flour_wife", "tarren_mill", 24,
  """My brother found this when he was moving the shelves. It's an order, and it's paid for. It's four sacks of the best white, for a Jonah Crumb, a baker in Theramore, and it's from three years ago. It was going on the Friday boat. Then there wasn't a Theramore, and it was put behind the oats and forgotten. Well, I've heard that he's alive. They say
  that he was out of the shop when it went, and that he's sat outside it ever since. That's the marsh, down past the Wyrmbog, so I wouldn't go yet. One day you'll be passing, though. We've had the man's money for three years.""",
  carry("crumb_flour", "Four Sacks for J. Crumb", "It's fine white flour, and the ticket on it says 'Paid, with thanks.'"),
  "I've sieved it again, so there's nothing in it. Mind the damp.",
  "That's my handwriting. That's what I'd gone out about! I went to see why it hadn't come, and I was stood on the quay being cross about it. I was so cross with that miller. Oh, look at me, I've got it all down my front. I'm going to build an oven. I've got half a wall, and I'm going to build an oven against it.", to="dwm_baker")
Q("surgeons_leeches", "The Surgeon's Leeches", "wr_surgeon", "wardenrise", 37,
  """People pull faces at a leech, and those people have never tried to save a crushed hand. There's nothing else that'll keep the blood moving in it. I had a jar of thirty when we came up here, and they've all died of the cold, and since then I've taken off eleven fingers that I might have kept. I want jungle ones. They're in the
  middle of Stranglethorn, round Lake Nazferiti, in great swarms, and I'm told that you won't have to look for them because they'll do the looking. Bring me twelve, alive, in water. If you're squeamish, then think about the fingers.""",
  get("jungle_leech", 12, "Jungle Leech", "It's in a jar, and it's looking at you as well as it can.", "Snapjaw Leechswarm"),
  "Put the lid on properly. You only make that mistake the once.",
  "Look at the size of them! Beautiful, every one of them. I've got a boy in the end bed with a thumb that's gone the wrong color, and he was going to lose it at sundown. Come and hold the lamp, and we'll introduce him.")
Q("cheese_for_menethil", "A Cheese for Menethil", "hsh_cook", "the_white_fold", 40,
  """This one's ready. Listen to that, there's no hollow in it anywhere. It's for a woman called Agnes, in Menethil Harbor, whose man's never off his nets. A peddler came through, years back, and she'd sent some thread up with him as a present, for no reason, only that he'd told her about us. It was good thread. It doesn't scratch. I've been putting a
  cheese by for her ever since, and I've never had anybody going that way who I'd trust with it. You smell honest, and you haven't touched the crust. It's down off the roof of the world and right along the coast, so take care on the way.""",
  carry("white_cheese", "Brona's White Cheese", "It's as heavy as a cobble, it's wrapped in a cloth that's been sewn with very fine thread, and it sounds perfect."),
  "Keep it out of the warm. It talks if it gets warm.",
  "That was four years ago! It was only a reel of thread, love, I'd bought two by mistake. And she's sewn the cloth with it. Would you look at those stitches? You could run your fingers along that and not find one. Pell, come in off that net, we've got a cheese.", to="mh_tf_az_net_wife")

# ------------------------------------------------------------------ things to work with
Q("bridge_pins", "Pins for the Southspan", "we_bridgewarden", "white_expanse", 6,
  """That crack's grown a finger since the thaw. The Southspan's nine hundred years old, and what holds it together is forty stone pins, cut in the Shardcut and never touched since. Four of them have gone. The post up there has cut me four new ones, and they sent them out by the cart road, and that was the last that anybody saw of them.
  The Splitstone crews in the North Shardcut have been robbing the carts. They'll have the pins, and they won't have any idea what they've got. It's over past the Shattered Reaches. Get them back before the next storm, or I'll be a bridgewarden with a very fine view and no bridge.""",
  get("span_pin", 4, "Southspan Pin", "It's as long as your forearm, and it's cut so true that it slides through your fingers.", "Splitstone Cart-Robber"),
  "Walk in the middle on your way over. I'm not joking.",
  "You've got all four! Stand back, and mind your toes. There she goes. Did you hear that? That's a bridge that's just stopped worrying. My grandfather used to say that it hums when it's happy, and I always thought that he was having me on.")
Q("proper_tractor", "A Proper Tractor", "we_farmhand", "white_expanse", 5,
  """I sold four hundred tractors, and I never drove one, and now I'd give my left leg for the worst of them. I've been digging this field with a spade since I got here. Farmer Hollin thinks that I've made them up. But I could build one. I know every part that there is, I've got the catalog in my head! It's only the axles that I can't get. Then a man
  on the skiff tells me that there are goblins who race motor cars on a salt flat, in the south of Kalimdor, the Shimmering Flats. Scrappers pick over the wrecks. It's no place for somebody who's just fallen out of the sky, I know. Put it on your list, and I'll keep digging.""",
  get("racing_axle", 2, "Racing Axle", "It's bent at one end, and somebody's scratched 'SORRY' on the other.", "Dustwheel Scrapper"),
  "There's no hurry at all. It's only potatoes.",
  "You've been gone so long that I've dug the whole field twice. These are racing axles. These are off something that does two hundred! Farmer Hollin, come and look at this, come and tell me again that I made it up. It's going to go up and down that row like a rocket. I'll have to do something about that.")
Q("rope_that_holds", "Cord for the Anchors", "ah_gate_crew", "anchorhold", 8,
  """You see all these lines? Every one of them's stopping something from floating off, and half of them have been mended so often that there's more knot than rope. Hemp's no good up here, because it freezes. We had a bit of silk cord once that somebody brought up from the ground, and it's still holding the cookhouse on. It was
  spider's silk. It came from a wood, he said, that got up and walked about, somewhere in the east of Tirisfal, and there's spiders living in the leaf piles. Eight hanks would do the whole of the gate. I'd sleep better, and so would the cook.""",
  get("leaf_silk", 8, "Hank of Leaf-Spider Silk", "It weighs nothing, and you can't break it. You did try.", "Leaf-Pile Spider"),
  "If the wood walks off while you're in it, hang on and see where it goes.",
  "That's the same stuff, that is. Give me a hand and pull. No, properly pull! See, it doesn't even creak. That's the gate done, and the bell, and there's enough over for the bridge. You can go and tell the cook that he's staying.")
Q("skiff_sails", "Moth Silk for the Skiffs", "lw_skiffmaster", "loftwood", 12,
  """Canvas is heavy, and up here heavy's another word for down. The good sails are moth silk, and we used to buy it off a trader who got it from the Quiet Kingdom, on the ground, in the south of Tirisfal. They've been in mourning over there for as long as anybody knows, and the moths have been eating black crepe all that time. It's made them big, and
  it's made the silk very fine. It dyes, too, once you've washed the sadness out of it. Ten cocoons would make me one new sail. I've got a skiff that's been listing to the left since the winter, and the passengers have started to lean without being asked.""",
  get("mourning_silk", 10, "Mourning-Moth Cocoon", "It's black, it's soft, and it sighs a little when you pick it up.", "Mourning-Moth"),
  "Give them a minute's silence when you're there. They like it, and it costs nothing.",
  "Feel how thin it is! You could read a letter through it. I'll boil it with a bit of madder, and it'll come up red, and nobody'll ever know that it's been to a funeral. The next time you want to go somewhere, you can sit at the front.")
Q("tether_grease", "Grease for Veyl's Chains", "sr_tether_keeper", "the_shattered_reaches", 11,
  """There's one anchor left on Veyl, and it's holding, and it screams. It's rust, that's all it is, but you try telling that to people whose houses are on the end of it. I want bear fat. Lamp oil goes stiff in the wind, and goose fat goes off, but a big thistle bear in the autumn is nothing but grease with a temper. They're on the ground, in the north
  of Darkshore, all through the fog by the river. Eight tubs will do every link that I can reach. The ones that I can't reach, I'll do anyway, and I'd rather that you didn't watch.""",
  get("bear_grease", 8, "Tub of Bear Grease", "It gets on everything. It's on the tub, and the lid, and you.", "Thistle Bear"),
  "Bring a rag. Bring more rags than you think.",
  "Listen to that. No, listen, there isn't anything! That's the first time in a month that I've been able to hear the birds. They'll be coming out of their doors over there now, wondering what's wrong. I'm going to do the last six links before I lose the light. Hold my feet.")
Q("thirty_one_lamps", "Wax for Thirty-One Lamps", "dsh_lamps", "auberdine", 14,
  """There are thirty-one lamps, and since the fog came in they've been lit for all of the day and all of the night as well. That's twice the wax, and there was never enough of it before. I used to go up to the hives in the glade, but the bees have given up. A traveler left me one candle, though, and it's been burning for nineteen days. It came from inside a birdcage.
  That's what he told me, a golden cage the size of a valley, up in the sky, and there are moths in it that live inside the bell. The Open Cage, he called it. If you ever find it, then eight good lumps would see us through the winter.""",
  get("bell_wax", 8, "Lump of Bell-Moth Wax", "It's gold, and it rings very faintly if you flick it.", "Bell-Moth"),
  "I'll put one in the window by the boat, so that you can find your way back.",
  "It doesn't even smoke. Look how far that goes! I can see the pump. I haven't been able to see the pump from here since it happened. I'll do the ones along the quay tonight, and then the boats can see us. You'd better put your hood up, or they'll all want to shake your hand.")
Q("somewhere_sunny", "Somewhere Sunny", "dsh_herbs", "auberdine", 16,
  """I had six sunflowers. They were a joke, really, a sailor gave me the seeds. They've come up, and they've turned round and round looking for it, and now they've all gone to face my lamp. I can't bear it. They can't stay here. There's a farmer up in the sky called Edda Fernhill, on the Tilting Fields, and she grows tulips by the acre with
  nothing between them and the sun. She'd know what to do with them. Would you carry them there for me? You'll have to be good with a blade before you get that far. Tell them that it's coming, if they start to droop.""",
  carry("six_sunflowers", "Six Sunflowers in Pots", "They're leaning toward you. You must be the brightest thing in the room."),
  "Give them a drink in the mornings, only a little one, and turn them so that they're even.",
  "All the way from the fog? You poor things, look at the necks on you. We'll have you in by the south wall. There, do you see that? They haven't been out of the pot for a minute, and they're looking straight up. I'm sending that woman some bulbs. Tulips don't mind the dark, if you tell them that it's winter.", to="tf_wheat_farmer")
Q("blank_pages", "A Thicker Book", "bmv_tf_scribe", "bloodmoon_village", 18,
  """That's the last page. I've written small, I've written in the margins, and last night I wrote up two worgen on the inside of the cover. The elder says that a ledger's a ledger and we'll have a new one when this one's done. It is done. The trouble is that nobody makes paper on Fenris. There's a place on the far side of Hillsbrad, though, called the Undelivered,
  and it's all letters, streets of them, and the wind gets in and the blank ones come loose and fly about. They bite, I'm told. Bring me twelve, once you've got a thick pair of gloves. I'd ask for more, but I'm trying to be hopeful about the worgen.""",
  get("blank_sheet", 12, "Blank Sheet", "It's good heavy paper, and it's stopped struggling.", "Loose Leaf"),
  "I'll use my sleeve until you're back. It won't be the first time.",
  "Oh, it's laid paper! It's got a watermark. I'm almost sorry to put a worgen on it. I'll do the first one tonight, there's a big gray one who's been at the north fence, and I'm going to give him a capital letter.")
Q("canopy_pollen", "Something to Sneeze At", "bmv_tf_herb_woman", "bloodmoon_village", 18,
  """Wolfsbane's all very well, but they're getting used to it. There was one on Tuesday who only sniffed. If a sneeze buys you a minute, then what I want is a thing that'd buy you five. I had a cousin who worked in the sky, in the Gilded Canopy, and she had to come home because of the pollen. It comes off the trees in great gold drifts, and it gets up and floats about after you.
  She sneezed for a week. She broke a rib! So I'd like ten good handfuls of that to hang over the doors. You'll want to tie something round your face, and I'd stand well back when you open the bag.""",
  get("gold_pollen", 10, "Handful of Gold Pollen", "It's in a bag, inside another bag, and your eyes are still streaming.", "Pollen Wisp"),
  "Breathe out when you grab it. Out, not in!",
  "Put it down over there. Further away than that, and bless you. Now that, that's what I call a deterrent. We'll put a pinch in a paper twist, and the children can throw it. If you hear something out in the reeds tonight that sounds like a barn door falling over, then that's us.")
Q("backward_mill", "The Mill That Goes Backward", "bkw_miller", "the_backwater", 18,
  """My father's stones were cut to turn with the sun. The river's turned round, and so have they, and a millstone that's going the wrong way doesn't grind, it polishes. I've got the shiniest wheat in Silverpine. What I need's a left-handed dressing, that's a different pattern of cuts, and I've never seen one. But there's a miller called Barnabas Hale, up on the
  Tilting Fields in the sky, who's got nine mills and no two alike. If anybody has the pattern for it, then he has. This is the drawing of mine. Tell him that the water's running uphill, and tell him that I haven't been drinking.""",
  carry("mill_drawing", "Josiah's Millstone Drawing", "It's a very good drawing of a millstone. He's put 'WRONG WAY' in the corner with an arrow."),
  "It's a fair climb. I'll be here, polishing.",
  "He says that it's going uphill? No, I believe you, you should see what my pasture's doing. A left-handed stone, now, I've got one of those. My grandmother put it in for a bet. Here, I'll lay some paper over it and rub it with a bit of charcoal, and he can cut straight off that.", to="tf_furrow_miller")
Q("left_handed_stone", "The Left-Handed Stone", "tf_furrow_miller", "the_tilting_fields", 24,
  """There you are, that's the whole face of it, every furrow. He's to start from the eye and work outward, and he's to go slower than he thinks. My grandmother cut the first one in a night, because somebody at the fair told her that it couldn't be done. She won a goose. It's been turning ever since, and I've never told anybody that it does the
  best pastry flour of the lot. Take it down to him at the Backwater. If he's got the river that he says he's got, then he might find that he's better off. Tell him about the goose.""",
  carry("stone_rubbing", "Rubbing of a Left-Handed Stone", "It's a wheel of black lines, and it makes you a bit dizzy if you follow one with your finger."),
  "Don't roll it too tight, or the charcoal comes off.",
  "Well, I'll be blowed. It's just the same, isn't it, only it's all looking at itself in a mirror! I can have that done by the end of the week. Dorrit, are you there? Tell them that there'll be bread. She won a goose with it? I'd have given her the farm.", to="bkw_miller", after="backward_mill")
Q("two_schools", "From One School to Another", "bkw_teacher", "the_backwater", 18,
  """I had a diagram of a hill with an arrow on it. I've turned it upside down on the wall, and the children were very good about it, but you could see that they'd started to wonder about everything else. So we've had a talk, and we've decided that we can't be the only ones. There's a schoolmaster called Bram Oakley, over in the Wandering Wood, and his whole town gets up and walks.
  What does he put on his wall? The children have written to his children. It's nineteen letters, and they've each drawn what's outside of the window. Would you take them? It would do us good to hear from somebody whose geography's gone wrong too.""",
  carry("nineteen_letters", "Nineteen Letters From Millward School", "There are a great many drawings of herring."),
  "Billy's is the one that's wet. I've given up asking him why.",
  "Herring, in the yard! Oh, that's marvelous. Class, sit down, or lean, whichever suits you at the moment. We're going to put these up in order, and then we're going to write back, and I want everybody to draw what's outside of the window. Yes, Tom, it'll have changed by the time you've done it. That's the lesson.", to="wwd_teacher")
Q("second_copy", "A Third Copy, Just in Case", "dr_tf_scribe", "dawnrest", 9,
  """There are two copies of the Lightwarden's notes, so that if one of them burns, there'll still be the other. They're both on the same shelf. I've pointed this out. I was told that it was a very good shelf. So I've made a third one, on my own time, and nobody knows about it except for you. There's a reader in the Lenswold, in the sky country, called Isaura Ambry. She looks after letters that
  nobody's read for four hundred years, and I can't think of anybody who I'd trust more. It's a fair way for you yet. Get it to her when you can, and please don't stand near any candles.""",
  carry("third_copy", "The Third Copy", "It's two hundred pages in a very small neat hand. On the last one she's written 'I'm sorry if this is wrong.'"),
  "Wrap it in something. Then wrap that in something else.",
  "She's copied the smudges. Do you see? Here, and here, she's drawn round every one, and put a note to say that it's a smudge. I've been waiting my whole life for somebody who does that. It's going in the case with the good lock. I'd like to write to her, only I'm rather particular about my ink.", to="lz_isaura")
Q("particular_ink", "Particular About Ink", "lz_isaura", "the_lenswold", 15,
  """She's used a naga ink. You'd know it anywhere, it's got that green in it when you tip the page, and it doesn't fade. It's never faded. There are letters in it here that were older than this college! There hasn't been any to buy since the sea traders stopped. The sirens on her own coast make it, the Saltspine ones, down below the Duskfall Woods, and they keep it in little shells round their necks.
  Six of those would last me for ten years. I can hardly write to somebody who draws round smudges and do it in brown.""",
  get("siren_ink", 6, "Shell of Siren's Ink", "It's black until you tip it, and then it's the green of deep water.", "Saltspine Siren"),
  "They sing when they're cross. Hum something, and you won't hear the words.",
  "There, tip it, do you see? That's the sea at night. 'Dear Scribe Quillbright,' I'll put, only that's too stiff. 'Dear Annalis,' then. Oh, that looks well, doesn't it? You can go now, if you like. I think that I'm going to be some time.", after="second_copy")
Q("never_unpacked", "The Bundle", "dh_amberwatch_hauler", "amberleaf_glade", 5,
  """It's full of maps, if you were wondering, and I can see that you were. My father surveyed the whole of Quel'Thalas, every wall and every spring, and he handed it to me at the gate and told me to run. So I ran. It's been over a sea and up a hill with me, and I've never been able to open it, because none of it's there any more. There's a man called Elandrin who draws maps at Kael's Bastion,
  down in the crystal caverns under the Arathi country. My father taught him. He ought to have it. It's a long road, and a deep one, and it might be years before you're down there. That's all right. I've had practice at not opening it.""",
  carry("quelthalas_maps", "Caelan's Bundle", "It's wrapped in a good cloak, and the knots haven't ever been undone."),
  "It's strange, isn't it? My arms keep coming up.",
  "I know that knot. He tied everything with that knot. Is his boy alive, then? Give it here, and help me clear the table. Look, it's the Sunstrider road, and there's my own street. He's marked the bakery. Everybody down here has forgotten where the bakery was, and they fight about it. I'm going to hang it where they can all see.", to="kb_cartographer")
Q("count_it_instead", "Count It Instead", "kb_cartographer", "kaels_bastion", 34,
  """The first three surveys disagree with each other, and now the fourth disagrees with all of them. The cavern doesn't move. It's been sat up with and watched. So it's the light that's doing it, all this crystal throws it about, and there isn't a line down here that you can trust your eyes on. Then I heard about somebody who's never had that trouble. There's a map-maker called Rory Coldbyre, on the White Fold, away up
  over the far side of the Tallows, and he does the whole of it by counting his steps. It's all written out here, everywhere that I've gone wrong. Would you ask him how he does it? There's no pride in it. There was, about two surveys ago.""",
  carry("four_surveys", "Four Surveys That Disagree", "They've been laid on top of one another and pricked through with a pin. None of the holes line up."),
  "Tell him that I'll pay him for it. Tell him that I'll pay him in rope.",
  "Give us your hand, and put it on the paper. I can feel what he's done. There's four of them, and he's started from a different place each time! You can't do that. You've got to have a door that's always the same door. Tell him to put a bell up by the front gate, and to go forty steps off it and stop, and to do nothing clever at all. It'll come right.", to="hsh_rory")
Q("two_straight_lines", "Two Straight Lines", "dwm_mapmaker", "where_theramore_was", 40,
  """Roads, harbors and city walls, I've surveyed all of them, and I've never in my life seen an edge like that one. There isn't a chip in it. It's been measured forty times, and all that I've got is forty of the same number. There's a young woman up in the Badlands who's having the same sort of trouble. Priya Natarajan, she's called, and she's a geologist. She's supposed to be mapping where one kind of rock turns into
  another, and it doesn't turn. It just stops, and there's the next one. Give her my figures. She won't know what they mean, and neither do I. It'd only be good to have somebody to look at them who won't tell me that it was the weather.""",
  carry("edda_figures", "Edda's Forty Measurements", "It's the same number forty times. She's checked it, and she's put a tick by every one."),
  "Don't tell her what I think. I haven't told you, and I'm not going to.",
  "Forty times, and she's got no spread on it at all? You always get a bit of spread. If you measure your own kitchen table, then you get a bit of spread. Okay, then, I'm going to put mine next to hers. I'm not going to write a conclusion, because I haven't got one. You can tell her that I didn't sleep either, though. That I can give her.", to="bn_geologist")
Q("good_rope", "Three Hundred Fathoms", "lh_basketmaster", "lanternhang", 26,
  """That rope's got about a year left in it. It's three hundred fathoms, and there's a basket on the end, and there's people in the basket. Everybody up here makes a thin sort of line, pretty stuff, and you wouldn't hang washing on it. What I want's dwarf rope. When the Thandol Span lost its middle, there was a dwarf who strung a rope bridge across the gap, and it's carried wagons ever since. Hilda Stonebraid, that's
  her name, at the top of the Wetlands. This is what I need, and it gives the length and the weight. It says what we can pay, and it says how deep it goes. The second one's the one that she'll look at, if I'm any judge.""",
  carry("rope_order", "Orla's Rope Order", "It gives the length, the load and the drop. Under 'reason' she's put 'People.'"),
  "Go over the bridge while you're there, and tell me if it creaks.",
  "Three hundred fathoms, over nothing at all, in the dark? And who's been splicing it for her, does it say? She's been doing it herself, has she? You can tell Basketmaster Tetherby that it'll be on the first skiff that can lift it, and that she's not to pay me until it's been up for ten years. And you can tell her to go and get some sleep.", to="wn_span_warden")
Q("level_floor", "Something to Level a Floor", "bw_innkeeper", "bracewell", 25,
  """It's the only flat floor in Bracewell, and it's flat because my husband gets up at five and knocks wedges in under it. We've used up all of the oak. We've used the shutters, and we've used the piano. It's got to be a hard wood that doesn't squash, and it's got to be light, or we'll go over all the sooner. There was a logger who stopped here once and talked for two hours about aspen. I
  can't say that I was listening until he came to that part. Hateg Barkhand, he was called, and he's in Stonetalon, up in the aspen country. Take him this. It's the last wedge that we cut, so he'll see what we're after.""",
  carry("last_wedge", "The Last Oak Wedge", "It's an inch and a quarter at the thick end. There's still a bit of piano varnish on it."),
  "Walk downhill to the door. It's the only way that it goes.",
  "This is oak, and it's been crying. Look, it's crushed along here. How much floor's sitting on it? You don't say. Then green aspen's no use, she'd have it like porridge. You want it seasoned two years, and cut on the quarter. I've got some of that. I was keeping it for a door, but nobody's going to fall off a door.", to="asp_logger")
Q("aspen_wedges", "Forty Wedges", "asp_logger", "the_aspen_wilderness", 26,
  """That's forty, and I've numbered them. Her man's to put them in from the low side, thin end first, and he's to tap them and not hit them. If he hits them, then I'll hear it from here. The islands up there are leaning, aren't they? I've felled trees on a slope for the whole of my life. The thing about a slope is that you get used to it, and then one morning you're standing somewhere flat and you fall over. Tell her that they'll want new
  ones every second winter. Tell her that I'll have them cut. I don't talk much, as a rule, but I had a good time in that inn.""",
  carry("aspen_wedge", "Forty Aspen Wedges", "They weigh next to nothing, and they've been sanded. Nobody asked him to sand them."),
  "Keep them dry until they're in. After that it doesn't matter.",
  "He's numbered them! Come and see this, Joss, he's numbered them, and he's sanded the ends. Go on, get down there and put number one in. Did you feel that? My soup's gone level. I'm going to stand a marble on the bar, and the first person who can make it roll gets a free drink.", to="bw_innkeeper", after="level_floor")
Q("white_horsehair", "Hair for a White One", "wsh_small", "the_sunken_queen", 20,
  """The black ones are easy, and I've got a barrel of black. It's the white ones. A little girl in Tarren Mill has wished for a white pony with a real tail, she was very clear that it's got to be a real one, and I'm not going to send her a pony with a tail made out of string. Now, there's a kingdom in the north where they've been having the same funeral for years, and the horses that pull the hearse are as white as milk. It's
  the grief, I think, or else it's the powder. They shed something terrible. Six good hanks would do me. You might find that they don't want to stand still for it.""",
  get("hearse_hair", 6, "Hank of White Horsehair", "It's as white as milk, and it's been combed every day for thirty years.", "Hearse Horse"),
  "Take a carrot with you. I don't know that they eat, but it's good manners.",
  "Now that's a tail. Look at the way it falls! I'll have her done by the morning. She'll be fourteen hands of nonsense, and she'll have a temper, because they always do when they're wished for that hard. I'll put a black hair in it too, just the one, so that she knows it's real.")
Q("held_farthing", "He's Still Holding It", "wsh_bell", "the_sunken_queen", 22,
  """It's the farthing, the one in Desolace. I've been listening to it for three weeks now. He takes it out of his pocket, and he holds it over the water, and then he puts it back. You get to know them, from the way that they breathe. He's a guard, I think, an orc, on the road in the north of it, the one that comes down out of Stonetalon. He's called Dakrath. We're not supposed to do this, but it's
  getting so that I can't hear anybody else. Give him this, will you, once you can manage that road? It only says that it doesn't have to be a big one.""",
  carry("listeners_note", "A Listener's Note", "It's on pink paper. It says 'It doesn't have to be a big one, love. Yours, D.S.'"),
  "You didn't get it from me. You found it in a well.",
  "Who told you about that? Nobody knows about that. I've got a brother, all right? We had words, and it was years back, and I thought that I'd wish we hadn't, and then I thought that it was a stupid thing to waste one on. It doesn't have to be a big one, she says. Look the other way for a minute, would you? I'm going to go and stand by the trough.", to="dn_road_warden")
Q("second_tune", "A Second Tune", "qk_piper", "the_quiet_kingdom", 13,
  """I know the one tune. I've played it every day for nineteen years, in the rain mostly, and it's a grand tune, but last week I caught one of the pallbearers mouthing the words, and there aren't any words. There's a fellow who plays the accordion over in Auberdine, across the sea on the Darkshore side, by the name of Bartley Snook. My cousin heard him off a boat, and she danced. She was seasick at the time! Would you give him this? It's my tune, I've
  written it down, and I'm asking if he'd swap me one. It'd need to be something that you could still carry a coffin to.""",
  carry("sad_tune", "Lachlan's Tune", "It's one page of music. There's a note at the end to say that you go back to the start."),
  "If he wants to hear it, just hum it slowly and look at your boots.",
  "Give it here. Ah, now, that's gorgeous, that'd take the paint off a door. And he's been playing this for nineteen years with nothing else in his pocket, the poor devil. Hold on to that glass for me. I've got just the thing for him, it's a tune that my mother had, and it starts like a funeral and it ends like a wedding.", to="dsh_grocer")
Q("starts_like_a_funeral", "It Starts Like a Funeral", "dsh_grocer", "auberdine", 14,
  """There, I've written it big, because I don't know what the light's like over there. It's in two halves. The first half you could bury a king to, and nobody'd lift an eyebrow. Then there's a wee turn, there, do you see it, and after that God help you if you've got a wooden leg. Tell him that he doesn't have to play the second half. He can just know that it's there. I played it at my own father's, and we got as far as the
  gate before my aunt went. Bring it back to him in the Quiet Kingdom, and tell him that I'm keeping his.""",
  carry("two_part_tune", "Bartley's Tune", "The first half's marked 'slow.' The second half's marked 'you'll see.'"),
  "I've the other one stuck in my head now. That's me done for the week.",
  "Is that the whole of it? Let me try the front end. Aye, that's respectful, that's just lovely. And then it goes round there, and up. Oh, I can't play that here. Did you see that? Old Fergus's foot moved! I'll do it on Thursdays, when it's only the crows.", to="qk_piper", after="second_tune")
Q("keeper_to_keeper", "From One Keeper to Another", "dsh_light", "darkshore_north", 15,
  """My lamp's dark, and I trim it all the same. You'll think that's an old elf's foolishness. But there's a light to the south, right down past Dustwallow, that stands beside a city that isn't there any longer, and I've heard that the man in it does just the same thing. He's a human, Barnaby Stell. He can't have had very many years at it. I've had four thousand, and I've learned some things about wicks, and about what you say to yourself in the small
  hours. I've put them down for him. It's too far, and it's too dangerous for you now, and he isn't going anywhere. That's rather the point of us.""",
  carry("keeper_letter", "Naelin's Letter", "It's four pages about wicks, and then there's one line at the bottom that isn't about wicks."),
  "Walk softly on your way out. The bones on the beach are asleep.",
  "Four thousand years, did you say? Let me sit down. 'Trim it square, and never at an angle.' I've been doing it at an angle! Well, there you are. And what's this on the end? 'You're not the only light on the coast.' No, I don't suppose I am. It's a good hand, that. I'll need to find a better pen.", to="dwm_light")
Q("still_burning", "Still Burning", "dwm_light", "where_theramore_was", 40,
  """It's a short one, since there's not much that I could teach an elf. There's a trick with the glass, though, that my old dad showed me. You breathe on it, and you use newspaper. She won't have newspaper, so I've put some in. It's three years out of date, it's got the harbor times on it, and I find that I don't need those now. Tell her that I've squared off my wick, and that it's burning a good foot higher. You couldn't
  see it from up there. You'd need to be a gull. But I went up last night, and I gave it one long and two short, north by west, just in case.""",
  carry("barnaby_letter", "Barnaby's Letter", "There's half a page, and it's wrapped up in the Theramore Gazette."),
  "Go steady on the flats. The tide comes in from the side there.",
  "It's an old newspaper! In four thousand years, it never came into my head. One long and two short, he says. Do you know, I was out on the gallery that night. There was nothing to see. There was only the fog, the same as ever, and I stood and looked south for quite some time, and I couldn't have told you why.", to="dsh_light", after="keeper_to_keeper")

# ------------------------------------------------------------------ makers, scholars and one of each
Q("feathers_for_ugak", "One From Every Coast", "crossroads_child", "crossroads", 13,
  """All the caravans are counted, so now I'm doing birds. You can't count them if you haven't got one. That's my rule, it isn't Ma's. There's a vulture, and there's two chickens. Now I want a screecher from the Echo Isles, and that's easy, everybody goes there. Then I want an owl from the wood that walks, over the sea, because the wind rider man says that they've got one that's up all day. And I want a gull from the sky! There's gulls in
  the sky, on the Coffer Ring, and they've got lightning in them. That'd be five sorts, and nobody at the Crossroads has got five.""",
  [get("isle_feather", 1, "Isle Screecher Feather", "It's green on the one side and very loud.", "Isle Screecher"), get("owl_feather", 1, "Tired Owl's Feather", "It's brown, it's soft, and it's half asleep.", "Owl, Up Too Early"), get("storm_feather", 1, "Stormcrest Feather", "It gives you a little shock whenever you forget about it.", "Stormcrest Gull")],
  "Don't get a chicken. I've got two chickens.",
  "That one bit me! It bit me, and it's only a feather! This is the best one, this is the best one that anybody's ever had. That makes five. I'm going to put them all in the one hat. Do you know how many caravans it's been since you left? You can guess, but you won't get it.")
Q("shells_for_edson", "Shells From Other Beaches", "rq_edson_fortes", "echo_isles", 12,
  """The trolls won't buy them, you see, because they've got the same shells at home. It's a real problem. What you want in a bracelet is a shell that somebody hasn't stepped on that morning. So I've been asking the sailors. There's a pink one from the elves' island, Amberleaf Glade, off a tideshell crab. There's a gray one from the north of Darkshore that's got a hole in it already, and that saves me a job. And there's a river in Silverpine that
  runs backward, and there's sea crabs in it, and they're homesick! You can hear it if you put one to your ear. Four of each, and I'll make you one for nothing. Don't tell my sister that I said nothing.""",
  [get("pink_shell", 4, "Tideshell", "It's the pink of the inside of a cat's ear.", "Tideshell Crab"), get("gray_shell", 4, "Holed Gray Shell", "There's a neat little hole in it. Something's been at it.", "Shingle Crawler"), get("homesick_shell", 4, "Homesick Shell", "You put it to your ear, and it's asking you for directions.", "Homesick Crab")],
  "Two for a silver when they're done, but for you it's still two for a silver.",
  "Oh, this one's crying! I can sell that, I can sell that to anybody who's got a mother. Hold your wrist out. There you go, one pink, one gray, one sad. It suits you. My sister's going to ask what you paid for it, and you're going to say four silver and look upset.")
Q("bait_that_falls_up", "Bait That Falls Up", "ub_fisher", "the_underbed", 12,
  """De river's on top of us, mon, so you got to fish upward. Dat part I worked out. But de worm, he fall back down on your head every time, and den de fish laugh at you. I been t'inking about it for two years. Now somebody tell me dere's a river up in Silverpine, de Backwater, dat run de wrong way up a hill, and dere's eels in it dat only know how to go up. You cut a bit of dat, and you let go of it, and where it going to go? It going to go up!
  Get me six. Dey strong, so wait till you strong too. I got nowhere to be.""",
  get("uphill_eel_bait", 6, "Piece of Uphill Eel", "You have to keep hold of it. It wants the ceiling.", "Uphill Eel"),
  "Keep de bag tied shut, or you going to be chasing it round de rafters.",
  "Watch dis, now. I let go. Look at it, look at it go! Straight up, like it got a letter to deliver. And dere he is, de old one wid de scar, he never seen a t'ing like dat in his life. Step to de side, mon. Step to de side now, he coming down!")
Q("late_homework", "Late Homework", "ls_tf_gate_student", "lowstair", 15,
  """It's four hundred words on 'What Lives in a River,' it was due in the spring, and I've never seen one. We haven't got one! It's an island in the sky, it's got a pond. Everybody else copied theirs out of a book, and she knew, she always knows. So I thought that if I turned up with the real thing, then she might not ask me what month it is. There's a river in Durotar with a whole village under it, and there's lurkers in the reeds. There's one in the
  north of Darkshore called the Cliffspring, and something in there's got a snout. And I'd like a stinger off one of those flat ones in the Echo Isles, though I think that may be the sea. I'll say that it was visiting.""",
  [get("reed_lurker_eye", 1, "Reed Lurker in a Jar", "It's still lurking.", "Reed Lurker"), get("fisher_snout", 1, "Cliffspring Snout", "It's mostly whiskers.", "Cliffspring Fisher"), get("flatfin_stinger", 1, "Flatfin Stinger", "It's as long as a pencil, and it's a good deal sharper.", "Flatfin Stinger")],
  "Is there any chance that you'd do the four hundred words as well? I thought that you might say that.",
  "They're absolutely horrible! This is the best homework that anybody's ever done! I'm going to put the jar on her desk and just stand there. What's it doing? Is it meant to look at you like that? Four hundred words. 'What lives in a river. This does.'")
Q("skate_blades", "Blades for the Long Race", "wwd_ice", "the_winter_ground", 15,
  """My grandfather skated it in 1963, and he finished with one eye frozen shut. That's two hundred kilometers. We wait our whole lives for ice like that, and here it is, it's four miles of it, and I've got a pair of skates that I made out of a cow. Bone's no good. You can't hold an edge on a cow! It wants to be steel, a special steel that's been cold for so long that it doesn't mind any more. There's soldiers standing in the frozen part of
  Ashenvale, in the east, the Rimeguard, and they've had swords on them for a hundred winters. Four good pieces would make me two blades. If you skate at all, make it six.""",
  get("rime_steel", 6, "Piece of Rime Steel", "It's so cold that it's sticky. Your glove's still on the last one.", "Rimeguard Sentinel"),
  "Blow on your fingers before you pick it up. I mean it.",
  "Do you hear that? That's how it should ring. I'll have these ground by tonight. Two of them are for you, and I won't hear anything about it, because you need somebody to race, or else it's only a man going round and round in the cold. My grandfather came in ninth, you know. He said that it was the best day of his life, and he couldn't feel his face.")
Q("leaf_book", "Leaves From Somewhere Else", "wwd_leaf", "the_wandering_wood", 12,
  """They get counted as they come down, and the good ones get pressed. It isn't for anything. People always ask me what it's for. But it struck me the other night that I've only got the one wood, and that's not a collection, that's a habit. They tell me that up in the sky there's a forest where the leaves are really gold, the Gilded Canopy, and it isn't only that they look it. And there's a college next to that, the Lenswold, where the hedges have got loose. One of
  each would do me, and flat, if you can manage it. They'll go in the book, across from ours, so that they've got something to look at.""",
  [get("gold_leaf", 1, "Real Gold Leaf", "It's a leaf, and it's gold, and it's both of those all the way through.", "Goldleaf Sprite"), get("hedge_leaf", 1, "Runaway Hedge Leaf", "It's been clipped into a very small square, and it's furious about it.", "Overgrown Topiary")],
  "If you find a red one on the way, then I've got plenty of red ones.",
  "Oh, listen, it clinks! I'll have to sew that one in. And this one's trying to get out of the book. I'll put them on the same page, and they can sort it out between themselves. That's four thousand, nine hundred and eighty now, and two. You see, it's the two that make it a collection.")
Q("the_right_wood", "The Right Wood", "fw_carver", "freewind_post", 29,
  """My father carved these before me, and mine are always the wrong color. He used mulgore oak. There isn't any, and what comes up that ramp is pale stuff that takes a knife like butter and says nothing back to you. It seems to me that if I can't have his wood, then I'll have wood that knows what it is. There's twigs that fall off the trees in the Wandering Wood, across the sea, and they get up and follow the others. Bring me three of those. There's saplings in the
  Gilded Canopy that are gold down to the heart, and I want three of them as well. They're not hard to come by, for you. They're only far. You'll see what they ought to be when I've got them in my hand.""",
  [get("walking_twig", 3, "Twig That Got Left Behind", "It's stopped wriggling, but it's still pointing north.", "Twig That Got Left Behind"), get("gold_heart", 3, "Gold Heartwood", "It's heavy, and it's warm, and there's no end to the grain.", "Gold Sapling")],
  "Don't let anybody saw it. If it's got to be cut, then I'll be the one who cuts it.",
  "This one's walked further than I have. And this one's never been anywhere, and it's perfectly content. So it's a kodo, then. It's a kodo made of the one, with the other for the horns. My father would've told me that it's the wrong color. He'd have turned it over in his hands for a long time before he said so, though.")
Q("other_mountains", "Stones From Other Mountains", "sr_tf_lodge_student", "sun_rock_retreat", 26,
  """The elder says that you don't know a mountain until you've got its name, and I've learned forty-one. Then I asked him what the mountains were called on the other side of the sea, and he said that he'd never met them. He'd never met them! So I'm going to find out. If I put a stone from somewhere else on my shelf, then I can sit with it, and it might tell me. There's a high place behind Hillsbrad called the Headwaters, and the rams there have
  got grit in their hooves. There's the Badlands, too, with all the stripes, and a cougar there'd have some between its claws. You're bound to go to both of them. Bring me a stone from each, and I'll tell you what they say.""",
  [get("headwater_stone", 1, "Stone From the Headwaters", "It's gray, it's round, and it was stuck in a ram.", "Crag Ram"), get("striped_stone", 1, "Striped Stone", "It's red, then white, then red again. You count nine stripes.", "Canyon Cougar")],
  "Don't tell me anything about them. I want to do it by myself.",
  "Don't talk for a minute. This one's old, and it's cross about something, there's water that isn't going where it should. And this one doesn't talk at all, it just counts. That's what they're like, isn't it? I got it right! That makes it forty-three. I'm going to go and tell him that I've met them.")
Q("three_colors", "It Isn't Black", "lsh_painter", "the_long_shadow", 28,
  """Everybody comes, they stand there, and they say 'My, isn't it black.' It isn't black at all! There's a green in it, down at the bottom, like an old coin. There's a red that comes at about four o'clock. And there's a blue right along the edge that'd break your heart. I can see it, and I can't get it, because all that I've got is soot. So I'm sending you shopping. The green's on the copper at the Sunken Queen, it's all over the poor woman. The red's in the foxes at Arrebol, up in the
  sky, they roll in the ocher. And the blue you'll only find in lightning glass, in the Stormbelt. Three of each. Then I'll show them what I'm looking at.""",
  [get("verdigris", 3, "Scraping of Verdigris", "It's the green of a very old penny.", "Green on the Copper"), get("fox_ocher", 3, "Pinch of Fox Ocher", "It's red, and it's got hairs in it.", "Ochre Fox"), get("storm_blue", 3, "Sliver of Storm Blue", "It isn't blue until you hold it up, and then it's the only blue that there is.", "Strikeglass Shardling")],
  "Don't mix them in the bag. I once lost a very good yellow that way.",
  "Stand there, and don't speak to me. The green goes down first, so, and then you drag the red across it while it's wet. And now the blue, just at the edge, and you've got to hold your breath. Now, then, what color is it? It took me four years and three countries to paint a shadow, and it's the brightest thing that I've ever done.")
Q("hat_with_a_feather", "A Hat With a Feather in It", "lsh_hatter", "the_long_shadow", 25,
  """In Buenos Aires you'd have one good hat, and you'd wear it to the opera and to the bank. Here they wear them so that they don't die. It's the same hat, over and over, big brim, plain band. I'm going out of my mind. What I want's a hat that's no use at all! It needs a tail feather from the peacocks in the Crownlands, the gilded ones, they've got them walking about on the lawns up there. And there's a condor over the Salt Mirror with a black feather as long as my arm.
  You'll need to be careful of that one. One of each, and I'll make a hat that you could be buried in.""",
  [get("peacock_tail", 1, "Gilded Peafowl Feather", "It's got an eye on the end, and it's looking down its nose at you.", "Gilded Peafowl"), get("condor_plume", 1, "Condor's Plume", "It's black, and it's as long as your arm, and it still has some wind in it.", "Rim Condor")],
  "If you can carry it upright, carry it upright. Never crush a plume.",
  "Look at that sweep! No, you don't put it at the side, you put it behind, so that it comes into the room after you do. It won't keep the sun off, it'll blow away if you look at it, and you couldn't fight a cat in it. It's the first real hat that I've made in three years. I may have to lie down.")
Q("unpublished", "A Theory, With Rubbings", "arr_undated", "arrebol", 24,
  """I've sent it to four colleges, and they've all sent it back. One of them had used it to press a flower. It's the work of my life! It's two hundred pages on how to read the bands at Arrebol, and it comes with rubbings. What I need is one honest reader who knows about old things that got buried. There's a woman like that. She's one of your Earthborn, Dr. Carvalho, and she's at the ruins in the south of Darkshore, where I understand that the dead have been
  correcting her. I'd like that. I'd like to be corrected by somebody who's qualified. Take her the manuscript, and don't let her put a cup on it.""",
  carry("lucan_manuscript", "Two Hundred Pages on the Bands", "It's tied up with string, and it's got a coffee ring on it already. That was the third college."),
  "If she laughs, I'd rather know. Not how loudly, only that she did.",
  "Oh, this poor man. He's got it upside down. He's got the whole of it upside down, he's put the newest at the bottom. But look at these rubbings! Look at this one, he's done every quarter of an inch, it must have taken him a year. I'd kill for a student like that. Tell him that he's wrong about everything, and tell him that I want him to write to me every week.", to="dsh_scholar")
Q("step_in_brill", "The Step in Brill", "arr_undead", "arrebol", 23,
  """You came through Brill, did you, dear? They all do. There's a bench there, just along from my old step, and Ambrose Finch sits on it. He used to sit there with his wife. She came back different, so he sits there on his own now, and I'd sit on my step, and we'd not say very much. Then I heard about the sunsets, and I got up one night and I went. I never told him! I've felt bad about it for two years. I've knitted him this. It's all the colors, you see,
  I've done it in rows, one for every evening, and I've tried to get them right. Would you put it round his neck for me? He feels it in the damp, whatever he says.""",
  carry("sunset_scarf", "Philippa's Scarf", "It's nine feet long. There's a row for every evening, and no two of them are the same red."),
  "Tell him that the gray one was a Tuesday, and that it rained.",
  "So that's where she got to. I thought that she'd gone the other way, the way that my wife went, and I didn't like to ask. Is that what it looks like up there, every night? Well, I never. Come round this side, and you can hold the end. Which one's this? It's more of an orange. I'd have liked to see that one. How far is it, would you say, for a man with a stick?", to="br_tf_square_bench")
Q("sheep_uphill", "Sheep That Won't Drink", "bkw_shepherd", "the_headwaters", 21,
  """They won't touch it. It's the same spring, it's the same water, it's only that it's going the wrong way, and a sheep knows. It's to be carted up from the Hillsbrad side in barrels, and I'm sixty-eight. There's eighty ewes. So I've been thinking about a thing that I don't like to think about. There's a man on the Tilting Fields, up in the sky, Garrow Penn. The east side of his pasture went, and his whole flock went with it, and he stayed. Three people have told
  me that now. He's got grass and he's got no sheep, and I've got the other thing. Ask him if he'd take forty of mine, till this is mended. I'd not ask anybody who hadn't stayed.""",
  carry("angus_crook", "Angus's Spare Crook", "The top's been worn smooth, and there's a notch in it for every lambing. There are fifty-one."),
  "Give him that. If he takes hold of it by the right end, then he's a shepherd.",
  "There's fifty-one lambings on this. I've not had one of these in my hand since it went. He's got mountain sheep, has he? They'll be up on the wall, they'll be in the kitchen, they'll have every one of these fences down by Sunday. You tell him yes. You tell him to send them before I've had time to think about it.", to="tf_shepherd")
Q("candles_for_the_altar", "Candles for the Sun Altar", "cl_temple_priest", "the_crownlands", 22,
  """They took the gold in the spring, and I let them, because gold's only gold. Last month they came back for the candles. A thousand years we've kept that light, and I've been keeping it since Midsummer with lamp oil in a soup bowl. I won't have it go out, and I won't have it look poor either. There's a country under the ground, called the Tallows, where the whole of it's wax. They say that the bees down there make it out of the glow. Ten good cakes of that amber would do us for
  a year. It's dark, it's a long way down, and it's not for the young. I can wait. It's what I'm for.""",
  get("amber_wax", 10, "Cake of Amber Wax", "It's got a light of its own, very small, right in the middle.", "Amber Drone"),
  "Go with the sun, then, and take some of it down there with you.",
  "They're shining, and I haven't lit them. How long has it been down there? It's never seen the sky, and it's been trying to be the sun this whole time, all on its own. Hand me that taper. We'll start with this one. If the levy comes back for these, then they can stand here and take them out of my hands, with everybody watching.")
Q("good_linen", "Linen for the Guesthouse", "ad_innkeeper", "ardenhall", 20,
  """This house had linen that kings slept in. The assessor has it now, it's on a list, and I've got twelve beds made up with curtains. I'm not proud about where it comes from, so long as it's clean and it's been hemmed by somebody who cared. There used to be a weaver in Hillsbrad who sent up a bale every autumn. I wrote to ask, and it did leave. It got as far as the Azurelode road, and the Syndicate's prospectors are using it for sacks. They're putting rocks in it! Get me back six bolts, and I'll boil
  them twice. There's a family from Lowmere in the end room, and I'd like the little ones to have a sheet that doesn't have a curtain ring in it.""",
  get("hillsbrad_linen", 6, "Bolt of Hillsbrad Linen", "There's a coal smudge on it, and a very neat hem under the smudge.", "Syndicate Prospector"),
  "Roll it, and don't fold it, because it's a week's ironing if you fold it.",
  "Would you look at that selvage, and they were putting rocks in it. Well, it'll wash. Everything washes, that's the one thing I've learned in forty years. I'll do the end room first. You're stopping the night, and you're having a proper bed, and I don't want to hear that you'd have been all right in the stable.")
Q("zeppelin_patches", "Patches for the Zeppelin", "gg_tf_zeppelin_watcher", "gromgol", 30,
  """It isn't leaking. It's breathing out. That's how I put it to the pilot, and he said that it'd breathe out into a mountain. So we need patches. Hide's too heavy, and cloth lets the gas through, and the last thing that I tried was pancakes. But there's a fish that floats. I'm serious, it's up in the sky, off the edge of the Coffer Ring, it's called a cloudskate, and it's got a skin on it like a drum. It's full of the same stuff! It's practically a small zeppelin already. Bring me
  eight skins, and I'll have her tight as a banker. You can have a free ride. You can have a free ride on the second flight.""",
  get("cloudskate_skin", 8, "Cloudskate Skin", "You've had to put a rock in the bag with it.", "Cloudskate"),
  "Don't stab it in the middle. You'll be picking it out of the trees.",
  "Look at that, it's pulling! Get a hand on that end, quick. That's one on the nose, and two on the belly, and we'll put one where the pancakes were. There she goes, she's stopped whistling. I'd got quite used to the whistling. All right, first flight's in ten minutes. You did say that you wanted the second one, didn't you?")
Q("troll_knot", "The Knot That Doesn't Slip", "gg_tf_net_mender", "gromgol", 31,
  """The trolls here taught me the jungle knot, and it's a good one, and it slips when it's wet. It's a net. It's always wet. There's an old troll at Shadowprey Village, over in Desolace on the far coast, by the name of Hasha. They say that she's got a knot that's never slipped, and that she won't show it to anybody who can't show her a better one. Well, I'm an orc, and I'm seventy, and I haven't got a better one. What I've got's a knot that my mother used for tying a baby on her back in the old
  country. I've tied it on this. Let her have a look at it. I'll be here, tying the bad one.""",
  carry("mothers_knot", "Kasha's Mother's Knot", "It's a bit of red cord. You've tried to follow the knot round, and you keep ending up back where you were."),
  "If she can undo it, then I want to know how long it took her.",
  "Come here to de light. What is dis? Dis go under, and it go under again, and den it hold itself. It don't slip because it holding its own hand! Who made dis? For a baby? Of course it was for a baby, you wouldn't take dat much trouble over a fish. You sit down, mon. I'm going to tie her mine, and you're going to carry it back, and we both going to be dead before anybody make a better one.", to="sp_net_mender")
Q("arm_for_edwin", "An Arm for Edwin", "hmf_tf_forsaken_child", "hammerfall", 33,
  """It's this one, look. It comes off. It came off in the tug of war, and it came off when I waved, and now they don't ask me to play. The apothecary says that it's as good as new, but he's never been in goal. Somebody told me that you can have a clockwork one. He said that there's owls made out of clockwork in a garden in the sky, at the Lenswold, and their wings never come off. And there's the goblins on the Shimmering Flats, too, who've got little boilers that make things go hard. If I had four
  gears off an owl, and one of the boilers, then Mum says that the smith would have a go. I wouldn't hit anybody with it. I'd just hold on.""",
  [get("owl_gear", 4, "Clockwork Owl's Gear", "It's brass, it's the size of a button, and it hoots if you spin it.", "Garden Clockwork Owl"), get("little_boiler", 1, "Little Boiler", "It fits in the palm of your hand, and it's ticking over.", "Dustwheel Boilerman")],
  "It's my left one. Tell them that it's the left one, if they ask.",
  "It's got a hoot in it! Mum, it hoots! Can he put it on me now? I'm going to go and ask them if they want to play. I won't say anything about it, I'm going to wait until they've got hold of the rope. Then I'm going to say that I'm ready.")
Q("dry_boots", "One Dry Pair of Boots", "wn_fen_trapper", "wetlands_north", 31,
  """Back home in Terrebonne you'd get wet to the knee, and then you'd go home. Here there ain't no home to it. These boots been off twice in three years, and the second time I wished I hadn't looked. You name it, I've tried it. I tried mink oil, and I tried bacon. Then a fella comes through selling candles, and he spills some on his boot, and I watch him walk clean through a slough and come out dry. It's from a place down in the caverns called the Tallows. There's slugs there that sweat it. Get me eight lumps, and I'll do
  my boots, and I'll do yours, and we'll go stand in the river like a couple of gentlemen.""",
  get("slug_tallow", 8, "Lump of Slug Tallow", "It's soft, it's yellow, and water runs straight off it. So does everything else.", "Tallow Slug"),
  "Go on down there when you've got the legs for it. I ain't going to get any wetter.",
  "Hold that over the fire a minute. Now rub it in with your thumb, all along the seam there. That's got it. Now come on, get in with me. What do you feel? You don't feel nothing, do you? Lord have mercy. I'd forgot that I had toes.")
Q("look_at_this_horseshoe", "Tell Me What's Wrong With It", "dm_unclaimed_smith", "desolace_middle", 34,
  """I can see that it's bad. That isn't the same as knowing why. The Maraudine work stone, and nobody in the clans has ever put iron in a fire. When I left them, I thought that it'd be the same thing, only hotter. But it cracks when it's cold, it cracks when it's hot, and once it cracked when I'd gone to bed. A trader tells me that there's a man in Kindlewatch, on the islands above, who's kept a giant's forge going for years. Joe, he's called. He used to do it for money, in some other
  world. This is the best shoe that I've ever made. Show it to him, and let him laugh, and then ask him.""",
  carry("bad_horseshoe", "The Best Horseshoe Brakhun Ever Made", "It's nearly the right shape. There's a crack in it that you could keep a letter in."),
  "He can keep it. I've got about ninety more.",
  "Who made this? No, I'm not laughing, come here, look at the bend on it, that's a hell of a bend. He's got hands. You know what he's doing? He's quenching it like it's stone, he's just dunking it. Tell him to go slow, and let it go from cherry to straw, and then the water. He's got no color chart. I'm going to paint him a color chart. Ninety of them? God bless him, I made two hundred.", to="kw_stoker")
Q("desert_glass", "The Other Kind of Glass", "sb_glass_picker", "the_stormbelt", 32,
  """This is what lightning does to sand, and there's people in Aurelion who'll give you a month's wages for a clear bit. Eleven years I've picked it, and I know it better than my own sister. Now there's somebody undercutting me. It's darters' wings! They come off some dragonfly in a salt desert, on the ground, and they're as clear as you like, and he's selling them as storm glass. There has to be a way to tell them apart. Get me ten wings off your glasswing darters, from the Shimmering Flats. Give me a night
  with a lamp and a bucket of water, and then he'll be seeing me in Aurelion, right next to his stall.""",
  get("darter_wing", 10, "Glasswing", "You can see your hand through it. You can only just see the wing.", "Glasswing Darter"),
  "Wrap them in straw. If they get here in bits, then I've learned nothing.",
  "Now watch this. This one's mine, in the water it goes, and you can still see it. And this is one of his. In it goes, and it's gone. You can't see it at all! That's all I need. I'm going to take a bucket to that man's stall on market day, and I'm not going to say one word. I'm only going to ask if I can wash one.")
Q("seed_barley", "Barley That Never Froze", "sf_cloud_walker", "the_stonefallen", 31,
  """It was standing. You've got to picture it, there was a whole hill of it, a week off cutting, and it froze in the one night with the wind still in it. You can walk through it now, and it rings. I've been through every barn that we've got left, and there isn't a seed that'll take. It's all dead in the middle. There's a vault, though, down under the Tilting Fields, where they keep a bit of everything, and there's borers in it that have been stuffing themselves for years. They don't chew it. They swallow it whole, and it's
  warm in there. I'd like six pouches. I know where they've been, and I don't mind.""",
  get("borer_barley", 6, "Pouch of Borer's Barley", "It's clean seed. It's a good deal cleaner than what it came out of.", "Seedvault Borer"),
  "Come back over the cloud, if you're not afraid of it. It's the quickest way, and it's very quiet.",
  "Give me one, and let me bite it. Oh, that's sweet, that's alive, that is! I know a bit of ground behind the kitchen wall where the snow's thin. It won't be a hill. It'll be about as big as a bed. I'm going to put it in tonight, and then I'm going to come out every morning and be unbearable about it.")
Q("waxed_coats", "Coats for the Gate", "rh_gatewarden", "rodhaven", 32,
  """There are three of us on this gate, and we've got the one dry coat. We take it in turns. Whoever's got it does the writing, and the other two stand there and get rained on. It's rained since I was a corporal. Good hide goes to rot inside a season here, because the water comes at it from underneath. A sailor told me about the crocolisks in the middle of Stranglethorn. They lie about in the wet from the day they're hatched, and it never gets in. I'd want eight of those. That's a coat for me, and for Brisk, and for the lad, and the bits left over can
  go on the book. The book's in a worse state than we are.""",
  get("croc_hide", 8, "Oiled Crocolisk Hide", "You've left it in the river all night, and it's dry on the inside.", "Snapjaw Crocolisk"),
  "I'll put you down in the book as 'gone for coats.' It'll look odd in a hundred years.",
  "Feel that sleeve. It's running straight off! Lad, come here, put your arms out. That's three coats. That's all three of us, stood in the rain, and there's nobody getting wet. I don't know what we're going to talk about now.")
