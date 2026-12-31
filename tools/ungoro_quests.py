"""
Un'Goro Crater's quests (48-55): the three outside maps, the Understory, the caves and the two dungeons
(docs/ungoro_brief.md). Read by tools/build_ungoro_quests.py.

THE STORY. A piece of Montana from the end of the age of dinosaurs landed in the crater with everything on it alive. The
Titans' pylons have switched on to decide what belongs there, and each one's list has a new column in it that's about
people. Runekeeper Brunna follows the three pylons down to the hall that writes the list. Renata, Sverre and the others
from Earth get to meet what they've spent their lives digging up, and they know what the rock says happened next. The hive
is digging in from the south-west and the pylons don't mind it, which bothers the druid who's noticed.

Nobody says why the Integration happened. Nobody wins an argument about whether the animals have been saved.
"""
from tools.build_durotar_quests import kill, fetch
from tools.shattered_reaches_quests import R, explore as _explore, deliver, carry, boss

BASIN, RUN, RIDGE, UNDER = "lakkari_basin", "terror_run", "fire_plume_ridge", "understory"
TOWN = "marshals_refuge"
SEEP, HOLLOW, PIPES = "dripping_seep", "steaming_hollow", "glass_pipes"
HALL, THROAT = "hall_of_sorting", "plumes_throat"

WILLIDEN, DOSSIE, HANNO, RENATA, SVERRE, CLEM, SPRAGGLE, SURI = (
    "rfg_williden", "rfg_innkeeper", "rfg_cook", "rfg_ferrante", "rfg_halvard", "rfg_priddy", "rfg_spraggle", "pt_rfg_herbs")
GARRIK, DUNNA, TARROW, ADELINE, FIZZY, ORLA, ODALYS, KARNA, BRUNNA, TORWA = (
    "rfg_smith", "pt_rfg_works", "pt_rfg_hide", "pt_rfg_cloth", "rfg_tinker", "rfg_flightmaster", "rfg_teacher", "rfg_karna",
    "rfg_pylon_reader", "rfg_torwa")
IDRIS, TESSY, GRITZ = "ugb_slope_warden", "ugb_pylon_watcher", "ugb_tar_puller"
NKECHI, CASIMIR, KENNA, ZANJU = "ugr_camp_lead", "ugr_herd_watcher", "ugr_camp_guard", "ugr_springs_healer"
MERRIN, QUINTIS = "ugf_ash_scout", "ugf_hive_reader"
ODDA, INES = "ugu_lamp_keeper", "ugu_cradle_reader"

HUB_GIVERS = {WILLIDEN, DOSSIE, HANNO, RENATA, SVERRE, CLEM, SPRAGGLE, SURI, GARRIK, DUNNA, TARROW, ADELINE, FIZZY, ORLA,
              ODALYS, KARNA, BRUNNA, TORWA}
#: the Refuge answers to nobody. The tauren in it still pay their own, the goblins theirs, and the druid his circle
FACTIONS = {**{g: "thunder_bluff" for g in (HANNO, TARROW, TORWA, KENNA)}, **{g: "steamwheedle_cartel" for g in (FIZZY, GRITZ)},
            QUINTIS: "cenarion_circle", ZANJU: "darkspear_tribe"}


def k(target, n, zone=BASIN):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=BASIN, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


FETCH_DROPS = {
    "Lakkari Tar Lurker": [("ugq_jar_of_tar", "Jar of Lakkari Tar", "A sealed jar of something black that hasn't stopped moving "
                            "since you put the lid on.")],
    "Bloodpetal Lasher": [("ugq_bloodpetal_sap", "Bloodpetal Sap", "A vial of thick red sap. It's started on the cork already.")],
    "Crater Stegodon": [("ugq_stegodon_haunch", "Stegodon Haunch", "A haunch you need both arms to carry. It really does "
                         "smell a bit like chicken.")],
    "Lakkari Gorilla": [("ugq_green_hat", "Very Small Green Hat", "A long green cap that would fit a gnome. One of the gorillas "
                         "had been wearing it.", 0.25)],
    "Dakotaraptor": [("ugq_raptor_feather", "Dakotaraptor Feather", "A barred feather as long as your forearm, brown and white "
                      "like a hawk's, and still warm.")],
    "Young Tyrant": [("ugq_rooted_tooth", "Tooth With the Root On", "A tooth the length of a banana with its whole root still "
                      "attached. There's fresh blood on it, and some of that's yours.", 0.75)],
    "Living Slag": [("ugq_slag_heart", "Slag Heart", "A fist of metal that's been melted and cooled more times than anyone's "
                     "counted. It rings when you tap it.")],
    "Ridge Devilsaur": [("ugq_whole_hide", "Unspoiled Devilsaur Hide", "A sheet of black hide thick enough to stand up on its "
                         "own, without a single hole in it.", 0.75)],
    "Basin Sorting Drone": [("ugq_drone_lens", "Drone Lens", "A blue glass eye out of a sorting drone. If you hold it up to "
                             "your own, everything you look at has a little mark over it.")],
}
STARTER_DROPS = {}
STARTER_IDS = {}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=TOWN, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi, description=desc,
             objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt, _prefix=prefix,
             _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: v for kk, v in engine.items() if v})
    return q


#: scripted fights (world/quest_fights.py). Both giants at once, between the plain and the pass; nobody dies for good
FIGHTS = {
    "ugx_the_same_water": {
        "zone": RUN, "at": [172, 87], "radius": 4, "level": 57, "scales": False, "tune": {"health": 0.75, "damage": 0.25},
        "waves": [["King Mosh", "The Duchess"]],
        "intro": ("The whole road's shaking. King Mosh has come out of the pass with his head down, and the Duchess has "
                  "walked up off the plain to meet him, and they've both just noticed you standing in between."),
        "between": [],
        "won": ("King Mosh goes first, limping, back toward the Basin. The Duchess watches him all the way to the trees. "
                "Then she looks at you for a long moment, and she turns round and walks home."),
    },
}


def fight(fid, label):
    return {"type": "fight", "target": fid, "count": 1, "label": label}


def build():
    out = []
    A = out.append

    # ============================================================================== THE LAKKARI BASIN (48-50)
    A(Q("ugx_a_page_from_the_slope", "A Page From the Slope", IDRIS, 48, 48, "Slope-Worn",
        "I keep a book of everyone who walks down off the Sands, and I cross each name out when it walks back up. This page has "
        "thirty one names on it from last month. I've crossed out twenty two. I don't think the other nine are lost, not all of "
        "them, because people do come down here and stay, but somebody in the Refuge ought to check. Williden Marshal knows "
        "everyone who sleeps in town. Follow the road down off the Slope and west along the cliff to Marshal's Refuge, and give "
        "him the page.",
        [deliver("ugq_slope_page", "Take the Slope Warden's page to Williden Marshal in Marshal's Refuge")],
        "Stay on the road until you see the gate, and if the birds go quiet, don't stay on the road.",
        "Seven of these are upstairs at the inn arguing about a jawbone, so you can tell Idris to stop worrying about them."
        "\n\nThe other two went to look at the tar. I'll cross those out myself, thank you. Sit down a minute, because if you're "
        "staying I've got work for you.",
        zone=BASIN, turn_in_npc_id=WILLIDEN, nxt="ugx_keep_the_road_open",
        grant_items=carry("ugq_slope_page", "Page From the Slope Book", "A page of names in careful handwriting. Most have a line "
                          "through them, and nine don't.")))
    A(Q("ugx_keep_the_road_open", "Keep the Road Open", WILLIDEN, 48, 49, "Refuge",
        "Everything this town eats comes down one road, and the ravasaurs have worked that out. They used to hunt in threes. Since "
        "the new animals turned up on the other side of the crater they've been pushed east, all of them at once, and now there's "
        "a pack of them behind every tree between here and the Slope. The Ravasaur Runner goes for the mules first and whoever's "
        "holding the mule second. Get out on the road and thin them down before the next wagon comes through.",
        [k("Ravasaur Runner", 8)],
        "They'll let you see one of them, and it's never the one you've got to worry about.",
        "The wagon came in this morning with all four wheels and both mules, and the driver only swore at me once.\n\nThey aren't "
        "bad animals, you know. Something bigger's moved into their house, and they've had to move into ours."))
    A(Q("ugx_deeper_than_my_knee", "Deeper Than My Knee", TORWA, 49, 50, "Pathfinder's",
        "There's a print by the water south of the tar pits, and when I stood in it, it came up past my knee. I know every "
        "devilsaur in this crater, and I've known King Mosh since he was small enough to run from. It isn't his. There's a big "
        "nest on that side of the Basin that's sat empty for years, and I think somebody's moved back into it. Go to the Great "
        "Nest in the south-east of the Lakkari Basin, tell me what's in it, and take the young Crater Devilsaur down while it's "
        "still young.",
        [explore(170, 138, "Find the Great Nest"), k("Crater Devilsaur", 3)],
        "If the ground starts to shake, stop and find out which way it's coming from before you run.",
        "Eggs, and fresh ones, and you got out again with both your legs.\n\nThen the devilsaurs are breeding like they haven't in "
        "ten years. An animal only does that when it's found plenty to eat, or when it thinks it's going to lose."))
    A(Q("ugx_tar_for_fizzy", "Tar for Fizzy", FIZZY, 49, 49, "Tar-Proof",
        "I've got an order for forty jars, and I've got nine jars, and the customer's the sort who counts. The stuff on top of the "
        "pools is no good, because it's full of leaves and somebody's hat. What I want is the live tar, and the Lakkari Tar Lurker "
        "is made of nothing else. It'll reach up out of the edge of a pool to get hold of you, which saves you the bother of "
        "looking for it. Go to the Lakkari Tar Pits, east of the crater road, and fill me some jars.",
        [fetch("ugq_jar_of_tar", 8)],
        "Put the lid on quickly, and don't leave your thumb in the way, because it bites.",
        "Oh, that's lovely, that is, and look at it go round and round in there.\n\nYou didn't hear this from me, but if you leave "
        "one on a warm shelf it spells things. I've told the customer that's a feature."))
    A(Q("ugx_the_ones_who_leaned", "The Ones Who Leaned", FIZZY, 50, 50, "Tar-Proof",
        "My crew boss Gritz started with nine diggers and he's down to six. He says they leaned, and that's what he always says. "
        "I went and had a look, and there's a tunnel behind the pits where all the tar comes from, with drag marks going into it. "
        "I paid for those boots, so I know whose they were. There's a pool at the back that the crew call the Swallowed, and "
        "they've stopped going anywhere near it. Go into the Dripping Seep, off the east side of the tar pits, and kill the "
        "Swallowed for me.",
        [boss("The Swallowed", SEEP)],
        "Take friends, stay off the soft bits, and don't shake hands with anything.",
        "That's three pairs of boots and one good hat, and I'd know that hat anywhere.\n\nI'm going to tell Gritz it's done, and "
        "then I'm going to buy the crew a drink, and if you tell anybody I paid for it I'll deny it.",
        elite=True))
    A(Q("ugx_somebody_elses_bones", "Somebody Else's Bones", CLEM, 50, 50, "Preparator's",
        "There's a thing in the Dripping Seep that's made of tar, and it keeps its shape by picking up bones and sticking them in "
        "wherever they'll hold. The diggers call it Old Stickfast. One of them drew me a picture, and I've been looking at it for "
        "two days, because there's a shoulder blade in its left knee that doesn't belong to any animal I know from either world. "
        "I can't put a fossil together if it's still walking about. Go into the Dripping Seep and put Old Stickfast down, and "
        "I'll see to the rest.",
        [boss("Old Stickfast", SEEP)],
        "Try not to hit it in the left knee, though I'll understand if you're busy.",
        "Well, would you look at that. It's a wing, or it was going to be one.\n\nNobody's going to believe me about this, so I'll "
        "need a very long table and somebody to hold the lamp. You needn't stay, unless you'd like to.",
        elite=True))
    A(Q("ugx_one_of_them_gave_me_a_rash", "One of Them Gave Me a Rash", SURI, 49, 50, "Bloodpetal",
        "I walked through the Bloodpetal Hollow in short sleeves, and I'd like that not to be the thing I'm remembered for. The "
        "sap got on my arm and it's been trying to digest me since Tuesday. The funny thing is that the edges have healed up "
        "better than anything I've ever brewed. It melts what's dead and it leaves what's living, once you've got it to calm "
        "down. The Bloodpetal Lasher has the most of it, up in the Hollow between the crater road and the first pylon. Bring me "
        "some vials, and wear sleeves.",
        [fetch("ugq_bloodpetal_sap", 6)],
        "It aims for your wrists, and it's a good deal quicker than anything with roots ought to be.",
        "These are perfect, and you've still got all your skin, so you've already done better than I did.\n\nI've got a hunter "
        "in the back room with a bite that won't close. Give me an hour with this, and I think it will."))
    A(Q("ugx_a_very_large_chicken", "A Very Large Chicken", HANNO, 48, 49, "Camp-Cook's",
        "Three professors sat at my table last night and told me a bird and a dinosaur are the same family. I said that I'd been "
        "saying so for years, and that I'd cook them one to prove it. Now I've promised ninety people a roast. The Crater Stegodon "
        "is slow and fat and there are plenty of them, all through the Basin and down in the marsh. Mind the tail, because it's "
        "got four spikes on it and it knows where they are. Bring me enough haunches to feed a room full of arguing people.",
        [fetch("ugq_stegodon_haunch", 6)],
        "Cut above the knee, and if it's still kicking then you've started too soon.",
        "Look at the size of those, and there's a good layer of fat on every one.\n\nCome back at supper. I'm going to put it on the "
        "table, I'm going to say nothing at all, and I'm going to watch three clever faces while they chew."))
    A(Q("ugx_a_green_hat", "A Green Hat", SPRAGGLE, 49, 50, "Frock's",
        "My friend Linken came down here to save the world, or he thought so, and he doesn't always wait to find out whose world "
        "it is. I got here two days behind him. I found his camp, and I found one of his boots, and all the way round it there "
        "were footprints with thumbs on them. The Lakkari Gorilla likes anything bright, and he does wear a very green hat. They "
        "live down in the Marshlands, in the south-west of the Basin. If one of them's got it, could you bring it back to me?",
        [fetch("ugq_green_hat", 1)],
        "It's quite a silly hat, so I don't think you'll mistake it for anybody else's.",
        "Oh, that's it, that's his, and look, he's mended the end of it with fishing line.\n\nIt isn't torn, and there's no blood on "
        "it. I'm going to choose to think he lost it running. He was always very good at running. Thank you ever so much."))
    A(Q("ugx_its_reading_me_back", "It's Reading Me Back", TESSY, 49, 50, "Wobblecog",
        "When the pylon came on it sent out its helpers, and they've been over every inch of this corner of the crater. They've "
        "measured the ferns, and they've measured my tent. This morning one of them measured me, and then it wrote something down, "
        "and it wouldn't show me what. They keep everything they've seen in the lens. If we had a few of those, the Runekeeper in "
        "Marshal's Refuge could read what they've been writing. Take the lenses out of the Basin Sorting Drone, here round the "
        "First Pylon, and carry them to Brunna.",
        [fetch("ugq_drone_lens", 6)],
        "They'll try to tidy you up before they try to hurt you, so you'll have a moment.",
        "Tessy's sent me drones' eyes in a sandwich box, has she? Give them here, then, and hold the lamp steady.\n\nThat's a fern, "
        "and a gorilla, and another fern. Now that's a mark I've never seen, and here's another one. That's her tent. That one's her. "
        "They've made up a new word for people.",
        zone=BASIN, turn_in_npc_id=BRUNNA, nxt="ugx_the_new_column"))
    A(Q("ugx_the_new_column", "The New Column", BRUNNA, 50, 50, "Runekeeper's",
        "Each pylon keeps a list of what lives round it, and every list's got two columns. One's for what belongs here, and one's "
        "for what'll be removed. I've read Titan work my whole life and it's always two. The lenses you brought have a third, with "
        "no heading, and there's nothing in it but us. I want to know if it's only the one pylon that's done it. Go to the First "
        "Pylon in the north-west of the Lakkari Basin, stand close enough for it to look at you, and tell me what lights up.",
        [explore(48, 41, "Stand in front of the First Pylon and let it look at you", radius=5)],
        "It won't hurt you, or at least it hasn't hurt anybody yet, and I'd be interested to hear.",
        "It lit the third column for you, then, and it left the heading blank.\n\nYou'd think it'd be simple. I was born on Azeroth, "
        "so put me on the left, and Doctor Falk was born in Leipzig, so put her on the right. It won't do it. It keeps us "
        "together, and it can't think of a word for it.",
        nxt="ugx_the_second_list"))

    # ============================================================================== THE TERROR RUN (50-52)
    A(Q("ugx_the_river_i_knew", "The River I Knew", RENATA, 50, 50, "Bone-Yard",
        "I'd like you to go and look at something for me, and then come back and tell me I'm not mad. West of the Basin the jungle "
        "stops in a line. On the other side there's a river I've known since I was twenty three, only when I knew it, it was a "
        "stripe of mud in a cliff in Montana. Now it's got water in it. Doctor Balogun has a camp on the bank, and she's stopped "
        "writing to me in whole sentences. Go to Hell Creek, on the Terror Run, and find her at Cutbank Camp.",
        [explore(94, 116, "Stand on the bank of Hell Creek", zone=RUN), deliver("ugq_renatas_note", "Take Renata's note to Dr. "
                                                                                "Balogun at Cutbank Camp")],
        "Look at the trees by the water, please, because I think the big pale flowers'll be out.",
        "Renata wants to know whether it's real. She's been out here four times, and she asks me every single time.\n\nYes, the "
        "magnolias are out, and you can tell her that. Tell her the duckbills are eating them, too, because she'll like that, and "
        "we both had money on it.",
        turn_in_npc_id=NKECHI, grant_items=carry("ugq_renatas_note", "Renata's Note", "A page torn out of a field notebook. It says "
                                                 "'IS IT REAL' and it's underlined three times.")))
    A(Q("ugx_counting_the_calves", "Counting the Calves", SVERRE, 51, 51, "Herd-Counter's",
        "I count the herds each morning, and this week my knee won't take me as far as the river. I'll tell you why I do it. In the rock back "
        "home there's a line about as thick as your thumb. These animals are under it, and nobody has ever found one "
        "above it. They had a spring just like this one, and it was the last. So I count the young ones, because every calf that's "
        "born this week is news to the rock. Walk the plain at Hell Creek for me, by the bend, the far bank and the "
        "old bones, and count them properly.",
        [explore(76, 142, "Count the calves at the south bend", zone=RUN), explore(54, 116, "Count the calves on the west bank",
                                                                                 zone=RUN),
         explore(100, 134, "Count the calves by the east trees", zone=RUN)],
        "Count the little ones twice, because they do run about, and I'd hate to be one out.",
        "Fourteen, you say, and you're sure of it, and you counted twice?\n\nIt was eleven last week. Excuse me a moment, there's "
        "something in my eye, and it's sixty six million years old."))
    A(Q("ugx_they_walk_up_to_things", "They Walk Up to Things", KENNA, 51, 52, "Longspear",
        "I guard eleven scholars, and every one of them has a favourite animal, and every one of them wants to touch it. This week "
        "it's the Dakotaraptor. They've got feathers, and the scholars think that's wonderful, and the raptors think that a man "
        "crouching in the reeds with a notebook is wonderful too. They hunt along the west side of the plain, in the big female's "
        "ground. I can't leave the camp to go after them, because somebody would wander off. Thin them out for me before one of my "
        "professors gets his wish.",
        [k("Dakotaraptor", 8, RUN)],
        "They'll jump and hold you down with the big claw, so don't let them get you on your back.",
        "Good, that's the reeds clear for a few days, and I might even sleep.\n\nI haven't told the scholars. They'd want to know "
        "exactly how each of them died and what its face was doing, and I'm just not ready for that conversation.",
        zone=RUN))
    A(Q("ugx_ive_been_a_tree", "I've Been a Tree", CASIMIR, 50, 51, "Watcher's",
        "I've got a blind down by the water, and I built it out of branches, and it took me two days. The Bonehead Ram walked up "
        "and looked at it. Then he lowered his head and knocked it flat, and he looked very pleased with himself. I put it back up "
        "and his brothers came. It isn't hunger, you understand, it's a hobby. I can't watch the herds with my nose in the mud. "
        "They live all over the plain at Hell Creek, and I'd be glad of a few less of them.",
        [k("Bonehead Ram", 6, RUN)],
        "Don't stand in front of anything you're fond of, because he'll come through it.",
        "My blind's still standing, and it's been the whole morning.\n\nThere's a calf asleep against the back wall of it, so now "
        "I can't get out. I don't mind it at all. Would you hand me that sandwich?",
        zone=RUN))
    A(Q("ugx_the_water_is_angry", "The Water Is Angry", ZANJU, 50, 51, "Spring-Blessed",
        "Dese springs been good to me, mon. Dey fix my back and my bad shoulder, and dey fix a professor who don't stop talkin' "
        "for three days. Den dat pylon lights up over de hill, and now de water gets up and walks about, and it's boilin' when it "
        "gets hold of ya. The Golakka Bather comes out of every pool from here to de cliff. I tried talkin' to one, and it threw "
        "me in a bush. Go on up to de Golakka Springs and calm dem down for me, de way ya do.",
        [k("Golakka Bather", 6, RUN)],
        "Don't let it hug ya, mon, no matter how nice and warm it looks.",
        "Ya hear dat? De pools are just bubblin' away like dey should, and nobody's shoutin'.\n\nCome sit down, and I'll put a hot "
        "stone on ya neck. Ya got de shoulders of somebody who carries everybody else's problems.",
        zone=RUN))
    A(Q("ugx_mostly_brown", "Mostly Brown", CLEM, 51, 52, "Preparator's",
        "I've glued together nine of these animals in my life, and every one of them went in a glass case with a painted backdrop. "
        "The painter always asked what colour to do them, and I always said that nobody knows, and it bothered me each time. Now "
        "I know a woman who can post a parcel to anywhere. I'd like to send that painter some feathers. The Dakotaraptor's got the "
        "best ones, out on the west side of the plain at Hell Creek. Good clean ones, if you can, with the pattern showing.",
        [fetch("ugq_raptor_feather", 6)],
        "Pick them up by the shaft, the way you would a goose feather, and don't put them in a pocket with anything sticky.",
        "It's brown and white, in bars, just like a hawk's.\n\nHe did one in green once, with orange spots, and it stood in the main "
        "hall for thirty years. I'm going to wrap these up very carefully, and I'm going to write 'told you so' on the box, even "
        "though I didn't."))
    A(Q("ugx_a_tooth_with_the_root_on", "A Tooth With the Root On", RENATA, 52, 52, "Bone-Yard",
        "When we find a tyrant's tooth it's nearly always broken off, because they shed them, and they grew new ones all their "
        "lives. If you want to know how old an animal was and what it was eating, you need the root. I've held two in thirty years. "
        "There are young ones out on the Duchess's Ground, on the far side of Hell Creek, throwing their weight about where their "
        "mother can't see. The Young Tyrant loses a tooth every time it bites something harder than it expected. I'm told that "
        "you're quite hard.",
        [fetch("ugq_rooted_tooth", 3)],
        "If an old grey one with a torn lip looks up, then you're finished for the day, whatever you've got.",
        "It's still got the root on, and the nerve, and oh, that's disgusting. That's the best thing anybody's ever given me."
        "\n\nThis one was four years old. She'd been eating duckbill, and fish, and what I think is part of a tent."))
    A(Q("ugx_forty_feet_of_wing", "Forty Feet of Wing", ORLA, 51, 52, "Stonewing",
        "I lost a gryphon in the spring and I nearly lost a second last night. There's a cliff on the north side of the Terror Run "
        "that we used to rest them on, and it's taken now. The Rookery Quetzalcoatlus stands as tall as a house, it walks about "
        "on its knuckles, and when it opens up you can't see the sky. My birds won't go past it. That's the only safe line I've got "
        "between here and Feralas. Go up to the Rookery and clear me enough of that ledge to land on.",
        [k("Rookery Quetzalcoatlus", 6, RUN)],
        "They're no use at all in a tight space, so get in among the rocks and make them fold up.",
        "I flew the line this morning with my best girl, and she put her feet down on that ledge as if it was her own.\n\nShe "
        "brought me back a fish that long. It wasn't a kind either of us had ever seen, and she'd eaten the good half."))
    A(Q("ugx_the_second_list", "The Second List", BRUNNA, 51, 52, "Runekeeper's",
        "The First Pylon's got us in a column with no name on it. I need to see if they agree with each other, because if they do, "
        "then something's telling them what to write. The Second Pylon's on the far side of the plain at Hell Creek, on the Terror "
        "Run, and it's had a great deal more to think about, with the whole of Montana to go through. It's got more helpers, too, "
        "and they've started clearing. Go and stand in front of it, and break enough of the Pylon Sorting Drone to slow it down "
        "while you're there.",
        [explore(28, 108, "Stand in front of the Second Pylon", zone=RUN, radius=5), k("Pylon Sorting Drone", 6, RUN)],
        "Look at the ground when you get close, and see whether it's been swept.",
        "It's swept clean, down to the stone, and there's a pile of bones at the edge with the pieces put in order of size.\n\nIt "
        "put the raptors on the left and the tyrants on the right. Then it came to you, and it used the same blank column as the "
        "other one. They're all copying from somewhere.",
        nxt="ugx_the_one_that_went_dark"))
    A(Q("ugx_nobody_comes_out_clean", "Nobody Comes Out Clean", DOSSIE, 52, 52, "Innkeeper's",
        "I've got ninety people and one bathtub. There's a cave behind the Golakka Springs with warm water in it from front to "
        "back, and I had it all worked out, with towels and a little sign and somebody on the door. I sent two lads in to measure "
        "it. They came out without the tape measure, and they won't tell me what they heard. The hunters say there's something "
        "white in the steam that hasn't got any eyes, and they call it Whitescald. Go into the Steaming Hollow, kill it, and get "
        "me my bath house.",
        [boss("Whitescald", HOLLOW)],
        "The lads said the worst part was when the dripping stopped, so I'd listen out for that.",
        "It's dead, and you're cleaner than I've ever seen you, so I'd say the place works.\n\nI'm calling it Whitescald's. "
        "People like a bit of a story with their soap. You can go in free for life, as long as you wipe your feet.",
        elite=True))

    # ============================================================================== FIRE PLUME RIDGE (52-54)
    A(Q("ugx_where_the_ground_stays_put", "Where the Ground Stays Put", WILLIDEN, 52, 52, "Refuge",
        "I've got one scout left who'll go south of the Basin, and that's Merrin. She sits up on the road above the volcano, and "
        "she sends me a note every other day to tell me whether the mountain's in a mood. Yesterday's note was one word long, and "
        "I'm not going to repeat it. I'd like her to have some company, and some of Hanno's cooking, because she forgets to eat "
        "when she's worried. Take the crater road all the way south until it comes out on Fire Plume Ridge, and give her this "
        "basket.",
        [deliver("ugq_hannos_basket", "Take Hanno's basket to Ash Scout Merrin Vale on Fire Plume Ridge")],
        "Once the trees stop, look where you're putting your feet, because some of the black bits aren't finished.",
        "Is that Hanno's roast? You can put it down there, and slowly, please, because I haven't had a hot meal since the ground "
        "started humming.\n\nI'll tell you what I couldn't fit in the note. The mountain's always breathed a bit. It used to breathe "
        "out, and now it's holding it in.",
        turn_in_npc_id=MERRIN, nxt="ugx_before_it_lets_go", grant_items=carry("ugq_hannos_basket", "Hanno's Basket",
                                                                             "A covered basket that smells wonderful and weighs "
                                                                             "about as much as a small child.")))
    A(Q("ugx_before_it_lets_go", "Before It Lets Go", MERRIN, 52, 53, "Ash-Scout's",
        "There are two streams of fire coming off the sides of the mountain, and they've both moved since I got here. The lava "
        "doesn't do that by itself. The Fire Run Scorcher walks along the edge and pushes it, and the Living Slag piles up behind "
        "it, and between the two of them they're digging it a new road. If they get it round the south side it'll come straight up "
        "the crater to the Refuge. Get down to the Fire Runs and break them up, and use the black crust to cross.",
        [k("Fire Run Scorcher", 6, RIDGE), k("Living Slag", 5, RIDGE)],
        "The crust holds if it's dull, and if it's shiny then it's only just got there.",
        "It's running back in the old bed, and I can see it from here.\n\nThey'll start again, because they're fire and they haven't "
        "got anything else on. It buys us a few weeks, though, and I'd like you to know that I ate the whole basket.",
        zone=RIDGE))
    A(Q("ugx_it_rings_when_you_tap_it", "It Rings When You Tap It", GARRIK, 53, 53, "Holloway",
        "I've been a smith for twenty six years, and I thought I knew what iron was. One of Merrin's scouts brought me a lump off "
        "the volcano that's been melted and cooled so often there's nothing left in it but the good part. I tapped it with a "
        "hammer and it rang for a full minute, and the dog left. It came out of a Living Slag. They crawl along the Fire Runs and "
        "the Cinder Fields on Fire Plume Ridge, and there's one of those lumps in the middle of each of them. Get me enough for "
        "one good blade.",
        [fetch("ugq_slag_heart", 6)],
        "Let them go grey before you reach in, or you'll be picking things up with your other hand from now on.",
        "Listen to that, all six of them, and every one's a slightly different note.\n\nI don't know who I'm making it for yet. A "
        "thing like this, you make it first, and then you wait and see who comes in looking for it."))
    A(Q("ugx_a_hide_without_a_hole", "A Hide Without a Hole", TARROW, 53, 54, "Tarrow's",
        "I've tanned devilsaur for thirty winters, and I'll tell you what's wrong with every hide I've ever been brought. There's a "
        "hole in it where somebody put a spear. I'd like to make one coat before I'm done that hasn't got a patch on it. The Ridge "
        "Devilsaur is the biggest of them, and it's got the thickest skin, and it walks about up in the trees north of the "
        "volcano. How you kill it without spoiling the leather is your own business, and I'd only slow you down with advice.",
        [fetch("ugq_whole_hide", 2)],
        "Its throat's no use for leather, if that helps you make up your mind.",
        "There isn't a mark on either of them. I've turned them over twice, and I'm going to turn them over again after you've "
        "gone.\n\nMy father used to say you could tell a good hunter by what was left. I wish you'd met him, because he'd have "
        "been very rude to you, and he'd have meant it kindly."))
    A(Q("ugx_not_on_the_list", "Not on the List", QUINTIS, 53, 54, "Cenarion",
        "The pylons have marked the raptors, the gorillas, the volcano's own fire, and me. I've stood here for a month and watched "
        "the silithids come up out of the ground, and not one of them has been marked. The drones fly round them. I don't believe "
        "the Titans put them here, and I don't like what's left if they didn't. I can't answer that from up here, and in the "
        "meantime they're still digging. The Gorishi Reaver guards the Slithering Scar, and the Gorishi Tunneler makes it wider. "
        "Drive them back into the ground.",
        [k("Gorishi Reaver", 6, RIDGE), k("Gorishi Tunneler", 5, RIDGE)],
        "They'll feel you walking before they see you, so expect the first one to come from underneath.",
        "That's the digging stopped for tonight, and I can hear the crickets again.\n\nWhile you were down there I watched a drone "
        "go over. It stopped, and it measured the ones you'd killed, and it still didn't write anything down.",
        zone=RIDGE, nxt="ugx_where_the_dirt_goes"))
    A(Q("ugx_where_the_dirt_goes", "Where Do the Bugs Put the Dirt?", QUINTIS, 54, 54, "Cenarion",
        "When you dig a hole you get a heap, and I've been round the whole of the Slithering Scar looking for theirs. There isn't "
        "one. Everything they've dug out has gone down instead of up, which means there's somewhere for it to go. There's a large "
        "mound in the middle of the Scar with a way into it, and warm air comes up out of it that smells of ferns. Go to the mouth "
        "of that mound and have a look. If there's a cavern under this crater, somebody ought to tell Lampwright Odda, because "
        "she's been down there for a week and thinks she's alone.",
        [explore(127, 147, "Look into the mound in the middle of the Slithering Scar", zone=RIDGE, radius=5),
         deliver("ugq_quintis_warning", "Warn Lampwright Odda Kettlestone at Lampside Camp, in the Understory")],
        "She's camped near the old stair, on the other side of the lake, and she sings when she's working.",
        "So that's what I've been hearing. I thought it was the pipes, and I've been humming along with it for a week.\n\nWell, that "
        "puts a different face on things. I came down here to count lamps, and I've got a hive at the end of the corridor.",
        zone=RIDGE, turn_in_npc_id=ODDA, grant_items=carry("ugq_quintis_warning", "Quintis's Warning", "A note on birch bark in a "
                                                           "very elegant hand. It says 'you have neighbours'.")))
    A(Q("ugx_the_one_that_went_dark", "The Third Pylon Went Out", BRUNNA, 53, 53, "Dark-Pylon",
        "There are three pylons in this crater, and the third one's gone out. It lit up along with the others and it burned for a "
        "week, and then it stopped in the middle of a line. I've never heard of a Titan machine giving up. The Third Pylon's on the "
        "east side of Fire Plume Ridge, off the road by the cliff. If it was writing when it stopped, then the last thing it wrote "
        "will still be cut into the stone. Go and read me the bottom of the list, and be quick about it, because I don't know why "
        "it went out either.",
        [explore(178, 62, "Read the last line on the Third Pylon", zone=RIDGE, radius=5)],
        "Start at the bottom and go up, and copy the marks exactly, even if one looks like it's a mistake.",
        "It's got as far as us, and it's written 'ask', and that's the last line.\n\nThen there's somebody down there it means "
        "to ask. They aren't copying, they're waiting for an answer. I think I know where it's got to come from, and it isn't "
        "on any map of mine.",
        nxt="ugx_the_old_way_down"))
    A(Q("ugx_the_pipes_are_singing", "The Pipes Are Singing", ADELINE, 54, 54, "Croft's",
        "There's a wasp on Fire Plume Ridge with wings like window glass, and if you could sew with that, you'd have a cloak that "
        "nobody'd see until you wanted them to. I asked one of the hunters to bring me a pair. He came back with a lump on his neck "
        "the size of an egg, and Suri says that it was an egg. They all come from one queen, and she lives in the Glass Pipes, in "
        "the cliff past the Cinder Fields. I still want the wings. I want the Glasswing Matron dead rather more.",
        [boss("The Glasswing Matron", PIPES)],
        "Turn your collar up and keep it up, and have somebody look at the back of your neck when you're done.",
        "The wings came through without a scratch, and so did you, so let me see your neck. Good, that's fine.\n\nI've put the first "
        "one under the lamp, and I can read my pattern book straight through it. Our poor hunter's getting the first cloak, once "
        "he can bear to hear the word wing.",
        elite=True))
    A(Q("ugx_holding_its_breath", "Holding Its Breath", WILLIDEN, 54, 55, "Refuge",
        "Merrin says the mountain's holding its breath, and my grandmother wrote the same thing in her book the year before the "
        "south side came down. She drew what she saw when she went in to look. There's a way inside, on the south face, and a ring "
        "of ledges, and a lake, and there's something standing up in the lake. She called it the Plume. I've got a town now, with a "
        "school in it. Take some people you trust into the Plume's Throat, and knock the wind out of that thing before it lets go.",
        [boss("The Plume", THROAT)],
        "Both ways round the lake come out in the same place, so take whichever one's got less on fire.",
        "It breathed out at sundown, one long breath, and every window in the Refuge rattled, and then it was quiet.\n\nI've written "
        "it in my grandmother's book, under hers, with your name. Nobody'd ever put anything on that page but her, and I don't "
        "think she'd mind.",
        elite=True))
    A(Q("ugx_it_went_too_deep", "It Went Too Deep", DUNNA, 54, 54, "Copperlode",
        "A miner knows when she's hit something she shouldn't, and she stops. There's a digger in the back of the volcano that "
        "didn't. The hive cut its way in behind the Plume's Throat, and their biggest one went through the wall of the lake, and "
        "the fire went in at its joints. The dwarf in me feels a bit sorry for it. The rest of me's noticed that it's still "
        "digging, and that it's between me and the best thorium in the crater. Go into the Plume's Throat and kill Hivebreaker "
        "Kryzz.",
        [boss("Hivebreaker Kryzz", THROAT)],
        "It's burning from the inside, so don't stand behind it either.",
        "It's done, then, and I hope it was quick.\n\nI've dug in some bad places because somebody told me to. If I'm ever that far "
        "down with the fire in my boots and still swinging, I'd want someone to come and tell me I could stop.",
        elite=True))

    # ============================================================================== THE UNDERSTORY (53-55)
    A(Q("ugx_the_old_way_down", "The Old Way Down", BRUNNA, 53, 54, "Kettlestone",
        "The pylons are asking somebody a question. There's an old Titan gate in the west cliff of the Terror Run that's never "
        "opened for anyone, and last week Odda Kettlestone leaned on it and fell through. She's my cousin, so of course she did. "
        "She says there's a whole valley under the crater with lamps in it. If the list gets written anywhere, it's written there. "
        "Go down the old way and find her at Lampside Camp, in the Understory, and give her my rubbings of all three lists.",
        [deliver("ugq_three_rubbings", "Take Brunna's rubbings to Lampwright Odda Kettlestone at Lampside Camp, in the Understory")],
        "If she offers to show you every lamp, tell her you've got a bad foot.",
        "Brunna's sent her homework, bless her, and it's all in the right order.\n\nI've seen these marks. They're cut over a door at "
        "the far end of the Nursery, as tall as I am. I didn't go in. I've leaned on enough things for one month.",
        turn_in_npc_id=ODDA, nxt="ugx_both", grant_items=carry("ugq_three_rubbings", "Three Rubbings", "Three long sheets of charcoal "
                                                               "rubbings, tied with a bootlace. The last one stops halfway "
                                                               "down.")))
    A(Q("ugx_somebody_rubs_them_out", "Who's Rubbing Out My Marks?", ODDA, 53, 54, "Lampwright's",
        "I put a chalk mark on each lamp when I've counted it, and somebody keeps rubbing them out. I sat up last night to catch "
        "them at it. It's the drones. They come along the garden with a little cloth, they wipe off my chalk, and then they stand "
        "there looking at the lamp as if they're proud of it. I'd find it sweet if they hadn't started on my tent. The Garden "
        "Sorting Drone works all round the Lamp Garden and up the Old Stair. Break a few of them so I can finish my count.",
        [k("Garden Sorting Drone", 7, UNDER)],
        "They'll step round you right up until you're in the way, and you'll be in the way.",
        "Four hundred and nineteen lamps, and I've counted every one of them twice with nobody helping.\n\nHalf of them are still "
        "burning. I've no idea on what. When I was an apprentice I couldn't get a lamp to last a week, and I had a great deal to "
        "say about it.",
        zone=UNDER))
    A(Q("ugx_i_know_a_nest", "I Know a Nest", INES, 54, 54, "Nest-Finder's",
        "I've dug up more nests than anybody living, and I know what I'm looking at, even when it's made of glass. There's a hall "
        "on the east side of the cavern with cradles in it, in rows, and each one's just the right size and just the right shape, "
        "and there's a hollow in the middle that's still warm. Somebody sat with these. I want to get close enough to measure one, "
        "but the Nursery Attendant puts me back outside every time. It isn't rough about it. It tucks my scarf in. Clear me a way "
        "to the middle row, please.",
        [explore(124, 34, "Get to the middle of the Nursery", zone=UNDER, radius=5), k("Nursery Attendant", 6, UNDER)],
        "If one of them starts to hum at you, then don't sit down, however much you'd like to.",
        "I got my hand flat in the hollow, and it's warm, and it's been worn smooth. You don't wear glass smooth in one season."
        "\n\nI used to tell my students that a nest is the only fossil of a feeling. I've waited my whole life to be this right "
        "about something.",
        zone=UNDER))
    A(Q("ugx_what_they_never_let_out", "What They Never Let Out", TORWA, 54, 54, "Pathfinder's",
        "There's a smell on the wind from the old gate, and I've been sleeping badly. I followed it down, and there's a wood of "
        "white mushrooms in the south of that cavern as tall as trees, and nothing sings in it. The Lampless Stalker hunts there. "
        "It's got no eyes, and it had its head turned to me before I'd put my foot down. I've hunted raptors since I was a calf, "
        "and I've never had one listen to my heart. Go down to the Understory and hunt the Pale Wood, before they find out how far "
        "that stair goes up.",
        [k("Lampless Stalker", 8, UNDER)],
        "Make up your mind before you go in, because they'll hear you doing it.",
        "You've come back quiet. I did too, and I went and stood in the sun for an hour.\n\nSomebody raised those, and looked at them, "
        "and shut the door. I've been angry with the Titans about a good many things. I think that door was the kindest thing they "
        "ever built."))
    A(Q("ugx_neighbours", "Neighbours", ODDA, 54, 55, "Lampwright's",
        "I've got to talk to you about the neighbours. The hive's come through the wall at the south-east end, right where the "
        "gallery stops, and they've knocked out two of my lamps doing it. Those lamps have been lit since before there were dwarves. "
        "The Gorishi Wallbreaker's still chewing at the hole, and the Gorishi Vanguard stands in front of it and looks at me. I've "
        "got a tent, a chalk, and a professor who thinks they're fascinating. Please go down to the Broken Wall and make them "
        "less so.",
        [k("Gorishi Wallbreaker", 6, UNDER), k("Gorishi Vanguard", 6, UNDER)],
        "They fight side by side in the gap, so don't go straight at the middle of them.",
        "That's bought us some peace, and I've been up a ladder and got one of the lamps going again.\n\nIt's a funny thing. The "
        "drones came along behind you and tidied up what you'd left, and they swept round the hole in the wall as if it had always "
        "been there.",
        zone=UNDER))
    A(Q("ugx_forty_empty_cells", "Forty Empty Cells", RENATA, 55, 55, "Bone-Yard",
        "Ines has been reading me the signs off the doors down there, and I want you to hear this one. There's a row of cells in "
        "the Hall of Sorting. Forty of them are empty, and each has a little plate that says what was in it and why it was let go. "
        "The last cell's locked, and there's no plate. Somebody's just carved the same mark over and over, all round the door, and "
        "Brunna says that it means 'sorry'. The hive's digging straight at it. Go into the Hall of Sorting and end it for Specimen "
        "Forty-One, before they let it out.",
        [boss("Specimen Forty-One", HALL)],
        "It's never seen anything but that room, so whatever it does, please don't be angry with it.",
        "Thank you for telling me all of it, and I did want to know.\n\nWe've got drawers like that back home, you know, in the "
        "basement, with things in them that somebody was ashamed of. I'm going to write it a plate, and I'll say that it had "
        "beautiful wings.",
        elite=True))
    A(Q("ugx_the_drones_step_round_her", "The Drones Step Round Her", KARNA, 55, 55, "Karna's",
        "I was a girl in this crater, and I've been frightened of a good many things in it, but I always knew where I stood. The "
        "gorillas don't like you, and the raptors do. The silithids are different. I watched one walk up to a drone, and the drone "
        "moved over. Brunna's found out they've got right into the Hall of Sorting, under the crater, and there's one in charge of "
        "it called Vanguard Ix'zara. If that hall's deciding who gets to live here, I don't want her standing next to it when it "
        "does.",
        [boss("Vanguard Ix'zara", HALL)],
        "Watch the swarm when she calls it, because it'll go for whoever's keeping the rest of you alive.",
        "She's dead, and I slept in the cave last night with the door open, the way we used to.\n\nIt doesn't tell us why the drones "
        "like them. Father always said that when you can't find the answer, you've got to write the question down properly, so I "
        "have, and I've pinned it over the stove.",
        elite=True))
    A(Q("ugx_the_king_is_walking", "The King Is Walking", TORWA, 54, 56, "Kingwalker's",
        "You'll have felt him by now. The cups on Dossie's shelf start to rattle, and everybody in the Refuge stops talking "
        "until they've finished. That's King Mosh. He walks the Basin and he walks Fire Plume Ridge, always the same way round, "
        "and for years he let the road alone. Since the young ones hatched he's been coming right up to the gate. I don't want "
        "him dead, and I'm not sure you could manage it. He has to be beaten once, properly, by something that lives here, and "
        "then he'll remember where his ground stops. Take your friends and go and stand up to King Mosh.",
        [boss("King Mosh", BASIN)],
        "He can't follow you between the trees, because he's too wide. If it's going badly, that's the way to run.",
        "He got up again. I watched him from the ridge, and he shook himself like a wet dog and went off the long way round.\n\n"
        "He'll keep his distance from the gate for a while, and then one day he won't, and we'll do this again. My father had it "
        "out with his mother, you know. It's how you live next to somebody like that.",
        elite=True))
    A(Q("ugx_a_spears_throw", "A Spear's Throw", KENNA, 54, 56, "Longspear's",
        "She came by again last night. I was on watch, and the Duchess walked past the end of the tents, near enough to hit with "
        "a spear, and I had one in my hand and I didn't throw it. The professors slept through the whole thing. In the morning "
        "they measured the prints and cheered. She's not angry with us. I think she's working out whether we're food, and it "
        "won't take her much longer. Doctor Balogun won't hear of killing her. So go out on the Terror Run and hurt the Duchess "
        "badly enough that she decides we aren't worth it.",
        [boss("The Duchess", RUN)],
        "You'll feel her before you see her. She walks the whole plain round, and she never leaves the trail for long.",
        "She's lying down by the creek, and she's breathing, and three of my scholars are crying about it.\n\nI told them what "
        "you did and why. The oldest one asked me whether you were frightened. I said that I hoped so, and he wrote it down.",
        zone=RUN, elite=True))
    A(Q("ugx_the_same_water", "The Same Water", RENATA, 55, 56, "Both Crowns",
        "I want you to picture something. King Mosh walks the Basin, and the Duchess walks the Terror Run, and there's one gap in "
        "the rock between the two of them. The creek's low this month, so they've both started coming to that gap to drink. "
        "Torwa's seen the prints cross. Neither one's ever met another animal its own size that wasn't family. When they do meet, "
        "one of them's going to die there, and then I'll have lost either the last king of this crater or the only grown "
        "Tyrannosaurus anybody's ever going to see. So get in between them, please, and give them both something worse to worry "
        "about.",
        [fight("ugx_the_same_water", "Break up the fight where the Terror Run meets the Basin")],
        "It's the gap at the east end of the plain, where the Basin road comes through. I know what I'm asking, and I've got no "
        "right to.",
        "They both walked away. I had Torwa tell me twice, and then I had to go and sit with the drawers for a bit.\n\nWhen I was "
        "a girl there was a painting on my wall of two of them fighting over something, and I used to lie there and wish I could "
        "see it. I'd forgotten that. I think I'd like it better if somebody painted this one.",
        elite=True))
    A(Q("ugx_both", "Both", BRUNNA, 55, 55, "Runekeeper's",
        "Here it is, then. There's a judge at the top of the Hall of Sorting, and it's called the Arbiter of Kinds, and the pylons "
        "have been asking it the one question for weeks. Do the people from Earth belong here or not? It's stuck, and I'll tell you "
        "why. Every time it gets hold of a rule that puts Doctor Falk on one side, it puts me there with her. A Titan machine that "
        "can't sort something throws it away. It's going to strike out the column with all of us in it. Take your friends, go up "
        "to its seat, and don't let it finish.",
        [boss("The Arbiter of Kinds", HALL)],
        "If it asks what you are, then you tell it the truth, and I'd like to see its face.",
        "I've been out to the First Pylon to look. The column's got a heading at last, one word long, and I sat down on the grass "
        "and laughed until my ribs hurt.\n\nThere are two marks for where a thing belongs. It's never used them together "
        "before. It says 'both'.",
        elite=True))
    return out
