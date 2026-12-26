"""High roads: the Burning Steppes, Felwood, Azshara, Silithus, Winterspring, the Plaguelands and Deadwind, for somebody who's been to the top and come
back up again. The fifth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. This is where most people stop. The ones who live here have watched a lot of people arrive, and they've only seen a few arrive twice.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "hr_", "climb_high_roads", "HIGH ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "storm_glass": ("Lump of Storm Glass", "It's where the lightning went into the ground. It's still got some in it.", ["Bound Storm Spirit", "Altar Stormcaller"]),
    "fel_acorn": ("Acorn That Didn't Rot", "It's green on one side only.", ["Warpwood Treant", "Fel-Rotted Bear"]),
    "wet_key": ("Highborne Door Key", "It's an ordinary one. It's for a kitchen, or a coal cellar.", ["Eldarath Shade", "Eldarath Construct"]),
    "amber_bag": ("Amber Voice Bag", "If you hold it up to your ear, somebody's laughing in it.", ["Street Neighbour", "Street Constable"]),
    "salt_book": ("Page From a Beetle's Copybook", "'I am fine, thank you. How is your mother?' It's been marked out of ten.", ["Post Digger", "Post Spitter"]),
    "race_flag": ("Course Flag With Teeth Marks", "It says EVERLOOK TEN THOUSAND, and somebody's eaten the zeros.", ["Flats Grizzly", "Glacial River Wolf"]),
    "blue_ice": ("Chip of Old Blue Ice", "There's a bubble in it. That's air from before there was anybody to breathe it.", ["Glacier Revenant", "High Glacier Giant"]),
    "clean_seed": ("Seed Out of a Crow's Crop", "It's a grain of wheat. It's just ordinary, healthy wheat.", ["Stead Crow", "Plaguewing Vulture"]),
    "spore_glass": ("Slide of Vale Spores", "They're moving away from the light. They didn't use to mind it.", ["Vale Plague Slime", "Spore-Walker"]),
    "red_tabard": ("Scarlet Tabard, Turned Inside Out", "Whoever had it had been wearing it that way for a while.", ["Scarlet Outrider", "Scarlet Field Chaplain"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ the Burning Steppes
    q("less_moving", "I'd Like to Move Less", "es_storm_watcher", "east_steppes", 53, 1,
      "I told you once that I'd like to move less. It wasn't much of a joke. When the ogres call the storm the grass catches, and then we take down eleven tents and forty horses, and we go. We've done it thirty-one times.\n\nElder Dorj found something the last time. The lightning had come down on the old camp after we'd left it, and it hadn't burned. Everything round it was black, and there was one ring of green grass, with a lump of glass in the middle. It'd drunk it! It drank up the storm. "
      "If I had enough of that, I could put it all the way round the camp, and we could sit in the middle of it, and listen to it rain. The spirits up at the altar are full of the stuff.",
      [fetch("storm_glass", 7), kill("Altar Stormcaller", 5, "east_steppes")],
      "Carry it in wool. If your hair starts to stand up, put it down and walk backwards.",
      "They called one last night. I sat in the door of my tent. It came down eleven times, and each time it went into the glass and hummed.\n\nMy little brother's planted onions. He's never lived anywhere long enough to see one come up. He's been out there since dawn, looking at the dirt.", "same_fires"),
    q("same_fires", "One Fire Too Many", "fc_lookout", "flame_crest", 55, 1,
      "I count the fires at Blackrock every night. I've done it for years. They count ours as well, I'd imagine. There'll be some poor devil sitting up there in the wind, just the same as me.\n\nHe's been putting out a lantern on the wall at the end of his watch. I thought that it was a signal, and I had half the ridge stand to. Then I tried putting one out myself, and he did it again. We've been doing that for a month. Last night he didn't light his, and there was a warband on the south road an hour later. "
      "He was telling me. I don't know who he is, but he's an orc, and he told me. I want that warband gone before somebody up there works out how we knew.",
      [kill("Warcamp Grunt", 7, "west_steppes"), kill("Warcamp Warcaller", 5, "west_steppes")],
      "I'm going to light mine as usual. If he lights his then I'll know that he's still there.",
      "There, that's him. It's a bit late, and it's in a different window. They've moved him to a better post!\n\nOne of these days that gate's going to come open, and I'll be going up there with everybody else. I'm going to have to ask every single one of them if he's got a lantern.", None, POOL="fires"),
    q("tea_and_shouting", "He Drinks the Tea Now", "fc_envoy", "flame_crest", 54, 2,
      "You'll remember how it was when I first came up here. Your Commander shouted, and I drank tea.\n\nI must tell you what's happened. He came to my tent last night. He didn't knock, he never does. He sat down, and I gave him a bowl, and he drank it, and he didn't say a word for an hour. Then I heard somebody shouting, and it was me. I'd been shouting at him about the hay. I haven't raised my voice since I was eleven years old! "
      "He was so pleased. He said that I'd got a good chest for it. So now I'm worried that we've caught each other, like a cold. You've known the both of us for longer than anybody. Which of us has got worse?",
      [say("neither", "him", "you")],
      "I'd ask the Commander, but he'd only listen to me.",
      "I'm going to write that down, and I'm going to send it to Aigerim, and she'll laugh so much that the horses will run away.\n\nYou're to take this. It's the bowl that he used. He's asked for his own one, with a handle on it. He says that a warrior oughtn't to have to hold it with both hands."),
    # ------------------------------------------------------------------------------------------------ Felwood and the Hold
    q("still_here", "I'd Like to Still Be Standing Here", "es_treant_elder", "emerald_sanctuary", 52, 1,
      "I said to you that I was standing here before the glade was cleansed, and that I'd like to still be standing here after. That's the kind of thing that a tree says. It isn't very exciting, but I've done it.\n\nI've been thinking about what comes next. I'm not used to it. The others go and hit the green things, and it's very good of them, but I'm eleven hundred years old, and I know what I'm for. I'm for acorns. I dropped some, up in the Irontree Woods, when I was young, before it all went bad. I'd like to know if any of them are mine. "
      "The sick ones have been holding on to them. I don't think that they know why. I expect that it's because it's the last thing that they remember about being a tree.",
      [fetch("fel_acorn", 7), kill("Plaguefang Wolf", 6, "north_felwood")],
      "Don't hurry on my account. I shan't be going anywhere.",
      "Let me smell them. That one's a stranger, and that's a stranger. Oh, that's my nephew.\n\nThis one's mine. It's the crooked one. Put it down there by my foot, please, where I can see it. In four hundred years I shall have somebody to talk to.", "the_drums"),
    q("the_drums", "What the Face Should Be", "th_carver", "timbermaw_hold", 54, 1,
      "There was a totem in the yard that was waiting for its last face. I told you that I wouldn't carve one for somebody who wasn't dead. I must've said that to everybody. I was quite pompous about it.\n\nThe Elders have decided. They want me to put a Deadwood on it. It isn't an Elder, and it isn't a hero, it's just a Deadwood, a cousin, so that when they come home they'll see that they were kept a place. I've got a chisel in my hand, and I've been standing here for two days. I can't remember what they looked like before. "
      "Barrowpaw says that there are some in Felpaw who still tend their gardens. They're as sick as the others, and they'll go for your throat, but the rows are straight. Go and put the sick ones to rest for me, and look at them while you do it. Then come and tell me what you saw.",
      [kill("Deadwood Gardener", 6, "north_felwood"), kill("Deadwood Warrior", 6, "north_felwood")],
      "I've got plenty of wood, so I can afford to get it wrong a few times.",
      "She'd got soil on her nose? Then I'll put that in. Nobody's ever put soil on a totem.\n\nThere, it's finished. I think that it's the best one that I've ever made. It isn't fierce at all. It looks as if you've just called its name, and it's turned round.", None, POOL="hold"),
    q("tapping_back", "What's Digging", "th_deep_warden_b", "timbermaw_hold", 55, 3,
      "We take turns listening at the gate. I told you that some nights there's something on the other side, and that it's digging. I've listened to it for so long that I'd know it anywhere.\n\nIt's stopped digging. It knocks now. It isn't trying to get in. It does it about the same time that we have our supper, and it's quite soft. Grothar says that I'm not to do anything about it, and he's right. I knocked back. "
      "I'm not proud of it. I only did it the once. And it's gone and told somebody, because there've been satyrs at the bottom of the pass every night since, looking for a way round. Will you see to them? I won't do it again. I don't think that I'll do it again.",
      [kill("Haldarr Rogue", 6, "west_azshara"), kill("Haldarr Felsworn", 6, "west_azshara")],
      "Please don't mention it to Grothar. He's got a bad heart.",
      "Thank you. It's been quiet tonight.\n\nI put my ear on the stone, just at supper time. I could hear it breathing. I think that it had its ear on the other side."),
    # ------------------------------------------------------------------------------------------------ Azshara
    q("ordinary_keys", "The Key to the Coal Cellar", "tl_archaeologist", "talrendis_landing", 55, 1,
      "Everybody wants the big key. It's gold and moonstone, and it's as long as your arm, and I had to give it to both sides at once in the middle of the yard, so that nobody could hit anybody. I've had enough of important keys.\n\nHere's what I've been doing with my evenings. I've been finding the little ones. There were four thousand houses in Eldarath, and somebody locked up every one of them that night, and they put the key in their pocket, because they thought that they were coming back. "
      "The shades have still got them. I'd like to put them in a case, with the numbers of the houses. It wouldn't be gold. I think that it'd be the only thing in the whole museum that anybody remembered.",
      [fetch("wet_key", 8), kill("Mennar Mana Wyrm", 5, "central_azshara")],
      "They don't like you taking them. Say what it's for, it seems to help.",
      "Number forty-one, Weaver's Row. There's a bit of string on it, look, and there's a bead. That's so that you could find it in the dark at the bottom of your bag.\n\nMine's just the same. I've still got it, for my flat in Enugu. I'll put that in as well, I think. I'll put it at the end of the row, and I won't label it.", "last_of_the_watch"),
    q("last_of_the_watch", "The New Gate at Valormok", "az_valormok_grunt", "west_azshara", 54, 1,
      "I was the last of the watch who didn't leave. That's done with. I've got nine of them now! They just walked up. There's two of them who deserted in the first place, and I didn't say a word about it. I gave them a broom each.\n\nWe've hung the gate. The furbolg's totem is on it, over the top, and it scowls at you. It's a very good gate, only the wood's green, and it won't shut properly till it's dried. The Haldarr have noticed that it doesn't shut. "
      "I held this place by myself for a year, and I wasn't scared, there wasn't anything to lose. I've got nine now. I haven't slept since Tuesday.",
      [kill("Haldarr Trickster", 6, "west_azshara"), boss("Vrexx the Hornbreaker", "west_azshara")],
      "I'll keep them behind the wall. They'll want to come with you, because they're idiots.",
      "The gate's shut! It went by itself, in the night. There was this great big creak, and then a clunk, and every one of us sat up.\n\nI said, 'That's the gate.' Then I went to sleep. They tell me that I snore. I never had anybody to tell me.", None, POOL="gate"),
    # ------------------------------------------------------------------------------------------------ Silithus
    q("copybook", "Marked Out of Ten", "chd_transcriber", "cenarion_hold", 56, 1,
      "Come and see this, and don't tell the Archdruid. You know that I used to teach. I've got nineteen years of marking in these hands, and you can't just turn that off.\n\nThe hive's started to do homework. There's one of them at the Listening Posts, a digger. It's been writing out sentences, and leaving them under a stone, where I'd find them. So I corrected one. I couldn't help myself. I put it back, and the next day there was another, and it'd got it right. That was in the spring. There are nine of them doing it now. I've got a class! "
      "Then the rest of the Posts found out, and they've been taking the pages off them. I want my homework back.",
      [fetch("salt_book", 7), kill("Post Wasp", 5, "salt_road")],
      "My nine have got a dab of blue on the shell. You're to leave those alone, they've got a test on Friday.",
      "Look at this one. 'Dear Miss, I didn't do it because they ate it.' I've been waiting for that for my entire career.\n\nI know what it is, out there. I know what it's done. But I'll tell you what I used to tell the principal. If they're writing to you, then they aren't doing anything else.", "said_it_was_you"),
    q("said_it_was_you", "Somebody Only You'd Know", "chd_sentinel", "cenarion_hold", 59, 1,
      "I've turned you away from this gate four times this week. You'll not remember it, because it wasn't you.\n\nThe first one couldn't do the hands. The second one was very good, and it asked for a drink, and it poured it into its ear. But last night I had one that I'd have let in. It had your walk. I asked it for something that only you'd know, and it told me about the beginning. It knew about the hut, and the first road, and it cried. I'd got my hand on the bar, and then it told me the whole thing again, and it was different. It'd got you starting somewhere else. "
      "You've begun more than once, haven't you? It's heard all of them. It doesn't know that they're supposed to be one person. It's still out there, on the road, and it's very upset. I'd like for there to be only the one of you.",
      [fight("the_borrowed_one", "Meet the one that says it's you, on the road outside Cenarion Hold")],
      "If you both come back, then I'm going to ask you what I had for breakfast, and I'll shoot the one who knows.",
      "Right, what was my breakfast? Good, you've no idea, so come in.\n\nI did wonder about it, afterward. It'd got every story of yours that anybody's told in earshot of the sand. It must've thought that if it learned enough of them then it'd be somebody.", None, POOL="borrowed"),
    q("still_laughing", "A Bag With Somebody Laughing In It", "chd_scholar", "cenarion_hold", 59, 4,
      "I sharpened my pens, and I put my notebooks in a trunk, and I sat on the trunk. I lasted nine days.\n\nI've been over them all again. I thought that the hive collected words, you see. But there's one sort of bag that I'd put to one side, because I couldn't transcribe it. They're from that street of theirs, from the Neighbours. It's people laughing. There's nothing else in them. They've got dozens. They can't use it for anything, it isn't a word, it doesn't open a gate. They've just kept it, and I've found that they take them out and listen to them when there's nobody about. "
      "I'd like as many as you can get. I know what you have to do to get them. I've thought about that, and I've put it in my notes.",
      [fetch("amber_bag", 8), kill("Hive Longleg", 5, "hivelands")],
      "If you should hear your own, then you're welcome to keep it.",
      "That's Akli, the caravan man, and he's been dead for two years. That's a child, and I don't know whose. That one's me! When did I ever laugh like that?\n\nI'll send Akli's to his brother. I haven't the faintest notion what I'll say to the Archdruid. We always asked if it was learning to be like us. I don't think that anybody asked if it was lonely."),
    # ------------------------------------------------------------------------------------------------ Winterspring
    q("ten_thousand", "The Everlook Ten Thousand", "ev_dazzle", "everlook", 57, 1,
      "It's happening, it's the Everlook Ten Thousand! It's not ten thousand of anything, I just like how it sounds on the posters.\n\nI've got nineteen sleds. I've got a goblin in a barrel, and I've got the woman from Fairbanks, who's going to win it, and I've got a troll who's under the impression that it's a swimming race. What I haven't got is a course. I put out two hundred flags on Monday, all the way over the tarn and down across the flats, and by Tuesday something had eaten them. "
      "Nobody can race if they don't know which way to go. They'll do it anyway, but they'll do it in nineteen directions.",
      [fetch("race_flag", 6), kill("Flats Grizzly", 5, "winterspring_north")],
      "I'll take them chewed. I'll tell everybody that it's a feature.",
      "What a race! Karin won it by a mile, and then she went back round for the troll. He'd found some water. He's very happy.\n\nI made eleven hundred gold, and I spent twelve hundred on bandages. It's the best day of my life, and I'm going to do it again next year, and it'll be the Everlook Hundred Thousand.", "old_air"),
    q("old_air", "Old Air", "ws_n_glacier_eske", "winterspring_north", 58, 1,
      "I've got readings going back three winters now, and I've got a drawer full of ice. I'd like to show you something. Put your ear down by the glass. I'm dropping a bit in.\n\nThat popping's the bubbles. That's air, and it was shut in when the snow came down. In Fairbanks I could go back a hundred thousand years, a layer at a time, and tell you what the sky was like. So I did it with this. I went down through your world, and then I hit the join, and I went on down, and it was mine. I knew it at once. It's got soot in it. It's got a bit of lead, from about when my mother was born. "
      "I want the layer right at the join. Whatever the sky was on that day, it's in there. The giants bring it up from the bottom, on their feet.",
      [fetch("blue_ice", 6), kill("Glacier Revenant", 5, "winterspring_north")],
      "Keep it cold, and please don't put it in a drink. Bud did that.",
      "I dropped it in, and I put my nose over the glass like an idiot.\n\nIt was rain. It was only rain on a warm road, and somebody's cut grass, and it was a Thursday. I'd forgotten that it was a Thursday. I had to go outside for a while.", None, POOL="north"),
    q("sorrels_pool", "One Guest at a Time", "ws_springs_sabine", "winterspring_west", 56, 2,
      "Welcome to the lodge! It's got a sign, it's got a bell, and it's got one towel. I've had guests. I had two of them on the same day once, and I didn't know where to look.\n\nI'll tell you what the trouble is. There's a chimaera chick in the end pool. I must've missed it. It'd have been in the egg when you came and cleared them out. It's about as big as a dog, and it's got two heads, and one of them's frightened of the other one. It's been eating soap. I ought to do something about it, and I've been calling it Maurice. "
      "The wolves can smell it. They've been up on the rim every night, a few more each time. I've only got a mop.",
      [kill("Winterspring Snow Wolf", 7, "winterspring_west"), kill("Shardtooth Bear", 5, "winterspring_west")],
      "If he comes up to you, then say hello to both of them. The left one gets jealous.",
      "Not a single howl all night. He slept on my feet. He's got one hot end and one cold end, and it's perfect, I should've had one years ago.\n\nA couple came up from Everlook this morning, and they asked me if he bites. I said, 'Which one?' They've booked in for the week."),
    q("what_is_under", "What's It Like, the Second Time?", "ev_rosalie", "everlook", 58, 5,
      "You've got a minute, haven't you? Sit down by me. I've been watching you come through this gate for years, and I don't think that anybody up here's asked you a proper question.\n\nMy people followed the caribou. It's the same trail every year, up in the spring and back in the fall. When I was small, I asked my grandmother if she wasn't bored of it. She said, 'You think that it's the same because you're only looking at the ground.' I didn't know what she meant. I was fifty before I did. "
      "So I'm asking you. You've been up this mountain, and you went back down to the bottom of it, and you've walked all the way up again, and I've counted you doing it. What do you look at?",
      [say("people", "light", "feet")],
      "I'm not in a hurry. The caribou aren't due until Thursday.",
      "She'd have liked you. She'd have made you carry something, but she'd have liked you.\n\nThis was hers. It's for walking. It's been up and down that trail more than two hundred times, and I'm too old to take it any further, and it's no good to it to be hanging on a wall.", None, POOL="caribou"),
    # ------------------------------------------------------------------------------------------------ the Plaguelands
    q("inside_out", "Turned Inside Out", "wpl_pf_flamekeeper", "bulwark", 52, 1,
      "I wore the red for a year. I tell everybody so, and I tell them first, before somebody else can. It gets easier. It doesn't get easy.\n\nThere's been a thing happening on the road. My scouts have been finding tabards. They're Scarlet ones, and they've been turned inside out. There's one under a hedge, and there's one hung up on a gate. That's what I did with mine. I hadn't the nerve to throw it away, so I just turned it round, so that you couldn't see, and I walked west. I never told anybody that. "
      "They're trying to get here, and they're being caught. The outriders have got orders to bring the tabards back. Get them off them, and thin out whoever's doing the catching.",
      [fetch("red_tabard", 6), kill("Andorhal Skeletal Archer", 5, "western_plaguelands_south")],
      "If you meet somebody with no tabard on at all, and they're shaking, tell them that there's soup.",
      "That's six tabards, and I've four of the lads in the kitchen, and none of them'll look at me. I know just what that's like.\n\nI'll put mine on the table with the rest of them. I've still got it. Then I'll see who picks up a spoon first.", "the_red_letter"),
    q("the_red_letter", "Come to Collect", "wpl_pf_drillmaster", "bulwark", 53, 1,
      "Half of mine came out of the Crusade, and half came off the road. You've heard me say it. I've stopped being able to tell which is which, and I was very happy about that until this morning.\n\nThere's an Inquisitor on the road. Her name's Marguerite Sole. She trained half of them, and she knows them all by their first names. She hasn't come to fight, she says, she's come to take her children home, and she's standing out there in the rain calling them, one after another, in a lovely soft voice. I've got grown men in there with their hands over their ears. "
      "I could order them not to listen. I'd rather that she stopped talking.",
      [fight("the_soft_voice", "Meet Inquisitor Marguerite Sole on the road outside the Bulwark")],
      "She'll know your name too. She'll have asked somebody. Don't let it bother you.",
      "It went quiet, and nobody moved. Then the youngest one got up, he's nineteen, and he said, 'She never got my name right.' And they laughed. They couldn't stop.\n\nWe've done four hours of drill since then. They asked for it. I've got a hoarse throat, and I'm going to have to buy them all a drink.", None, POOL="flame"),
    q("something_ordinary", "Something Ordinary", "epl_cg_widow", "lights_hope_chapel", 56, 1,
      "I said that I'd go back to the stead in the spring and plant something. I said it to you, on the day that you laid the last of them down. I expect that you thought it was just a thing that people say.\n\nI've been every spring. Nothing's come up. It's grey, and it's sour, and it doesn't even grow weeds. I've tried it with beans, and I've tried it with kale. Then last week I saw a crow in the top field, and it was eating something. There's nothing out there to eat! I got down on my hands and knees in what it'd left behind. It was wheat. "
      "It's getting it from somewhere. I don't care where. Those birds have got crops full of clean seed, and I've a field.",
      [fetch("clean_seed", 7), kill("Marris Farmhand", 5, "eastern_plaguelands_west")],
      "The hands have started walking again. They would do, it's nearly harvest.",
      "It's come up! Come and see, you've got to get right down and look along it. There, d'you see? It's green, and it's only about as long as an eyelash.\n\nI've got nobody left to tell. So I went and told all the stones. And then I thought, well, there's you.", "kinder_mushroom"),
    q("kinder_mushroom", "Away From the Light", "epl_cg_mycologist", "lights_hope_chapel", 57, 1,
      "It grew back. I told you that the vale would die off within a week, and I was very pleased to have been right, and then it grew back. I've had to write a second paper.\n\nHere's the thing. It isn't the same one. The old Mass went toward anything warm, and it ate it. This one goes away. I had some of it on a slide, and I brought the lamp over, and it hid. I've studied fungi for twenty-three years, and I've never seen one be shy. I think that it remembers what happened to the last one. I think that it remembers you. "
      "The slimes are eating it, and so are the walkers, because it won't fight back. I'd like some samples, and I'd like it to have a little peace and quiet.",
      [fetch("spore_glass", 6), kill("Cult Plaguebringer", 5, "eastern_plaguelands_west")],
      "Walk slowly when you're out there, please. Try not to look like yourself.",
      "It's come out from under the log. It's putting up caps, tiny ones, they're blue. I haven't got the lamp on, I'm drawing them by feel.\n\nThe Gravewarden says that there's a clean patch round it. The ground's gone brown. It isn't eating the dead at all. It's eating what's wrong with them.", None, POOL="vale"),
    q("squires_boots", "Polishing His Own Boots", "epl_lh_squire", "lights_hope_chapel", 58, 2,
      "I'm not his squire any more. I'm Ser Tomas! They did it on Sunday, in the chapel, with the sword and everything, and my knees shook. Then on Monday I got up at five to polish his boots, and he was sitting there, and he'd done mine.\n\nI don't know what to do. I've never had anybody do my boots. He says that that's how it finishes, and that nobody ever tells you. He's old now. He gets out of breath on the chapel steps. "
      "He always rode up to the gate at Stratholme on the anniversary, and he read their names out. He can't do it this year. I'm going to do it. But I've got a voice like a goose, and there are a lot of things on that road that don't like being read to.",
      [kill("Gate Death Knight", 7, "eastern_plaguelands_west"), kill("Gate Gargoyle", 5, "eastern_plaguelands_west")],
      "I'll start when you've gone round the bend. I don't want you to hear me do it.",
      "I read them all. My voice went on Mardenholde, and I had to stop, and then somebody took it up from behind me. He'd followed us, on foot! He'd done the whole road in his good boots.\n\nI told him off all the way home. I've never told him off before. He was delighted."),
    # ------------------------------------------------------------------------------------------------ Deadwind, and the last of it
    q("many_moments", "The Same Tuesday", "wc_petro_hnatiuk", "bulwark", 60, 10,
      "I sit with the pyres. It's twelve a day, and I count them, and I've told you that counting's a kind of praying, if you do it slowly. You've sat down next to me more times than anybody has.\n\nI've counted you as well. I hope that you don't mind it. I used to count people going by on my street, back home, and I'd always know the ones who were going somewhere from the ones who were only going. You were going somewhere, the first few times. You had your chin out. I don't see that now. You come up that road as if it's your own street. "
      "I'd like to light one for you. It isn't for the dead, I don't mean it like that. It's for the ones that you were. There've been ten of them at least, and nobody ever sat with them. I'll need the road quiet for as long as it takes to burn.",
      [kill("Andorhal Abomination", 8, "western_plaguelands_south"), kill("Andorhal Necromancer", 8, "western_plaguelands_south")],
      "You needn't say anything over it. I'll do the counting.",
      "That's the last of the smoke. It went straight up. That's good, where I come from.\n\nI counted ten, and I left a space at the end. You'll be back, and I'll be sitting here, and I'll say, 'Eleven,' and you'll sit down.", None, POOL="pyre"),
]

SPOTS = {}

TOPICS = {
    "hr_tea_and_shouting": {
        "neither": ("Neither of you. You've each got half of the other's manners.", "Baatar thinks about it over the rim of the bowl. \"Then between us there's one quiet man,\" he says, \"and one loud one. It's what I'd have asked for, if I'd known who to ask.\""),
        "him": ("The Commander has. He said please to somebody yesterday.", "Baatar puts his bowl down very carefully. He asks you who it was, and you tell him that it was a horse. He shuts his eyes. \"It's gone further than I thought,\" says the envoy of the Nine Banners."),
        "you": ("You have, and it's not close. They could hear you about the hay from Thorium Point.", "He's horrified, for a moment. Then he starts to smile, and he tries to hide it in his sleeve. \"From Thorium Point,\" says Baatar softly. \"Do you know, that's nearly nine miles.\""),
    },
    "hr_what_is_under": {
        "people": ("I look at the people. They're never the same.", "\"No, they aren't,\" says Rosalie. She's looking across the square, at Bud, who's arguing with a barrel. \"The first time you think that they're there to tell you the way,\" she says. \"I did that as well.\""),
        "light": ("I look at how the light's changed.", "She nods for quite a long time. \"There's a place on the river,\" she says, \"where it comes round the hill at the end of August, and it's gold for about as long as it takes to boil a kettle. I walked past it for thirty years with my head down.\""),
        "feet": ("I look at where I put my feet. It still tries to kill me.", "Rosalie laughs until she has to wipe her eyes. \"That's what she said when I was fifty!\" she tells you. \"I'd come running to tell her that I'd understood it, and she said, 'That's lovely, but look where you're going.'\""),
    },
}

FIGHTS = {
    "the_borrowed_one": dict(zone="The Salt Road", door="Cenarion Hold", level=59, waves=[["Post Spitter", "Post Digger", "Post Wasp"], ["The One That Learned Your Name", "Post Wasp"]], where="the road at the foot of the Hold",
                             intro="It's standing in the road with its back to you, and it's got your cloak on, or the shape of one. It turns round. It's got nearly everything right. \"I was born in a hut,\" it says, in your voice. \"I was born in a crypt. I was born on a boat.\"",
                             between=["\"Which one was it?\" says the thing with your face. It's really asking. Then the face comes open down the middle, and there are far too many legs in there."],
                             won="It's folded up on the sand, and it's gone back to being something small with a shell. \"I'll start again,\" it says, very quietly, and it's nobody's voice in particular."),
    "the_soft_voice": dict(zone="Western Plaguelands South", door="The Bulwark", level=54, waves=[["Scarlet Outrider", "Scarlet Field Chaplain", "Scarlet Outrider"], ["Inquisitor Marguerite Sole", "Scarlet Field Chaplain"]], where="the road outside the Bulwark",
                           intro="She's got a kind face, and she's holding a lantern, and she's soaked through. \"You've come a long way round to get here, haven't you?\" says Marguerite Sole. \"You must be so tired. Come home with me.\"",
                           between=["\"I'd hoped that you'd be sensible,\" she says, and she sets the lantern down on the wet road, and she takes her gloves off a finger at a time."],
                           won="The lantern's gone out. She's still talking, but there isn't anybody listening to it, and after a while she seems to notice."),
}
BOSSES = {
    "The One That Learned Your Name": ("vermin_sneaky", 59, 2.1, "fe_silithid_ravager", "boss", "nature", ["Too Many Legs", "Says It in Your Voice", "Gets the Beginning Wrong"], "Tries Being You"),
    "Inquisitor Marguerite Sole": ("humanoid_caster", 54, 2.1, "scarlet_priest", "boss", "holy", ["Gentle Correction", "Calls You by Your Name", "Come Home"], "For Your Own Good"),
}
TUNE = {"the_borrowed_one": (1.0, 0.9), "the_soft_voice": (1.1, 1.0)}
BOSS_TUNE = {"The One That Learned Your Name": (1.9, 0.9), "Inquisitor Marguerite Sole": (1.9, 0.9)}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "fires": (57, [("Lantern on the Other Wall", "off_hand", "of the Prophet", None, H), ("Storm-Drunk Bracers", "wrist", "of the Champion", _a("plate"), S), ("Onion-Bed Trowel", "main_hand", "of the Tiger", _w("dagger"), A)]),
    "hold": (56, [("Soil on Her Nose", "ring", "of the Prophet", None, H), ("Carver's Second Chisel", "main_hand", "of the Tiger", _w("dagger"), A), ("Yard Totem Shoulders", "shoulder", "of the Champion", _a("plate"), S)]),
    "gate": (57, [("Bar of the New Gate", "two_hand", "of the Champion", _w("mace_2h"), S), ("Number Forty-One, Weaver's Row", "neck", "of the Sorcerer", None, I), ("Deserter's Broom Gloves", "hands", "of the Tiger", _a("leather"), A)]),
    "borrowed": (61, [("Cloak It Got Nearly Right", "back", "of the Tiger", _a("cloth"), A), ("Somebody's Good Name", "ring", "of the Champion", None, S), ("Red Ink for Nine Pupils", "off_hand", "of the Sorcerer", None, I)]),
    "north": (60, [("Runner-Up's Goggles", "head", "of the Tiger", _a("leather"), A), ("Air From a Thursday", "neck", "of the Prophet", None, H), ("Core-Driller's Treads", "feet", "of the Champion", _a("plate"), S)]),
    "caribou": (60, [("Grandmother's Walking Stick", "two_hand", "of the Prophet", _w("staff"), H), ("Two Hundred Springs", "feet", "of the Tiger", _a("leather"), A), ("Porcupine River Beadwork", "waist", "of the Sorcerer", _a("cloth"), I)]),
    "flame": (56, [("Hoarse Drillmaster's Whistle", "neck", "of the Champion", None, S), ("Lantern Left in the Rain", "off_hand", "of the Prophet", None, H), ("Vest With the Red Side In", "chest", "of the Tiger", _a("leather"), A)]),
    "vale": (59, [("Eyelash of Green Wheat", "ring", "of the Prophet", None, H), ("Shy Blue Caps", "head", "of the Sorcerer", _a("cloth"), I), ("Top Field Plough Blade", "main_hand", "of the Champion", _w("axe_1h"), S)]),
    "pyre": (63, [("Space Left at the End", "ring", "of the Champion", None, S), ("Slow Counting Beads", "neck", "of the Prophet", None, H), ("Smoke That Went Straight Up", "ranged", "of the Sorcerer", _w("wand"), I)]),
}
