"""Home roads: Durotar, the Echo Isles, Tirisfal, Silverpine and the three Barrens, a second time over, for somebody who's been through before. The tenth
batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. Everybody starts here, so these are the places that you pass through most. They're about the people who never leave: the ferryman, the
scarecrow man, the one who counts the carts. There's more to do with your hands in this lot than there is to say.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "hm_", "climb_home_roads", "HOME ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": lv + 4, "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def fight(fid, label):
    return {"type": "fight", "target": PRE + fid, "count": 1, "label": label}


def fetch(item, count):
    return {"type": "fetch", "target": PRE + item, "count": count}


def boss(name, zone):
    return {"type": "kill_boss", "target": name, "count": 1, "zone": zone}


LETTERS, NPCS = [], []

ITEMS = {
    "road_nail": ("Caltrop", "Four points on it, and one of them's always up.", ["Razormane Scout", "Razormane Battleguard"]),
    "thunder_scale": ("Scale That Still Sparks", "It makes your teeth itch.", ["Thunder Lizard", "Crackling Thunderhide"]),
    "net_float": ("Painted Net Float", "It's got a little blue eye on it, so that it can see its way home.", ["Coastal Murloc", "Murloc Netcaster"]),
    "coconut": ("Green Coconut", "Something's been trying to open it for a long time.", ["Isle Coconut Crab", "Sand Burrower"]),
    "ship_brass": ("Brass Fitting", "There's a maker's name on it, from Kul Tiras.", ["Wreck Scavenger", "Drowned Crewman"]),
    "straw_hand": ("Straw Hand", "It's holding on to your sleeve.", ["Dead Field Harrower", "Risen Farmhand"]),
    "seed_corn": ("Handful of Good Seed", "It's dry, it's gold, and nothing's wrong with it at all.", ["Blighted Grain Thresher", "Solliden Farmhand"]),
    "clean_moss": ("Grave Moss, Curled Up", "It pulls away from the light and tries to get behind your thumb.", ["Grave Moss Creeper", "Risen Husk"]),
    "toll_coin": ("Hargak's Toll Penny", "It's been stamped with a very small H.", ["Road Bandit", "Bandit Cutthroat"]),
    "clean_oil": ("Flask of Clean Oil", "It doesn't smell of anything. That's how you know.", ["Venture Co. Oil Driller", "Pumpjack Guard"]),
    "old_tusk": ("Tusk of a Very Old Kodo", "There's a village scratched on it, with a fence and a well.", ["Aged Kodo", "Giantbone Hyena"]),
    "fuse_tin": ("Tin of Modan Fuses", "It says STAND WELL BACK, and somebody's crossed out WELL.", ["Dwarf Explosives Expert", "Dwarf Engineer"]),
}

QUESTS = [
    # ------------------------------------------------------------------------------------------------ Durotar and the isles
    q("nephew", "Nervous Doesn't Cover It", "durotar_vot_road_traveler", "durotar", 6, 1,
      "I'm heading down to the Valley to see my nephew off. It's his first trial. I said that to you once before, didn't I? It was my sister's eldest, that time. There's always one of them who's just about to start.\n\n"
      "I've made him a cake, and it's got candied boar in it, and the quilboar have been down on the road since sunup, throwing spikes about. They don't want the road. They only like to see a cart go over. I've got two good legs and one bad kodo, and he goes in at noon, and I've never missed one of them yet.",
      [fetch("road_nail", 6), kill("Tamed Razorback", 5, "durotar")],
      "Mind your feet. I trod on one in the year of the floods, and I still know when it's going to rain.",
      "Look at him, he's trying so hard not to look round. Now he's looked round. Go on and wave, you're worth ten of me.\n\nHe did well. He cried a bit, and he hit it anyway. That's the family motto, or it ought to be.", "ridge_ache"),
    q("ridge_ache", "It Comes Up Through the Saddle", "durotar_orgrimmar_gate_guard", "durotar", 8, 1,
      "The gates of Orgrimmar are close, now. Prove yourself worthy, and so on. I say it forty times a day. You can take the rest as read, you've been in and out of there more than I have.\n\n"
      "Here's something that I've not told anybody. It's my wolf. She won't stand on the north side of the road any more, she only shakes. I took my boots off to see what was the matter, and you can feel it, it comes up through your feet, it goes 'tick, tick, tick' like a cooling pan. It's the lizards. There's a storm in that ridge, and they've been soaking it up for a month and not letting it out. "
      "When they do, I'd like to be somewhere else. I can't be, I'm the guard. So bring me their scales, before it goes off by itself.",
      [fetch("thunder_scale", 7), kill("Static Hatchling", 4, "durotar")],
      "Do it with something that's got a wooden handle. I'm being perfectly serious.",
      "Stick them in the bucket, and stand away from the bucket.\n\nShe's lying down on the north side, look. She's got her chin on my foot. I'd forgotten what it's like when nothing's humming.", None, POOL="road"),
    q("grandfathers_net", "Little Blue Eyes", "echo_isles_net_mender", "echo_isles", 10, 1,
      "The nets don't mend themselves, and the sea doesn't care that my hands ache. I'll be saying that on my deathbed.\n\nMy grandfather painted the floats. Every one of them's got an eye on it, a little blue one, so that the net can see the way back to the beach. It's silly, and I paint them too. And something's been cutting them off. They're not eating the fish, they're only taking the floats! "
      "I sat in the reeds, and I saw it. It's the murlocs on the Durotar side. They've got them strung up over their nests, with the eyes all facing in. They've got new spawn, and I think that they don't want them to be frightened of the dark. I'd let them have it, if I wasn't down to my last two nets.",
      [fetch("net_float", 6), kill("Murloc Tidehunter", 5, "durotar")],
      "You could leave them the one. I'll not count that carefully.",
      "I make that one short.\n\nWell, there was a big wind that night. I expect it blew off, and I expect that it blew right into somebody's nest. These things happen at sea.", "the_plan"),
    q("the_plan", "A Boat, a Crew and a Plan", "echo_isles_goblin_salvager", "echo_isles", 12, 1,
      "I said that I needed a boat, a crew and a plan. I've got a boat, and it floats! I've got a crew, he's called Bill, he's asleep. I'm one for three on the plan.\n\n"
      "This is it. There's eleven hundred gold's worth of Kul Tiran brass on that wreck. The first time that I met you, I thought about the gold. Then I went and I lived next to that wreck for four years. I know the names on the bunks. I've been polishing the bell. I don't want to sell it, I want to *sail* it. I'm short of fittings, and the drowned lads have got them in their pockets, and they've got a captain who thinks that he's still in charge. "
      "I've got nothing against him. I'd just like to be asked on board.",
      [fetch("ship_brass", 7), boss("Captain Morrow", "echo_isles")],
      "If he salutes you, then salute him back. It costs nothing, and it's his ship.",
      "That's every last hinge. I've put his hat up over the wheel, where he can see out.\n\nI took her round the point last night, just me and Bill, no lights. She went like a swan. I've turned down nine offers since breakfast, and one of them was from my mother.", None, POOL="isle"),
    q("mask_for_you", "One With No Name on It", "wc_ozji_maskkeeper", "echo_isles", 13, 3,
      "Every mask on dis island has a family an' a name, mon. I keep dem both. I got three hundred an' eleven, an' I can say dem in de dark.\n\nI got one here dat I never told nobody about. It came up on de beach de mornin' after de sky change. It's new wood. It's got no name on it, an' I put it on de wall, an' every time I turn my back it's lookin' at de door. An' den you walk in, all small again, an' it stop. It don' look at de door no more. It look at *you*. "
      "I t'ink dat it's been waitin' for you to come round enough times. But a mask want coconut oil, fresh, or it won' talk to nobody. De crabs been hoardin' dem.",
      [fetch("coconut", 6), kill("Flatfin Stinger", 5, "echo_isles")],
      "Don' look at it when you go out. It's shy, an' it's proud, an' dat's a bad pair.",
      "You hold still, an' I put it up to your face, just for a breath.\n\nIt got nothin' to say. I never had one do dat. It say dat it's *listenin'*. It say you go an' do de rest of it, an' it'll put de name on after.", None, POOL="mask"),
    # ------------------------------------------------------------------------------------------------ Tirisfal and Silverpine
    q("widow_field", "What the Fields Are For", "wt_solliden_farmer", "brill", 6, 1,
      "I still walk out to tend them every morning. I told you that I don't know why. You didn't say anything clever about it, and I was obliged to you.\n\nI know why, now. There was a lad came by, one of the new ones, he'd only been up for a day. He was from a farm. He saw me with the hoe, and he took the other one, and he did the next row. He never spoke. He did it right to the end, and his shoulders came down. And I thought, that's what it's for. It's for *that*. "
      "I've got nine of them now, of a morning. I'd like us to put something in that might come up. There's good seed yet in the old barn, if you can get it off the ones who've forgotten what to do with it.",
      [fetch("seed_corn", 7), kill("Agamand Servant", 5, "western_tirisfal")],
      "If one of them should stop, and look at his hands, then you leave that one be. Send him over to me.",
      "That's a full sack, that is. We'll have it in by Friday.\n\nThere's one of them who used to be a bandmaster. He's got them hoeing in time.", "scarecrows"),
    q("scarecrows", "They Don't Climb the Ladder", "sp_df_farmhand", "silverpine_north", 13, 1,
      "I sleep in the barn. The scarecrows don't climb the ladder. I used to say 'so far', but I've stopped saying it, because one of them did.\n\nI woke up, and it was stood there at the top. It didn't do a thing. It'd got its hat in its hand. It held out its arm to me, and there was no *hand* on it, somebody'd had it off, and it was sort of showing me. Then it went back down again. There were eleven of them out there in the field last night, and none of them have got any hands. "
      "It's the Harrowers. They've been taking them to make themselves longer. I'm frightened to death of the lot of them, but fair's fair. Fetch me the hands, and I'll sew.",
      [fetch("straw_hand", 6), kill("Blighted Crow", 5, "silverpine_north")],
      "I've got some string, and I've got a needle. I've not got any idea which hand goes on who.",
      "I did it by moonlight. They lined up. They were ever so patient, and they held each other's hats.\n\nI've not seen a crow since. And I woke up this morning, and somebody'd put a blanket on me.", None, POOL="field"),
    q("moss_boots", "Off the Path", "sp_rh_acolyte", "silverpine_north", 13, 2,
      "The moss on these stones isn't growing, it's feeding. I told you to keep to the path, and I expect that you didn't, because nobody does.\n\nI've studied it now for four years. I've been feeding it, a bit, on the quiet. What it eats is grief! It gets into a grave that somebody's cried on, and it takes it all in. I thought that that was horrible. Then the Mourner came up from the Sepulcher, the one who can't remember who it's for. They sat down on the moss for an hour, and they got up, and they said, 'I feel a bit better.' "
      "I'd like to put some of it by the gate, in a pot. It'll have to be the clean sort. There's bad moss out there as well, that's been eating other things, and it's got legs.",
      [fetch("clean_moss", 6), kill("Skeletal Groundskeeper", 5, "silverpine_north")],
      "Try to think of something dull while you're carrying it.",
      "I've put it next to the bench. There's been a line.\n\nIt's had a flower! Just a grey one. The Mourner's asked if they can take it home and look after it. They've never wanted to look after a thing before."),
    q("lakes_tally", "The Lake Keeps a Tally", "sp_ferryman", "silverpine_south", 17, 1,
      "The boat goes where the lake lets it. The lake keeps a tally. I don't say it to be mysterious, it's a real one, it's on the bottom of the boat. I turn her over in the winter to do the tar, and there's another scratch, for everybody that I've carried who didn't come back over.\n\nYou've got one. You've got a good many. I noticed it when I was on my back under there with a brush. It scratches you in, and then it's got to scratch you *out* again, and it's getting very cross about it. The keel's nearly through. "
      "I'm going to have to talk to it. It'd help if I'd got the drowned ferrymen out from under it first. They're the ones who hold the nail.",
      [kill("Bloated Corpse", 7, "silverpine_south"), boss("Drowned Ferryman", "silverpine_south")],
      "Pay up front. No, I mean it, it'll want to see that you've paid.",
      "That's holding now. I've put a patch on, and I've shown it the patch.\n\nWe've come to an arrangement. It's not going to scratch you in any more. It's just going to leave a gap, and it says that you know what you owe.", None, POOL="lake"),
    # ------------------------------------------------------------------------------------------------ the Barrens
    q("my_road", "His Road, His Rules", "nb_road_warden", "northern_barrens", 14, 1,
      "It's the Gold Road, it's my road, and it's my rules. You pay the toll or you don't. You never have. I've got you down for sixty-one pennies.\n\nI don't care about the pennies. I stamp them, do you see, there's a little H on each one. I give them to the lame ones, and to the kids who come through with nothing, and I tell them to show it at the Crossroads, and Ruka gives them a dinner. It's not written down anywhere. It's just a thing that we do. "
      "And the bandits have found out about it. They've been taking them off children! There's a grown man down there with a belly like a kodo, eating a dinner that was meant for a little girl with one shoe.",
      [fetch("toll_coin", 8), kill("Bandit Outrider", 4, "northern_barrens")],
      "I'd come myself, but somebody's got to stand here and look like a miserable old goat.",
      "That's the lot. I'll have to go to a new stamp. I'll do a K next, so they don't guess.\n\nWe'll call it sixty-one pennies, and we're square. Don't you dare tell anybody that I'm nice.", "clean_oil"),
    q("clean_oil", "From a Safe Distance", "nb_sludge_inspector", "northern_barrens", 17, 1,
      "I used to work for the Venture Company, and now I watch them work from a safe distance, with a large wrench. I've got a larger one now. I've had time.\n\nLet me show you something. This is what comes up, it's black, and it'll take the skin off your hand. And *this* is out of the same hole. It's clear as water. It burns with no smoke, it doesn't stink, you could run a lamp in a nursery on it. They've been getting it up for a year, and they've been mixing sludge into it, because if folk found out that there was a clean sort then nobody'd buy the other. "
      "I need enough of it to show to Gazlowe. He's a crook, but he's got grandchildren.",
      [fetch("clean_oil", 7), boss("Supervisor Lugwizzle", "northern_barrens")],
      "It doesn't smell. If you can smell something, that's not oil, and you should run.",
      "He lit it, and he put his face right over it, and he breathed in. He didn't say anything for a bit. Then he shouted for his lawyer.\n\nThere's a lamp in the window of every house in Ratchet tonight. I walked down the whole street. I'd left the wrench at home.", None, POOL="rig"),
    q("argue_boars", "If You Like Arguing", "cb_quilboar_ranger", "central_barrens", 16, 1,
      "There's boars to the left, there's boars to the right, and there's a road down the middle, and it's a pleasant walk if you like arguing. That's my joke. I've had it for years, and I think that I've got to retire it.\n\n"
      "They've stopped fighting us. They're fighting each other. The Bristleback on the one side and the Razormane on the other, over a bit of a thorn hedge that you could jump across. I sat up in a tree and I listened. I've picked up some of the grunting. One side says that the hedge was planted by somebody's grandmother, and the other says that so did theirs. It's the same grandmother! They've forgotten that they're cousins. "
      "The road's shut, the carts can't get through, and it's going to be all the Barrens by the autumn. Take the loudest ones out of it, on both sides, the same number of each. It's got to be fair, or they'll notice.",
      [kill("Bristleback Raider", 6, "central_barrens"), kill("Razormane Veteran", 6, "central_barrens")],
      "Six and six. If you do a seventh, then you've got to go back and even it up.",
      "It's gone quiet. I went down there at dusk. They were sat along both sides of that hedge, and nobody was saying anything, and there was a very old sow going along the row with a bucket, giving all of them a drink.\n\nI think that's grandmother. She gave me one too. It was awful.", "shaman_hedge"),
    q("shaman_hedge", "The Loudest of the Lot", "cb_quilboar_ranger", "central_barrens", 17, 2,
      "The hedge held for a whole season. I thought that I'd got a treaty to my name. I'd started to think about a statue.\n\nThere's one on each side who won't have it. There's Thulg, for the Razormane, and there's Grunka for the Bristleback, and neither of them's got a thing to do unless there's a war. They've each been round to see the old sow, and told her that the other one's been at the water. I don't know how you explain to a warchief that he's boring everybody. "
      "I'll walk with you as far as the hedge. The old sow's going to sit on the top of it, and she's bringing a stool. She'd like to watch.",
      [boss("Wardchief Thulg", "central_barrens"), boss("Sow-Mother Grunka", "central_barrens")],
      "It doesn't matter which one you do first. They'll each say that it should've been the other.",
      "That's the pair of them, and I heard a sort of cheer go up from both sides. The old sow got down off the hedge, and she picked up her stool, and she patted me, just here.\n\nShe's cut a gap in it. It's about as wide as a cart. She's put a gate on, and there isn't any latch.", None, POOL="hedge"),
    q("village_on_a_tusk", "Now It's Bones, Hyenas and Me", "sb_bonehunter", "southern_barrens", 19, 1,
      "Giants walked this plain once. Now it's bones, and hyenas, and me. I like the company. You're all right as well, in small amounts.\n\nI found something. There was an old bull went down by the Rift, and when I came to do the tusks, there was a picture on one. It's scratched on, ever so small. It's a village, and it's got a fence, and a well, and a dog. I thought, some herder's done that, to pass the time. So I went back and looked at the others, that I've had in my shed for thirty years. It's on *all* of them. It's the same village. The oldest one's from before there were any tauren. "
      "I want to see the really old ones. There's a few of them still up on their feet. Either somebody's been following those herds since the start of the world with a needle, or I don't know what.",
      [fetch("old_tusk", 6), kill("Bone-Dust Wraith", 5, "southern_barrens")],
      "Turn it to the light and squint. If you see the dog, then you've got it.",
      "I've laid them all out in the order that they're in. The well's getting deeper, and there's a tree that gets bigger. The dog's always there. It's the same dog.\n\nAnd on this last one there's a road, and there's somebody walking up it. I've had my glass on it. I'd say that it was you, but the hat's wrong.", "stand_well_back"),
    q("stand_well_back", "But I Know a Hole When I See One", "sb_crater_digger", "southern_barrens", 21, 1,
      "Fizzwick Boltcog, licensed excavator! I *am* now. I've got the certificate. I sat an exam. Nyx did the drawing part.\n\n"
      "So this is official. That crater's getting bigger, by about a yard a week, and it isn't us. It's the Modan lot. They've dug in from the other side, and they've gone under it, and they're putting in charges to bring the middle down. I've seen the plan. It's a lovely bit of work, except that the fellow who drew it's got it upside down. If they light it, it won't drop. It'll go *up*. It'll go up as far as Ratchet. "
      "I've written to them. I got a letter back, and it says that they don't take advice from amateurs. Get the fuses off them, please. I've never been so frightened by a man's handwriting.",
      [fetch("fuse_tin", 6), kill("Modan Overseer", 4, "southern_barrens")],
      "Don't put them near the oil. Don't put them near *me*, I'm smoking, I only do it when I'm nervous.",
      "I've counted, and that's every fuse on the drawing. I've got them in the pond.\n\nThey sent a dwarf over with a white flag. He'd turned the plan the other way up. He'd gone the color of milk. He didn't say anything, he shook my hand for about a minute, and he's left us a barrel.", None, POOL="crater"),
    q("one_eye", "Somewhere After That", "crossroads_retired_warrior", "crossroads", 18, 5,
      "I lost the eye at Ashenvale. I lost the taste for fighting somewhere after that. You've heard that. You bought me a drink, on the first time through, and you didn't ask me where.\n\nI'll tell you, then, since you keep on coming by. It was here. It was on that bench. I'd been home for a week, and there was a boy practicing with a stick, and he was doing it wrong, and I opened my mouth to tell him how. And I thought, if I tell him, then he'll go. So I never said. He went anyway. "
      "I look at you, and you've been down that road and back so many times that there's a groove in it. I've one eye, but I'm not blind. So what was I meant to say to him?",
      [say("teach", "stay", "sorry")],
      "I'm only asking. I've got the bench until sundown, and it's my round.",
      "Well, he's called Dresk, and he guards the caravans, and he's forty now. He's stood over there by the well, look, holding his spear as if it was a broom.\n\nI'm going to go and tell him about his elbow. It's twenty years late, and he'll be insufferable. Hold my drink.", None, POOL="bench"),
    q("still_not_moving", "Don't Ask About the Vulture", "durotar_razorhill_road_merchant", "durotar", 7, 2,
      "The road's clear between here and Razor Hill, or it mostly is. There was a thing with a vulture yesterday, don't ask.\n\nYou always ask, so all right. It's been the same vulture since you were last down here. It took my hat, and I took it back, and it's been personal. It doesn't come by itself now. It's got *friends*. It's told the harpies on the coast. I can't put a stall up without something coming out of the sun and going off with a melon. I've been wearing a pan. "
      "I've tried an apology. I left it out on a rock, in writing. It ate it.",
      [kill("Coastal Harpy", 7, "durotar"), kill("Saltcrust Crab", 5, "durotar")],
      "The crabs are only witnesses, but I don't trust them.",
      "There's nothing up there, there's only sky. I took the pan off. It felt very odd, like losing a tooth.\n\nIt came down this morning, all by itself, on foot. It put my hat down in front of me, and it stood there. I gave it a melon. Neither of us is ever going to speak of it."),
]

SPOTS = {}

TOPICS = {
    "hm_one_eye": {
        "teach": ("You should've shown him how. He was going either way.", "Thokk doesn't speak for a bit. He turns the cup round by its rim. \"He was,\" says the old warrior. \"He'd got his boots on. I sat here and told myself that I was saving him, and I sent him off with a bad elbow.\""),
        "stay": ("You could've told him what it cost you.", "\"With my own mouth?\" says One-Eye Thokk, and he nearly laughs. He puts his thumb up to the patch, and he leaves it there for a moment. \"I let him think that it was glory. They all look at this, and they think that it was *glory*.\""),
        "sorry": ("I don't know. I'd have done the same.", "He looks at you with the one eye for a good long time, and it's very blue. \"Hm,\" he says at last. \"You're the first one who didn't have an answer.\" He pushes the jug across to you. \"That's something, that is. I'd been thinking it was only me.\""),
    },
}

FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "road": (11, [("Bucket Lid That Still Hums", "off_hand", "of the Bear", _w("shield"), S), ("Boots Off the North Side", "feet", "of the Monkey", _a("leather"), A), ("Candied Boar Ring", "ring", "of the Owl", None, I)]),
    "isle": (15, [("Dritt's Third Part of a Plan", "off_hand", "of the Sorcerer", None, I), ("Little Blue Eye", "neck", "of the Prophet", None, H), ("Kul Tiran Boarding Axe", "main_hand", "of the Champion", _w("axe_1h"), S)]),
    "mask": (16, [("Mask That's Listening", "head", "of the Prophet", _a("cloth"), H), ("Coconut-Oiled Bow", "ranged", "of the Tiger", _w("bow"), A), ("Three Hundred and Twelfth Name", "neck", "of the Champion", None, S)]),
    "field": (16, [("Hat Held by a Scarecrow", "head", "of the Tiger", _a("leather"), A), ("Ninth Man's Hoe", "two_hand", "of the Champion", _w("polearm"), S), ("Blanket From Nobody", "back", "of the Prophet", _a("cloth"), H)]),
    "lake": (20, [("Nail That Kept the Tally", "main_hand", "of the Tiger", _w("dagger"), A), ("Paid-Up-Front Ring", "ring", "of the Prophet", None, H), ("Tarred Keel Vest", "chest", "of the Champion", _a("mail"), S)]),
    "rig": (20, [("Larger Wrench", "main_hand", "of the Champion", _w("mace_1h"), S), ("Smokeless Lamp", "off_hand", "of the Sorcerer", None, I), ("Safe-Distance Gloves", "hands", "of the Tiger", _a("leather"), A)]),
    "hedge": (20, [("Gate With No Latch", "off_hand", "of the Champion", _w("shield"), S), ("Old Sow's Ladle", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Hedge-Cousin's Thorn", "main_hand", "of the Tiger", _w("dagger"), A)]),
    "crater": (24, [("Excavator's Actual Certificate", "off_hand", "of the Sorcerer", None, I), ("Pond-Damp Fuse Belt", "waist", "of the Tiger", _a("leather"), A), ("Tusk With a Dog on It", "neck", "of the Champion", None, S)]),
    "bench": (21, [("Thokk's Spare Patch", "head", "of the Tiger", _a("leather"), A), ("Practice Stick, Twenty Years On", "main_hand", "of the Champion", _w("sword_1h"), S), ("My Round", "ring", "of the Prophet", None, H)]),
}
