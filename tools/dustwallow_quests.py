"""Dustwallow's quests, talks and scripted fights (docs/dustwallow_brief.md). Read by tools/dustwallow_data.py; half of them have something to kill or gather in them."""
from tools.build_durotar_quests import fetch, kill
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss, carry, deliver, explore as _explore, gather

ROAD, RIM, WYRM = "The Drowned Road", "Where Theramore Was", "The Wyrmbog"
R, M, W, B = "drowned_road", "where_theramore_was", "wyrmbog", "brackenwall_village"
C1, C2, C3, LD, EM = "foundations", "foundations:_the_lock-up", "foundations:_the_deep_moorings", "hags_larder", "emberden"
(INN, SHOP, SMITH, CHIEF, DUNT, COOK, QUAGG, NUB, HUM, GURDA, TWINS, TOLLA, OGG, ENVOY) = ("dwm_innkeeper", "dwm_shop", "dwm_smith", "dwm_chief", "dwm_manners", "dwm_cook", "dwm_herbs", "dwm_hides", "dwm_gate", "dwm_poet", "dwm_twins", "dwm_nurse", "dwm_fisher2", "dwm_tauren")
(BRAY, IVES, ROSALIE, TOBIN, MARGERY, SAM, FAYE, JONAH, EDDA, GRIFF, JEM, BARNABY) = ("dwm_innkeeper2", "dwm_shop2", "dwm_lamplighter", "dwm_harbor", "dwm_list", "dwm_diver", "dwm_bell", "dwm_baker", "dwm_mapmaker", "dwm_stair", "dwm_fisher", "dwm_light")
SCOUT, OHANZE, WYLL, HOB, GRAMPS, VIZZIK, YSOLDE = "dwm_road_scout", "dwm_seer", "dwm_sergeant", "dwm_hermit", "dwm_stonemaul", "dwm_eggman", "dwm_doorwatch"
JORY, ELDER = "mh_tf_az_old_sailor", "taurajo_elder"

STARTER_DROPS = {"Drowned Levy": [("dwmq_order", "Order in a Tin", "It's been soldered shut, and it's as dry as the day it was written. It's got a red seal on it, and it says 'Tuesday'.", 0.25)]}
STARTER_IDS = {"dwmq_order": "dwm_relieved_on_the_tuesday"}
FETCH_DROPS = {
    "Causeway Crocolisk": [("dwmq_belly_hide", "Pale Belly Hide", "It's the soft bit. He'd have kept it if he could.")],
    "Darkmist Weaver": [("dwmq_silk", "Hank of Darkmist Silk", "It's stronger than rope, and it's still trying to stick to you.")],
    "Bluefen Fisher": [("dwmq_fork", "Officer's Fish Fork", "It's silver, it's got an anchor on it, and a murloc's been using it to comb himself.")],
    "Salvage Cutthroat": [("dwmq_doorknob", "Brass Doorknob", "There's a number on the plate. It's off somebody's front door.")],
    "Ashfen Raptor": [("dwmq_feather", "Long Red Feather", "It's got a curl in it, like handwriting.")],
    "Somebody's Neighbor": [("dwmq_key", "House Key", "It's cold right through, and it doesn't weigh anything until you stop looking at it.")],
}
#: what somebody calls them, where that isn't their whole name
CALLED = {"The Pilot, Bringing Her In": "pilot", "Causeway Crocolisk": "crocolisk", "Lantern Midges": "midges", "Withervine Choker": "Withervine", "Drowned Levy": "drowned", "Pantry Spider": "spiders", "Something in a Jar": "jar", "Gull-Eater Crab": "crabs", "Tidefury Hydra": "hydra", "Rim Eel": "eels", "Rimwater Makrura": "makrura",
          "Somebody's Neighbor": "neighbors", "Cellar Militia": "militia", "Stonemaul Straggler": "stragglers", "Ashfen Raptor": "raptors", "Cinderfen Whelp": "whelps", "Emberden Hatchling": "hatchlings", "Rake-Born Drakonid": "drakonids", "Burnt Bog Lord": "bog lords", "Peat-Fire": "peat-fires",
          "Cooper Hask, Who Drinks With His Work": "Cooper Hask", "The Harbormaster, Still Signing Them In": "the Harbormaster", "Madam Speaker, Who Has the Floor": "Madam Speaker"}


def ex(x, y, label, zone, radius=5):
    return _explore(x, y, label, zone=zone, radius=radius)


def stand(fight_id, label):
    return {"type": "fight", "target": fight_id, "count": 1, "label": label}


def ask(*topics):
    return {"type": "dialogue", "topics": list(topics)}


def steps(rows, label, zone, wrong=None, r=3):
    return {"type": "steps", "zone": zone, "label": label, "spots": [dict(x=x, y=y, text=t, r=r) for x, y, t in rows], **({"wrong": wrong} if wrong else {})}


FIGHTS = {
    "dwm_dinner": dict(zone=ROAD, at=[46, 146], radius=5, level=38, waves=[["Withervine Choker", "Causeway Crocolisk"], ["Causeway Crocolisk", "Causeway Crocolisk", "Withervine Choker"], ["Drowned Levy", "Drowned Levy", "Drowned Levy"]], where="the Ogre Gate, outside Brackenwall",
                       intro="You can hear the forks from out here. Something in the reeds can smell the gravy.", between=["\"More coming,\" says Hum, and he straightens his collar. \"They haven't been asked.\"", "The last lot are in uniform, and they're dripping. \"Have you got an invitation?\" says Hum, and he waits for them to answer."],
                       won="It goes quiet out in the reeds. From inside there's a noise like a landslide, and it takes you a moment to work out that it's forty ogres clapping."),
    "dwm_hold_the_end": dict(zone=ROAD, at=[214, 122], radius=5, level=38, waves=[["Drowned Levy", "Drowned Levy"], ["Drowned Levy", "Drowned Levy", "Causeway Crocolisk"], ["Drowned Levy", "Drowned Levy", "Drowned Levy"]], where="the end of the road, by the Last Watch",
                             intro="They come up out of the water in step. The one on the left's got a drum, and there's a crab in it.", between=["\"That's Corporal Hobb,\" says Wyll. \"He owed me money.\" He hits him with a pike.", "\"Stand,\" says Wyll, and his voice goes. \"Stand, damn you, it's only the lads.\""],
                             won="The last of them stops, with his foot in the air. He looks at Wyll's stripes, and he salutes. Then he lies down in the road like a man who's come off shift."),
    "dwm_wake_the_nest": dict(zone=WYRM, at=[36, 84], radius=5, level=42, waves=[["Cinderfen Whelp", "Cinderfen Whelp"], ["Cinderfen Whelp", "Cinderfen Whelp", "Rake-Born Drakonid"]], where="the eggs on the Emberfoot",
                              intro="Vizzik was right about the four seconds. He was wrong about what happens in them.", between=["\"That's the babysitter,\" shouts Vizzik, from a very long way away."], won="There's one egg that hasn't gone off. It's warm, and somebody inside it's tapping."),
    "dwm_salvage_rights": dict(zone=RIM, at=[42, 48], radius=5, level=41, waves=[["Salvage Cutthroat", "Salvage Cutthroat"], ["Salvage Cutthroat", "Salvage Cutthroat", "Salvage Cutthroat"]], where="the wrecks on the Dreadmurk",
                               intro="\"It's nobody's,\" says the man with the sack. There's a child's shoe sticking out of the top. \"There isn't anybody for it to be.\"", between=["\"That was my brother,\" says somebody behind him. You're not sure if he means the man on the ground or the shoe."],
                               won="The sack's come open. It's all front-door numbers, and spoons."),
}
#: (label, answer). The ids an objective names are the right ones; the rest are there to be wrong
TOPICS = {
    "dwm_the_fish_knife": {
        "stab": ("\"It's for stabbing the fish.\"", "Dunt thought so too! But look at it. It's got no point. You'd have to stab the fish very slowly, and he'd just swim off."),
        "butter": ("\"It's a butter knife that got ideas.\"", "There's already a butter knife. It's on page six, and it's got a page all to itself. No, it isn't that."),
        "bones": ("\"It's flat so that you can slide the fish off its bones, and nobody chokes.\"", "So nobody chokes.\n\nDunt's brother choked. He was a big ogre, and it was a little bone. Dunt always thought that the book was about looking nice. It's so that everybody gets up from the table, isn't it? That's what it's been about the whole time."),
        "music": ("\"You hit the glass with it, to make everybody be quiet.\"", "That's any knife! Bom does it with a chair."),
    },
    "dwm_whats_the_motion": {
        "food": ("\"It'll be about who's been eating the cheese.\"", "They've had that one. It was carried, and so was the cheese."),
        "war": ("\"She's voted to go to war with the Lock-Up.\"", "That's only the usual business. It says 'as per the last meeting' next to it, about ninety times."),
        "up": ("\"It's that nobody's to go up the stairs and look, in case there isn't anybody there.\"", "Read me that again.\n\nThey never got stuck, then. The door's been open the whole time. They took a vote on it, because if nobody looked, then the city might still be cross with them, and that's better than it being gone. I've been keeping a list for three years, and I've left a line at the bottom for the same reason."),
        "crown": ("\"She's made herself queen.\"", "She's got a chain on, and that's near enough. But it isn't what they were all so frightened of."),
    },
    "dwm_second_line": {
        "wetter": ("\"'Wetter.'\"", "It's good. It's got drama. But where would you go after 'wetter'? You'd have used it all up."),
        "home": ("\"'Ours.'\"", "Wet. Ours.\n\nIt's horrible, and it stinks, and it's ours. Oh, that's very good. Gurda had it down to 'big' and 'frog'. She's going to go and say it to somebody, quite loud."),
        "swamp": ("\"'Swamp.'\"", "That's just telling them where they are. They know where they are, it's in their boots."),
        "help": ("\"'Help.'\"", "That was the first draft."),
    },
}

QUESTS = [
    # ================================================================ the way in
    Q("dwm_his_good_leg", "His Good Leg", JORY, "Old-Salt's", 36, 39,
      "Thirty times I sailed to Theramore, and I had a girl who sold oranges on the quay. She wasn't my girl, she just gave me the bruised ones. Nobody's been back since the world changed. I've asked every captain that comes in here, and they look at their feet. You go about on land, though, don't you? There's an old stone road that goes out to it from the Barrens, straight through the marsh. I'd go myself if they'd let me have a horse, but I fall off. "
      "I'd only like to know if it's still there. Take my old harbor pass, so that they'll know who's asking.",
      [deliver("dwmq_harbor_pass", "Take Jory's harbor pass down the Drowned Road from the Southern Barrens, to whoever's Harbormaster at Theramore")],
      "You can tell me straight. I've been to sea, I'm used to it.",
      "That's Jory Swan's! He owed us eleven silver in mooring fees. I'd let him off, if I'd got a book to cross it out of.\n\nYou came down the road, so you've seen it. There's not a lot that I can add. We were out for the herring, forty-four boats of us. I was looking right at it. I bent down to pick up a rope.",
      M, turn_in_npc_id=TOBIN, nxt="dwm_eight_corners", grant_items=carry("dwmq_harbor_pass", "Thirty-Year-Old Harbor Pass", "It says that Jory Swan can tie up at the third pier, and that he's not to sing.")),
    Q("dwm_forty_clubs", "Forty Clubs", ELDER, "Longtread's", 36, 38,
      "Our scouts say that the ogres of Brackenwall have a town again, out in the marsh. The council wanted to know if they'd stand with us, so we sent Talohn Greywater to ask them for forty clubs. He's a good man, and a calm one. That was two weeks ago. I've had one letter, and it says that he's very comfortable, and could I send his other shirt. It isn't like him. I think that they may have him in a pot. "
      "Go out along the stone road, east of the Field of Giants, and take the first way south. If he's alive then give him his shirt.",
      [deliver("dwmq_shirt", "Take the clean shirt to Envoy Talohn Greywater, in Brackenwall Village")],
      "Don't eat anything until you've seen who else is at the table.",
      "That's my good shirt! Thank you. We dress for dinner here.\n\nI know how it sounds. I came with a speech about blood and thunder, and the chief let me get right to the end of it. Then he said, 'And how was your journey?' Nobody's asked me that in my life. Sit down, they've got a chair for you. They made it this morning.",
      B, turn_in_npc_id=ENVOY, nxt="dwm_how_do_you_do", grant_items=carry("dwmq_shirt", "Talohn's Other Shirt", "It's been ironed. Longtread's put a small knife in the pocket, in case.")),
    # ================================================================ the ogres and the book
    Q("dwm_how_do_you_do", "How Do You Do", CHIEF, "Twice-Washed", 36, 38,
      "You'll want to know why. Morok broke his own brother's jaw for this chair. Then a barrel came down the channel, and it had a book in it, and Dunt read it to us. It said that a man who's sure of himself doesn't need to shout. Morok thought about that for nine days. He'd been shouting for thirty years. So now we've got napkins. But half the marsh still thinks we're only ogres, and they come over the wall to see if it's made us soft. It hasn't made us soft! "
      "There are crocolisks on the causeway that took two of ours while they were wiping their feet. You go and explain it to them.",
      [kill("Causeway Crocolisk", 8, zone=R)],
      "Morok would do it himself, but he's just had these pressed.",
      "That's all eight, is it? It's one for each of ours, and six for the cheek of it.\n\nYou're to have a seat at the long table. It's got your name on a card. Dunt spelled it, so it says 'Guest', but he took a good long time over it.",
      B, nxt="dwm_the_fish_knife"),
    Q("dwm_the_fish_knife", "The Fish Knife", DUNT, "Page-Nineteen", 36, 38,
      "Dunt's read this book forty times, and he understands it all, except for page nineteen. It's a picture of a knife. It's flat, and it's wide, and it's got no edge on it, and underneath it says 'fish knife', and it doesn't say why! It's no good for a fight. It's no good for a fish. Dunt lies there at night and he thinks, what if that's the important one? What if we've got everything else right, and we've got that wrong, and nobody likes to tell us? "
      "You've been to places with tables. What's it for?",
      [ask("bones")],
      "Dunt's got a real one. He won't let anybody else hold it.",
      "Dunt's going to write that in. There's room, at the bottom of the page.\n\n'So that everybody gets up from the table.' He's going to read it out tonight, before the soup. He might have to stop halfway.",
      B, nxt="dwm_forty_places"),
    Q("dwm_forty_places", "Forty Places", COOK, "Broadspoon's", 36, 39,
      "Morok wants a dinner. It's a real one, with people at it who aren't us. He wants the sad ones from the big hole, the boat people, because they've had three years of fish. Olg's got the menu, and he's got the big pot, and he's got a problem. There were forty forks in the barrel with the book. We put them down on the bank to dry, and the murlocs had them. An ogre can eat with his hands. But you can't ask a guest to, it's on page two. "
      "Get back what you can from the Bluefen. Olg'll make do with six, and he'll put them where the guests are.",
      [fetch("dwmq_fork", 6), gather("herb_liferoot", 3)],
      "And some liferoot, if you see it. It's the only green thing in the marsh that doesn't bite.",
      "They've got scales on. That'll boil off.\n\nSix forks, six guests! Olg's never cooked for somebody who might say no. He's thrown away four soups. The fifth one's looking at him in a funny way, but he thinks that it's the one.",
      B, nxt="dwm_you_are_invited"),
    Q("dwm_you_are_invited", "You're Invited", CHIEF, "Gilt-Edged", 37, 39,
      "Morok wrote it himself. It took a day and a half, and he broke three pens and a table. It says that there'll be a dinner, and that nobody'll be on the menu. Dunt told him to take that bit out, and Morok said no, they'll be wondering. But an ogre can't walk into Evenwatch with a letter. He'd get as far as the first boat and there'd be screaming, and somebody'd fall in. "
      "You take it. They run it from a raft on the north side, and there's a woman who does the lamps. Morok's seen her light from here. Give it to her.",
      [deliver("dwmq_invitation", "Take the invitation to Lamplighter Rosalie Fenn, at Evenwatch")],
      "You see it, every night, just over the reeds. He'd like her to know that somebody does.",
      "'The Chief of Brackenwall requests the pleasure of your company.' He's spelled 'pleasure' three different ways, and he's left them all in.\n\nHe can see my light from there? I never knew that anybody could see it. I'd thought that it was only for people who aren't here. Yes, I'll come. I'll bring Constance, and I'll bring Jonah if I can get him to put his boots on.",
      M, turn_in_npc_id=ROSALIE, nxt="dwm_nobody_on_the_menu", grant_items=carry("dwmq_invitation", "Invitation, Heavily Corrected", "There's a thumbprint on it the size of a saucer. It's got a ribbon round it.")),
    Q("dwm_nobody_on_the_menu", "Nobody on the Menu", HUM, "Doorkeeper's", 37, 39,
      "They really came! There's six of them, and they're sitting very close together. One of them's crying, but Olg says that it's the onions. Hum's on the gate, and he's got a list, and he's only to let in who's on it. But you can smell that gravy right across the marsh. There's things coming up out of the reeds, and Hum can't leave the gate, and he can't shout, because they're on the second course. "
      "Come and stand out here with Hum. If anything comes that hasn't been invited, then we'll tell it so, but quietly.",
      [stand("dwm_dinner", "Stand at the Ogre Gate with Hum, and see that nobody spoils the dinner")],
      "Hum's got a new collar on. He'd rather not get anything on it.",
      "They're all still there. The one who does the lamps is dancing with Morok. She's standing on his feet.\n\nHum never got any dinner. But the little baker came out, and he'd saved him a roll, and he said, 'You'll be hungry, stood out here.' Hum's looked all through the book, and he can't find what page that's on.",
      B, requires_quests=["dwm_you_are_invited"]),
    Q("dwm_second_line", "The Second Line", GURDA, "Versifier's", 36, 38,
      "Gurda's poem starts, 'Wet.' That took a year. Everybody says that it's the best first line there's ever been, and that's the trouble. What do you put after it? It's got to be as good. It's got to be about the whole marsh, and who we are, and why we don't live somewhere nice. It can only be one word, because that's the style. "
      "You've come from outside, and you've got fresh ears. Say some words at Gurda, and she'll tell you if she feels anything.",
      [ask("home")],
      "Don't say 'frog'. She's been hurt by 'frog'.",
      "Gurda said it to Thunk, and he had to go and sit down.\n\nThere's going to be a third line now. She can feel it coming. It'll be about four years.",
      B),
    Q("dwm_waistcoats", "Waistcoats", NUB, "Nub-Stitched", 36, 38,
      "Everybody wants a waistcoat. There's a picture of one on page three, with a little pocket for a watch. Nobody's got a watch, but they want the pocket. Nub can do the backs out of any old hide, but the front's got to be belly, because it's soft and it shines. It takes three crocolisks to do one ogre. It takes nine to do Bim and Bom, and they can't agree on the buttons. "
      "Cut Nub five good pale belly hides, and don't go through the middle, that's where the buttons go.",
      [fetch("dwmq_belly_hide", 5)],
      "If it's still moving then it isn't ready.",
      "You could see your face in that. You could see somebody else's.\n\nNub's going to do Hum's first. He's out on that gate in all weathers, and he's never once asked. He just looks at the picture when he thinks that nobody's about.".replace("he's never once asked", "he won't ask"),
      B),
    Q("dwm_forty_napkins", "Forty Napkins", TOLLA, "Laundress'", 36, 38,
      "Tolla boils them, and she beats them, and she hangs them on a line, and by the morning there's holes. It isn't moths. It's those midges, the ones with the lights in. They think it's the moon, and they go for it, and they go straight through it. She's down to twenty-two. Last night Bim had one and Bom didn't, and there was a scene. "
      "Go out on the causeway and thin them out for Tolla. And if you can find where that spider silk is, over in Darkmist, she could darn the rest.",
      [kill("Lantern Midges", 6, zone=R), fetch("dwmq_silk", 3)],
      "Keep your mouth shut when you hit them. She's telling you that as a friend.",
      "That's good silk. You could hang an ogre with that.\n\nThere, that's one done. You can't even see where it was. Tolla used to mend her own mother's nets like that. She'd forgotten that her hands knew how.",
      B),
    Q("dwm_quaggs_list", "What Quagg Needs", QUAGG, "Quagg-Boiled", 36, 38,
      "Quagg's got half the village in with bad stomachs. They've been eating with forks, and they've been eating more, because it's slower and they don't notice when they're full. She wants the roots of a Withervine. It's a horrible plant, and it'll have you by the ankle, and it tastes like a boot. But it'd move a mountain. You'll want goldthorn as well, so that it stays moved. "
      "You kill the vine first, and then you dig. Quagg's sister did it the other way round, and we still find bits of her.",
      [kill("Withervine Choker", 6, zone=R), gather("herb_goldthorn", 3)],
      "Wash your hands after. No, wash them before as well. It's a new idea, and she thinks that there's something in it.",
      "That'll do them. Stand well back from the long hut for about a day.\n\nShe used to swap roots with the other one, over on the hill. They'd sit there and argue about toads. That was before the other one started putting names on the jars.",
      B, nxt="dwm_a_name_on_the_jar"),
    Q("dwm_an_iron_lace", "Iron Lace", SMITH, "Ironpan's", 36, 39,
      "There's a picture of an officer, on page one, and he's got lace at his neck. Bragga looked at that for a week. She can't make thread, her fingers go through it. But she can make iron do what it's told. So she's drawn it out as thin as a hair, and she's done roses! It weighs four pounds, and it'd turn an axe. She wants to do Morok's whole collar before the winter. "
      "She needs clean iron for it, with none of that marsh in. If you break up any of the drowned soldiers, then see if they've still got a buckle on. It was good steel, that road was built with.",
      [gather("ore_iron", 5), kill("Drowned Levy", 5, zone=R)],
      "If it goes 'tink' then it's good, and if it goes 'tunk' then that's you.",
      "It went 'tink'! Did you hear it?\n\nHe's going to look like a wedding cake that could kill you. Bragga's going to put a little fish in the pattern, right at the back where he won't see. Smiths always do that. She's never told anybody before.",
      B),
    Q("dwm_after_you", "After You", TWINS, "Two-Headed", 36, 38,
      "\"We want to go for a walk,\" says Bim. \"We've not been out since the book came,\" says Bom. \"There's a gate at the end of it, and he won't go first.\" \"It's rude to go first.\" \"We used to go on all of our walks,\" says Bim. \"We used to do the old camp, and the end of the road, and then back along the bank, and we'd be home for tea.\" "
      "\"You go,\" says Bom, \"and then you come back and tell us, and it'll be like we went.\" \"But do it in the right order,\" says Bim, \"or it isn't a walk. It's just being in places.\"",
      [steps([(100, 150, "This is the old camp. There's a view, if you stand on the big stone, and somebody's worn two smooth patches in it, side by side."), (206, 126, "It's the end of the road. There's a very bad drawing of a duck on the parapet. It's been signed twice."), (24, 102, "It's the bank by the First Arch. You can see right back along the whole of it from here, and the smoke from Brackenwall going up.")],
             "Go on Bim and Bom's walk: Blackhoof Stand, then the Last Watch, then back to the First Arch", R, wrong="\"No,\" you can hear Bim saying. \"That isn't how it goes.\" You'd better start again from the old camp.")],
      "\"Don't forget to look at the duck,\" they both tell you, at the same time.",
      "\"You saw the duck!\" says Bim, and he's beaming. \"I drew that duck,\" says Bom.\n\n\"You held the chalk,\" says his brother. They're quiet for a bit. \"We could go,\" says Bom. \"We could go at the same time. We'd have to go sideways.\" \"It isn't in the book,\" says Bim, and then they go anyway.",
      B),
    Q("dwm_the_quiet_line", "The Quiet Line", OGG, "Ogg-Knotted", 36, 38,
      "Ogg likes his fishing. He sits on the end of the bank and he holds the line, and nobody talks to him, and it's the best part of being an ogre. But there's a crocolisk out by the arch. She's Old Nine-Eggs, and she's had nine clutches, and every one of them has eaten somebody. She comes up under Ogg's float and she takes it. She doesn't want it! She just looks at him, and she goes down again. "
      "It's not about the fish. Ogg wants to sit there, and not be looked at.",
      [kill("Old Nine-Eggs", 1, zone=R)],
      "She's up in the Bluefen, most days. She lies there like a boat with an opinion.",
      "Is it quiet?\n\nOgg's going to go and see. You can come, if you like, there's room on the log. You needn't say anything. That's how you'll know that he likes you.",
      B),
    # ================================================================ the witch
    Q("dwm_a_name_on_the_jar", "A Name on the Jar", QUAGG, "Jar-Labeled", 37, 40,
      "Quagg'll tell you about Grandmother Sedge. She was the best boiler of things that Quagg ever met. We'd nothing in common, except for the boiling, and it was enough. Then one day there was a jar on her shelf that said 'Hob's uncle'. Quagg said, 'Is that his, or is it him?' And Sedge laughed. She'd got frogs in her hair by then, and she was calling them all by name. "
      "Quagg shut the door, and she went home, and she's never told the others. There've been more since. She lives under the big mangrove on Witch Hill. You'll have to do it, because Quagg would only stop and ask her what she's got in the pot.",
      [boss("Grandmother Sedge", LD)],
      "Don't eat it. Quagg doesn't care how good it smells. It'll smell very good.",
      "Did she say anything?\n\nNo, she wouldn't have. Quagg's got a recipe of hers here, for burns. It's the best there is, and it's in her writing. You can be both, that's what nobody tells you. Quagg's going to go on using it, and she's going to feel sick every time.",
      B),
    Q("dwm_none_of_hobs_business", "None of Hob's Business", HOB, "Next-Door's", 37, 39,
      "I mind my own business, me. I've lived on this hill for thirty years, and I've never looked over that hedge. So I couldn't tell you that there's spiders got into her pantry. I couldn't tell you that they come out of there at night the size of a dog, and they go past my window with a jam jar each. And I certainly couldn't tell you that one of the jars waved. "
      "If somebody was to go down there and tread on a few, then I'd not have seen them do it. I'd have been looking the other way, like I always do.",
      [kill("Pantry Spider", 6, zone=LD), kill("Something in a Jar", 4, zone=LD)],
      "I didn't see you, and you didn't see me.",
      "I never asked you to.\n\nWas there one with a blue lid? He was a carter. He'd come up here to ask me the way, and I said that I didn't know, she might. That's all I said. I only said, 'You could try next door.'",
      R),
    # ================================================================ Blackhoof
    Q("dwm_nineteen", "Nineteen", OHANZE, "Ash-Walker's", 36, 38,
      "There were nineteen of us at this stand. I was a runner, and I'd gone to Taurajo with a message, and it wasn't an important one. When I came back it was all smoke. I've been told that it was the ogres, and I've been told that it was the humans from the road. I don't know that it matters to the grass. I say their names in the evening, and I've got as far as eighteen. I can't get to the end. "
      "The drowned ones walk through here at night. They go right across where the children slept. Would you stop them? I've no right to ask. But I can't do the names with that going on.",
      [kill("Drowned Levy", 7, zone=R)],
      "They don't mean any harm by it. They're only going home from work.",
      "It's quiet now. Thank you.\n\nI'll tell you why it's eighteen. The last one's Tamsu, and she was nine, and she'd asked me to bring her back a sweet. I've got it here. I've had it for three years. I think that if I say her name, then I'll have to put it down.",
      R, nxt="dwm_who_burned_blackhoof"),
    Q("dwm_who_burned_blackhoof", "Who Burned Blackhoof", OHANZE, "Truth-Bearer's", 36, 39,
      "I found this in the ashes. It's a badge, off a uniform, and it's been under the post where the gate was. I've carried it about, and I've thought about what I'd do. There's a sergeant still at the end of that road, with five men. He's never moved. I've watched him from the reeds with a bow, more than once. He puts a kettle on at four. "
      "I don't want to shoot a man who puts a kettle on. Will you take it to him, and ask him? Say it's from Blackhoof. You'll be able to tell by his face.",
      [deliver("dwmq_badge", "Take the burned badge to Sergeant Wyll Amberton, at the Last Watch")],
      "If he lies, then come back and tell me that he lied. I'd still sooner know.",
      "Where did you get that?\n\nThat's Captain Vance's. We'd orders to clear the road, and we'd got to the gate, and there were kids. I said no. Nine of us said no. He went in with the rest, and I stood there on the causeway and I listened to it. I've told myself that I'm here because of the order. Tell him that it was us. Tell him that I'm not going anywhere, and he knows where I am.",
      R, turn_in_npc_id=WYLL, nxt="dwm_a_kettle_at_four", grant_items=carry("dwmq_badge", "Burned Badge", "There's an anchor on it, and half of a name.")),
    Q("dwm_a_kettle_at_four", "A Kettle at Four", WYLL, "Two-Cups'", 36, 39,
      "I've written it all down. It's got the names, and it's got what each of us did, and what I didn't. If he wants to take it to his chiefs then he should. I'll sign whatever they like. And there's this. It was in the captain's kit, and I took it off him, after. It's a doll, it's made of corn. I couldn't throw it away, and I couldn't look at it. "
      "Would you take them both to him? You needn't tell him that I'm sorry. I don't see what he'd do with it.",
      [deliver("dwmq_statement", "Take Wyll's statement and the corn doll to Far-Walker Ohanze, at Blackhoof Stand")],
      "I put the kettle on at four. I'd like him to know that there's a second cup.",
      "This is hers. It belonged to Tamsu.\n\nThere, I've said it, and that makes nineteen.\n\nI'm going to walk down there this evening. I've left the bow by the fire. I don't know what I'll say to him, and I don't know if I'll drink it. But I'd like to hear him say the captain's name out loud, and I'd like to say hers.",
      R, turn_in_npc_id=OHANZE, grant_items=carry("dwmq_statement", "Four Pages and a Corn Doll", "He's written it very small. The doll's got one arm, and a red thread for a mouth.")),
    # ================================================================ the last watch
    Q("dwm_relieved_on_the_tuesday", "Relieved on the Tuesday", "item:dwmq_order", "Late-Relief", 37, 39,
      "It's an order in a sealed tin, off a drowned soldier. It's for the watch at the end of the road. It says that they're relieved, as of the Tuesday, and that they're to come home, and there'll be a hot dinner. It's three years old. He must've been bringing it up the causeway on the morning that it happened. "
      "There's a sergeant at the end of the road who's still waiting for it.",
      [deliver("dwmq_order", "Take the order in the tin to Sergeant Wyll Amberton, at the Last Watch")],
      "It's got his name on it, and it's been spelled right.",
      "'You are relieved.' It's from the old man himself.\n\nIt was on its way! D'you know, I thought that they'd forgotten us. That's what I couldn't get past. Eight thousand people, and I was lying there at night feeling sorry for myself, because nobody'd sent a runner. He got to within half a mile. What was his name? I'd like to put it on something.",
      R, turn_in_npc_id=WYLL),
    Q("dwm_the_end_of_the_road", "The End of the Road", WYLL, "Rearguard's", 37, 39,
      "They come up the causeway every night. It's the garrison, and it's what's left of them. They were on the road when it went, and it took the city, and the sea came over the walls of the road and it took them. They're trying to get back to barracks. There's no barracks. But I can't let them past, there's families down there, on boats. "
      "There's six of us, and I've got a lad who's crying in the tower because one of them's his dad. Stand with me tonight. I only need the one night where it isn't so close.",
      [stand("dwm_hold_the_end", "Stand with Sergeant Amberton at the end of the road, and hold it")],
      "Aim for the legs. It's kinder, and they stop sooner.",
      "He saluted me. Did you see that? Hobb never saluted anybody.\n\nI think that's it. I think that he only wanted somebody to tell him that he could stop. I'm going to do it properly, tomorrow night. I'm going to stand up on the parapet, and I'll give the whole lot of them the order to fall out.",
      R),
    Q("dwm_a_copper_and_a_goat", "And One for the Goat", SCOUT, "Farstep's", 36, 38,
      "I'm mapping it for the Warchief's council. It's a good road, and if we ever want to come this way then we'll be glad of it. But there's an ogre under the First Arch, The Toll Collector, he calls himself, and he isn't one of Brackenwall's. They've sent him three letters. He wants a copper to go over, and he wants a copper for the goat. I haven't got a goat! I said so, and he said that it'd be two coppers, then, for lying. "
      "I've been over that bridge six times, and I'm a silver down. It's not the money. I'd just like him to stop smiling.",
      [kill("The Toll Collector", 1, zone=R)],
      "If he asks you about a goat, don't answer him. It goes on for ages.",
      "Is he gone? And what's that?\n\nHe had a goat. He had it the whole time. It was his goat! He's been charging everybody for his own goat. Well, it can come with me. I've paid for most of it.",
      R),
    # ================================================================ where Theramore was
    Q("dwm_eight_corners", "Eight Corners", TOBIN, "Assistant's", 39, 41,
      "You'll have to look at it. Everybody does, and it's better to get it over with. I'd start at the west side, where the road comes in, because there's a rail. Then you go up to the north point, and you'll see how deep it is. Then right round to the east. I used to walk it every morning, on the walls, when there were walls. It's a mile and a quarter. I'd count the towers. "
      "Go on round it, and then come back and have a drink. You don't have to say anything clever. Nobody's thought of anything yet.",
      [steps([(74, 102, "The road gets to the edge, and it stops. There's a rail across it, made out of oars, and somebody's tied a lot of ribbons on."), (128, 58, "You lean out, and you look down. It's as smooth as a glass. A long way down you can see lines on the floor, in squares, like the ground plan of a very big house."), (182, 106, "There's a post here with a man's hat on it. It's in the sun all afternoon, and it's faded, and nobody's moved it.")],
             "Look over the edge at the end of the road, then the north point, then the east side", M, wrong="You've come at it from the wrong side, and you've lost count of the corners. You'd better start from the end of the road.")],
      "Mind the edge. There's no wind, but you'll feel as if there is.",
      "That's Pettibone's hat. He'd hung it up to scratch his head, and then he went in to get his sandwiches.\n\nWell, now you've seen it. I've got a bottle here that I was saving for my promotion.",
      M, nxt="dwm_the_list"),
    Q("dwm_the_list", "The List", MARGERY, "By-the-Street", 39, 41,
      "I do it by street. People can't always tell you a name, but they can say, 'There was a man on Chandler's Row who whistled.' And then somebody else says, 'That's Amos Till,' and there he is, and I write him down. But there's a gang on the Dreadmurk, and they've been pulling things out of the wrecks, and they're selling them. They've got doorknobs. They've got the numbers off the doors! "
      "I could do half of Harbor Street with those. Get me five, and I'll know whose they were by the wear on them.",
      [fetch("dwmq_doorknob", 5)],
      "They're not worth anything. You could try telling them that, but I did.",
      "Forty-one, Harbor Street. That's the Fennimores. She did it with vinegar, every Saturday, you can still see the shine.\n\nThere's a family in that. There's four of them, and a lodger. I'd only got the lodger.",
      M, nxt="dwm_three_and_a_stop"),
    Q("dwm_salvage_rights", "Salvage Rights", IVES, "Chandler's", 40, 42,
      "I'm a trading man, and I've sold some things in my time. But there's a line. There's a fellow on the Dreadmurk who came to me last week with a sack, and he tipped it out on my counter, and it was shoes. He wanted a silver a pair. He said that it was good stock, there'd hardly been anybody in them. I told him to get off my boat, and he laughed at me. "
      "I'm not a fighter. I'm sixty, and I've got a hip. But I'd pay a good deal to have it explained to him.",
      [stand("dwm_salvage_rights", "Go to the wrecks on the Dreadmurk, and have a word with the man with the sack")],
      "He'll say that it's nobody's. That's what he says to everybody.",
      "Give it here. I'll take it over to Margery, and she'll put it out on the long bench, and people can come and see.\n\nYou'd be surprised who comes. There's a big man off the *Petrel*, and he comes every week. He doesn't want anything. He just picks up a spoon, and he looks at it, and he puts it back.".replace("*Petrel*", "Petrel"),
      M),
    Q("dwm_is_it_this_street", "Is It This Street", FAYE, "Bellringer's", 40, 42,
      "You'll have seen the neighbors, on the Rim. That's what we call them. They're grey, and they walk up and down, and they stop where a door would be. I don't think that they were in the city. I think that they were on the way home to it. They were coming up from the fields, or they'd stopped to talk, and it went, and there was nothing to come home to. So they can't. They ask you if it's this street. It's awful, because it was. "
      "I ring the bell for them, but it only makes them look up. Would you see to a few of them? And if they've got a key on them, then bring it to me. I've had an idea about the keys.",
      [kill("Somebody's Neighbor", 6, zone=M), fetch("dwmq_key", 3)],
      "Say good evening to them first. It doesn't cost you anything.",
      "They're ever so cold.\n\nI'm going to hang them on the rope, just under the clapper. Then when I ring it, they'll all go as well. You know the noise that keys make when somebody's come in, and they drop them in the dish? That's what I want it to sound like.",
      M),
    Q("dwm_a_tray_in_the_oven", "A Tray in the Oven", JONAH, "Crumb's", 39, 41,
      "I've got the flour. That's the stupid thing. I've still got the sack that I went out for. I've got my front door, and I've got my window, and I've got half of a counter. I could bake. People keep on saying that I should. But there's crabs in the yard, great big ones, and they've had every egg off the gulls, and you can't make a bun without an egg. "
      "I expect that you think it's an excuse. It might be. Clear the crabs off, and then I shan't have one, shall I?",
      [kill("Gull-Eater Crab", 7, zone=M)],
      "They won't touch the flour. I used to wish that they would.",
      "So there's eggs.\n\nI don't know if I remember how. I'm lying, I do, my hands have been doing it on the blanket. I'll do plain ones. I might do a few with cheese in, at the back of the tray, and if nobody says anything then I'll do some more tomorrow.",
      M),
    Q("dwm_the_flats", "The Flats", JEM, "Cockler's", 40, 42,
      "It's the hydra that's ruined me. They come in off the deep water. The city'd be going all night, see, there'd be carts, and hammering, and the drunk ones singing, and they never liked it. Now it's as quiet as you please, and there's five of them on my best cockle bed. They've got three heads each. You keep your eye on two of them, and you think you're doing well. "
      "I've had these flats from my father. I'd like them back, and I'd like a bit of noise while you're at it.",
      [kill("Tidefury Hydra", 6, zone=M)],
      "It's always the middle one that gets you.",
      "I heard that from here! I heard you shouting. That was a treat.\n\nD'you know what I miss? There was a woman on Tanner Street who used to throw her slops out of the window at five in the morning, and she'd yell 'Heads!' I used to hate it. I could hear it right out here on the flats.",
      M),
    Q("dwm_the_bar", "Hard Over", BARNABY, "Lightkeeper's", 40, 42,
      "There's a pilot out there, off the flats, and I know him. He's Dan Orrin. He'd row out to the big ships, and he'd bring them in over the bar, and he never lost a plank. He was out on it when the city went. He's drowned, he must've been out there for days, looking for the harbor mouth. And he's still doing it. He's calling ships in. We had a boat last month, and she heard him, and she turned hard over, right where he said. "
      "It was right, too. It would've been right, if there'd been a harbor. Stop him for me. He'd be sick about it, if he knew.",
      [kill("The Pilot, Bringing Her In", 1, zone=M)],
      "You'll hear him before you see him. He's got a lovely voice.",
      "He gave me my first job. I held the lamp.\n\nI'll ring down to the boats tonight, and tell them that it's the light that they want to go by now, and nothing else. That's me, then. I always thought that it was him who did the hard part.",
      M),
    Q("dwm_forty_feet_down", "Forty Feet Down", SAM, "Breath-Holder's", 39, 41,
      "I dive for a living, or I did. I did the hulls. So I went down the outside of it, on a rope, on the sea side, and it's just rock, and then forty feet down there's a pipe. It's a drain. It's still got water running out of it! It was warm. You tell me how you get warm water, out of a city that's not there. I'd go back down, but it's got eels in the mouth of it now, and they're not small ones, and they're not shy. "
      "Knock the eels off it for me, and the makrura as well, the big clicking things. I want to get my ear on that pipe.",
      [kill("Rim Eel", 6, zone=M), kill("Rimwater Makrura", 5, zone=M)],
      "If your leg goes numb then that's the eel, and if it goes missing then that's the other one.",
      "I've been down. I got my ear on it, and I counted to ninety.\n\nSomebody's doing the washing up. I know what I heard. There was a plate, and then there was another plate, and there was somebody singing, and they'd got the words wrong. Don't tell Margery. Don't tell anybody, not until you've seen Griff.",
      M),
    Q("dwm_three_and_a_stop", "Three, and a Stop", GRIFF, "Stair-Cutter's", 41, 42,
      "Ye think I'm daft, but put your hand on that rock. It's three, and then it stops, and then it's three. Rock doesn't do that. I built half of those cellars. They went right under the whole place, wine and cheese and coal, and they were all joined up. And whatever it was that took the city, it cut off at the ground. I've measured it. It took the houses, and it left the floors. "
      "I've got the stair down to where the first door is. I got it open about an inch, and somebody put a broom handle through at me, and shouted, 'Not on the rota!' There's folk in there, and they've got a militia, and they're not right. There's old Cooper Hask, and he's rolling barrels at anybody who knocks. You'll have to go through him.",
      [boss("Cooper Hask, Who Drinks With His Work", C1), kill("Cellar Militia", 5, zone=C1)],
      "You'll want to go canny. They've been in the dark for three years.",
      "There were beds? There was washing?\n\nAnd how many of them are there? No, don't tell me, I've got to sit down. I've been up here for three years, cutting a stair to a hole, and I told everybody that I was doing it for the exercise.",
      M, elite=True, requires_quests=["dwm_the_list"], nxt="dwm_whats_the_motion"),
    Q("dwm_whats_the_motion", "What's the Motion", GRIFF, "Minute-Taker's", 41, 42,
      "They've got a parliament down there. Did you see all of those benches? There's a woman with a chain on, and she's got the floor, and she's had it since the second week. She won't let any of them up the stair. And I looked, there's no lock on that door. There never was! There's a book by her chair. It's the minutes of every meeting that they've ever had. "
      "She'll not give it up, so you'll need to go through Madam Speaker to get it. Then take it to Margery. She can read anything. I want to know why they've never come up.",
      [boss("Madam Speaker, Who Has the Floor", C1), ask("up")],
      "Mind the gavel, she's got a good arm on her.",
      "I've got to put this down for a minute.\n\nThere's a hundred and sixty names in the back of it. They're alive, or they were last month. I've got every one of them on my list. I've got Amos Till. He's on the committee for candles.",
      M, turn_in_npc_id=MARGERY, elite=True, nxt="dwm_the_wrong_side"),
    Q("dwm_the_wrong_side", "The Wrong Side of the Door", MARGERY, "Turnkey's", 42, 43,
      "It says in the minutes that they've lost the Lock-Up, down underneath. It was full, that morning, and the turnkey was Abel Rusk. I knew Abel. He was as soft as butter, he used to take them a cake at midwinter. It says, 'Prisoner Eleven has the keys, and the turnkey's no longer been heard.' And they've just gone on to the next item! "
      "There's a trapdoor in the north-west of the cellars. Prisoner Eleven's the one who's running it. And Abel had a dog, a great soft thing. He only ever called him Good Dog, and you'd better be careful. I don't think that he'll be soft now. See if you can find out what happened to Abel.",
      [boss("Good Dog", C2), boss("Prisoner Eleven", C2)],
      "He'd have shared his dinner with them. That's what I keep on thinking.",
      "That's his writing. 'On the ninth day I gave the last of my bread to Eleven, as he's a big lad. Today Eleven says that it isn't right that I've got the keys and they haven't, and I can see his point. I've told him that he can have them, if he'll let me out to look for some food.'\n\nThat's all there is. He'd opened the door himself.",
      M, elite=True, nxt="dwm_signing_them_in"),
    Q("dwm_signing_them_in", "Signing Them In", TOBIN, "Port-Authority", 43, 44,
      "The Harbormaster's down there, isn't he? There's a dock under the city, right down at the bottom, and he had his office in it, because he said that it was quieter. He was waiting for the Anne Marie. She was due in on the Monday, and she was late, and he wouldn't go up until she'd docked. There's a light on, Griff's seen it through the grating, and there's somebody sitting there and writing. "
      "I'm in his hat. I've been doing his job, and I've been doing it badly, and I've been waiting for him to walk in and tell me so. Go down through the Water Gate. There's something in the dock, and we only know it as What Came Up the Chain, and you'll need to get by it. If he's what I think he is, then he ought to be let off.",
      [boss("What Came Up the Chain", C3), boss("The Harbormaster, Still Signing Them In", C3)],
      "He takes his tea black. I don't know why I'm telling you that.",
      "This is the book. It's every night, for three years. 'Nothing came in tonight, and I've lit the lamp.' It's the same on every page. And there's a bit here at the back.\n\n'If Wray's still up there, he'll have had to take over. He's a worrier, but he's got a good eye, and he's never late. I ought to have told him so.'\n\nCould you give me a minute? I'm going to go and stand over there.",
      M, elite=True, nxt="dwm_the_other_list"),
    Q("dwm_the_other_list", "The Other List", MARGERY, "Not-Yet-Crossed", 43, 44,
      "So now I've got two lists. There's the long one, and I know that by heart. And there's this one, out of the minutes, and there's a hundred and sixty people on it. They've got wives up here. They've got mothers! There's a boy who sits by the rail every day, and his dad's on the candle committee. I've got to tell them, and I don't know how you do it. "
      "Rosalie and Faye both think they know, and they don't agree. Go and hear them out. I'll do whichever one you think's right. I can't pick, my hands won't stop.",
      [deliver("dwmq_other_list", "Take the other list to Lamplighter Rosalie Fenn, at Evenwatch")],
      "It's got to be tonight. I couldn't look at that boy again and not say.",
      "A hundred and sixty? Under our feet?\n\nI've been putting the light up so they could find their way back. They were never lost. They were just downstairs.\n\nSit down, and I'll tell you what I think, and then Faye'll tell you what she thinks. She's wrong, but she's a good girl.",
      M, turn_in_npc_id=ROSALIE, grant_items=carry("dwmq_other_list", "The Other List", "It's a hundred and sixty names, in Margery's best writing. She's pressed so hard that it's gone through.")),
    Q("dwm_one_at_a_time", "One at a Time", ROSALIE, "Lamplit", 43, 44,
      "You go round to each boat. You knock on the side, and you sit down, and you say it quietly to whoever it is, and then you wait with them. It'll take us all night, and it'll take us tomorrow as well. But some of them aren't going to have anybody on that list. If you ring a bell, and you shout it out, then there's going to be a hundred people cheering, and there'll be somebody sat there who's got to hear it. "
      "I don't want anybody finding out like that. If you think the same, then take the list back to Margery, and tell her that we'll start with the boy.",
      [deliver("dwmq_list_quiet", "Take the list back to Margery Holt, and tell her that it's to be one boat at a time")],
      "I'll bring the lamp. It's hard to tell a person something in the dark.",
      "One at a time, then. I'll put my shawl on.\n\nWe told the boy first. He didn't say anything. He got up, and he went to the rail, and he started to take the ribbons off it. He said, 'He won't need those now, will he?' And then he asked if his dad would know him, because he's grown.",
      M, turn_in_npc_id=MARGERY, requires_quests=["dwm_the_other_list"], excludes_quests=["dwm_ring_it"], grant_items=carry("dwmq_list_quiet", "The List, With a Lamp Mark by Each", "She's put a very small lamp next to each one that they've got to visit.")),
    Q("dwm_ring_it", "Ring It", FAYE, "Bell-Rung", 43, 44,
      "I know what Rosalie says, and she's kind, and it's how you'd do it for a death. But this isn't one! We've done nothing up here for three years except be careful of each other. I ring that bell for fog. I ring it for supper. I'm twenty-six, and I've never rung it because something good had happened. I say you get everybody up on the big raft, and you ring it till your arms drop off, and Margery reads out every name. "
      "And if there's somebody who hasn't got one, then they've got all of us stood next to them, and they're not sat on their own in a boat. If you're with me, then take the list back to her and tell her to bring her loud voice.",
      [deliver("dwmq_list_loud", "Take the list back to Margery Holt, and tell her that Faye's going to ring the bell")],
      "She's got one. She used to sell fish.",
      "On the big raft. In front of everybody. Oh, my goodness.\n\nI read them all. I did the first ten and I couldn't see, so Jonah held the lamp, and then he couldn't see. And d'you know who shouted the loudest? It was old Pettibone's wife, and he isn't on it. She'd got hold of that boy, and she was jumping up and down.",
      M, turn_in_npc_id=MARGERY, requires_quests=["dwm_the_other_list"], excludes_quests=["dwm_one_at_a_time"], grant_items=carry("dwmq_list_loud", "The List, Folded for Shouting", "It's got 'LOUD' written across the top, and it's been underlined.")),
    Q("dwm_bruised_oranges", "Bruised Oranges", TOBIN, "Homeward", 43, 44,
      "Before I forget. You came here for Jory Swan, didn't you? He wanted to know about a girl who sold oranges on the quay. I asked about. Her name's Philippa Marsh, and she's on the candle committee, and she's cross with everybody, and she's fine. I told her who was asking. She said, 'Is he the one who sang?' And then she went away, and she came back with this. "
      "It's an orange. I don't know where she got it. They've not had any fruit down there for three years, so I think it's probably best that nobody eats it.",
      [deliver("dwmq_orange", "Take the orange to Old Jory Swan, in Menethil Harbor")],
      "Don't let him forget that he still owes us eleven silver.",
      "Would you look at the bruise on that!\n\nIt's as hard as a rock, and it's bruised, look, on the one side. She's gone and picked out a bad one. Thirty years, and she remembered to give me a bad one!\n\nI'm going to put it on the shelf over the bar. If anybody asks, then it's an orange, and it's none of their business. How do you get on a horse?",
      M, turn_in_npc_id=JORY, requires_quests=["dwm_signing_them_in"], grant_items=carry("dwmq_orange", "A Very Old Orange", "It doesn't weigh anything, and it rattles. There's a thumbprint in the bruise.")),
    Q("dwm_exact_to_the_inch", "Exact to the Inch", EDDA, "Surveyor's", 40, 42,
      "It's got eight points, and every one's the same as the next. I've had a chain on it. Nature doesn't do that, and neither did the men who built the walls, because the south-east tower was always out by a foot. The hole's more accurate than the city was! It's as if somebody had drawn it from memory, and they'd remembered it a little bit better than it really was. It keeps me up at night. "
      "I want iron in the ground at the points, so that I can see if it's moving. I've no nails left. If you could find me some ore, and clear the makrura off my pegs, then I could sleep.",
      [gather("ore_iron", 6), kill("Rimwater Makrura", 6, zone=M)],
      "They pull the pegs out. I think that they think it's food.",
      "They're all in, and I've been round them twice.\n\nIt isn't moving. It's not getting bigger, and it's not getting smaller. I ought to be pleased. I think that I'd hoped it was a tiny bit smaller. You'd know then that it was going to get better by itself.",
      M),
    Q("dwm_nine_hammocks", "Nine Hammocks", BRAY, "Harbor-Street", 39, 41,
      "I'd nineteen rooms, and every one of them had a bell-pull and a jug. I used to grumble about the stairs. Now I've got nine hammocks and forty-odd people, and they take it in turns. It'd be all right if they could get some sleep. But there's a thing in the water that comes round at night, and it sings under the boards. We call it Widow Current. It's a woman, or it used to be. It takes hold of your ankle, very gently, and it says that it's lonely. "
      "I've lost two regulars. She's out on the Rim, when it's light. I'd call it a kindness, but I'm not feeling kind.",
      [kill("Widow Current", 1, zone=M)],
      "If she asks you to come in, the water's cold, and you've just eaten.",
      "So that's why it's so quiet. I thought I'd gone deaf.\n\nThey all slept. I went round with the lamp, and I looked at them. There were nine across and three deep, and somebody's foot in somebody's face. I had a full house. I'd forgotten what that sounds like. It's like the sea, only friendlier.",
      M),
    # ================================================================ the Wyrmbog
    Q("dwm_only_landing", "It Was Only Landing", GRAMPS, "Old-Hold", 41, 43,
      "Three hundred at one table! Brackenwall's got a nice little table. This was the hold. It was all stone up to here, and the gate took ten of us to shut. It came in the night, and we heard the wind first. There was one foot, and it went from there to there. We'd got spears. We ran out with our spears, and it had already gone by. It hadn't come to fight us. It never even knew that there was anybody here. "
      "There's a few stragglers left, and they've gone strange. They just hit things. They're my grandsons, some of them. Knock them down for me, and maybe they'll stay down, and I'll talk to them.",
      [kill("Stonemaul Straggler", 8, zone=W)],
      "You'll need to hit them hard. They get that from me.",
      "They're sitting down. That's a start. One of them asked where his mum was.\n\nIt's a terrible thing, to be beaten. We've been beaten before, we'd have got over it. It's being trodden on that they can't get over. I keep telling them that it wasn't personal, and it doesn't help.",
      W, nxt="dwm_a_place_at_the_table"),
    Q("dwm_a_place_at_the_table", "A Place at the Table", GRAMPS, "Three-Hundredth", 41, 43,
      "I've heard about Morok. They say he's got a book, and he's gone soft in the head. I knew his father, and he'd have eaten the book. But my lads won't get up again for me. They need a wall round them, and somebody to shout at them, and a dinner. I've been thinking about it, and I've got it down to two words. I'm not going to say them. "
      "You take him this. It's the head off the old gate. He'll know what it is. It means that Stonemaul's asking.",
      [deliver("dwmq_gatehead", "Take the stone head from Stonemaul's gate to Chief Morok, in Brackenwall Village")],
      "If he laughs, then you come back and you tell me, and I'll find a spear.",
      "That's Stonemaul's gate.\n\nMorok's father went to that gate on his knees once. They let him stand there for two days, in the rain, and then they said no. Morok was there. He was nine.\n\nYou tell the old one that there's no need to ask. Tell him that we've put out a chair, and it's a big one, and it's next to Morok's. And tell him to wipe his feet, because Tolla will have him, she doesn't care who he is.",
      B, turn_in_npc_id=CHIEF, grant_items=carry("dwmq_gatehead", "Head Off a Stone Gate", "It's an ogre's face, and it's worn smooth. It's the size of a pumpkin, and it's still got some gate on it.")),
    Q("dwm_four_seconds", "Four Seconds", VIZZIK, "Egg-Broker's", 41, 43,
      "They pay eleven gold each for these in Gadgetzan! You do them soft, with a bit of toast. The only trouble is that they're still using them. There's a clutch on the Emberfoot, just lying out there, and nobody's with it. I've watched it all morning. I've got a basket, and I've got a glove. I had two gloves. What I haven't got is somebody to stand there while I run. "
      "There's nothing to it. You pick one up, and you count to four, and if it ticks then you throw it.",
      [stand("dwm_wake_the_nest", "Go to the eggs on the Emberfoot, and pick one up")],
      "I'll be right behind you! I'll be quite a long way behind you.",
      "You brought one back? With the top on?\n\nIt's tapping, and it's looking at me! It's got its little nose through, and it's looking right at me, and it's sneezed on my glove.\n\nI can't eat that. Oh, this is going to be terrible for business. What do they eat? Do they eat toast?",
      W, nxt="dwm_what_do_they_eat"),
    Q("dwm_what_do_they_eat", "What Do They Eat", VIZZIK, "New-Father's", 41, 43,
      "He doesn't eat toast. He's called Percival. I tried him on fish, and I tried him on a boot, and he had the end off my tent pole. He's crying, and when he cries it sets fire to things. I haven't slept since he came! I had a good life. I had a basket. There's raptors down in the Ashfen, and I'm told that there's nothing like it for putting weight on a baby. "
      "Get me some, will you? And watch out for the other whelps. They're nippy, and I can't look at them now, it upsets me.",
      [kill("Ashfen Raptor", 7, zone=W), kill("Cinderfen Whelp", 5, zone=W)],
      "If he's crying, then he likes it if you hum.",
      "Look at him go! He's got it all down his front.\n\nI wrote to the man in Gadgetzan. I told him that the egg business was closed. He wrote back and he said that he'd double it, and I read it out to Percival, and he burned it. So I think that's settled. I'm going to need a bigger tent.",
      W),
    Q("dwm_off_my_eggs", "Off My Eggs", GRAMPS, "Nest-Breaker's", 42, 44,
      "There's a big one down in the Emberden, and my lads call her The Broody One. She's not the one who did this. She's about a tenth of it. But she's young, and she's got a nest, and she's got sixty eggs in it, and some of them are hatchlings already. I've been a chief, and I can count. That's sixty, and in five years they'll all be out here on this bog looking for somewhere to sit. I saw what one foot did. "
      "I don't like it. She's only doing what anybody'd do. But I've got forty lads, and I'd like them to be old.",
      [boss("The Broody One", EM), kill("Emberden Hatchling", 6, zone=EM)],
      "Go in low. They always look up, it's what they'd do.",
      "It's done, then.\n\nI had a speech ready, and it was about victory. I don't think that I'll do it. You sit down, and I'll get you something hot. That's what she did in there, isn't it? She kept them warm.",
      W),
    Q("dwm_eleven_years", "Eleven Years", YSOLDE, "Door-Watcher's", 42, 44,
      "I took the job for a month. My father had it before me, and he said, 'You watch the door, and if it opens, then you run.' That's all that there's ever been to it. It's always been shut. But there's drakonids come here now, in armor, and they stand in front of it with their heads down. They're saying something to it. "
      "I'm not brave. I write it in a book. I've got eleven years of a book that says 'Shut'. Will you get rid of them, please, before it answers?",
      [kill("Rake-Born Drakonid", 8, zone=W)],
      "Don't lean on it. I know that you wouldn't. Everybody says that they wouldn't.",
      "I can't hear them any more. I didn't know how loud it was until it stopped.\n\nI put my hand on the door, just now. I've never done it before. I only wanted to know if it was cold.\n\nIt's as warm as you are. I'm going to write that down, and then I'm going to move my chair back a bit.",
      W, nxt="dwm_dont_knock"),
    Q("dwm_dont_knock", "Don't Knock", YSOLDE, "Unopened", 42, 44,
      "I want somebody else to know. If I'm the only one, then it's just a woman on a chair with a book. I've made a copy, it's got all eleven years in it, and it's got the last page in red. I thought about who'd take it seriously. The humans would hold a meeting. That tauren at Brackenwall was sent by the Warchief's council, wasn't he? He's got a kind face, and he writes letters. "
      "Ask him to send it to somebody who's got an army. Tell him that it isn't urgent. Tell him that I don't know that it isn't urgent.",
      [deliver("dwmq_door_book", "Take Ysolde's book to Envoy Talohn Greywater, in Brackenwall Village")],
      "It's still shut. I looked, just now, while you were reading.",
      "It's a book of a door being shut. It's four thousand and seventeen lines, and it's the most frightening thing that I ever read.\n\nI came here for forty clubs. I'm going to write to the council and tell them that we've got them, and that they can use a napkin. And then I'm going to tell them what they'd better be for.",
      B, turn_in_npc_id=ENVOY, grant_items=carry("dwmq_door_book", "Eleven Years of a Door", "Every line says 'Shut'. The last one says 'Shut. Warm.'")),
    Q("dwm_under_the_peat", "Under the Peat", GRAMPS, "Bog-Cutter's", 42, 44,
      "We used to cut peat on the Ashfen. It burns lovely. But my grandfather told me to stop when you got to the black stuff, because there's something in it. He said that it'd been a man, or a tree, or both, and it'd been put there. Well, it's all been turned over now, hasn't it? It's been ploughed. And The Thing Under the Peat's got up. "
      "It's down among the raptors, with a few of those burnt bog lords to keep it company. It walks like it's forgotten what knees are for. Put it back, and tread the ground down after.",
      [kill("The Thing Under the Peat", 1, zone=W), kill("Burnt Bog Lord", 4, zone=W)],
      "If it holds out its hand, don't shake it.",
      "Did you tread it down? I'd go back and tread on it some more.\n\nMy grandfather said that they put it there because it kept asking them questions. He wouldn't tell me what. He said, 'It asks you what you did with your day.' And he went white. I've always tried to have an answer ready, just in case.",
      W),
    Q("dwm_smoke_in_your_eyes", "Smoke in Your Eyes", VIZZIK, "Singed", 41, 43,
      "It isn't the dragons that'll kill you out here, it's the floor. It's on fire! It's all peat, and it's been burning since that thing scraped it, and it goes along underneath where you can't see. Then the peat-fires get lonely, and they come up to see who's there. They've had my good chair. They've had my other partner's hat, and he was in it at the time. "
      "Percival thinks that they're his friends. He runs right up to them. Put some of them out, before he learns something that I can't unteach him.",
      [kill("Peat-Fire", 8, zone=W)],
      "Hit it, and then don't stop hitting the bit where it was.",
      "I can see my feet!\n\nHe cried, though. He went and sat by the wet patch. So I sat down next to him, and I told him about my uncle, who was also mostly smoke. I think that it helped. I don't know when I turned into this.",
      W),
    Q("dwm_a_red_feather", "A Red Feather", GURDA, "Quill-Cut", 41, 43,
      "Gurda needs a pen. She's been using a stick, and it's a very good stick, but it's only got the one word in it. Thunk says that there's raptors in the burnt bog, and they've got red feathers, as long as your arm, with a curl at the end. You'd get a whole line out of one of those. You might get a rhyme! "
      "She'd like four. That's one to write with, and one for when she breaks it, and one for Dunt, because he cries when he sees a nice pen. The last one's for her hat.",
      [fetch("dwmq_feather", 4)],
      "She hasn't got a hat. She's going to get one, to go with it.",
      "Oh, look at the curl on that.\n\nShe's got it. She's got the third line. It was in the feather the whole time! It goes, 'Wet, and ours, and mind the step.' It's a joke, and it's true, and it's about the step.",
      B, requires_quests=["dwm_second_line"]),
]


def also(qid, objs, words):
    """The other half of a quest that somebody's already written: something to kill or pick on the way."""
    q = next(q for q in QUESTS if q["quest_id"] == qid)
    q["description"] += " " + words
    q["objectives"] = q["objectives"] + objs
