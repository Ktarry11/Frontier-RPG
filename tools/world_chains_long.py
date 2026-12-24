"""
World chains, the long ones (Kyle, 23 Dec 2026): "now that we have more zones we can start to do more massive multi-zone
and multi-continant quests too! Like 10+ quest chains for one quest."

Two chains for a level 60 with the whole world open. Each crosses both continents, the sea and the sky, meets people who
were already standing there, and pays one item level 68 epic out of five made for it (tools/build_world_chains.py, "row").
Same bar as every other world chain. Added to CHAINS by tools/world_chains_content.py.
"""
from tools.build_underforge_loot import dot, hot, pct, proc


def _burn(*args):
    """A fighter's burn: the school's Fire, and the arm's strength is what feeds it."""
    p = dot(*args)
    p["apply_effect"]["power"] = "attack"
    return p


def _q(id, title, giver, turn_in, zone, desc, objectives, accept, done, **kw):
    return dict(id=id, title=title, giver=giver, turn_in=turn_in, zone=zone, level=60, desc=desc, objectives=objectives,
                accept=accept, done=done, **kw)


def ask(label, *topics):
    return {"type": "dialogue", "topics": list(topics), "label": label}


def carry(item, label):
    return {"type": "deliver", "target": item, "count": 1, "label": label}


def slay(target, n, zone, label):
    return {"type": "kill", "target": target, "count": n, "zone": zone, "label": label}


def fight(fid, label):
    return {"type": "fight", "target": fid, "count": 1, "label": label}


def go(zone, sub, label, radius=8):
    return {"type": "explore", "target": zone, "sub": sub, "radius": radius, "label": label}


def add_long(CHAINS, T):
    # =================================================================================================================
    # THE LONG CALL (60, sixteen quests): Camp Taurajo -> Mulgore -> Freewind Post -> Camp Mojache -> Un'Goro ->
    # Cenarion Hold -> Moonglade -> Timbermaw Hold -> Grom'gol -> Pearlwatch -> Hammerfall -> Kargath -> Light's Hope ->
    # Aurelion -> under the Fallen Bluff -> Camp Taurajo.
    # Thunder Bluff's Long Drum could send one message round the whole world, drummer to drummer, and the last of them
    # carried the answer home. It was struck the night the city fell and no answer ever came, so every drummer on the
    # road has kept their place for three years. The player walks the call. It got everywhere. Everybody heard, and
    # everybody answered; the last drummer died on the road home with the answer in his saddlebag. Under the bluff the
    # old Drum-Mother is still striking the question, dead, and she can't stop until somebody answers her. Hopeful.
    # =================================================================================================================
    CHAINS["the_long_call"] = dict(
        title=("{name}, Who Answered the Drum", "Earned walking the Long Call round the world and bringing its answer home."),
        step=8,
        items={
            "wc_lc_stick": (
                "The Call-Stick",
                "A forearm's length of old kodo horn, smooth in the middle from hands. The bearer of the Long Call "
                "carries it, and every drummer on the road cuts one notch in it, so nobody can say they weren't asked."),
            "wc_lc_hide": (
                "A Roll of Devilsaur Belly-Hide",
                "It's as thick as a saddle and it's still warm. Huln says it's the only leather in the world that's "
                "louder than the thing it came off."),
            "wc_lc_jar": (
                "Oakthump's Honey",
                "A clay jar with a bear's paw pressed into the lid. The label says it's for the ape people's healer, "
                "with the compliments of the Basin, and somebody has already had one finger in it."),
            "wc_lc_answer": (
                "The Answer",
                "A strip of hide as long as you are, marked with thirteen lines of beats in thirteen different hands. "
                "The last hand is the neatest, and there's a brown stain across the end of it."),
        },
        creatures={
            "Old Thumper": dict(template="beast_large", level=(60, 60), kit="drumhide", sprite="gorilla",
                                zones=["Central Stranglethorn"], subs=["Veilfall Basin"], chance=0.4, boss=True, mult=1.9),
        },
        fights={
            "wc_lc_beam": dict(
                zone="Western Mulgore", sub="The Ravaged Caravan", level=60, scales=False,
                waves=[["Hollowed Plainstrider", "Seam Hound"],
                       ["Penitent Brave", "Seam Hound", "Seam Hound"],
                       ["Boneknit Kodo", "Penitent Brave"]],
                intro=("The caravan went over here on its way out of the city, and nobody's been back for it. Bedding "
                       "and cook pots have sunk half into the grass. One wagon was carrying drums, and you can see a "
                       "horn case strapped under its seat, just where Hotah said. Something that used to be a "
                       "plainstrider lifts its head out of the wreck and looks at you with too many eyes."),
                between=["The hounds come through the long grass without a sound. A brave walks behind them with his "
                         "hands open, and he's crying while he does it.",
                         "The ground shakes. A kodo gets up out of the ditch in the wrong order, back legs first."],
                won=("The plain goes quiet again. The horn case comes free with one pull and the stick's inside it, "
                     "wrapped in a child's blanket. There are eleven old notches down one side of it, one for each "
                     "time the call's gone round the world. The other side is clean."),
                where="the overturned caravan on the plain"),
            "wc_lc_wall": dict(
                zone="The Hivelands", sub="The Practice Wall", level=60, scales=False,
                waves=[["Hive Scuttler", "Hive Longleg", "Hive Scuttler"],
                       ["Hive Shieldhead", "Row Spitter"],
                       ["Word-Carrier", "Hive Shieldhead", "Hive Wasp"]],
                intro=("The beat comes out of the wall in front of you. Hundreds of them are clinging to it, knocking "
                       "their heads on the crystal together, and they're one beat short every time. They get to the "
                       "end, they stop, and they start again. It's the saddest thing you've heard in this desert. "
                       "Then one of them notices there's somebody new to ask."),
                between=["The knocking doesn't stop while you fight. The ones on the wall are still counting.",
                         "Something bigger pushes out between the crystals. It opens its mouth, and Hanu's drum comes "
                         "out of it."],
                won=("The last one falls against the wall and its head hits the crystal once. The whole wall goes "
                     "still. Then, very slowly, they start again from the beginning, and this time they get the last "
                     "beat right. It's a turn of the Long Call, and it's exactly how Elder Hanu plays it."),
                where="the Practice Wall in the Hivelands"),
            "wc_lc_grave": dict(
                zone="Eastern Plaguelands East", sub="Blackwood Lake", level=60, scales=False,
                waves=[["Blackwood Drowned", "Carrion Bat"],
                       ["Blackwood Snapjaw", "Blackwood Drowned", "Blackwood Drowned"],
                       ["Blighted Warhorse", "Darrowshire Spirit", "Blackwood Drowned"]],
                intro=("The cairn's where Moll said, on the west side of the lake, with a drum hoop set in the top of "
                       "it like a wreath. It's been dug at. Wet prints go down from the stones to the water and "
                       "they don't come back up. The surface of the lake is moving, though there's no wind."),
                between=["More of them walk up out of the shallows, and something with a shell comes with them.",
                         "Hooves on the road. It's a grey horse with an empty saddle, and it's a long time dead."],
                won=("The horse goes down last, and it's wearing a tauren saddle. There's a bag on it that's been "
                     "strapped shut for three years. Inside is a roll of hide as long as you are, marked from end to "
                     "end in beats, each line in a different hand. He never lost it. He'd got two days down the road."),
                where="the drummer's cairn at Blackwood Lake"),
            "wc_lc_drum": dict(
                zone="The Fallen Bluff Approach", sub="Torvah's Path", level=61, scales=False,
                waves=[["Unrested Brave", "Unrested Brave", "Spirit-Rise Wailer"],
                       ["Bluff-Fallen Brave", "Seam Hound", "Seam Hound"],
                       ["Hunter-Rise Stalker", "Bluff-Fallen Brave", "Spirit-Rise Wailer"],
                       ["Unrested Brave", "Bluff-Fallen Brave", "Bluff-Fallen Brave"]],
                intro=("The Long Drum came down the cliff when the lifts did, and it landed the right way up. It's "
                       "bigger than a house. An old woman stands on the rim of it with a stick in each hand, and you "
                       "can see the bluff straight through her. She's playing the first turn of the call. Hotah sets "
                       "his own drum on the grass and unrolls the hide, and his hands aren't quite steady. He tells "
                       "you to keep them off him until he gets to the end."),
                between=["Hotah plays Freewind's line, and Mojache's after it. The old woman's head turns. The dead "
                         "on the path turn with her, and a lot of them start to run.",
                         "Grom'gol goes by, much too fast, and then a reel that never came off any tauren drum. She's "
                         "stopped playing now. She's listening, with the sticks held up.",
                         "He's on the last line. It's the drummer's own from Light's Hope, and it has a brown stain "
                         "across it, so Hotah plays it from memory."],
                won=("Hotah stops, and nothing moves on the path. The Drum-Mother looks along the hide, all thirteen "
                     "lines of it, and her lips are moving as she counts. Then she bends down, slowly, because her "
                     "knees were always bad, and she lays her sticks side by side on the skin of the Long Drum. The "
                     "sound has been under everything in this valley for three years, and you only notice it now that "
                     "it's stopped."),
                where="the Long Drum, below the bluff"),
        },
        quests=[
            _q("wc_lc_three_years", "Hotah Can't Put It Down", "tj_tf_drummer", "tj_tf_drummer", "Camp Taurajo",
               desc=("Drummer Hotah has played every evening since Camp Taurajo was raised. He's played with a fever and "
                     "with a broken thumb, and on the night his daughter was married he left the feast to do it. The "
                     "children think it's for the dead, because that's what he tells them. This evening his hands "
                     "are bleeding and he's asked you to sit down. There's a second reason that he plays, and he "
                     "wants to tell somebody who's able to walk a very long way."),
               objectives=[ask("Ask Hotah why he can't stop", "the_call", "that_night", "why_you")],
               topics={
                   "the_call": T("What are you playing?",
                                 "It's one turn of the Long Call. When there was news that every one of our people had to "
                                 "hear, the great drum in Thunder Bluff struck it, and I took it up here. Freewind took it "
                                 "from me, and then Mojache, and on it went, camp to camp and over the sea, until it had "
                                 "gone all the way round the world. Eleven times it's been sent since there was a drum to "
                                 "send it on. My teacher's teacher heard the tenth."),
                   "that_night": T("When was the last one?",
                                   "It was the night the city fell. Drum-Mother Tokala was seventy-eight, and she climbed up "
                                   "on the rim of the Long Drum when everybody else was running for the lifts. I was here, "
                                   "in a field with no camp in it yet, and I heard the first turn come over the hills. So I "
                                   "played mine, and I heard Freewind take it. Then I waited for the answer, and I'm still "
                                   "waiting."),
                   "why_you": T("Why can't you stop?",
                                "The last drummer on the road brings the answer home, and until it's home every one of us "
                                "keeps our place. That's the rule. If I stop, and Tokala's listening, she'll think there's "
                                "nobody left. It's been three years, and I know what that means, I'm not a calf. But I'd "
                                "like to know how far it got before somebody dropped it."),
               },
               accept=("Sit on the other side of the drum, please, so I can see you while I play. I can talk and keep "
                       "time. I've had the practice."),
               done=("So that's what it is. I've told the children it's for the dead because it's easier, and it's not "
                     "even a lie. Will you walk it for me? Go where the call went, and find out where it stopped.")),
            _q("wc_lc_stick", "The Bearer's Horn", "tj_tf_drummer", "fwp_tf_spirit_drummer", "Camp Taurajo",
               desc=("Nobody on the road will talk to you about the call unless you're carrying the call-stick. It's a "
                     "piece of kodo horn, and each drummer cuts a notch in it. The stick left Thunder Bluff on the last "
                     "wagon out, and the wagon went over on the plain in the west of Mulgore. Hotah's known where that "
                     "wagon lies for three years, and he hasn't been able to leave the drum to fetch it. Bring it out of there, "
                     "and take it straight to Enapay at Freewind Post. He's the next one along."),
               objectives=[fight("wc_lc_beam", "Get the call-stick out of the overturned caravan in Western Mulgore")],
               accept=("It's under the seat of the drum wagon, in a horn case. Tokala's apprentice was driving. I don't "
                       "expect you'll find her, but if you do, she was called Sinopa and she was very quick."),
               done=("I know that stick. I've got a drawing of it. Hold it still and let me look, because I never "
                     "thought I'd be the one to cut it. Hotah's still playing, then? I hear him when the wind's in the "
                     "north, and I answer, so he'll know.")),
            _q("wc_lc_freewind", "The First Notch", "fwp_tf_spirit_drummer", "mj_tf_drummer", "Freewind Post",
               grant=["wc_lc_stick"],
               desc=("Enapay has cut Freewind's notch, and his was easy to hear about. The call came over the canyon at "
                     "midnight, he played his turn into the wind, and he felt the drum at Camp Mojache pick it up "
                     "through the soles of his feet. That's how they do it, he says, because the mesa's hollow. He's "
                     "never met Achak. They've been neighbours on the road for nine years and they only know each "
                     "other's hands. He'd like you to say hello, as well as asking about the call."),
               objectives=[carry("wc_lc_stick", "Take the call-stick to Drummer Achak at Camp Mojache")],
               accept=("Tell Achak that he rushes the end of his second phrase. Then tell him I've come to like it, and "
                       "I'd miss it if he fixed it."),
               done=("He says I rush it? I've been leaving him room, because he's always late! Nine years I've been "
                     "waiting on that man. Give me the stick. Oh, that's old. That's a good deal older than either of "
                     "us.")),
            _q("wc_lc_mojache", "A Hole in the Drum", "mj_tf_drummer", "tf_rfg_huln", "Camp Mojache",
               desc=("Mojache heard the call, and Achak played it on, and he's sure that somebody south of him took it "
                     "up. He only heard the first half of the turn, and then there was a noise like a tree coming "
                     "down. The next drummer was in Un'Goro Crater, in a cave with eight other people and one spear. "
                     "His name was Huln Palehorn, and nobody's had a word from him since. Gordunni ogres have the high "
                     "road out of Feralas, and you'll need them out of your way first."),
               objectives=[slay("Gordunni Warlord", 8, "The High Wilderness", "Clear Gordunni warlords off the high road")],
               accept=("I've cut my notch. It isn't very straight, because my hand was shaking, and you can tell Enapay "
                       "that as well. Go and see if Huln's alive. He owes me a drumstick."),
               done=("Achak's still breathing? Well, I never. Mind your feet, the Refuge has got very smart and I "
                     "haven't. I had the turn half played when a devilsaur put its foot through my drum. It looked as "
                     "surprised as I was.")),
            _q("wc_lc_huln", "Louder Than What It Came Off", "tf_rfg_huln", "tf_rfg_huln", "Marshal's Refuge",
               desc=("Old Huln Palehorn never finished his turn of the call, and it's bothered him for three years. He "
                     "did the next best thing. He ran up onto the rim of the crater with a cook pot and a ladle and "
                     "beat the rest of it out on that, and he thinks that Silithus heard him, but he wouldn't swear to "
                     "it. He won't cut the stick until he's played his turn properly. For that he wants a new skin on "
                     "his drum, and he knows exactly whose."),
               objectives=[slay("Ridge Devilsaur", 5, "Fire Plume Ridge", "Take belly-hide from the devilsaurs of Fire Plume Ridge")],
               accept=("The belly, not the back. The back's all scars. You'll want to be quick about it, since the other "
                       "devilsaurs do notice."),
               done=("Oh, that's lovely, that is. That's a beautiful bit of leather. Give me an hour with it and some pegs. "
                     "I'll play them my whole turn, start to finish, and anything out there that doesn't like it can "
                     "come and put its other foot through.")),
            _q("wc_lc_hold", "One Beat Short", "tf_rfg_huln", "chd_transcriber", "Marshal's Refuge", grant=["wc_lc_hide"],
               desc=("Huln's played his turn, all of it, and every dinosaur in the basin has gone quiet to listen. He's "
                     "cut a very deep notch. The next drum is at Cenarion Hold in Silithus, where Elder Hanu Stillhorn "
                     "has the watch. Huln has cut you a spare piece of the hide for him, because the salt wind's hard on "
                     "a drum. When you ask for Hanu, though, the Hold will likely send you to Ngaio Tamihana first. "
                     "She's the one who listens to the hive, and she's heard something odd coming out of it."),
               objectives=[carry("wc_lc_hide", "Bring the hide to Cenarion Hold and ask Ngaio Tamihana what she's heard")],
               accept=("Give Hanu my best. He'll pretend that he doesn't remember me, and that's how you'll know he does."),
               done=("You've come about drums? Then sit down, because I've got a page here I can't make head or tail of. "
                     "The hive's stopped talking, on the south face. It's been knocking instead, the same bit over and "
                     "over, and it's one beat short every time.")),
            _q("wc_lc_wall", "They've Been Practising", "chd_transcriber", "chd_transcriber", "Cenarion Hold",
               desc=("Three years ago, Elder Hanu Stillhorn played his turn of the Long Call off the wall of the Hold, on "
                     "a still night, over a desert that everybody thought was empty. Something out there was listening. "
                     "It had never heard anybody say anything on purpose before. Ngaio Tamihana thinks that it's the "
                     "first thing the hive ever tried to learn, before it had words, and it's been stuck on the last "
                     "beat ever since. She'd like you to go down to the Practice Wall and hear it for yourself. They "
                     "won't thank you for the visit."),
               objectives=[fight("wc_lc_wall", "Listen to the Practice Wall, and get out again")],
               accept=("I taught English to new arrivals for twenty years. You'd be amazed what people will hang on to, "
                       "just because it was the first thing anybody said to them."),
               done=("They got it? Truly, the whole thing? I need to sit down. Hanu's cut your stick, and he went out on "
                     "the wall straight after and he hasn't said a word. I think he's working out what it means that "
                     "they answered him.")),
            _q("wc_lc_glade", "Down Through the Water", "chd_transcriber", "mgl_tf_camp_drummer", "Cenarion Hold",
               desc=("No drum's loud enough to reach Moonglade from Silithus. The druids' way of doing it was to set the "
                     "drum down beside the Hold's moonwell and let the water take it. Whatever's played at one well can "
                     "be felt at the others, if there's somebody standing in the right place with bare hooves. Drummer "
                     "Ahote stands in the right place every night. Ngaio has written the turn down for you, in case he "
                     "asks, though she says that he won't need it. Find him in the tauren camp in Moonglade."),
               objectives=[go("Moonglade", "The Great Moonwell", "Stand at the Great Moonwell and listen"),
                           ],
               accept=("Six stops, and it hadn't been dropped yet. Is it all right if I say I'm enjoying this? I "
                       "transcribe a hive for a living. I don't get many good ones."),
               done=("You felt it in your feet. Everybody does, and then they look down to see who's there. Yes, it came "
                     "up through the well that night, and I played it. The night elves were furious, until they saw "
                     "Hamuul's face, and then they went and lit the lanterns.")),
            _q("wc_lc_hold_bears", "It Takes All Afternoon", "mgl_tf_camp_drummer", "th_tf_basin_drummer", "Moonglade",
               desc=("Ahote passed the call to the furbolgs through the tunnel, and he heard Oakthump take it up on the "
                     "big drums in the Basin. After that it was the bears' to send over the sea. Nobody in Moonglade has "
                     "ever asked them how they did it. Ahote thinks it's magic. The Winterfall and the ice giants hold "
                     "the high glacier above the Hold, and the giants stamp, and Oakthump says it spoils everything he "
                     "plays. Quieten the glacier down, and then ask him where the call went."),
               objectives=[slay("High Glacier Giant", 5, "Winterspring North", "Quieten the giants on the High Glacier"),
                           slay("Glacier Revenant", 4, "Winterspring North", "Put down the revenants round them")],
               accept=("There's my notch, next to Hanu's. We trained together, and he cut his bigger than mine, so I've had "
                       "to go a little deeper. Please don't tell Remulos I used the good knife."),
               done=("It's quiet up there! I can hear my own drum. You want to know how the bears sent it over the sea? We gave it to "
                     "a goblin. He had a zeppelin with a very loud engine, and we told him to run it slow, slow, quick, all the way "
                     "to the jungle.")),
            _q("wc_lc_gromgol", "The Goblin Kept Good Time", "th_tf_basin_drummer", "gg_tf_long_shaman", "Timbermaw Hold",
               grant=["wc_lc_jar"],
               desc=("The zeppelin came in over Grom'gol with its engine thumping out the call, and it hit the tower, "
                     "and the pilot kept the beat right through the crash. Oakthump's very proud of him. The one who "
                     "took it up on the other side was Witch Doctor Kwazi, who was in the longhouse asking the spirits "
                     "for some quiet at the time. Oakthump never got to thank him. He's got a jar of honey that he's "
                     "been keeping for whoever came to ask, and he'd like it to get there with the lid on."),
               objectives=[carry("wc_lc_jar", "Take the honey to Witch Doctor Kwazi at Grom'gol")],
               accept=("Two paws under the jar, please. My grandmother's bees made that, and she'll ask me if you were "
                       "careful."),
               done=("Honey, from de bears? Dat's a good people. Yah, I remember dat night, mon. De sky fall on de tower and it was "
                     "fallin' in rhythm. So I pick up de drum. What else you gonna do?")),
            _q("wc_lc_thumper", "The Ape Who Learned It Wrong", "gg_tf_long_shaman", "pw_tf_earth_fiddler", "Grom'gol",
               desc=("Kwazi played the call the troll way, about twice as fast as anybody else. The divers' boat out in the bay "
                     "heard him and carried it to sea. So did somebody else. There's a silverback at Veilfall Basin as "
                     "old as the camp, and ever since that night he's beaten the turn on his chest at sundown, and got it "
                     "wrong. The other apes have gone mad with it. They come down on the camp every time that he starts. "
                     "Deal with him, and then take the boat to Pearlwatch and ask for the fiddler."),
               objectives=[slay("Old Thumper", 1, "Central Stranglethorn", "Stop Old Thumper at Veilfall Basin")],
               accept=("I cut de stick wit' de little knife, look, it's a very small notch but it got style. Now go see "
                       "'bout de ape. He got no style at all."),
               done=("You're the one carrying the stick? Would you look at that. I've been playing your tune for three "
                     "years and nobody ever told me what it was.")),
            _q("wc_lc_reel", "The Drummer's Reel", "pw_tf_earth_fiddler", "pw_tf_earth_fiddler", "Pearlwatch",
               desc=("Seamus Rourke was playing the last set on the Leeward Star when the diving boat came alongside with "
                     "a troll in the bow, beating a drum as if the sea were on fire. Seamus did what any musician would. "
                     "He joined in. By morning the ship had taken it down the whole west coast of the Eastern Kingdoms, "
                     "with forty passengers stamping. It's been the last tune of the night in the Driftwood ever since. "
                     "He's gone a bit pale. He'd like to know what he's been playing at weddings."),
               objectives=[ask("Tell Seamus what the tune is, and hear where it went", "what_it_is", "who_heard", "his_notch")],
               topics={
                   "what_it_is": T("It's how a city said goodbye.",
                                   "Ah, lord, and I put a key change in it. I've had people proposing to each other over "
                                   "that tune. Though I'll say this, and I'm not only saying it to feel better. At home, half "
                                   "the reels we've got were somebody's bad news once, and the only reason we still have the "
                                   "news is that you could dance to it."),
                   "who_heard": T("Who heard it from the ship?",
                                  "Everybody did, we'd every window open. We ran past Southshore about four in the morning, and "
                                  "there was a fella up on the cliffs of Arathi with a war drum, and he picked it up as clean "
                                  "as you like. He was a big orc by the sound of him. He played it dead straight, no "
                                  "ornaments at all. I remember thinking that he must have been fierce sad about something."),
                   "his_notch": T("You're on the road. You get a notch.",
                                  "I'm not a drummer, now. I'm a fella with a fiddle who washed up on a reef. But if you're "
                                  "sure they wouldn't mind it, I'd be honoured, and I'll do it properly. There's a mark my "
                                  "father cut on every instrument he ever mended, a little wren. Give me the stick here to "
                                  "the light, and don't be talking to me while I do it."),
               },
               accept=("Go easy on me, I've a wedding on Saturday and they've asked for it by name. It's called the "
                       "Drummer's Reel. That's what I've been calling it, so I wasn't far off, was I?"),
               done=("It's a good wren, that. I'll keep playing it, if it's all the same to them, only now I'll "
                     "tell people what it's for before I start. The orc was in Arathi. Hammerfall, I'd say."),
               prefix="Drummer's", rewards=[("shoulder", "armor", "cloth", "caster_crit"), ("feet", "armor", "leather", "assassin"),
                                             ("wrist", "armor", "plate", "strength_crit")]),
            _q("wc_lc_krug", "Three for Drill, Five for Battle", "hmf_tf_muster_drummer", "kg_tf_troll_drummer", "Hammerfall",
               desc=("Drummer Krug only knows two rhythms. It's three beats for drill and five for battle, and he's never "
                     "been asked for another. He was on the cliff that night because he couldn't sleep, and a ship went "
                     "by playing something that was neither. He played it back until it was out of hearing. In the "
                     "morning the whole garrison was standing in the yard in full kit, and nobody could tell the "
                     "sergeant who'd called them out or what for. He's been in trouble about it ever since."),
               objectives=[slay("Barrow Shade", 8, "Arathi East", "Clear the barrow shades off the cliff road for Krug's patrol")],
               accept=("Then it was real! Would you put that in writing, for Sergeant Blackstone? I cut the stick with my "
                       "own axe. It went a bit deep. I ran it to the Kargath rider myself, all the way, tapping it on my "
                       "leg so I wouldn't lose it."),
               done=("Dat orc run up to da rider wit' his hand slappin' his leg, and da rider come here slappin' da "
                     "saddle, and I say, what is wrong wit' everybody? Den I hear it. I beat it off dis ledge till "
                     "da sun come up. Da steppe got it from me.")),
            _q("wc_lc_lights_hope", "The Last Drum on the Road", "kg_tf_troll_drummer", "lhc_tf_az_cg_wife", "Kargath",
               desc=("Zan'jo's notch is the twelfth, and he knows whose the last one ought to be. The road ended at Light's "
                     "Hope, with a tauren in the Argent Dawn by the name of Wohali Longstride. He was the one who had to "
                     "write down every answer and carry it home to Thunder Bluff. The riders from the steppe took it to "
                     "him, Zan'jo is certain of that much. So the call got the whole way round in three nights, and "
                     "nobody dropped it. It's the answer that's missing. Ask at the well, where his horse used to drink."),
               objectives=[slay("Tyr's Hand Crusader", 8, "Eastern Plaguelands East", "Fight through the Crusade on the Light's Hope road")],
               accept=("Everybody been waitin' three years for one fella, mon, and nobody knew who to be angry wit'. You go "
                       "easy when you find him. I don't t'ink he be late on purpose."),
               done=("Yes, I knew Wohali. He watered his horse here every morning, and he bowed to me as if I were a "
                     "duchess. You'd better come and sit on the wall. I'm the one who found him.")),
            _q("wc_lc_cairn", "Two Days Down the Road", "lhc_tf_az_cg_wife", "tj_tf_drummer", "Light's Hope Chapel",
               desc=("Moll Tolliver says that Wohali rode out four days after the call came in. He had the fever already, "
                     "and the nurses told him that he'd be dead in a week, and he said that it was only nine days to "
                     "Mulgore if you didn't stop. The outriders found him by Blackwood Lake, sitting against a rock with "
                     "his hood over his eyes. They built him a cairn with his drum hoop on it. Nobody found the horse. It "
                     "was carrying a saddlebag, and Moll's husband swears he's seen it on the lake road, after dark."),
               objectives=[fight("wc_lc_grave", "Go to the drummer's cairn at Blackwood Lake and find what he was carrying")],
               accept=("I never knew what was in the bag. He only said that it was the best news he'd ever been trusted "
                       "with, and he laughed, and then he had to hold on to the saddle for a while."),
               done=("That's thirteen lines, so that's all of us. Look, this is Freewind, and that's Achak rushing it. This one's a "
                     "reel! They all answered. Every one of them answered her that same week, and it's been lying by a "
                     "lake. Do you know what it says? It's the same in every hand. It says we hear you, and we're still "
                     "here.")),
            _q("wc_lc_answer", "Somebody Has to Tell Her", "tj_tf_drummer", "tj_tf_drummer", "Camp Taurajo",
               desc=("Hotah has read the answer through four times. Then he put his ear to the ground, the way that he "
                     "does each evening, and he went very still. There's a drum under all the others. He's always "
                     "thought that it was his own heart. Scouts from Bloodhoof have seen her, up on the rim of the Long "
                     "Drum at the foot of the bluffs, and they took her for one more of the dead. She's still asking. "
                     "He's packed his drum, and tonight somebody else can play for the camp."),
               objectives=[fight("wc_lc_drum", "Guard Hotah at the Long Drum while he plays Tokala the answer"),
                           ],
               accept=("I'm not a fighter, and I'm slow with a drum on my back. But it has to be a drummer who gives it to "
                       "her, and it has to be all of it, so I'll need about as long as it takes to boil a kettle."),
               done=("She used to rap my knuckles with those sticks. I was sure she'd find something wrong with it. Did "
                     "you see her, though? She was counting them. She got to thirteen and she smiled, and I've never in "
                     "my life seen that woman smile at a drummer. Sit with me a while. There's no hurry. Listen to that. "
                     "I can hear the crickets."),
               rewards=[
                   dict(row=("Tokala's Knuckle-Rapper", "main_hand", "mace_2h", "s_big",
                             "The beater of the Long Drum, as long as a tauren's arm. Three generations of apprentices flinch when it's picked up.",
                             proc("on_crit", 16, 5, "Your critical strikes have a 16% chance to strike the Long Drum: up to 3 other enemies take 50% as much Nature damage. Can't happen again for 5 turns.",
                                  splash_damage={"pct": 0.5, "school": "nature", "max_targets": 3})), hue=0.09),
                   dict(row=("The Thirteen Notches", "trinket", "accessory", "any_ap",
                             "A piece of kodo horn with thirteen marks down one side, in thirteen hands. One of them's a wren.",
                             pct("on_crit", 18, 6, "wc_lc_in_time", "In Time", 4, {"haste": 60, "damage_dealt_pct": 5},
                                 "Your critical strikes have an 18% chance to put you In Time: 60 Haste Rating and 5% more damage for 4 turns. Can't happen again for 6 turns.")), hue=0.1, start="gear_epic_fq_trailblazer_s_warhorn"),
                   dict(row=("Wohali's Road Hood", "head", "cloth", "c_bighaste",
                             "He had it over his eyes when they found him, like a man having a rest. It still keeps the sun off.", None), hue=0.08, start="gear_inv_helmet_26"),
                   dict(row=("Answer of the Long Call", "trinket", "accessory", "any_heal",
                             "A strip of hide with one sentence on it, written thirteen times. It says we hear you, and we're still here.",
                             hot("on_heal_cast", 16, 4, "wc_lc_still_here", "Still Here", 4, 1.8,
                                 "Your heals have a 16% chance to say it back: the ally is healed again over 4 turns, more with your healing power. Can't happen again for 4 turns.")), hue=0.1, start="scroll_of_hope"),
                   dict(row=("Hoop of the Last Drummer", "off_hand", "shield", "t_health",
                             "The iron hoop off a cavalry drum, with a new skin on it. Huln picked the skin, and it's louder than what it came off.",
                             proc("on_block", 16, 5, "When you block, a 16% chance to Hold Your Place: a ward absorbs 8% of your maximum health for 3 turns. Can't happen again for 5 turns.",
                                  apply_effect={"effect_id": "wc_lc_hold_place", "name": "Hold Your Place", "effect_type": "buff", "duration": 3,
                                                "stat_mods": {}, "absorb_pct_max_health": 0.08, "on_target": False})), hue=0.07),
               ]),
        ],
    )

    # =================================================================================================================
    # THE MAN WHO SOLD THE MOON (60, fifteen quests): Menethil Harbor -> the Wetlands -> Booty Bay -> Everlook ->
    # Moonglade -> Marshal's Refuge -> Cenarion Hold -> Ratchet -> Pearlwatch -> Aurelion -> the Bulwark -> Steamwheedle
    # Port -> Tanaris -> Ratchet -> Menethil Harbor.
    # Somebody's been going round the world selling people things nobody can own, for a silver or two, with a stamped
    # deed: a bridge, a wind, the moon in a lake, the next earthquake, a square of sky. Not one of them wants the money
    # back. Bickersnatch and Daughter, a debt house, has worked out that the stamps are real, and it's collecting the
    # deeds by force so it can charge rent on them. The seller is Ignatius Quillfeather, who stamped evictions in
    # Lordaeron's deed office for thirty-one years and kept the stamp when the office burned. He's been two doors down
    # from the first buyer the whole time. Happy.
    # =================================================================================================================
    CHAINS["the_man_who_sold_the_moon"] = dict(
        title=("{name}, Owner of the Road", "Earned chasing the man who sold the moon, and paying him a copper at the end of it."),
        step=8,
        people=[
            ("wc_quillfeather", "Ignatius Quillfeather", "Menethil Harbor", 84, 8, "human", "male", 6,
             "I'm retired, thank you. I used to be in property."),
        ],
        items={
            "wc_mm_demand": (
                "A Notice of Repossession",
                "It's four pages long and it's printed in red. It says that the undersigned bridge is the property of "
                "Bickersnatch and Daughter, along with anybody who happens to be standing on it."),
            "wc_mm_sash": (
                "A Scrap of Purple Ribbon",
                "Real silk, cut from a longer piece, with a blob of wax still on the end. Every one of the deeds is tied "
                "with the same ribbon."),
            "wc_mm_deeds": (
                "Ten Impossible Deeds",
                "A bridge, a name, a wind, a moon, an earthquake, some shade, a sea, a voyage, a square of sky and the noise of an "
                "inn, in a bundle tied with purple ribbon. All ten of them are stamped."),
            "wc_mm_stamped": (
                "Ten Perfectly Legal Deeds",
                "Every one of them has a second stamp now, with Gazlowe's name on it. Clerk Ledgerwick pressed so hard "
                "that it's come through on the back."),
        },
        creatures={
            "Bickersnatch Repossessor": dict(template="humanoid_warrior", level=(59, 60), kit="press_yard_enforcer", sprite="goblin_overseer",
                                             zones=["Wetlands North", "Winterspring East", "The Lakkari Basin", "Northern Barrens"],
                                             subs=None, chance=0.35),
            "Bickersnatch Bailiff": dict(template="humanoid_ranged", level=(60, 60), kit="venture_co_blaster", sprite="goblin_sapper_1",
                                         zones=["Winterspring East", "Northern Barrens", "Northern Tanaris"], subs=None, chance=0.3),
            "Madam Bickersnatch": dict(template="humanoid_caster", level=(60, 60), kit="foreman_dask_corrow", sprite="st_venture_foreman",
                                       zones=["Northern Tanaris"], subs=["The Caravan Road"], chance=0.45, boss=True, mult=2.2),
        },
        fights={
            "wc_mm_rent": dict(
                zone="Western Plaguelands South", sub="Bulwark Gate", level=60, scales=False,
                waves=[["Bickersnatch Repossessor", "Bickersnatch Bailiff"],
                       ["Bickersnatch Bailiff", "Bickersnatch Repossessor", "Bickersnatch Repossessor"]],
                intro=("There's a cart across the road with a folding table on it and a cash box on the table. A sign says "
                       "that the noise of the Bulwark is under new ownership, and it's a copper a word. A line of "
                       "Forsaken is waiting to pay, and not one of them is saying anything. The goblin with the cash "
                       "box looks up at you, and then he looks at your weapon, and he starts to add up what that'll cost."),
                between=["The cash box goes over and coppers run all across the road. Two more of them drop out of the "
                         "back of the cart with a net."],
                won=("It's very quiet for a moment. Then somebody at the back of the line says a word that you wouldn't use in "
                     "front of your mother, and somebody else laughs, and all at once everybody's talking. In the bottom of "
                     "the cash box there's an auction list with today's date on it."),
                where="the toll cart on the plague road"),
        },
        quests=[
            _q("wc_mm_bridge", "One Bridge, Hardly Used", "mh_tf_dwarf_mason", "mh_tf_dwarf_mason", "Menethil Harbor",
               desc=("Grenna Coalhand owns the Thandol Span. She bought it two springs ago from a nice old man in a purple "
                     "ribbon, for three silver, and she's got the deed to prove it. She isn't a fool. She knew perfectly "
                     "well that he couldn't sell it. It's just that nobody had looked after that bridge since the war, and "
                     "it seemed to her that if it was hers then she'd better get up there with a bucket of mortar. This "
                     "morning she got a letter about it, and it wasn't from him."),
               objectives=[ask("Ask Grenna about her bridge", "the_sale", "the_letter", "the_mortar")],
               topics={
                   "the_sale": T("Who sold you a bridge?",
                                 "He never gave a name, and I never asked, because I didn't want to spoil it. He was a tall "
                                 "old fella with ink on his cuffs. He said that he'd noticed me looking at the Span the way "
                                 "some folk look at a baby. Then he took out a sheet of proper vellum and asked me how much "
                                 "I had on me."),
                   "the_letter": T("And who's the letter from?",
                                   "It's from an outfit called Bickersnatch and Daughter, that buy up debts. They say they've "
                                   "had a lawyer look at my deed, and the stamp on it's real, so the sale's real too. They "
                                   "say that I owe nineteen years of back rates on a bridge. If I don't pay by Friday it "
                                   "goes to them, and they'll be putting a gate on it."),
                   "the_mortar": T("You've been mending it?",
                                   "Every rest day for two years, me and my nephew, hanging off it on a rope. There isn't a "
                                   "loose stone in the whole north tower now. I had an army captain ride over it last month "
                                   "and he took his helmet off to it. You'll never convince me I was robbed, so please don't "
                                   "start."),
               },
               accept=("Before you say it, everybody's already said it. My mother came down from Loch Modan specially."),
               done=("There's a gang of them up on the Span this minute, measuring it. They've got a gate with them on a cart. "
                     "I've a good mind to go up there myself, but I'm told that hitting a bailiff costs extra.")),
            _q("wc_mm_gate", "Nobody's Putting a Gate on It", "mh_tf_dwarf_mason", "mh_tf_dwarf_mason", "Menethil Harbor",
               desc=("Bickersnatch and Daughter have sent their repossessors up into the Wetlands to take the Thandol Span "
                     "away from a woman with a bucket. They're big for goblins, they're better armed than the garrison, and "
                     "they get paid by the item. Clear them off the north road. While you're at it, go through their "
                     "pockets for whatever's telling them where to go. Grenna's had an uncomfortable thought. The old man "
                     "had a whole case of vellum with him, and she doesn't suppose that she was his only customer."),
               objectives=[slay("Bickersnatch Repossessor", 8, "Wetlands North", "Run the repossessors off the Wetlands road")],
               accept=("If they ask, you're a guest on my bridge. Guests of the owner can do what they like."),
               done=("Look at this, it's a round. They've got a list as long as my arm, with a place beside each name, and "
                     "I'm only the top of it. There's somebody in Booty Bay down here, and Everlook, and Moonglade. He sold "
                     "somebody the moon!")),
            _q("wc_mm_name", "A Name, Nearly New", "mh_tf_dwarf_mason", "bb_tf_ring_drunk", "Menethil Harbor", grant=["wc_mm_demand"],
               desc=("There are ten buyers on the list, and Bickersnatch's people are working their way along it. Somebody "
                     "ought to get there first and tell them. Grenna can't leave the harbour, because the keep's "
                     "foundations are due, and besides, there's a bridge to sit on. The second name on the list isn't a "
                     "name at all. It only says the old captain who sleeps on the fighting ring at Booty Bay. Take him her "
                     "notice so that he knows what one looks like, and find out what he bought."),
               objectives=[carry("wc_mm_demand", "Warn the captain on Booty Bay's fighting ring")],
               accept=("Find out if any of them have been robbed, too. I'd like to know if it's only me who thinks she came "
                       "out ahead."),
               done=("Shh, not so loud. They'll all want one. I had a ship and I lost her, and I lost what she was called along "
                     "with her, and there's nothing so low as a captain who can't say the name of his ship. That old man "
                     "sold me another for a silver. She's the Second Tuesday. Isn't that lovely?")),
            _q("wc_mm_wind", "The Wind Between the Gate and the Tower", "bb_tf_ring_drunk", "ev_flightmaster", "Booty Bay",
               grant=["wc_mm_sash"],
               desc=("The captain's been sober for a year, near enough. He says that you can't go round being drunk when "
                     "you've got a ship's name to look after. He's hidden his deed in a place that he won't tell you about. "
                     "He did keep one thing off the old man, a scrap of the ribbon that he ties them with. It's from "
                     "Everlook, he's sure of it, because nobody else could charge that much for purple. Zeppelin Master "
                     "Grubbs is on the list there. Show him the ribbon and see what he owns."),
               objectives=[carry("wc_mm_sash", "Show the ribbon to Zeppelin Master Grubbs in Everlook")],
               accept=("When you talk about her, you say the Second Tuesday. You don't say your boat. It hurts her feelings."),
               done=("Yeah, that's his ribbon. What about it? I own the wind, pal, from the west gate to the top of this tower, and "
                     "I've got paper on it. You know what I used to do with a bad crosswind? I'd fly in it, 'cause it wasn't "
                     "my problem. Now it's my name on it. I ain't crashed in fourteen months.")),
            _q("wc_mm_everlook", "Rent on a Breeze", "ev_flightmaster", "mgl_tf_pier_fisher", "Everlook",
               desc=("Bickersnatch's bailiffs came through Everlook yesterday and tried to charge the town for breathing. The "
                     "guards threw them out, but they've set up in the snow on the east road and they're stopping sleds. "
                     "Grubbs says it's costing him business, and it's his wind that they're standing in. Send them home. "
                     "After that it's Moonglade, and he says to look for an old elf by the name of Kaelen, down on the pier. "
                     "Kaelen's the one who bought the moon. Grubbs thinks he overpaid."),
               objectives=[slay("Bickersnatch Repossessor", 6, "Winterspring East", "Clear the repossessors off the Everlook road"),
                           slay("Bickersnatch Bailiff", 4, "Winterspring East", "Send the bailiffs home")],
               accept=("I ain't soft about it. It's just a real good wind, and I'd like to keep it."),
               done=("You've come about the moon, and I'd ask you to lower your voice, because it's asleep. I don't own "
                     "the one in the sky. I'm not a lunatic. I own that one, there, in the water. It was two silver, and "
                     "I've never been so happy.")),
            _q("wc_mm_moon", "The Moon in the Water", "mgl_tf_pier_fisher", "tf_rfg_pim", "Moonglade",
               desc=("Kaelen watched the fish in this lake for four hundred years, and in all that time it didn't occur to him "
                     "to pick up any of the rubbish. Then an old man sold him the moon's reflection. He's had a skiff out "
                     "every morning since, with a net on a pole, because he can't abide a leaf on it. He wants to know "
                     "whether everybody on the list is the same. The next buyer is a gnome at Marshal's Refuge, in Un'Goro, "
                     "who rings the bell when the ground shakes. Bickersnatch's people are in the basin already."),
               objectives=[slay("Bickersnatch Repossessor", 8, "The Lakkari Basin", "Get the repossessors out of the Lakkari Basin")],
               accept=("If you find him, tell him that it was full last night. He'll want to know. He asked me to look after "
                       "it, you see, and I'd like him to hear that I have."),
               done=("I'm Pim, and I own the next earthquake! Not the last one, that was somebody else's. When it comes, it's "
                     "mine. I used to be so frightened of them that I couldn't hold the rope. Now I'm out here with my "
                     "sandwiches, waiting for it. I can't wait to see it!")),
            _q("wc_mm_quake", "Two Coppers of Shade", "tf_rfg_pim", "tf_chd_bramwick", "Marshal's Refuge",
               desc=("Pim Copperwhistle has drawn you a map with the next buyer on it, who's a bucket mender at Cenarion Hold. "
                     "Pim's worried about him. Bickersnatch has a price list out, and shade in Silithus is at the top of it. "
                     "The road over goes by the White Pans, and the pans are full of things that would like a bit of shade "
                     "themselves. Clear a way across for the water carts. Then find Bramwick Tolley, and ask him whether he's "
                     "still got it, and whether he'd let you stand in it for a minute."),
               objectives=[slay("Saltback Scorpid", 8, "The Salt Road", "Clear the scorpids off the White Pans")],
               accept=("If the ground shakes while you're gone, I want it written down that I was here and that I liked it."),
               done=("You can have a stand in it, and welcome. It's four foot by six, on the north side of the well, and it "
                     "moves about a bit. Two coppers, he charged me. I put a bench in it. There's folk come in off those "
                     "pans half dead, and they sit there, and I give them water. I was only ever going to stop a week.")),
            _q("wc_mm_shade", "As Far as You Can See", "tf_chd_bramwick", "rt_tf_tauren_traveler", "Cenarion Hold",
               desc=("Bramwick Tolley came to Silithus to mend one bucket. He's worked out since then that the old man sold him "
                     "a reason to stay, and got it down on paper before he could argue. The next one's in Ratchet. It's a "
                     "tauren who walked all the way from Mulgore to look at the sea, and got to the end of the pier, and "
                     "couldn't make himself go home. By the list, he bought it. Bickersnatch has a price on that one that "
                     "Bramwick had to have read out to him twice. They've men on the Merchant Coast tonight."),
               objectives=[slay("Bickersnatch Repossessor", 6, "Northern Barrens", "Stop the repossessors on the road to Ratchet"),
                           slay("Bickersnatch Bailiff", 4, "Northern Barrens", "Stop the bailiffs with them")],
               accept=("I've had a letter from my sister, asking when I'm coming home. I've started the answer four times. "
                       "I think I'll just send her the deed."),
               done=("It's mine as far as I can see from this post. He was very exact about the post. I was ashamed, you "
                     "understand, because I'd seen the biggest thing in the world and I had nobody to tell. He said that an "
                     "owner has to show people round. So I do. Would you like to see it? It's very good today.")),
            _q("wc_mm_sea", "Passage Paid", "rt_tf_tauren_traveler", "pw_tf_earth_deckhand", "Ratchet",
               desc=("Ohanzee Windwalker has shown the sea to four hundred and six people. He's got a tally on the post. The "
                     "eighth buyer is out in the middle of it, at Pearlwatch, on a ship that ran up on a reef and won't "
                     "ever come off again. Tommo Nguyen stands a watch on her deck every night, though nobody's told him to. "
                     "Ohanzee would go himself, but he's never been out on it, and he says that a man should be careful of "
                     "getting too familiar with his own property. The drowned crews off the wrecks are bad out there this week."),
               objectives=[slay("Drowned Deck-Crewman", 8, "The Outer Reef", "Put down the drowned crews around the reef")],
               accept=("Stand on this mark, and look along my arm. That's the line where it stops. He told me nobody's ever "
                       "found the other side of that line, so I've got more than I paid for."),
               done=("Yeah, that's me, I've got it in my bunk. It's a ticket. He sold me the Leeward Star's next voyage. I "
                     "know she's not going anywhere, mate, she's got a palm tree growing through her. But somebody's got to "
                     "stand watch till she sails, hey? And while I'm standing it, she's still a ship.")),
            _q("wc_mm_sky", "Where the House Was", "pw_tf_earth_deckhand", "au_tf_ring_mourner", "Pearlwatch",
               desc=("Tommo's bilge pump is a hundred years old and it's the only thing keeping the Leeward Star's lower deck "
                     "dry. The serpents off the Spurs have had the intake twice this month. Do him that favour first. Then "
                     "it's up to Aurelion. The ninth name on the list is Thessaly Wren, and what she bought is written down "
                     "as one hundred and forty square feet of air, off the end of a broken street. Tommo read that line out "
                     "loud, and then he stopped making jokes about it."),
               objectives=[slay("Spur Serpent", 6, "The Outer Reef", "Keep the serpents off the Leeward Star's intake")],
               accept=("Do us a favour and don't tell her about the palm tree thing. I reckon hers is the serious one."),
               done=("My parents' house stood out there, on the Eighth Ring, before it fell. The council struck the address off "
                     "the city roll. It was tidy of them. Then an old man from the ground walked up beside me with a sheet of "
                     "vellum, and he said, Miss Wren, I believe this is yours, and I only need you to sign.")),
            _q("wc_mm_noise", "A Copper a Word", "au_tf_ring_mourner", "blw_tf_inn_regular", "Aurelion",
               desc=("Thessaly Wren gets letters again. The city has to deliver to a registered address, so once a week a "
                     "skiff goes out to the end of the broken street, stops at nothing, and rings a bell. She writes some of "
                     "them herself. The last buyer is at the Bulwark, and she's afraid that you'll be too late for him. "
                     "Bickersnatch has got to it already. They've set up a toll on the plague road, and they're charging the "
                     "Forsaken to speak. Break it up, and then find an old man in the inn there, by the name of Barnabus."),
               objectives=[fight("wc_mm_rent", "Break up the toll cart on the plague road")],
               accept=("I'd have given him everything I own, and he took one silver. He said that if it were free I'd never "
                       "believe it."),
               done=("You've a good loud voice, haven't you? Say something else. I can't taste the ale, and I can't feel the "
                     "fire, but that racket in there's the finest thing in the world, and it's mine. I paid a copper for it. I "
                     "tell them to keep it up. Some nights I've got them singing.")),
            _q("wc_mm_auction", "The Whole Collection", "blw_tf_inn_regular", "stw_yard_boss", "The Bulwark",
               desc=("The auction list from the cash box is for this week, in the desert outside Steamwheedle Port. Madam "
                     "Bickersnatch means to sell the lot in one go, to somebody who'll put a fence round the moon. Old Barnabus "
                     "didn't have much to say about that, but he said it very loudly. The deeds that she's already grabbed are "
                     "in her strongbox, and she doesn't let it out of her sight. She'll be on the Caravan Road, with a big "
                     "hat and her best bailiffs. Yard-Boss Grizzel Hack knows her, and she'd pay to watch."),
               objectives=[slay("Madam Bickersnatch", 1, "Northern Tanaris", "Take the strongbox off Madam Bickersnatch"),
                           slay("Bickersnatch Bailiff", 5, "Northern Tanaris", "Go through her best bailiffs")],
               accept=("I had a house, when I was alive. There was a man came with a paper, and it was all in order, and by the "
                       "evening we were in the road. So I do like it when it goes the other way."),
               done=("Is that her hat? Oh, I'm having that for the office. Let's see the box. That's ten deeds, and not one of "
                     "them's a forgery. I know that stamp. It's from the deed office in Lordaeron City, and that burned down "
                     "with everybody in it.")),
            _q("wc_mm_stamp", "In Triplicate", "stw_yard_boss", "rt_tf_office_clerk", "Steamwheedle Port", grant=["wc_mm_deeds"],
               desc=("Grizzel Hack has been over the deeds with a glass, and the trouble is that Bickersnatch was right. The "
                     "stamp's good. Anybody else who comes along with a lawyer can do the same thing all over again. There's "
                     "one way to stop it, she says, and it's to make them so legal that nobody can touch them. It needs the "
                     "stamp of a goblin port that's never lost a case. Take them to Clerk Ledgerwick in Ratchet, and don't let "
                     "him tell you that it can't be done. He just likes to be asked twice."),
               objectives=[carry("wc_mm_deeds", "Take the ten deeds to Clerk Ledgerwick in Ratchet")],
               accept=("I sold a man his own cart once. It was the best day of my life, and even I wouldn't have thought of the "
                       "shade."),
               done=("This can't be done. You can't register a moon. Under what, exactly, livestock? Oh, you've got ten of "
                     "them. There's an earthquake. Does Gazlowe know about this? Well, he doesn't read what he signs. Sit there and don't touch anything. "
                     "Give me the big stamp. I've waited thirty years for something like this.")),
            _q("wc_mm_quill", "Two Doors Down", "rt_tf_office_clerk", "wc_quillfeather", "Ratchet", grant=["wc_mm_stamped"],
               desc=("Clerk Ledgerwick has stamped all ten, in triplicate, and he's kept a copy to look at when he's sad. He's "
                     "also noticed something, because he's a clerk. The seller put his own address on every deed, in the small "
                     "print, where the law says it has to go. Nobody read it. Nobody ever does. It's a back room on Keep Hill "
                     "in Menethil Harbor, two doors down from Grenna Coalhand. "
                     "You've been right round the world to find a man she could've hit with a trowel."),
               objectives=[carry("wc_mm_stamped", "Take the deeds to the address in the small print, in Menethil Harbor")],
               accept=("It was in the small print the whole time! I'm going to have that carved over the door."),
               done=("Ah, you've read the small print. In thirty-one years you're the first. You'd better come in and sit "
                     "down, and mind the vellum. Are they all right, my people? Did he say if the moon was full?")),
            _q("wc_mm_road", "One Copper, Please", "wc_quillfeather", "wc_quillfeather", "Menethil Harbor",
               desc=("Ignatius Quillfeather was second stamp in the deed office of Lordaeron City. He's read your ten deeds "
                     "twice, and he's had to take his spectacles off. He's eighty-three, and he's very tired, and he isn't at "
                     "all sorry. He'd like to explain himself before you decide what to do about it. There's a sheet of clean "
                     "vellum on the desk in front of him, with a bit of purple ribbon beside it. He keeps moving the ink pot so "
                     "that you won't notice."),
               objectives=[ask("Hear Ignatius Quillfeather out", "the_office", "the_first", "the_last_sheet")],
               topics={
                   "the_office": T("What did you do in the deed office?",
                                   "I took people's homes away. It was all quite correct. A paper would come up from the counting "
                                   "house, and I'd stamp it, and by nightfall there'd be a family in the road. I did that for "
                                   "thirty-one years and I had a very neat desk. Then the city died, and I was out of it by "
                                   "chance, with the stamp in my coat pocket. I was the last lawful officer of a kingdom that "
                                   "wasn't there."),
                   "the_first": T("Why did you start selling the moon?",
                                  "I saw a dwarf looking at a bridge. She loved it, and she'd never have laid a finger on it, "
                                  "because it wasn't hers. I thought, well, I know how to fix that. You see, I'd always believed a "
                                  "deed was a way of keeping people out. It turns out that it works just as well the other way. "
                                  "People will look after nearly anything, if somebody will only write down that they're allowed."),
                   "the_last_sheet": T("What's that you're writing?",
                                       "It's my last sheet, so I'd like to get it right. I've been wondering what on earth one "
                                       "sells to somebody who goes everywhere and stops for everyone. You haven't got a house, "
                                       "I notice. So I've put down the road. It's all of it, both sides, from wherever you're "
                                       "standing to wherever you're going. It's yours, and I'm afraid you'll have to keep it up."),
               },
               accept=("I won't run. I'm eighty-three and there's a flight of stairs. Please, take the good chair."),
               done=("It'll be one copper, please. No, I must insist, or else it isn't legal. There we are. It's a pleasure doing "
                     "business with you. Now, would you be very kind and knock at number four on your way past? Tell her that "
                     "I've seen the north tower, and it's a credit to her."),
               rewards=[
                   dict(row=("Deed to the Road", "trinket", "accessory", "any_sp",
                             "Both sides of it, from wherever you're standing to wherever you're going. It cost a copper and it's stamped twice.",
                             pct("on_damage_cast", 14, 6, "wc_mm_right_of_way", "Right of Way", 4, {"spell_power": 60, "haste": 50},
                                 "Your damaging spells have a 14% chance to give you the Right of Way: 60 spell power and 50 Haste Rating for 4 turns. Can't happen again for 6 turns.")), hue=0.76, start="qi_letter"),
                   dict(row=("Quillfeather's Purple Ribbon", "neck", "accessory", "any_healmp",
                             "The last yard of it. He'd been saving it for something, and he said that you'd do.", None), hue=0.78),
                   dict(row=("Madam Bickersnatch's Final Notice", "ranged", "gun", "a_pen",
                             "It's got her price list engraved down the barrel. Nobody ever needed to be sent a second one.",
                             _burn("on_crit", 16, 4, "wc_mm_interest", "Interest", 4, "fire", 0.9,
                                 "Your critical strikes have a 16% chance to charge Interest: Fire damage over 4 turns equal to 90% of your attack power. Can't happen again for 4 turns.")), hue=0.0),
                   dict(row=("The Second Stamp of Lordaeron", "main_hand", "mace_1h", "p_big",
                             "It took away four thousand houses and it gave back a moon. It's heavier than it looks.", None), hue=0.13),
                   dict(row=("Grenna's Bridge-Boots", "feet", "plate", "t_pardo",
                             "Dwarf-made, with a hobnail for every stone in the Thandol Span. They've never slipped off it yet.", None), hue=0.08),
               ]),
        ],
    )
